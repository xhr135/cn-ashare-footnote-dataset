# China A-Share Annual Report Footnote & Supply-Chain Dataset (2023–2025)
**中国 A 股上市公司年报附注与供应链全景结构化数据集（自带原 PDF 页码溯源）**

[[https://img.shields.io/badge/Free_Sample-27_Flagship_Leaders-blue]](#free-sample-included)
[[https://img.shields.io/badge/Audit-Dual--LLM_Verified_%2B_PDF_Pages-green]](#why-this-dataset)

Most financial APIs only expose surface-level income statements and balance sheets. The real alpha—and hidden landmines—live 100+ pages deep inside **annual report footnotes**: top-5 customer/supplier concentration, product-level gross margin reversals, construction-in-progress (CIP) budget overruns, related-party pricing, pending lawsuits, and R&D pipelines.

This repository provides a **free 27-leader sample pack** (CATL, BYD, Kweichow Moutai, Innolight, Cambricon, SMIC, NAURA, Sanhua, Leaderdrive, etc.) and links to the full structured dataset.

---

## Why This Dataset?
- **100% Page-Number Provenance (`source_pages`)**: Every single extracted row cites the exact page(s) in the official CNINFO annual report PDF (e.g., `P14-P15`, `P203-P204`) for instant auditability—zero black-box LLM hallucinations.
- **Dual-Model Cross-Audit + Math Reconciliation**: Extracted via Stage-1 LLM, verified with deterministic accounting reconciliation, and cross-audited by an independent Stage-2 LLM.
- **6 High-Signal Footnote Modules (7-Sheet Excel + Parquet + JSONL)**:
  1. `Top-5 Customers & Suppliers` (concentration %, amount, related-party flag)
  2. `Product-Level Gross Margins` (2023–2025 cross-year margin reversals)
  3. `Construction in Progress (CIP)` (budget vs. actual spend %, completion progress)
  4. `Material Related-Party Transactions` (counterparty, relationship, direction, amount)
  5. `Litigation & External Guarantees` (hidden off-balance-sheet risk)
  6. `Core R&D Pipelines` (active projects, R&D spend, commercialization stage)

---

## Real Counter-Intuitive Signals Uncovered (v1.0 · 448 Companies, 1,316 Reports)
| Signal Type | Company | Finding (2023 → 2025) | Original PDF Page |
|---|---|---|---|
| **Margin Reversal** | 锌业股份 (`000751`) | Sulfuric acid gross margin **-45.72% → +62.15%** (`+107.87pct`) | `P14-15 → P13-14` |
| **Margin Reversal** | 云南铜业 (`000878`) | Sulfuric acid gross margin **-6.06% → +66.27%** (`+72.33pct`) | `P25 → P24-25` |
| **Related-Party Risk** | 高新发展 (`000628`) | #1 customer accounts for **91.41%** of sales (Related Party = Yes) | `2024 P25-26` |
| **CIP Overrun** | 亚太实业 (`000691`) | Two capex projects at **367.0%** & **261.2%** of budget | `P203-204`, `P166-167` |

---

## Free Sample Included
Download directly from `sample_data/`:
- `sample_data/sample_27_leaders_2023_2025.xlsx` — 7-sheet Excel for 27 flagship A-share leaders (AI compute, semiconductors, humanoid robotics, EV, liquor, non-ferrous)
- `sample_data/sample_27_leaders_gold.jsonl` — Gold-verified structured JSONL records
- `quickstart.py` — 20-line Python script to inspect supply-chain concentration & margin changes

---

## Get the Full Dataset

| Edition | Coverage | Formats | Download |
|---|---|---|---|
| **v1.0 Core Pack (Instant Download)** | 448 Shenzhen Main Board + 25 Flagship Leaders (**1,316 reports**, 33,000+ rows) | 7-Sheet Excel + Parquet + JSONL | **[Buy on Gumroad ($29)](https://8527262910673.gumroad.com/l/cn-ashare-footnotes-v1)** |
| **v1.0 Full Batch (中国区 · 面包多)** | **448 Companies / 1,316 Reports** (2023–2025) | 7-Sheet Excel + Gold JSONL | [¥99 微信/支付宝直购](https://mbd.pub/o/bread/YZaXmpxpbQ==) |
| **v2.0 Full A-Share Vault** | Full **5,000+ A-Share Companies** (2023?2025, ~15,000 reports) | Excel + Parquet + SQLite + JSONL | *Pipeline Running ? Coming Soon* |

> **Disclaimer**: All records are structured from publicly disclosed corporate annual reports (CNINFO) for financial research, quantitative modeling, and educational purposes only. Not investment advice.
