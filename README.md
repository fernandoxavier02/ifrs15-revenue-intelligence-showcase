# IFRS 15 Revenue Intelligence — Showcase

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](LICENSE)
[![Domain: Financial Engineering](https://img.shields.io/badge/Domain-IFRS_15_%2F_ASC_606-412991.svg?style=for-the-badge)](https://github.com/fernandoxavier02)
[![FX Studio AI](https://img.shields.io/badge/FX_Studio_AI-Finance_Architecture-FF6B6B?style=for-the-badge)](https://github.com/fernandoxavier02)

**Architectural showcase and executable prototype for the 5-Step Revenue Recognition Model under IFRS 15 / ASC 606 / CPC 47.**

</div>

---

## 🌟 Executive Overview

This showcase models multi-element customer contracts, distinct performance obligations, transaction price allocation (including Standalone Selling Price / SSP methods), and revenue recognition schedules (over time vs. point in time) via a runnable FastAPI engine.

---

## 🎯 The 5-Step Model Implementation

| Step | IFRS 15 Standard | Engine Implementation |
| :--- | :--- | :--- |
| **Step 1** | Identify the contract with a customer | Contract validation against criteria in IFRS 15.9 |
| **Step 2** | Identify distinct performance obligations | Bundled goods and service decomposition |
| **Step 3** | Determine the transaction price | Fixed consideration and variable fee modeling |
| **Step 4** | Allocate transaction price to obligations | Standalone Selling Price (SSP) & residual allocation methods |
| **Step 5** | Recognize revenue as obligations are satisfied | Point-in-time vs. straight-line / milestone over-time schedules |

---

## 🏗️ Core Modules & Capabilities

| Module | Description | Impact |
| :--- | :--- | :--- |
| **Contract Management** | Contract registration, criteria validation, and modification tracking | Eliminates unmonitored contract obligations |
| **Performance Obligations** | Granular modeling of distinct goods and services | Explicit domain rule enforcement |
| **SSP Allocation Engine** | Adjusted market, expected cost plus margin, and residual methods | Compliance with IFRS 15.73–86 |
| **Revenue Waterfall** | Verifiable monthly recognition schedules with journal entry readiness | Automated revenue accounting schedules |
| **FastAPI Interactive Docs** | REST endpoints for contracts, waterfall inspection, and schedule export | Live local Swagger exploration |

---

## 🏛️ Architecture Blueprint

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Web Frontend  │    │  FastAPI Engine │    │    Database     │
│   (Angular/UI)  │◄──►│  (Python 3.11)  │◄──►│  (PostgreSQL)   │
│   AGGrid/Charts │    │  IFRS 15 Model  │    │  Tenant Scoped  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

---

## 🧪 Educational Prototype Quickstart

This repository includes a standalone Python + FastAPI prototype with synthetic fixtures demonstrating the end-to-end allocation and recognition engine:

```bash
cd prototype
python -m venv .venv
# On Windows: .venv\Scripts\activate
# On Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Once running, visit **`http://localhost:8000/docs`** to explore the interactive API endpoints and waterfalls.

---

## 📄 License & Attribution

- **Author:** [Fernando Xavier](https://github.com/fernandoxavier02) — *Founder, FX Studio AI | Finance Executive*
- **License:** [MIT License](LICENSE)
