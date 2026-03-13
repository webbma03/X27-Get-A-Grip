# Reconciliation & Month-End Close — Open Claw Research

## Table of Contents
1. [Bank Reconciliation](#bank-rec)
2. [Credit Card Reconciliation](#cc-rec)
3. [VAT Reconciliation](#vat-rec)
4. [AR & AP Reconciliation](#ar-ap)
5. [Payroll Reconciliation](#payroll-rec)
6. [Month-End Close Checklist](#month-end)
7. [Year-End Close Checklist](#year-end)
8. [Reconciliation Troubleshooting](#troubleshooting)

---

## Bank Reconciliation {#bank-rec}

### Purpose
Confirm that cash balances in the accounting system match actual bank statement balances. Catch fraud, errors, timing differences.

### Frequency
- Main current account: **monthly minimum** (weekly recommended)
- All other accounts: monthly

### Step-by-Step Process

**Step 1 — Download bank statement**
Get full statement for the period. Note opening and closing balance.

**Step 2 — Mark matched transactions**
Compare each bank statement line against the accounting system:
- Every bank entry should have a corresponding posted transaction
- Tick matching items on both the bank statement and system

**Step 3 — Identify timing differences (outstanding items)**

*Outstanding deposits (in system, not yet on bank):*
- Cheques written but not cleared
- BACS payments in transit

*Outstanding payments (on bank, not in system):*
- Direct debits not yet posted
- Bank charges not yet entered
- Interest earned not yet posted

**Step 4 — Prepare reconciliation statement**
```
Balance per bank statement (closing)              £XX,XXX.XX
Add: Outstanding deposits (in books not bank)    +£X,XXX.XX
Less: Outstanding payments (on bank not books)   -£X,XXX.XX
─────────────────────────────────────────────────────────────
ADJUSTED BANK BALANCE                             £XX,XXX.XX
═════════════════════════════════════════════════════════════

Balance per books (GL account)                    £XX,XXX.XX
Adjustments needed:
  Add: Interest not yet posted                   +£XX.XX
  Less: Bank charges not yet posted              -£XX.XX
  Add/Less: Errors found                         ±£X.XX
─────────────────────────────────────────────────────────────
ADJUSTED BOOK BALANCE                             £XX,XXX.XX
═════════════════════════════════════════════════════════════
```

**These two must be equal. If not — investigate.**

**Step 5 — Post adjustments**
Post any missing transactions identified during reconciliation.

**Step 6 — Sign off**
Date, preparer initial, reviewer initial.

### Red Flags During Bank Reconciliation
- Unmatched items older than 60 days → investigate immediately
- Unusual payees
- Round-number payments without invoices
- Duplicated transactions
- Payments to personal accounts
- Reconciliation differences that carry forward without resolution

---

## Credit Card Reconciliation {#cc-rec}

### Monthly Process
1. Download credit card statement for period
2. Confirm each transaction is posted in accounting system
3. Verify all expenses are coded correctly
4. Confirm outstanding balance on statement matches `2100 Credit Card Liability`
5. Post any missing transactions (petty items, subscriptions, online purchases)
6. Confirm payment from bank matches debit to `2100` and credit to `1000`

### Common Credit Card Issues
- **Subscription auto-renewals** — code correctly; verify if amount changed
- **Foreign currency transactions** — post at transaction-day exchange rate; difference to `6550/4500`
- **Refunds posted to card** — reverse original expense; do NOT post as income
- **Business + personal mixed** — identify personal spend; debit `1400 DLA` or `3210 Drawings`

---

## VAT Reconciliation {#vat-rec}

### Monthly Control Account Check
Confirm VAT control account balance matches expected position:

```
Opening VAT balance (2200)                         £X,XXX
Add: VAT on sales (2205 output)                   +£X,XXX
Less: VAT on purchases (1300 input)               -£X,XXX
Less: VAT paid to HMRC in period                  -£X,XXX
─────────────────────────────────────────────────────────
Expected closing balance (2200)                    £X,XXX
Actual closing balance (2200)                      £X,XXX
Difference (must be zero)                          £0
```

### VAT Return Pre-Submission Checklist
- [ ] All transactions for period posted
- [ ] Input VAT: blocked items excluded (entertainment, cars)
- [ ] Import VAT (PVA) included
- [ ] Reverse charge VAT included in both Box 1 and Box 4
- [ ] No double-counting of transactions spanning two VAT periods
- [ ] Large or unusual items reviewed
- [ ] Box 6 (net sales) reconciles to P&L revenue for period
- [ ] Box 7 (net purchases) reconciles to costs + capital expenditure
- [ ] Bad debt relief claimed if applicable
- [ ] Fuel scale charges applied if private fuel provided

---

## AR & AP Reconciliation {#ar-ap}

### Accounts Receivable (AR) Ageing

| Age | Action |
|---|---|
| Current (not yet due) | Monitor |
| 1–30 days overdue | Polite reminder |
| 31–60 days overdue | Second reminder + call |
| 61–90 days overdue | Formal letter before action |
| 90+ days overdue | Consider bad debt provision; legal action |

### AR Monthly Checks
- [ ] All invoices raised in period posted to `1100 AR`
- [ ] All receipts matched and allocated to specific invoices
- [ ] Unallocated receipts cleared from suspense
- [ ] Credit notes posted and matched to invoices
- [ ] Ageing reviewed — follow up overdue accounts
- [ ] Doubtful debts provisioned (`1105 Allowance for Doubtful Debts`)
- [ ] Reconcile `1100` balance to aged debtors report total

### Bad Debt Provision
When a debt becomes doubtful (not yet written off):
```
DR  6560  Bad Debt Expense            £[estimated irrecoverable]
CR  1105  Allowance for Doubtful Debts           £[same amount]
```
Release when recovered or write off:
```
If recovered:
DR  1105  Allowance                   £[amount]
CR  6560  Bad Debt Expense                       £[amount]

If written off:
DR  1105  Allowance                   £[amount]
CR  1100  AR                                     £[gross]
DR  2205  VAT Output (recover VAT)    £[VAT if applicable]
```

### Accounts Payable (AP) Monthly Checks
- [ ] All purchase invoices received and posted to `2000 AP`
- [ ] All payments matched and allocated to specific invoices
- [ ] Unallocated payments cleared
- [ ] Supplier statements reconciled to `2000` balance
- [ ] Upcoming payment schedule reviewed
- [ ] Duplicate invoices checked (same supplier/amount/date)
- [ ] Reconcile `2000` balance to aged creditors report

### Supplier Statement Reconciliation

```
Per supplier statement (closing balance)          £X,XXX
Less: Invoices on statement, not in our system   -£X,XXX   (post these)
Add: Invoices in our system, not on statement    +£X,XXX   (query with supplier)
Less: Payments in transit                        -£X,XXX
─────────────────────────────────────────────────────────
Expected balance per our AP ledger               £X,XXX
Actual balance in our AP ledger                  £X,XXX
Difference (must be zero)                        £0
```

---

## Payroll Reconciliation {#payroll-rec}

### Monthly
```
Payroll software: Gross wages                    £XX,XXX
Books: 6100 Gross Wages                          £XX,XXX
Difference (must be zero)                        £0

Payroll software: PAYE payable                   £X,XXX
Books: 2310 PAYE Payable                         £X,XXX
Difference (must be zero)                        £0

Payroll software: Employee NI                    £X,XXX
Books: 2320 Employee NI                          £X,XXX
Difference (must be zero)                        £0

Payroll software: Employer NI                    £X,XXX
Books: 2330 Employer NI                          £X,XXX
Difference (must be zero)                        £0
```

### After HMRC Payment
Confirm `2310 + 2320 + 2330` all clear to zero after HMRC payment.
Any balance = underpayment or overpayment — investigate.

---

## Month-End Close Checklist {#month-end}

Run in this order — each step depends on prior steps being complete.

### Week 1 of Following Month: Data Entry Complete

- [ ] All sales invoices for month raised and posted
- [ ] All purchase invoices received in month posted
- [ ] All bank transactions imported and coded
- [ ] All credit card transactions imported and coded
- [ ] Cash expenses / petty cash posted
- [ ] Payroll for month processed and posted
- [ ] Intercompany transactions posted

### Week 1–2: Reconciliations

- [ ] Main current account reconciled to bank statement
- [ ] All other bank accounts reconciled
- [ ] Credit card(s) reconciled to statements
- [ ] Petty cash count and reconciliation
- [ ] AR ledger reconciled — ageing reviewed
- [ ] AP ledger reconciled — supplier statements checked
- [ ] Payroll control account cleared

### Week 2: Journals

- [ ] Depreciation journal posted (`DEP-YYYY-MM`)
- [ ] Accruals posted (review prior month accruals — reverse then re-post)
- [ ] Prepayments released (monthly portion of each prepayment)
- [ ] Deferred income released
- [ ] Stock / inventory adjustments (if applicable)
- [ ] Currency revaluation (if foreign accounts)
- [ ] Director's loan account updated
- [ ] Any required corrections / reclassifications

### Week 2: Tax

- [ ] VAT control account reconciled
- [ ] VAT return prepared (if VAT period ends this month)
- [ ] PAYE/NI payments confirmed
- [ ] Corporation tax provision updated (monthly accrual)

### Week 2–3: Review & Reporting

- [ ] Trial balance reviewed — all accounts make sense
- [ ] Suspense accounts (9000, 9999) cleared
- [ ] Run P&L — review for unusual items
- [ ] Run Balance Sheet — check it balances; review all lines
- [ ] Budget vs Actual variance analysis
- [ ] Cash flow statement updated
- [ ] 13-week cash flow forecast updated
- [ ] Management pack prepared

### Sign-Off

- [ ] Preparer: initials + date
- [ ] Reviewer: initials + date
- [ ] Lock period in accounting software (prevent backdated entries)

---

## Year-End Close Checklist {#year-end}

### Pre Year-End (1–2 weeks before)

- [ ] Review all prepayments — ensure releasing correctly
- [ ] Review all accruals — confirm still valid
- [ ] Review fixed asset register — confirm additions/disposals
- [ ] Review slow-moving stock — consider write-down
- [ ] Review AR — identify debts for potential write-off
- [ ] Review AP — confirm no duplicate creditors
- [ ] Review DLA (Director's Loan Account) — document balance and nature

### At Year-End (immediately after period close)

- [ ] Post depreciation for final period
- [ ] Post all year-end accruals (audit fee, accountancy fee, outstanding invoices)
- [ ] Finalise stock valuation — physical count if applicable
- [ ] Post year-end adjustments (tax provisions, provisions for liabilities)
- [ ] Post closing entries for prepayments
- [ ] Calculate corporation tax provision: debit `8100`, credit `2350`

### Post Year-End (working with accountant)

- [ ] Provide trial balance (export from system)
- [ ] Provide detailed nominal ledger for full year
- [ ] Provide fixed asset register with movements
- [ ] Provide HR/payroll summary
- [ ] Provide VAT return for each period
- [ ] Provide bank statements for all accounts
- [ ] Provide director's loan account summary
- [ ] Corporation tax computation (CT600) — accountant prepares
- [ ] Statutory accounts prepared
- [ ] File accounts at Companies House (9 months)
- [ ] File CT600 at HMRC (12 months)
- [ ] Pay CT (9 months + 1 day)
- [ ] Roll accounts — open new financial year

---

## Reconciliation Troubleshooting {#troubleshooting}

### Trial Balance Won't Balance
1. Check last period it balanced — isolate which period introduced the problem
2. Search for single-sided entries (posted to only one account)
3. Check for accounts with unusual balance types (expense with credit balance, liability with debit)
4. Look for entries to equity accounts that shouldn't be there
5. Check conversion/opening balances if recently migrated

### Bank Reconciliation Won't Clear
| Symptom | Likely Cause |
|---|---|
| Small persistent difference | Rounding error; bank charge not posted |
| Large round-number difference | Missed payment or receipt; wrong amount |
| Difference equals an invoice | Invoice posted twice or payment posted twice |
| Difference keeps growing | Entries being posted to wrong bank account |
| Everything matches except opening | Prior month reconciliation has an error |

### AR Balance Doesn't Match Aged Debtors
- Unallocated receipts sitting in AR without being matched to invoice
- Credit notes not matched to invoices
- Invoices posted to wrong account (1110 instead of 1100)
- Intercompany invoices mixed with trade debtors

### VAT Return Doesn't Match
- Transactions posted with wrong VAT code
- Gross amount posted instead of net + VAT split
- Manual adjustments not reflected
- Import/reverse charge transactions not correctly entered
- Transactions spanning two VAT periods counted twice
