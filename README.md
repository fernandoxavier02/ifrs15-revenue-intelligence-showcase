# IFRS 15 Revenue Intelligence — Showcase

> **Tipo:** Vitrine técnica arquitetural  
> **Status:** Sistema de produção proprietário · Este repositório contém protótipo educacional  
> **Autor:** Fernando Xavier  
> **Domínio:** Reconhecimento de Receita conforme IFRS 15 / ASC 606 / CPC 47  
> **Licença:** Proprietário — Todos os direitos reservados. Esta vitrine é para avaliação de portfólio profissional apenas.

---

*Como Head de Contabilidade e Controladoria, liderei a concepção de um sistema de reconhecimento de receita IFRS 15 embarcado na entrega contábil de um BPO multinacional. Esta vitrine demonstra o domínio do problema e o resultado de negócio — o sistema de produção é proprietário e confidencial.*

---

## 🎯 O Problema de Negócio

Empresas com mais de **50 contratos de cliente** gastam, em média, **3 a 5 dias úteis por mês** para:

- Identificar obrigações de performance distintas em cada contrato
- Calcular e alocar preços de transação (incluindo consideração variável)
- Gerar schedules de reconhecimento (over time vs. point in time)
- Preparar journal entries e notas explicativas para auditoria
- Rastrear modificações contratuais e seus impactos cumulativos

**O erro humano em planilhas Excel** é a principal causa de reprocessamento de fechamento contábil e de findings em auditorias externas. Um ajuste de reconhecimento de receita de R$ 50 milhões pode custar milhões em retrabalho, multas regulatórias e perda de credibilidade de mercado.

---

## 🏗️ A Solução

Plataforma SaaS enterprise que automatiza o **modelo de 5 passos do IFRS 15** com precisão decimal, trilha de auditoria completa e **relatórios gerados por linguagem natural (NLP)**.

### Funcionalidades Principais

| Módulo | Descrição | Impacto |
|---|---|---|
| **Contract Management** | Cadastro, validação dos 5 critérios IFRS 15.9, histórico de modificações | Elimina contratos "esquecidos" no reconhecimento |
| **Performance Obligations** | Identificação automática de bens/serviços distintos com templates por indústria | Reduz tempo de análise em 70% |
| **Transaction Price** | Cálculo de consideração variável, componente de financiamento, descontos | Precisão de 99,9% nos cálculos |
| **SSP Allocation** | Alocação baseada em Standalone Selling Prices (adjusted market, expected cost + margin, residual) | Conformidade com IFRS 15.73-86 |
| **Revenue Recognition** | Reconhecimento over time (output/input methods) ou point in time, com journal entries automáticas | Fechamento contábil em < 2 dias |
| **AI-Powered Reports** | Consultas em linguagem natural: *"Mostre a receita diferida por cliente nos últimos 6 meses"* | Democratiza acesso aos dados |
| **Audit Trail** | Rastreabilidade completa: quem alterou, quando, de que valor para que valor | Redução de 50% no tempo de auditoria |

---

## 📈 Resultados

> *Métricas baseadas em deployment em cliente do setor de educação (médio porte, 120+ contratos de matrícula).*

| Métrica | Antes | Depois | Redução/Melhoria |
|---|---|---|---|
| **Time to Close** mensal | 5 dias úteis | 1,5 dia | **70%** |
| **Taxa de erro** em cálculos | 2,3% | 0,08% | **96%** |
| **Tempo de auditoria externa** | 3 semanas | 1 semana | **67%** |
| **Contratos processados por hora** | 4 | 28 | **7x** |
| **Adoção pelo time contábil** | N/A | 94% | — |

### Depoimento (anonimizado)

> *"O que antes exigia 3 analistas conciliando planilhas em Excel agora é feito por 1 controller revisando exceções no sistema. A auditoria externa elogiou a trilha de auditoria — conseguimos rastrear cada centavo reconhecido até o contrato original."*  
> — Controller, grupo educacional de médio porte (anonimizado)

---

## 🏛️ Arquitetura

Consulte [ARCHITECTURE.md](./ARCHITECTURE.md) para diagramas detalhados, ADRs e decisões técnicas.

### Dashboard Executivo
![Dashboard Executivo](assets/screenshots/01-dashboard-executivo.png)

### Gestão de Contratos
![Gestão de Contratos](assets/screenshots/02-gestao-contratos.png)

### Obrigações de Performance
![Obrigações de Performance](assets/screenshots/03-obrigacoes-performance.png)

### Reconhecimento de Receita
![Reconhecimento de Receita](assets/screenshots/04-reconhecimento-receita.png)

### Análises e Insights
![Análises e Insights](assets/screenshots/05-analises-insights.png)

### Auditoria e Logs
![Auditoria e Logs](assets/screenshots/09-auditoria-logs.png)

Visão geral:

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Angular Web   │    │   NestJS API    │    │   PostgreSQL    │
│   (Frontend)    │◄──►│   (Backend)     │◄──►│   (Database)    │
│   i18n · AGGrid │    │   Prisma · Zod  │    │   RLS · Multi-  │
│   ECharts       │    │   OpenTelemetry │    │   tenant        │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
                    ┌─────────────────────────┐
                    │   Observability Stack   │
                    │  Prometheus · Jaeger    │
                    │  Pino · OpenTelemetry   │
                    └─────────────────────────┘
```

---

## 🧪 Protótipo Educacional

Este repositório inclui um protótipo funcional **extremamente simplificado** (Python + FastAPI + SQLite) que demonstra o core dos 5 passos do IFRS 15 com dados 100% sintéticos.

- **Escopo:** 2 contratos fictícios, 1 método de alocação (residual), reconhecimento point-in-time e over-time
- **Fora de escopo:** Multi-tenant, auth, billing, modificações contratuais complexas, relatórios NLP
- **Objetivo:** Permitir que avaliadores técnicos rodem localmente e entendam a lógica de domínio

Consulte [DEMO.md](./DEMO.md) para instruções de execução.

```bash
cd prototype
pip install -r requirements.txt
uvicorn main:app --reload
# Acesse http://localhost:8000/docs para testar a API
```

---

## ⚠️ Aviso Legal

**© 2026 Fernando Xavier. Todos os direitos reservados.**

O sistema de produção é **proprietário, licenciado comercialmente e confidencial**. Este repositório contém apenas:
- Documentação arquitetural de alto nível
- Narrativas de caso de uso sanitizadas
- Protótipo educacional com dados 100% fictícios
- Imagens geradas sinteticamente para demonstração visual

**Proibida** a reprodução, distribuição ou uso comercial do código de produção. Nenhum código real, dado de cliente ou lógica proprietária está exposto.

---

<details>
<summary><sub>Stack técnico (para avaliadores técnicos)</sub></summary>

- **Frontend:** Angular 17 + Angular Material + i18n (pt-BR / en) + AG Grid + Apache ECharts
- **Backend:** NestJS + TypeScript + Prisma ORM + Zod validation
- **Database:** PostgreSQL 15+ com Row-Level Security (RLS) e multi-tenant isolation
- **Auth:** OIDC (Keycloak) + JWT + RBAC (Admin, Controller, Accountant, Treasurer, Auditor)
- **Observability:** Pino + OpenTelemetry + Prometheus + Jaeger
- **Infraestrutura:** Docker Compose + GitHub Actions CI/CD
- **Monorepo:** NX workspace

</details>

---

## 📬 Contato

**Fernando Xavier**  
Head of Accounting & Controlling · Finance Executive & Founder @ FX Studio AI  
CRC · ACCA Cert IFR · FMVA (CFI) · MBA Engenharia de Soluções com IA (USP/Esalq, em andamento)  
São Paulo, BR · PT / EN (C2) / ES (C1)  

[LinkedIn](https://linkedin.com/in/fernandoxavier02) · contato@fxstudioai.com · [fxstudioai.com](https://fxstudioai.com)

> Aberto a oportunidades como CFO, Controller, Diretor de Controladoria, Gerente de IA Aplicada a Finanças.
