# IFRS 15 Revenue Intelligence — Showcase

> **Tipo:** Vitrine técnica arquitetural  
> **Status:** Protótipo público educacional com dados sintéticos
> **Autor:** Fernando Xavier  
> **Domínio:** Reconhecimento de Receita conforme IFRS 15 / ASC 606 / CPC 47  
> **Licença:** Proprietário — Todos os direitos reservados. Esta vitrine é para avaliação de portfólio profissional apenas.

---

*Esta vitrine demonstra, em um cenário sintético, como modelar contratos, obrigações de performance, alocação e schedules de reconhecimento de receita. Não representa um sistema de cliente nem publica resultados de produção.*

---

## 🎯 O Problema de Negócio

Equipes financeiras precisam analisar contratos para:

- Identificar obrigações de performance distintas em cada contrato
- Calcular e alocar preços de transação (incluindo consideração variável)
- Gerar schedules de reconhecimento (over time vs. point in time)
- Preparar journal entries e notas explicativas para auditoria
- Rastrear modificações contratuais e seus impactos cumulativos

Uma implementação com regras explícitas, schedules reproduzíveis e trilha de auditoria pode reduzir dependência de planilhas e tornar exceções mais fáceis de revisar.

---

## 🏗️ A Solução

Protótipo educacional que implementa o **modelo de 5 passos do IFRS 15** com dados sintéticos, alocação residual, reconhecimento point-in-time/over-time e endpoints FastAPI para inspeção.

### Funcionalidades Principais

| Módulo | Descrição | Impacto |
|---|---|---|
| **Contract Management** | Cadastro, validação dos 5 critérios IFRS 15.9, histórico de modificações | Elimina contratos "esquecidos" no reconhecimento |
| **Performance Obligations** | Modelagem de bens/serviços distintos em contratos sintéticos | Regra de domínio explícita |
| **Transaction Price** | Cálculo do preço de transação do fixture | Valores reproduzíveis |
| **SSP Allocation** | Alocação baseada em Standalone Selling Prices (adjusted market, expected cost + margin, residual) | Conformidade com IFRS 15.73-86 |
| **Revenue Recognition** | Reconhecimento over time ou point in time no engine | Schedule verificável |
| **API demonstrativa** | Endpoints para contratos, detalhes e waterfall | Exploração local via Swagger |

---

## 📈 Evidência pública

O repositório oferece código executável, dois contratos fictícios, schedules conhecidos, endpoints documentados e testes automatizados. Não há métricas de clientes, adoção, depoimentos ou desempenho de produção declarados aqui.

---

## 🏛️ Arquitetura

Consulte [ARCHITECTURE.md](./ARCHITECTURE.md) para diagramas detalhados, ADRs e decisões técnicas.

Os diagramas e a stack enterprise descritos abaixo são referências arquiteturais; o código público executável é o protótipo Python descrito na seção seguinte.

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

Este repositório contém apenas:
- Documentação arquitetural de alto nível
- Protótipo educacional com dados 100% fictícios
- Imagens geradas sinteticamente para demonstração visual

Nenhum dado de cliente ou resultado de produção está exposto.

---

<details>
<summary><sub>Stack técnico (para avaliadores técnicos)</sub></summary>

- **Protótipo executável:** Python + FastAPI + Pydantic + SQLite in-memory
- **Dados:** fixtures sintéticos em `prototype/data/seed_contracts.json`
- **Referência arquitetural:** Angular, NestJS, PostgreSQL, RLS, OIDC, OpenTelemetry e Docker Compose são descritos como evolução possível, não como componentes deste protótipo

</details>

---

## 📬 Contato

[LinkedIn](https://linkedin.com/in/fernandoxavier02) · [FX Studio AI](https://fxstudioai.com)
