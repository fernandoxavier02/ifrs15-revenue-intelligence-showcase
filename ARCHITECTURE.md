# Arquitetura — IFRS 15 Revenue Intelligence

> Documentação arquitetural de alto nível do sistema de produção.  
> Detalhes sensíveis de infraestrutura, credenciais e endpoints internos foram omitidos.

---

## 1. Visão Geral da Arquitetura

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              CLIENT LAYER                                    │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐ │
│  │  Web App    │  │  Mobile*    │  │  API Clients│  │  Excel Import/Export│ │
│  │  Angular 17 │  │  (Future)   │  │  (REST)     │  │  (Bulk Operations)  │ │
│  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘  └──────────┬──────────┘ │
└─────────┼────────────────┼────────────────┼────────────────────┼────────────┘
          │                │                │                    │
          └────────────────┴────────────────┴────────────────────┘
                                    │
                    ┌───────────────▼────────────────┐
                    │      API GATEWAY / WAF         │
                    │   Rate Limiting · SSL · CORS   │
                    └───────────────┬────────────────┘
                                    │
┌───────────────────────────────────▼─────────────────────────────────────────┐
│                            APPLICATION LAYER                               │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                     NestJS Monolithic API                            │   │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐  │   │
│  │  │  Auth    │ │ Contracts│ │ Revenue  │ │ Reports  │ │  Health  │  │   │
│  │  │  Module  │ │ Module   │ │ Module   │ │ Module   │ │  Module  │  │   │
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────┘ └──────────┘  │   │
│  │                                                                      │   │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────────────┐   │   │
│  │  │  Zod     │ │  Prisma  │ │  Telemetry│ │  AI Report Service   │   │   │
│  │  │Validation│ │  ORM     │ │  (Otel)   │ │  (NLP → SQL)         │   │   │
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────────────────┘   │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
┌───────────────────────────────────▼─────────────────────────────────────────┐
│                              DATA LAYER                                    │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    PostgreSQL 15+ (Primary)                          │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌────────────┐ │   │
│  │  │  tenants    │  │  contracts  │  │ performance │  │  revenue   │ │   │
│  │  │  (RLS)      │  │  (IFRS 15.9)│  │ obligations │  │ schedules  │ │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └────────────┘ │   │
│  │                                                                      │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌────────────┐ │   │
│  │  │  audit_log  │  │  ssp_prices │  │  journal_   │  │  users/    │ │   │
│  │  │  (immutable)│  │  (history)  │  │  entries    │  │  roles     │ │   │
│  │  └─────────────┘  └─────────────┘  └─────────────┘  └────────────┘ │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
┌───────────────────────────────────▼─────────────────────────────────────────┐
│                         OBSERVABILITY LAYER                                │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐│
│  │   Pino      │  │ Prometheus  │  │   Jaeger    │  │  Alert Manager      ││
│  │   (Logs)    │  │  (Metrics)  │  │  (Traces)   │  │  (SLA < 500ms)      ││
│  └─────────────┘  └─────────────┘  └─────────────┘  └─────────────────────┘│
└─────────────────────────────────────────────────────────────────────────────┘
```

*Mobile app previsto para fase futura (não implementado no MVP).

---

## 2. IFRS 15 Domain Model (Simplificado)

```
┌─────────────────┐       ┌─────────────────────────┐       ┌─────────────────┐
│    Contract     │1─────N│  Performance Obligation │1─────N│  RevenueSchedule│
├─────────────────┤       ├─────────────────────────┤       ├─────────────────┤
│ id              │       │ id                      │       │ id              │
│ contract_number │       │ contract_id (FK)        │       │ pob_id (FK)     │
│ customer_id     │       │ description             │       │ period          │
│ transaction_price│      │ standalone_selling_price│       │ recognized_amount│
│ currency        │       │ allocated_price         │       │ deferred_amount │
│ start_date      │       │ recognition_method      │       │ journal_entry_id│
│ end_date        │       │   (OVER_TIME / PIT)     │       │                 │
│ status          │       │ progress_metric         │       │                 │
│   (DRAFT/ACTIVE)│       │   (OUTPUT / INPUT)      │       │                 │
└─────────────────┘       └─────────────────────────┘       └─────────────────┘
         │
         │1─────N
         ▼
┌─────────────────┐
│ContractModification
├─────────────────┤
│ id              │
│ contract_id (FK)│
│ modification_type│     SEPARATE / TERMINATION+NEW / PROSPECTIVE
│ price_change    │
│ effective_date  │
│ cumulative_catchup│
└─────────────────┘
```

---

## 3. Decisões Arquiteturais (ADRs)

### ADR-001 — Monorepo com NX

**Contexto:** Sistema com frontend Angular e backend NestJS compartilhando interfaces TypeScript, schemas Zod e tipos Prisma.

**Decisão:** NX workspace com libraries compartilhadas (`shared-types`, `shared-validation`).

**Consequência:** 
- ✅ Uma fonte de verdade para contratos de API
- ✅ Builds otimizados com cache distribuído
- ⚠️ Curva de aprendizado para devs unfamiliar com NX

### ADR-002 — PostgreSQL RLS para Multi-tenant

**Contexto:** Clientes exigem isolamento rigoroso de dados. Erros de query podem expor dados de outros tenants.

**Decisão:** Row-Level Security no PostgreSQL + `tenant_id` em toda tabela. Aplicação nunca filtra tenant no WHERE — o banco faz isso via políticas de segurança.

**Consequência:**
- ✅ Isolamento garantido a nível de banco
- ✅ Auditoria simplificada (políticas centralizadas)
- ⚠️ Overhead de performance de ~5-10% em queries complexas

### ADR-003 — AI Reports via NLP → SQL

**Contexto:** Controllers e Auditors precisam de relatórios ad-hoc sem depender do time de BI.

**Decisão:** Serviço que converte perguntas em linguagem natural para queries SQL parametrizadas via LLM (GPT-4o-mini), com validação de schema e sandboxing de dados.

**Consequência:**
- ✅ Democratização de relatórios
- ⚠️ Requer validação rigorosa para prevenir SQL injection conceitual
- ⚠️ LLM pode alucinar nomes de colunas — fallback para pre-approved templates

### ADR-004 — Event Sourcing parcial para Audit Trail

**Contexto:** Auditores exigem rastreabilidade completa de toda modificação em contrato e receita.

**Decisão:** Tabela `audit_log` append-only com eventos estruturados (JSONB). Não é full event sourcing (mantemos estado atual em tabelas normais), mas todo mutation gera evento imutável.

**Consequência:**
- ✅ Auditoria completa sem complexidade de event sourcing total
- ✅ Performance de leitura preservada
- ⚠️ Volume de dados cresce rapidamente — retenção de 7 anos + cold storage

---

## 4. Fluxo de Dados — Revenue Recognition

```mermaid
sequenceDiagram
    participant U as Usuário (Controller)
    participant A as Angular Web
    participant N as NestJS API
    participant E as Revenue Engine
    participant P as PostgreSQL
    participant L as Audit Log

    U->>A: Cria contrato + POBs
    A->>N: POST /contracts
    N->>N: Valida IFRS 15.9 (Zod)
    N->>P: INSERT contract (tenant_id via RLS)
    P-->>N: contract_id
    N->>E: Calculate SSP Allocation
    E->>E: Alocação proporcional
    E->>P: INSERT revenue_schedules
    N->>L: INSERT audit event
    N-->>A: Contract + Schedules
    A-->>U: Dashboard com waterfall
```

---

## 5. Segurança e Compliance

| Requisito | Implementação |
|---|---|
| **Isolamento de Tenant** | PostgreSQL RLS + `tenant_id` em todas as tabelas |
| **Autenticação** | OIDC (Keycloak) + JWT com expiry curto (15min) |
| **Autorização** | RBAC com 5 roles + permission matrix granular |
| **Audit Trail** | Append-only log com hash chain (imutabilidade verificável) |
| **Criptografia** | TLS 1.3 em trânsito; AES-256-at-rest no PostgreSQL |
| **Input Validation** | Zod schemas em todos os endpoints; sanitização de SQL via Prisma |
| **Rate Limiting** | 100 req/min por usuário; 1000 req/min por tenant |

---

## 6. Escalabilidade

| Métrica | Capacidade Atual | Estratégia de Escala |
|---|---|---|
| Contratos por tenant | 10.000 | Particionamento por tenant_id + índices compostos |
| Usuários simultâneos | 200 | Horizontal scaling do backend (stateless) |
| Latência p95 (API) | < 500ms | Query optimization + Redis cache para SSP lookups |
| Throughput de reports | 50/min | Fila assíncrona (BullMQ) para relatórios pesados |
