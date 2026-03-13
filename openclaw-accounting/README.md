# openclaw-accounting

**Open Claw Research — Accounting & Bookkeeping Skill**

A complete, professional-grade accounting and bookkeeping skill for use with Claude AI (claude.ai custom skills). Covers everything a qualified bookkeeper, management accountant, or finance specialist uses — from double-entry journals to VAT returns to financial statement production.

> **Before using:** Update account codes and tax thresholds in
> `references/` to match your entity. UK defaults are provided.

---

## What This Skill Does

Installs into Claude as a persistent skill that gives Claude:

- Full double-entry bookkeeping knowledge
- Complete Chart of Accounts (UK, 0000–9999 range)
- Transaction classification rules with decision trees
- Journal entry templates for 18+ common scenarios
- VAT rules, rates, schemes, and return computation
- UK Corporation Tax, Self-Assessment, PAYE knowledge
- R&D Tax Credit guidance (merged scheme + SME)
- Payroll processing (PAYE, NI, RTI, auto-enrolment)
- Month-end and year-end close checklists
- Bank reconciliation procedures
- Financial statement formats (P&L, Balance Sheet, Cash Flow)
- 30+ financial ratios with interpretation
- 13-week cash flow forecasting model
- Firefly III conventions and category naming

---

## File Structure

```
openclaw-accounting/
├── SKILL.md                          ← Main skill entry point (load this into Claude)
├── README.md                         ← This file
├── .gitignore
├── references/
│   ├── chart-of-accounts.md          ← Full account code list (0000–9999)
│   ├── bookkeeping-rules.md          ← Double-entry rules, journal templates
│   ├── financial-statements.md       ← P&L, Balance Sheet, Cash Flow formats
│   ├── tax-compliance.md             ← VAT, CT, Self-Assessment, R&D, MTD
│   ├── payroll.md                    ← PAYE, NI, RTI, pensions, P11D
│   ├── reconciliation.md             ← Bank rec, month-end, year-end checklists
│   ├── cashflow.md                   ← Cash flow forecasting, 13-week model
│   ├── ratios-analysis.md            ← 30+ financial ratios with benchmarks
│   └── firefly-conventions.md        ← Firefly III categories, tags, budgets
└── scripts/
    ├── validate_transactions.py      ← Validate CSV transactions for errors
    ├── generate_report.py            ← Generate P&L, Balance Sheet from CSV
    ├── reconcile.py                  ← Bank reconciliation matcher
    └── vat_return.py                 ← Compute VAT return boxes from CSV
```

---

## Installation

### Install into Claude.ai

1. Go to [claude.ai](https://claude.ai) → Settings → Skills (or Projects)
2. Create a new Skill
3. Upload `SKILL.md` as the skill definition
4. Name it: `openclaw-accounting`
5. Claude will now load this skill whenever accounting/finance tasks come up

### Install from this repo

```bash
git clone https://github.com/webbma03/X27-Get-A-Grip.git
```

Then upload the folder or `SKILL.md` to Claude per the instructions above.

---

## Using the Scripts

All scripts require Python 3.8+. No external dependencies — standard library only.

### Validate Transactions

```bash
python scripts/validate_transactions.py my_transactions.csv
python scripts/validate_transactions.py my_transactions.csv --report validation_report.txt
```

**Input CSV columns:**
```
date, reference, description, account_code, debit, credit, vat_code, notes
```

### Generate Financial Reports

```bash
python scripts/generate_report.py transactions.csv --period "January 2025"
python scripts/generate_report.py transactions.csv --start 2025-01-01 --end 2025-01-31 --output reports.txt
```

### Bank Reconciliation

```bash
python scripts/reconcile.py --books books.csv --bank bank_statement.csv
python scripts/reconcile.py --books books.csv --bank bank_statement.csv --window 7 --output rec_report.txt
```

**books.csv columns:** `date, reference, description, amount, account_code`  
**bank_statement.csv columns:** `date, description, amount, balance`

### VAT Return

```bash
python scripts/vat_return.py transactions.csv --start 2025-01-01 --end 2025-03-31
python scripts/vat_return.py transactions.csv --start 2025-01-01 --end 2025-03-31 --period "Q4 2024-25" --output vat_return.txt
```

---

## Coverage

This skill covers UK accounting standards and HMRC rules:

| Area | Covered |
|---|---|
| Double-entry bookkeeping | ✅ Full |
| Chart of Accounts | ✅ 0000–9999 (UK) |
| VAT (all rates and schemes) | ✅ Full inc. FRS, Cash, PVA |
| Corporation Tax (CT600) | ✅ Full inc. R&D, capital allowances |
| Self-Assessment (SA100) | ✅ Full |
| PAYE / NI / RTI | ✅ Full |
| Auto-enrolment / Pensions | ✅ Full |
| P11D / Benefits in Kind | ✅ Full |
| Making Tax Digital (MTD) | ✅ VAT + ITSA |
| Financial Statements | ✅ P&L, BS, CFS, SOCE |
| FRS 102 (UK GAAP) | ✅ Core principles |
| Management Accounts | ✅ Full monthly pack |
| Bank Reconciliation | ✅ Full procedure |
| Cash Flow Forecasting | ✅ 13-week + annual |
| Financial Ratios | ✅ 30+ ratios |
| Firefly III | ✅ Categories, tags, budgets |

---

## Customisation

To adapt for your entity:

1. **Chart of Accounts**: Edit `references/chart-of-accounts.md` — add custom codes in gaps
2. **Depreciation policy**: Update the policy table in the Fixed Assets section
3. **Firefly categories**: Edit `references/firefly-conventions.md` to match your Firefly setup
4. **Tax rates**: Update annually — all rates have "verify with HMRC" notes where they may change
5. **Capitalisation threshold**: Default is £500 — change in `chart-of-accounts.md` and `SKILL.md`

---

## Maintenance

Tax rates and thresholds change annually (usually from 6 April). Files to review each year:
- `references/tax-compliance.md` — VAT thresholds, IT bands, CT rates, NI rates, penalty rules
- `references/payroll.md` — NI thresholds, NMW, SSP/SMP/SPP rates, pension thresholds
- `references/ratios-analysis.md` — Industry benchmarks (review periodically)

---

## Licence

MIT — use freely, adapt for your needs. Not a substitute for professional accountancy advice.
Always verify with a qualified accountant for your specific circumstances.

---

*Built for Open Claw Research | Accounting knowledge current to UK tax year 2025/26*
