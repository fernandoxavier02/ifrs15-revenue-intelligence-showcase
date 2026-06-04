# Demo — Protótipo Educacional IFRS 15

> Este protótipo é uma **simplificação didática** do motor de domínio IFRS 15.  
> Não possui multi-tenant, autenticação, billing, nem a stack enterprise completa.  
> Foco exclusivo: demonstrar os 5 passos do IFRS 15 com dados sintéticos.

---

## 📋 Pré-requisitos

- Python 3.11+
- pip

---

## 🚀 Execução

```bash
cd prototype

# 1. Criar ambiente virtual (recomendado)
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Executar
uvicorn main:app --reload

# 4. Acessar documentação interativa
open http://localhost:8000/docs
```

---

## 🧪 O que o protótipo faz

### Contratos pré-carregados (dados 100% sintéticos)

| # | Cliente | Tipo | Preço Transação | POBs | Método |
|---|---------|------|-----------------|------|--------|
| 1 | Empresa Fictícia S.A. | SaaS Anual | R$ 120.000 | Licença (12x) + Implementação (PIT) | Over Time + Point in Time |
| 2 | Educação Exemplo Ltda. | Curso Pós | R$ 36.000 | Matrícula (18x) | Over Time |

### Endpoints disponíveis

| Endpoint | Descrição |
|---|---|
| `GET /contracts` | Lista todos os contratos |
| `GET /contracts/{id}` | Detalhes do contrato com POBs e schedule |
| `GET /contracts/{id}/waterfall` | Revenue waterfall do contrato |
| `POST /contracts/{id}/calculate` | Recalcula alocação e schedule |

### Exemplo de uso via curl

```bash
# Listar contratos
curl http://localhost:8000/contracts

# Ver waterfall do contrato 1
curl http://localhost:8000/contracts/1/waterfall

# Saída esperada (simplificada):
# {
#   "contract_id": 1,
#   "customer": "Empresa Fictícia S.A.",
#   "total_transaction_price": 120000.00,
#   "performance_obligations": [
#     {
#       "description": "Licença SaaS Anual",
#       "standalone_selling_price": 100000.00,
#       "allocated_price": 100000.00,
#       "recognition_method": "OVER_TIME",
#       "schedule": [
#         {"month": 1, "recognized": 8333.33, "deferred": 91666.67},
#         {"month": 2, "recognized": 8333.33, "deferred": 83333.34},
#         ...
#       ]
#     },
#     {
#       "description": "Implementação",
#       "standalone_selling_price": 25000.00,
#       "allocated_price": 20000.00,
#       "recognition_method": "POINT_IN_TIME",
#       "schedule": [
#         {"month": 1, "recognized": 20000.00, "deferred": 0.00}
#       ]
#     }
#   ]
# }
```

---

## 🏗️ Estrutura do protótipo

```
prototype/
├── main.py              # FastAPI app e endpoints
├── models.py            # Pydantic models (Contract, POB, Schedule)
├── engine.py            # Lógica dos 5 passos IFRS 15
├── database.py          # SQLite in-memory + seed data
├── data/
│   └── seed_contracts.json   # Dados sintéticos
├── tests/
│   └── test_engine.py   # 3 testes golden (valores conhecidos)
└── requirements.txt     # Dependências
```

---

## ⚠️ Limitações do protótipo vs. Produção

| Funcionalidade | Protótipo | Produção |
|---|---|---|
| Banco de dados | SQLite in-memory | PostgreSQL 15+ com RLS |
| Auth | Nenhuma | OIDC + JWT + RBAC |
| Multi-tenant | Não | Sim (isolamento por RLS) |
| Modificações contratuais | Não | Sim (3 tipos: separate, termination+new, prospective) |
| SSP Methods | Residual only | Adjusted market, expected cost + margin, residual |
| Relatórios NLP | Não | Sim (GPT-4o-mini → SQL parametrizado) |
| Observability | Não | Pino + OpenTelemetry + Prometheus |
| CI/CD | Não | GitHub Actions + security scanning |

---

## 📝 Disclaimer

Os dados utilizados neste protótipo são **100% fictícios**:
- Empresas: "Empresa Fictícia S.A.", "Educação Exemplo Ltda."
- CNPJs: 00.000.000/0001-00, 11.111.111/0001-11
- Valores: arbitrários para demonstração de cálculo

Qualquer semelhança com dados reais é mera coincidência.
