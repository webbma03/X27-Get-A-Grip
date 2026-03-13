# Bookkeeping Rules — Open Claw Research

## Table of Contents
1. [Double-Entry Rules](#double-entry)
2. [Journal Entry Format](#journal-format)
3. [Standard Journal Templates](#templates)
4. [Transaction Classification Rules](#classification)
5. [VAT Posting Rules](#vat-posting)
6. [Invoice Processing](#invoices)
7. [Payment Processing](#payments)
8. [Accruals & Prepayments](#accruals)
9. [Fixed Asset Journals](#fixed-assets)
10. [Payroll Journals](#payroll)
11. [Common Errors & Corrections](#errors)

---

## Double-Entry Rules {#double-entry}

### The Rule
Every transaction requires at least two entries totalling zero:
```
Sum of all Debits = Sum of all Credits
```

### Debit / Credit Matrix

| Account Type | To Increase | To Decrease |
|---|---|---|
| Asset | **Debit** | Credit |
| Liability | Credit | **Debit** |
| Equity / Capital | Credit | **Debit** |
| Income / Revenue | Credit | **Debit** |
| Expense | **Debit** | Credit |
| Drawings | **Debit** | Credit |

### Memory Aid
```
ASSETS  +  EXPENSES  +  DRAWINGS  = LIABILITIES  +  EQUITY  +  INCOME
    ↑ increased by DEBIT               ↑ increased by CREDIT
```

---

## Journal Entry Format {#journal-format}

### Standard Format
```
Date:       [YYYY-MM-DD]
Reference:  [JNL-YYYY-MM-NNN]
Description:[Brief description of the transaction]
Prepared:   [Initials]
Approved:   [Initials]

Account Code  | Account Name              | Debit (£) | Credit (£)
--------------|---------------------------|-----------|----------
XXXX          | Account name              | 000.00    |
XXXX          | Account name              |           | 000.00
              | TOTAL                     | 000.00    | 000.00

Supporting docs: [Invoice ref / bank statement / contract]
```

### Naming Convention for References
- Sales invoices: `SI-YYYY-NNN` (e.g., SI-2025-001)
- Purchase invoices: `PI-YYYY-NNN`
- Journal entries: `JNL-YYYY-MM-NNN`
- Bank receipts: `BR-YYYY-MM-NNN`
- Bank payments: `BP-YYYY-MM-NNN`
- Credit notes: `CN-YYYY-NNN`
- Payroll: `PAY-YYYY-MM`
- Depreciation: `DEP-YYYY-MM`
- Accrual: `ACR-YYYY-MM-NNN`
- Prepayment: `PRE-YYYY-MM-NNN`

---

## Standard Journal Templates {#templates}

### 1. Sales Invoice Raised
```
DR  1100  Accounts Receivable          £[gross]
CR  4000  Sales Revenue                          £[net]
CR  2205  VAT Output                             £[VAT]
```

### 2. Sales Invoice Paid (Cash Received)
```
DR  1000  Bank — Current Account       £[gross]
CR  1100  Accounts Receivable                    £[gross]
```

### 3. Purchase Invoice Received
```
DR  [6xxx] Expense Account             £[net]
DR  1300  VAT Input / Recoverable      £[VAT]
CR  2000  Accounts Payable                       £[gross]
```
*If standard-rated VAT and fully business use.*
*If exempt, blocked, or partial use — see VAT Posting Rules.*

### 4. Purchase Invoice Paid
```
DR  2000  Accounts Payable             £[gross]
CR  1000  Bank — Current Account                 £[gross]
```

### 5. Internal Transfer (Bank to Savings)
```
DR  1010  Savings Account              £[amount]
CR  1000  Current Account                        £[amount]
```
*No income, no expense. Pure balance sheet movement.*

### 6. Credit Card Purchase
```
DR  [6xxx] Expense Account             £[net]
DR  1300  VAT Input                    £[VAT]
CR  2100  Credit Card Liability                  £[gross]
```

### 7. Credit Card Payment (Paying off card from bank)
```
DR  2100  Credit Card Liability        £[amount]
CR  1000  Bank — Current Account                 £[amount]
```
*This is a liability settlement — NOT an expense.*

### 8. Petty Cash Reimbursement
```
DR  [6xxx] Expense Account             £[net]
DR  1300  VAT Input                    £[VAT if any]
CR  1020  Petty Cash                             £[gross]
```

### 9. Accrual — Expense
```
DR  [6xxx] Expense Account             £[amount]
CR  2010  Accruals                               £[amount]
```
*Reverse in next period:*
```
DR  2010  Accruals                     £[amount]
CR  [6xxx] Expense Account                       £[amount]
```

### 10. Prepayment
```
DR  1120  Prepayments                  £[amount]
CR  [6xxx] Expense Account                       £[amount]
```
*Release monthly over the period:*
```
DR  [6xxx] Expense Account             £[monthly portion]
CR  1120  Prepayments                            £[monthly portion]
```

### 11. Depreciation
```
DR  700x  Depreciation Expense         £[amount]
CR  01xx  Accumulated Depreciation               £[amount]
```

### 12. Fixed Asset Purchase
```
DR  00xx  Fixed Asset Account          £[net cost]
DR  1300  VAT Input                    £[VAT]
CR  2000  Accounts Payable                       £[gross]
```

### 13. Asset Disposal
**Step 1 — Remove cost:**
```
DR  8010  Loss on Disposal             £[net book value]
DR  01xx  Accumulated Depreciation     £[total depreciation to date]
CR  00xx  Fixed Asset Account                    £[original cost]
```
**Step 2 — Record proceeds (if any):**
```
DR  1000  Bank                         £[proceeds]
CR  8010  Loss / 8000 Profit on Disposal         £[proceeds]
```

### 14. Bad Debt Write-Off
```
DR  6560  Bad Debt Written Off         £[net amount]
DR  2205  VAT Output (reverse)         £[VAT — claim back if VAT registered]
CR  1100  Accounts Receivable                    £[gross]
```
*VAT can be reclaimed on bad debts >6 months old — see Tax Compliance reference.*

### 15. Dividend Declared
```
DR  3500  Dividends                    £[amount]
CR  2800  Dividends Payable                      £[amount]
```
*On payment:*
```
DR  2800  Dividends Payable            £[amount]
CR  1000  Bank                                   £[amount]
```

### 16. Director's Loan — Money Lent TO Company
```
DR  1000  Bank                         £[amount]
CR  2600  Director's Loan Account                £[amount]
```
*On repayment:*
```
DR  2600  Director's Loan Account      £[amount]
CR  1000  Bank                                   £[amount]
```

### 17. Director's Loan — Money Taken FROM Company
```
DR  1400  DLA (Debit)                  £[amount]
CR  1000  Bank                                   £[amount]
```
*Must be repaid within 9 months of year-end or taxed as benefit.*

### 18. Salary Payroll
```
DR  6100  Gross Wages                  £[gross]
CR  2310  PAYE Payable                           £[income tax]
CR  2320  Employee NI Payable                    £[employee NI]
CR  1000  Bank (net pay)                         £[net wages]
```
*Employer NI:*
```
DR  6110  Employer NI                  £[amount]
CR  2330  Employer NI Payable                    £[amount]
```
*HMRC Payment (PAYE + NI):*
```
DR  2310  PAYE Payable                 £[PAYE]
DR  2320  Employee NI Payable          £[employee NI]
DR  2330  Employer NI Payable          £[employer NI]
CR  1000  Bank                                   £[total to HMRC]
```

---

## Transaction Classification Rules {#classification}

### Decision Tree

```
Received money into bank?
├── From a customer for goods/services sold?
│   └── → Credit 4000–4040 Income (net) + Credit 2205 VAT
├── From HMRC (refund, R&D credit)?
│   └── → Credit 4210 / 1310 (NOT income if tax repayment)
├── From own savings account?
│   └── → Internal transfer — no P&L impact
├── From director's loan?
│   └── → Credit 2600 Director's Loan Account
└── Unknown source?
    └── → Debit 9000 Suspense — investigate

Paid money out of bank?
├── To a supplier for goods/services?
│   └── → Debit expense account (net) + Debit 1300 VAT input
├── To HMRC (VAT, PAYE, CT)?
│   └── → Debit control accounts (2200/2300/2350)
├── To own savings/credit card?
│   └── → Internal transfer — no P&L impact
├── To director as salary?
│   └── → Clear payroll control 9100
├── To director as drawings/loan?
│   └── → Debit 1400 DLA or 3210 Drawings
└── Unknown?
    └── → Credit 9000 Suspense — investigate
```

### What NEVER goes on the P&L
- VAT amounts (these are CTRL accounts — 2200/2205/2210/1300)
- Internal transfers between own accounts
- Loan principal repayments (only interest is expense)
- Credit card payments from bank (liability settlement)
- Capital items ≥ threshold (these are balance sheet assets)
- Drawings / DLA movements

### What ALWAYS needs a net/gross split
- Any VAT-registered purchase or sale:
  - Post net amount to income/expense account
  - Post VAT to VAT control accounts separately
  - Never post gross amount to income/expense

---

## VAT Posting Rules {#vat-posting}

### VAT Categories

| Category | Code | Input VAT Reclaimable? | Notes |
|---|---|---|---|
| Standard-rated (20%) | S | Yes — fully | Normal business purchases |
| Reduced-rated (5%) | R | Yes — fully | Energy, some home improvements |
| Zero-rated (0%) | Z | Yes — input VAT is zero, still report | Food, books, transport |
| Exempt | E | **No** | Financial services, insurance, postage |
| Outside scope | O | **No** | Wages, dividends, some grants |
| Standard-rated (partial use) | PU | Partial — per method | Mixed business/personal |
| Blocked input VAT | BK | **No** | Client entertainment, cars (unless taxi) |

### VAT on Client Entertainment
- ALWAYS blocked — cannot reclaim input VAT
- Post gross amount to `6650 Client Entertainment`
- Do NOT post anything to `1300 VAT Input`

### VAT on Cars
- Input VAT on car purchase: **blocked** unless exclusively business (rare)
- Input VAT on car fuel: **50% blocked** unless you keep mileage records
- Input VAT on commercial vehicles (vans): **fully reclaimable**

### Reverse Charge (Construction / digital services from overseas)
```
DR  [6xxx] Expense                     £[net]
DR  1300  VAT Input                    £[VAT @ 20%]
CR  2200  VAT Control / Output                   £[same VAT @ 20%]
CR  2000  Accounts Payable                       £[net only]
```
*The VAT nets to zero — you account for both output and input.*

---

## Invoice Processing {#invoices}

### Sales Invoice Requirements (UK)
A valid VAT invoice must include:
1. Unique sequential invoice number
2. Your business name and address
3. Your VAT registration number
4. Invoice date and tax point date
5. Customer's name and address
6. Description of goods/services supplied
7. Quantity and unit price
8. Rate of VAT applied
9. Total net, VAT amount, and gross total
10. Any discount applied

### Processing Purchase Invoices — Checklist
- [ ] Invoice addressed to your company?
- [ ] Invoice has supplier's VAT number (if claiming input VAT)?
- [ ] Date and tax point noted?
- [ ] Amount matches PO / contract (if applicable)?
- [ ] VAT rate correct for type of supply?
- [ ] Approved by appropriate signatory?
- [ ] Coded to correct nominal account?
- [ ] Input VAT blocked for entertainment/cars?
- [ ] Filed (digital or physical)?

### Credit Notes
```
DR  2000  Accounts Payable             £[gross credit]
CR  [6xxx] Expense Account                       £[net]
CR  1300  VAT Input (reverse)                    £[VAT]
```
*A credit note REVERSES the original invoice — it is NOT income.*

---

## Payment Processing {#payments}

### Matching Payments to Invoices
1. Identify which invoice(s) the payment covers
2. Mark invoice(s) as paid in AP/AR ledger
3. Post any unallocated payment to suspense; allocate within 7 days
4. Document partial payments — carry forward balance

### Early Payment Discounts
If supplier offers 2% for payment within 10 days:
```
DR  2000  Accounts Payable             £[full invoice]
CR  1000  Bank                                   £[net payment]
CR  6540  Bank/Discount Received                 £[discount amount]
```
Adjust VAT if the discount affects the taxable amount (VAT Notice 700, para 17.2).

---

## Accruals & Prepayments {#accruals}

### When to Accrue
Create an accrual when:
- A service has been received but no invoice yet
- Wages have been worked but not yet paid
- Interest has accrued on a loan
- Utilities used but not yet billed
- Year-end audit/accountancy fees not yet invoiced

### When to Prepay
Create a prepayment when:
- Insurance paid annually — spread monthly
- Software licence paid for 12 months upfront
- Rent paid quarterly — spread monthly
- Event sponsorship paid before the event

### Monthly Release Schedule
Track prepayments in a schedule:
```
Supplier | Total Paid | Period | Monthly Release | Remaining
---------|------------|--------|-----------------|----------
Insurer  | £1,200     | 12m    | £100/month      | £900
```

---

## Fixed Asset Journals {#fixed-assets}

### Capitalisation Policy
- Cost includes: purchase price, delivery, installation, legal fees to acquire
- Excludes: maintenance, repairs, financing costs (unless IFRS)
- Threshold: ≥ £500 and useful life > 1 year (adjust per policy)

### Annual Depreciation Calculation
```
Straight-Line:  Annual Charge = (Cost − Residual Value) / Useful Life (years)
Reducing Balance: Annual Charge = Net Book Value × Rate%
```

### Net Book Value
```
NBV = Cost − Accumulated Depreciation
```

### Fixed Asset Register — Required Fields
- Asset ID
- Description
- Date acquired
- Cost (£)
- Accumulated depreciation (£)
- Net book value (£)
- Depreciation method
- Rate / life
- Location
- Disposal date (if disposed)
- Disposal proceeds

---

## Payroll Journals {#payroll}

See `references/payroll.md` for full payroll detail.

### Key Rule
Post payroll as a net/gross split — never just post the bank payment:
1. Post gross wages journal (debit 6100, credit PAYE/NI/bank)
2. Post employer NI separately (debit 6110)
3. Post employer pension separately (debit 6120)
4. Reconcile 9100 Payroll Control to zero after all entries

---

## Common Errors & Corrections {#errors}

### Correcting a Wrong Account
**Do NOT delete.** Post a correcting journal:
```
DR  Correct Account                    £[amount]
CR  Wrong Account                                £[amount]
Description: "Correction — originally posted to [wrong] should be [correct]. Ref: [original ref]"
```

### Correcting a Wrong Amount (over-posted)
```
DR  Original Debit Account             £[over-post amount] (reverse)
CR  Original Credit Account                      £[over-post amount]
Description: "Correction of over-post on [date]. Original ref: [ref]. Correct amount: £X"
```

### Correcting a Completely Wrong Entry
Post exact reversal, then re-post correctly:
```
Step 1 — Reverse:
DR  [original credit account]          £[amount]
CR  [original debit account]                     £[amount]
Description: "Reversal of JNL-XXXX — [reason]"

Step 2 — Correct:
Post the transaction correctly as it should have been.
```

### Audit Trail Rule
- NEVER delete transactions in any accounting system
- Always correct by posting adjusting entries
- Reference original transaction in the correction
- Document reason for correction
