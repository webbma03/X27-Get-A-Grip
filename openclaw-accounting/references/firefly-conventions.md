# Firefly III Conventions — Open Claw Research

## Table of Contents
1. [Account Structure](#accounts)
2. [Transaction Types](#transaction-types)
3. [Category Naming Rules](#categories)
4. [Tag Conventions](#tags)
5. [Budget Rules](#budgets)
6. [Reconciliation in Firefly](#reconciliation)
7. [Reporting Setup](#reporting)
8. [Import Rules](#import)

---

## Account Structure {#accounts}

### Account Types in Firefly III

| Firefly Type | Used For | Maps to |
|---|---|---|
| Asset Account | Real bank/cash accounts you own | 1000–1020 |
| Revenue Account | Income sources (external) | 4000s |
| Expense Account | Payees (external suppliers) | 6000s |
| Liability Account | Loans, credit cards you owe | 2100–2999 |

### Naming Convention for Asset Accounts
```
[Bank Name] [Account Type] ([Currency if not GBP])
```
Examples:
- `Starling Business Current`
- `Monzo Personal Current`
- `Nationwide Savings`
- `Petty Cash`
- `PayPal Balance`
- `Wise Balance (USD)`

### Naming Convention for Expense Accounts
Use the real payee/supplier name — not a category description:
```
CORRECT:   "BT Business"
INCORRECT: "Phone Bills"
```
The category does the classification — the expense account is the who, not the what.

### Naming Convention for Revenue Accounts
Use the real payer/source name:
```
CORRECT:   "ACME Corp"
INCORRECT: "Client Payments"
```

### Liability Accounts
| Name | Type | Notes |
|---|---|---|
| `Barclaycard Business` | Credit card | Balance = outstanding owed |
| `NatWest Business Loan` | Loan | Full outstanding principal |
| `Director's Loan — [Name]` | Loan | If DLA is credit (company owes director) |

---

## Transaction Types {#transaction-types}

### Withdrawal
- Money leaves an asset account
- Goes to an expense account
- **Example**: Paying AWS hosting → from `Starling Business Current` to expense account `Amazon Web Services`
- Category: `IT — Hosting`

### Deposit
- Money arrives into an asset account
- Comes from a revenue account
- **Example**: Customer pays invoice → from revenue account `ACME Corp` to `Starling Business Current`
- Category: `Sales — Services`

### Transfer
- Money moves between two asset accounts you own
- **No category** — this is NOT income or expense
- **Example**: Moving £5,000 from current to savings
- Use description like `Monthly savings transfer`
- **NEVER** categorise a transfer — it would double-count

### Reconciliation
- Adjusting an account balance to match reality
- Use sparingly — usually means something wasn't captured
- Always add a note explaining what was missed

---

## Category Naming Rules {#categories}

### Hierarchy Format
```
[Group] — [Sub-type]
```

### Standard Category List

**Income**
```
Income — Sales: Products
Income — Sales: Services
Income — Sales: Subscriptions
Income — Grant
Income — R&D Credit
Income — Interest
Income — Refund
Income — Other
```

**Cost of Sales**
```
COS — Direct Materials
COS — Direct Labour
COS — Subcontractors
COS — Delivery
```

**Premises**
```
Premises — Rent
Premises — Rates
Premises — Utilities: Electric
Premises — Utilities: Gas
Premises — Utilities: Water
Premises — Building Insurance
Premises — Maintenance
```

**Staff**
```
Staff — Gross Wages
Staff — Employer NI
Staff — Pension
Staff — Training
Staff — Recruitment
Staff — Welfare
```

**IT & Technology**
```
IT — Software Subscriptions
IT — Hosting
IT — Hardware
IT — Telecoms
IT — Support
IT — Security
IT — Domains
```

**Marketing**
```
Marketing — Advertising
Marketing — Content
Marketing — SEO / Website
Marketing — Events
Marketing — PR
```

**Professional**
```
Professional — Accountancy
Professional — Legal
Professional — Consulting
Professional — Audit
```

**Office**
```
Office — Supplies
Office — Postage
Office — Printing
Office — Bank Charges
Office — Subscriptions (non-IT)
Office — Sundry
```

**Travel**
```
Travel — Rail
Travel — Air
Travel — Mileage
Travel — Accommodation
Travel — Subsistence
Travel — Parking
```

**Entertainment**
```
Entertainment — Client
Entertainment — Staff
```

**Finance**
```
Finance — Loan Interest
Finance — Overdraft Interest
Finance — Late Payment Fee
```

**Tax (payments — not expense)**
```
Tax — VAT Payment
Tax — PAYE/NI Payment
Tax — Corporation Tax Payment
Tax — Self-Assessment Payment
```
*Note: These are balance sheet settlements, not P&L expenses. In Firefly, use Transfer type to a liability account wherever possible rather than a withdrawal.*

**Capital**
```
Capital — Equipment Purchase
Capital — Vehicle Purchase
Capital — IT Hardware (capitalised)
```

**Personal (if tracking personal accounts)**
```
Personal — Groceries
Personal — Housing
Personal — Transport
Personal — Health
Personal — Leisure
Personal — Dining
Personal — Clothing
Personal — Gifts
Personal — Subscriptions
```

---

## Tag Conventions {#tags}

### Tag Purposes
Tags provide cross-cutting metadata — useful for project tracking, VAT flags, and reporting.

### VAT Tags
```
vat:standard     — Standard-rated (20%)
vat:reduced      — Reduced-rated (5%)
vat:zero         — Zero-rated
vat:exempt       — Exempt from VAT
vat:outside      — Outside scope
vat:blocked      — Input VAT blocked (entertainment, cars)
vat:reverse      — Reverse charge
vat:pva          — Postponed VAT Accounting (imports)
```
Apply to every transaction when VAT-registered. Enables VAT return computation from Firefly data.

### Project/Cost Centre Tags
```
proj:[project-code]   — e.g., proj:RSCH-2025-01
dept:[department]     — e.g., dept:operations
client:[client-code]  — e.g., client:ACME
```

### Document Reference Tags
```
inv:[invoice-number]  — e.g., inv:SI-2025-001
po:[PO-number]        — e.g., po:PO-2025-042
ref:[reference]       — e.g., ref:JNL-2025-01-003
```

### Status Tags
```
reconciled           — Confirmed against statement
pending              — Awaiting clarification
disputed             — Queried with supplier/customer
```

### Period Tags (if useful)
```
fy:2025-26           — Financial year
q:2025-Q4            — Quarter
```

---

## Budget Rules {#budgets}

### Budget Types in Firefly

**Monthly Budget**
- Set per category
- Use for recurring, regular costs
- Firefly tracks actual vs budget in real time

**Envelope Budgeting**
- Total monthly spend limit
- Split across categories
- Firefly's built-in budget tool uses this model

### Budget Naming Convention
Match exactly to category names — makes reconciliation simple:
```
IT — Software Subscriptions  →  Budget: "IT — Software Subscriptions"
```

### Budget Setting Rules
1. Anchor to prior year actuals for each category
2. Apply growth assumption (e.g., +5% for inflation)
3. Add known changes (new staff, dropped subscriptions)
4. Review quarterly — update for significant changes
5. Document assumptions for major line items

### What NOT to Budget in Firefly
- VAT payments (balance sheet, not P&L)
- PAYE/NI payments (balance sheet settlements)
- Loan repayments (capital portion)
- Transfers between own accounts

---

## Reconciliation in Firefly {#reconciliation}

### Monthly Process

1. In Firefly, go to each Asset Account
2. Open Reconciliation tool
3. Enter closing balance from bank statement
4. Mark each transaction as cleared (matches statement)
5. Any unmatched bank transactions → add to Firefly
6. Any Firefly transactions not on statement → check (timing? error?)
7. When difference = 0 → confirm reconciliation
8. Firefly records the reconciliation date and difference

### Dealing with Differences
- **Small rounding difference**: Post reconciliation adjustment to `Office — Sundry` with note
- **Missing transaction**: Add the transaction (with correct date, payee, category)
- **Wrong amount**: Edit existing transaction or post correction
- **Duplicate**: Delete one entry (note which statement it appeared on)

---

## Reporting Setup {#reporting}

### Reports to Run Monthly

**Profit & Loss (P&L)**
- Period: Current month
- Filter: Income categories + Expense categories (exclude transfers)
- Compare to: Prior month, prior year same month

**Cash Flow Summary**
- Income total vs Expense total per asset account
- Net movement

**Category Breakdown**
- Sort by spend
- Identify over-budget categories
- Note unusual one-offs

**Budget vs Actual**
- Firefly's built-in budget report
- Flag >10% variance lines

**Debtor Tracking (manual)**
- Firefly doesn't natively track AR/AP
- Maintain a separate spreadsheet for outstanding invoices
- Link to Firefly via transaction reference tags

### Custom Reports Setup
Use Firefly's "Reports" section:
- **Account report**: Shows all transactions per account
- **Category report**: Breakdown by category
- **Budget report**: Actuals vs budget
- **Tag report**: Filter by project/client/VAT code

---

## Import Rules {#import}

### Import Priority
1. Automatic bank sync (if bank supports GoCardless/Plaid/Nordigen) — set up once
2. CSV import — for banks without sync
3. Manual entry — for cash/petty cash/corrections

### CSV Import Mapping (common bank formats)

**Starling Bank CSV**
```
Date        → Transaction Date
Description → Description
Amount      → Amount (negative = debit/withdrawal)
```

**Monzo CSV**
```
Date        → Transaction Date
Name        → Payee
Amount      → Amount
Category    → Firefly Category (optionally map Monzo categories)
```

### Import Rules (Firefly Rule Engine)
Set up rules to auto-categorise recurring transactions:

Example rules:
```
IF Description CONTAINS "AMAZON WEB SERVICES"
  SET Account: Amazon Web Services
  SET Category: IT — Hosting
  SET Tag: vat:standard

IF Description CONTAINS "PAYE"
  SET Category: Tax — PAYE/NI Payment
  SET Tag: vat:outside
  
IF Description STARTS WITH "DIRECT DEBIT RENT"
  SET Category: Premises — Rent
  SET Tag: vat:exempt
```

### De-duplication
- Firefly detects likely duplicates on import
- Always review before confirming import
- Check: same date, same amount, same payee — likely duplicate
- Transfers between own Firefly accounts: match to existing counterpart transaction

### Handling Multi-Currency
- Transactions in foreign currency: enter at transaction-day exchange rate
- Firefly records both the foreign amount and GBP equivalent
- At period end: revalue foreign-currency accounts to spot rate
- Post FX difference to `Income — Other` (gain) or `Office — Sundry` (loss)
