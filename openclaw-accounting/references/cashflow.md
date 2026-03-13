# Cash Flow — Open Claw Research

## Table of Contents
1. [Cash Flow Concepts](#concepts)
2. [13-Week Cash Flow Forecast](#13-week)
3. [Monthly Cash Flow Model](#monthly)
4. [Cash Flow Metrics](#metrics)
5. [Improving Cash Flow](#improving)
6. [Stress Testing](#stress)

---

## Cash Flow Concepts {#concepts}

### Cash Flow vs Profit
A business can be profitable but cash-flow negative:
- Revenue recognised before cash collected (debtors)
- Expenses paid before recognised (prepayments)
- Capital expenditure (not on P&L, but uses cash)
- Loan repayments (capital portion not on P&L)

### Three Types of Cash Flow
| Type | What It Covers | Key Driver |
|---|---|---|
| Operating | Day-to-day trading cash | Collections, payments, working capital |
| Investing | Buying/selling assets | Capex, disposals, acquisitions |
| Financing | Loans, equity, dividends | Borrowing, repayments, dividends |

### Working Capital Cycle
```
Cash → Purchase materials/labour → WIP → Finished goods → 
Invoice customer (AR) → Collect cash → Cash
```

Extending credit to customers delays the final step. Speed it up by reducing debtor days.

---

## 13-Week Cash Flow Forecast {#13-week}

### Why 13 Weeks?
- Short enough to be reliable
- Long enough to see cash crises coming in time to act
- Standard in financial management and lender monitoring

### Template Structure

```
                    Wk1   Wk2   Wk3   Wk4   Wk5   Wk6   Wk7   ...  Wk13  TOTAL
OPENING BALANCE    £X     ...
─────────────────────────────────────────────────────────────────────────────────
INFLOWS
Customer receipts
Other income
Grants / funding
Intercompany
─────────────────────────────────────────────────────────────────────────────────
TOTAL INFLOWS
─────────────────────────────────────────────────────────────────────────────────
OUTFLOWS
Payroll (net)
PAYE/NI to HMRC
Pensions
Rent
Rates
Utilities
IT & subscriptions
Marketing
Professional fees
Insurance
Loan repayments
VAT to HMRC
Corporation tax
Capex
Other suppliers
─────────────────────────────────────────────────────────────────────────────────
TOTAL OUTFLOWS
─────────────────────────────────────────────────────────────────────────────────
NET CASH MOVEMENT
CLOSING BALANCE    £X     ...
Minimum balance threshold line ........................................£[minimum]
─────────────────────────────────────────────────────────────────────────────────
HEADROOM           £X     ...
```

### Building the Forecast

**Step 1 — Confirmed inflows**
- Outstanding invoices × expected collection date
- Confirmed contracts starting in period
- Grant payments due
- Tax refunds due

**Step 2 — Probable inflows**
- Pipeline deals weighted by probability
- Recurring revenue from existing contracts
- Estimate overdue debts (conservative)

**Step 3 — Fixed outflows (certain)**
- Payroll — exact from payroll system
- Rent and rates — exact dates known
- HMRC payments — calculated from payroll/VAT/CT
- Loan repayments — from loan schedule
- Direct debits — from bank records

**Step 4 — Variable outflows (estimated)**
- Supplier invoices expected — from purchase orders/contracts
- Utilities — based on prior months/seasonality
- Ad hoc capex planned

**Step 5 — Sensitivities**
- What if largest customer pays 2 weeks late?
- What if a major payment is missed/delayed?
- Always run base case + downside scenario

---

## Monthly Cash Flow Model {#monthly}

### Annual Forecast Template

```
                Jan    Feb    Mar    Apr    May    Jun    Jul    Aug    Sep    Oct    Nov    Dec    TOTAL

REVENUE (invoiced)
  Existing contracts
  New sales (forecast)
  Total invoiced

CASH COLLECTIONS
  Receipts from debtors
  New sales — immediate payment
  Grants / other
  Total inflows

OPERATING PAYMENTS
  Payroll (gross — incl. employer NI)
  HMRC — PAYE/NI
  Pensions
  Rent
  Rates & utilities
  IT & software
  Marketing
  Professional fees
  Insurance
  Materials / direct costs
  Other overheads
  Total operating payments

TAX PAYMENTS
  VAT to HMRC (or refund)
  Corporation tax
  Total tax

CAPEX
  Fixed asset purchases

FINANCING
  Loan drawdowns
  Loan repayments (capital)
  Dividends
  Capital introduced

NET CASH MOVEMENT

OPENING CASH
CLOSING CASH
```

### Debtor Days Assumption
To convert revenue to cash receipts:
```
Debtor Days = (AR balance / Annual Revenue) × 365

Example: AR £50,000, Revenue £600,000
Debtor Days = (50,000 / 600,000) × 365 = 30 days

Cash receipt month = Invoice month + Debtor Days
```

---

## Cash Flow Metrics {#metrics}

### Liquidity Ratios

| Metric | Formula | Interpretation |
|---|---|---|
| Current Ratio | Current Assets / Current Liabilities | >1.5 healthy; <1.0 danger |
| Quick Ratio (Acid Test) | (Current Assets − Stock) / Current Liabilities | >1.0 healthy |
| Cash Ratio | Cash & Equivalents / Current Liabilities | >0.5 comfortable |

### Working Capital Metrics

| Metric | Formula | Direction to Improve |
|---|---|---|
| Debtor Days | (AR / Revenue) × 365 | Lower is better |
| Creditor Days | (AP / Cost of Sales) × 365 | Higher = more float |
| Inventory Days | (Inventory / COS) × 365 | Lower = faster turnover |
| Cash Conversion Cycle | Debtor Days + Inventory Days − Creditor Days | Lower is better |

### Operating Cash Flow Metrics

| Metric | Formula | Healthy |
|---|---|---|
| Operating Cash Flow Margin | OCF / Revenue | >10% good |
| Cash Flow to Net Income | OCF / Net Income | >1.0 (cash > profits) |
| Free Cash Flow | OCF − Capex | Positive and growing |
| Cash Burn Rate | Monthly net cash outflow | Know your runway |
| Runway | Cash balance / Monthly burn | >6 months comfortable |

---

## Improving Cash Flow {#improving}

### Speed Up Collections
- Invoice immediately on delivery/completion
- Shorter payment terms (30 days → 14 days or immediate)
- Early payment discounts (2/10 net 30)
- Direct debit mandates for recurring customers
- Automated payment reminders (3 days before due, on due date, 7/14/30 days after)
- Require deposits or stage payments for large projects
- Use online payment links on invoices
- Review credit terms per customer — reduce for slow payers

### Slow Down Payments
- Negotiate longer terms with suppliers (30 → 45/60 days)
- Pay on due date, not before
- Use credit cards (provides float if managed)
- Group payments to suppliers weekly rather than ad hoc

### Reduce Working Capital
- Invoice on or before delivery (not after)
- Progress invoice long projects (monthly billing)
- Reduce stock levels — just-in-time
- Identify slow-moving stock and sell/write off

### Access Funding
- Invoice finance / factoring (sell receivables for immediate cash)
- Bank overdraft for short-term fluctuations
- CBILS / government-backed loans
- R&D tax credit advance (some lenders provide)
- Asset finance / leasing (preserve cash for capital items)
- HMRC Time to Pay arrangement (if tax liability is unaffordable)

---

## Stress Testing {#stress}

### Scenarios to Model

**Base Case:** Current forecast with realistic assumptions
**Downside:** 
- Largest customer delays payment by 30 days
- New sales 30% lower than forecast
- Unexpected cost overrun £X
**Severe Downside:**
- Largest customer defaults
- No new sales for 2 months
- Key cost shock (emergency repair, legal action)

### Minimum Cash Balance Policy
Define a floor below which action is triggered:
```
Minimum Cash Balance = [Fixed monthly outflows] × [safety months]
Example: £20,000/month × 2 months = £40,000 minimum
```

If forecast shows closing balance below minimum:
1. Accelerate collections — call overdue customers
2. Defer non-critical payments
3. Draw on overdraft facility
4. Delay capital expenditure
5. Talk to bank / investors before the crisis hits

### Cash Crisis Communication
If runway < 3 months:
- Brief directors / investors immediately
- Do not delay — early communication preserves options
- Prepare a recovery plan with specific actions and dates
- Review all contracts for scope to renegotiate
- Consider HMRC Time to Pay for tax liabilities
- Consider insolvency advice if insolvent (directors have duties)
