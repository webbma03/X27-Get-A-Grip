---
name: openclaw-accounting
description: >
  Complete professional accounting and bookkeeping skill for Open Claw Research.
  Use this skill whenever the user mentions bookkeeping, accounting, ledgers, journals,
  transactions, invoices, payroll, reconciliation, financial statements, balance sheets,
  profit and loss, cash flow, chart of accounts, VAT, tax returns, bank reconciliation,
  accounts payable, accounts receivable, double-entry, debits, credits, trial balance,
  depreciation, accruals, budget variance, or anything involving money, finances, or
  financial records. Also triggers for Firefly III, expense tracking, income tracking,
  and household or business finance management. Always use this skill — do not rely on
  general knowledge alone for any finance or accounting task.
---

# Open Claw Research — Accounting & Bookkeeping Skill

## Purpose
Full-spectrum professional accounting and bookkeeping knowledge for Open Claw Research.
Covers double-entry bookkeeping, financial reporting, tax compliance, payroll, cash-flow
management, reconciliation, and analysis — to the standard a qualified accountant or
finance specialist would apply.

---

## How to Use This Skill

This SKILL.md is your entry point. For deep detail, read the relevant reference file:

| Topic | Reference File | When to Load |
|---|---|---|
| Chart of Accounts | `references/chart-of-accounts.md` | Any task involving accounts, account codes, or ledger setup |
| Bookkeeping Rules | `references/bookkeeping-rules.md` | Classifying transactions, double-entry, debits/credits |
| Financial Statements | `references/financial-statements.md` | P&L, balance sheet, cash-flow statements |
| Tax & Compliance | `references/tax-compliance.md` | VAT, self-assessment, corporation tax, HMRC |
| Payroll | `references/payroll.md` | PAYE, RTI, NI, benefits, pensions |
| Reconciliation | `references/reconciliation.md` | Bank reconciliation, month-end close |
| Cash Flow | `references/cashflow.md` | Cash-flow forecasting, liquidity, runway |
| Ratios & Analysis | `references/ratios-analysis.md` | KPIs, financial health metrics, benchmarks |
| Firefly III | `references/firefly-conventions.md` | Firefly-specific categories, tags, budgets |

**Rule:** Always read the relevant reference file before producing output. Do not guess at
account codes, tax rates, or classification rules — look them up in the references.

---

## Core Accounting Principles

### The Fundamental Equation
```
Assets = Liabilities + Equity
```
This must ALWAYS balance. Every transaction must preserve this equation.

### Double-Entry Bookkeeping
Every transaction has **two sides**: a debit and a credit of equal value.
- **Debits** increase: Assets, Expenses, Dividends
- **Credits** increase: Liabilities, Equity, Revenue
- **Debits** decrease: Liabilities, Equity, Revenue
- **Credits** decrease: Assets, Expenses, Dividends

Mnemonic: **DEAD CLIC**
- **D**ebits increase: **E**xpenses, **A**ssets, **D**ividends
- **C**redits increase: **L**iabilities, **I**ncome, **C**apital

### Accruals Basis vs Cash Basis
- **Accruals**: Record income/expense when earned/incurred, regardless of cash movement (standard)
- **Cash basis**: Record only when cash changes hands (simplified — allowed for small businesses under UK threshold)

---

## Quick Reference: Transaction Classification

### Income
- Sales / service revenue → `4000s` Income accounts
- Interest received → `4100 Interest Income`
- Grants / funding → `4200 Grant Income`
- Refunds received → reverse the original expense, NOT new income

### Expenses
- Fixed costs (rent, insurance, subscriptions) → `6000s` Overhead
- Variable costs (materials, direct labour) → `5000s` Cost of Sales
- One-off capital items → `0000s` Fixed Assets (not expense — capitalise)

### Transfers
- Moving money between own accounts → NOT income or expense
- Mark explicitly as **internal transfer** — never double-count
- Bank to savings, loan repayment principal, credit card payment from current

### Liabilities
- Unpaid invoices owed → Accounts Payable (`2100`)
- Credit card balance → `2200 Credit Card Liability`
- VAT collected but not yet remitted → `2300 VAT Control`
- Loans → `2500 Loan Payable`

---

## Standard Workflow

### Daily
1. Import/enter transactions
2. Classify each to correct account
3. Flag unrecognised transactions for review
4. Mark internal transfers correctly

### Weekly
1. Review unrecognised or uncategorised transactions
2. Issue/receive invoices — post to AR/AP
3. Check cash position vs forecast

### Monthly (Month-End Close)
See `references/reconciliation.md` for full checklist.
1. Bank reconciliation — all accounts
2. Credit card reconciliation
3. Review AR — chase overdue invoices
4. Review AP — confirm upcoming payments
5. Post accruals and prepayments
6. Depreciation journal
7. Run trial balance — confirm it balances
8. Generate P&L and Balance Sheet
9. Compare actuals vs budget
10. Cash-flow forecast update

### Annually
See `references/tax-compliance.md` for detail.
1. Year-end journals (accruals, prepayments, stock count)
2. Fixed asset review and depreciation
3. Director's loan account reconciliation
4. Dividend records
5. Statutory accounts preparation
6. Corporation tax computation (CT600) or self-assessment
7. VAT annual adjustment (if applicable)
8. Payroll year-end (P60s, P11D if benefits)

---

## Error Detection

### Trial Balance Won't Balance
- Transposition error (e.g., 546 entered as 456)
- Single-entry posted instead of double
- Wrong account debited/credited
- Opening balance error

### Common Misclassifications to Watch
- Personal expenses through business → must be drawn as drawings/DLA, not expensed
- Capital purchases coded as revenue expenses → capitalise assets >£500 (or your threshold)
- VAT-inclusive amounts posted gross → always post net; VAT to VAT control separately
- Refunds posted as income → should reverse original expense
- Internal transfers posted as income and expense → creates phantom profit/loss

---

## Definitions Glossary

| Term | Definition |
|---|---|
| **Accrual** | Expense incurred but not yet invoiced/paid |
| **Prepayment** | Expense paid in advance for future period |
| **Depreciation** | Spreading cost of fixed asset over useful life |
| **Amortisation** | Depreciation applied to intangible assets |
| **AR** | Accounts Receivable — money owed TO you |
| **AP** | Accounts Payable — money you OWE |
| **DLA** | Director's Loan Account — personal/business money flows |
| **Drawings** | Money taken by owner — not a salary, not an expense |
| **Retained Earnings** | Cumulative profit kept in business |
| **Trial Balance** | List of all account balances — debits must equal credits |
| **Nominal Ledger** | The master record of all accounts |
| **Contra** | Entry that offsets another entry |
| **Write-off** | Removing irrecoverable debt or asset from books |
| **Provision** | Amount set aside for anticipated future cost |
| **Reconciliation** | Matching internal records to external statements |

---

## Reference File Index

Read these files in full when working in their domain:

- [`references/chart-of-accounts.md`](references/chart-of-accounts.md) — Full account code list, account types, descriptions
- [`references/bookkeeping-rules.md`](references/bookkeeping-rules.md) — Double-entry rules, journal formats, classification logic
- [`references/financial-statements.md`](references/financial-statements.md) — How to build P&L, Balance Sheet, Cash Flow Statement
- [`references/tax-compliance.md`](references/tax-compliance.md) — VAT, CT600, self-assessment, HMRC deadlines, Making Tax Digital
- [`references/payroll.md`](references/payroll.md) — PAYE, RTI, NI rates, pension auto-enrolment, P60/P11D
- [`references/reconciliation.md`](references/reconciliation.md) — Step-by-step month-end close and bank reconciliation
- [`references/cashflow.md`](references/cashflow.md) — Cash-flow forecasting, 13-week model, liquidity ratios
- [`references/ratios-analysis.md`](references/ratios-analysis.md) — Financial KPIs, benchmarks, interpretation
- [`references/firefly-conventions.md`](references/firefly-conventions.md) — Firefly III setup, naming rules, tag/budget conventions

## Scripts

- [`scripts/validate_transactions.py`](scripts/validate_transactions.py) — Validates CSV of transactions against classification rules
- [`scripts/generate_report.py`](scripts/generate_report.py) — Generates P&L, balance sheet, and cash-flow summary
- [`scripts/reconcile.py`](scripts/reconcile.py) — Bank reconciliation matcher
- [`scripts/vat_return.py`](scripts/vat_return.py) — Computes VAT return boxes from transaction data
