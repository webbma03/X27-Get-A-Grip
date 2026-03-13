# Financial Ratios & Analysis — Open Claw Research

## Table of Contents
1. [Profitability Ratios](#profitability)
2. [Liquidity Ratios](#liquidity)
3. [Efficiency / Activity Ratios](#efficiency)
4. [Leverage / Gearing Ratios](#leverage)
5. [Investment Ratios](#investment)
6. [KPI Dashboard](#kpi)
7. [Benchmarking](#benchmarking)
8. [Trend Analysis](#trends)
9. [Ratio Interpretation Guide](#interpretation)

---

## Profitability Ratios {#profitability}

### Gross Profit Margin
```
Gross Profit Margin = (Gross Profit / Revenue) × 100
```
- Measures: How much revenue remains after direct costs
- Higher = better
- Benchmark varies widely by industry (services: 50–80%; manufacturing: 20–40%)
- Declining trend → rising direct costs or pricing pressure

### Operating Profit Margin (EBIT Margin)
```
EBIT Margin = (Operating Profit / Revenue) × 100
```
- Measures: Profitability before financing and tax
- Compares operating efficiency across companies/periods

### EBITDA Margin
```
EBITDA = Operating Profit + Depreciation + Amortisation
EBITDA Margin = (EBITDA / Revenue) × 100
```
- Measures: Operating cash-generative ability
- Strips out non-cash charges (D&A) and financing
- Widely used in business valuations (EV/EBITDA multiple)

### Net Profit Margin
```
Net Profit Margin = (Net Profit After Tax / Revenue) × 100
```
- Measures: Bottom-line profitability
- 5%+ considered reasonable; 10%+ strong

### Return on Assets (ROA)
```
ROA = (Net Profit After Tax / Total Assets) × 100
```
- Measures: How efficiently assets generate profit
- Higher = more efficient asset use
- Asset-heavy businesses naturally score lower

### Return on Equity (ROE)
```
ROE = (Net Profit After Tax / Shareholders' Equity) × 100
```
- Measures: Return generated for shareholders
- 15%+ considered strong; compare to cost of equity

### Return on Capital Employed (ROCE)
```
ROCE = (EBIT / Capital Employed) × 100
Capital Employed = Total Assets − Current Liabilities
```
- Measures: Return on all capital (debt + equity)
- Should exceed cost of capital (WACC)

### Return on Investment (ROI) — for specific projects
```
ROI = ((Gain from Investment − Cost of Investment) / Cost of Investment) × 100
```

---

## Liquidity Ratios {#liquidity}

### Current Ratio
```
Current Ratio = Current Assets / Current Liabilities
```
| Score | Interpretation |
|---|---|
| > 2.0 | Strong; possible over-investment in current assets |
| 1.5 – 2.0 | Healthy |
| 1.0 – 1.5 | Adequate — watch closely |
| < 1.0 | Warning — current liabilities exceed current assets |

### Quick Ratio (Acid Test)
```
Quick Ratio = (Current Assets − Inventory) / Current Liabilities
```
- Excludes stock (which may not be quickly convertible to cash)
- > 1.0 = healthy; < 0.7 = concern

### Cash Ratio
```
Cash Ratio = Cash & Cash Equivalents / Current Liabilities
```
- Most conservative liquidity measure
- 0.5+ = comfortable; < 0.2 = very tight

### Operating Cash Flow Ratio
```
OCF Ratio = Operating Cash Flow / Current Liabilities
```
- > 1.0 = operating cash flows cover current obligations

---

## Efficiency / Activity Ratios {#efficiency}

### Debtor Days (Days Sales Outstanding — DSO)
```
Debtor Days = (Trade Debtors / Revenue) × 365
```
- Measures: Average time to collect from customers
- Lower = better (faster collection)
- Target: Match or beat payment terms (e.g., net 30 terms → target <35 days)

### Creditor Days (Days Payable Outstanding — DPO)
```
Creditor Days = (Trade Creditors / Cost of Sales) × 365
```
- Measures: How long you take to pay suppliers
- Higher = better for cash flow (more float)
- But don't damage supplier relationships

### Inventory Days (Days Inventory Outstanding — DIO)
```
Inventory Days = (Inventory / Cost of Sales) × 365
```
- Measures: How long stock sits before being sold
- Lower = better (faster turnover)
- N/A for pure service businesses

### Cash Conversion Cycle (CCC)
```
CCC = Debtor Days + Inventory Days − Creditor Days
```
- Measures: Days between paying for production and collecting from customers
- Lower (or negative) = better cash efficiency
- Negative CCC = customers pay before you pay suppliers (retail model)

### Asset Turnover
```
Asset Turnover = Revenue / Total Assets
```
- Measures: Revenue generated per £ of assets
- Higher = better asset utilisation

### Fixed Asset Turnover
```
Fixed Asset Turnover = Revenue / Net Fixed Assets
```
- Measures: Revenue per £ of fixed assets
- Higher = assets working harder

---

## Leverage / Gearing Ratios {#leverage}

### Debt-to-Equity Ratio
```
D/E = Total Debt / Shareholders' Equity
```
- < 1.0 = equity-financed (conservative)
- 1.0 – 2.0 = moderate gearing
- > 2.0 = high gearing (higher risk)

### Gearing Ratio
```
Gearing = (Long-term Debt / (Long-term Debt + Equity)) × 100
```
- < 25% = low gearing
- 25–50% = moderate
- > 50% = high gearing

### Interest Cover
```
Interest Cover = EBIT / Interest Expense
```
- Measures: How easily interest payments are covered by earnings
- > 3.0 = comfortable
- 1.5 – 3.0 = adequate
- < 1.5 = dangerous — earnings barely cover interest

### Net Debt to EBITDA
```
Net Debt = Total Debt − Cash & Equivalents
Net Debt / EBITDA ratio
```
- < 2.0 = low leverage
- 2.0 – 3.5 = moderate
- > 4.0 = high leverage; potential covenant breach

### Debt Service Coverage Ratio (DSCR)
```
DSCR = Net Operating Income / Total Debt Service
```
(Debt service = principal + interest payments in period)
- > 1.25 = lenders typically comfortable
- < 1.0 = cannot cover debt service from operations

---

## Investment Ratios {#investment}

### Earnings Per Share (EPS)
```
EPS = Net Profit After Tax / Weighted Average Shares Outstanding
```

### Price-to-Earnings (P/E)
```
P/E = Share Price / EPS
```
- Used for listed companies / valuation comparisons

### Enterprise Value (EV)
```
EV = Market Cap + Total Debt − Cash & Equivalents
```

### EV/EBITDA Multiple
```
EV/EBITDA = Enterprise Value / EBITDA
```
- Common valuation multiple
- Industry benchmarks vary: tech 15–30×; manufacturing 6–10×; services 8–15×

### Price-to-Book (P/B)
```
P/B = Market Cap / Net Assets (Book Value of Equity)
```

### Dividend Yield
```
Dividend Yield = (Annual Dividend Per Share / Share Price) × 100
```

### Dividend Cover
```
Dividend Cover = EPS / Dividend Per Share
```
- > 2.0 = dividend well covered by earnings

---

## KPI Dashboard {#kpi}

### Core Monthly KPIs to Track

**Financial Health**
| KPI | Formula | Target |
|---|---|---|
| Revenue (MTD) | Sum of invoiced sales | vs Budget |
| Revenue Growth (YoY) | (This month − Same month LY) / Same month LY | Positive |
| Gross Margin % | Gross Profit / Revenue | vs prior months / budget |
| EBITDA | Operating Profit + D&A | vs Budget |
| Net Cash | Cash & equivalents | vs Minimum threshold |
| Debtor Days | (AR / Revenue) × 365 | < Payment terms + 5 |
| Creditor Days | (AP / COS) × 365 | Stable / comfortable |

**Operational**
| KPI | Formula | Notes |
|---|---|---|
| Invoices Raised | Count | Trend |
| Overdue AR | AR > due date / Total AR | < 20% |
| Average Invoice Value | Total Revenue / Invoice Count | Trend |
| Monthly Burn Rate | Net cash outflow | Know your runway |
| Runway (months) | Cash / Monthly burn | > 6 months |

---

## Benchmarking {#benchmarking}

### Internal Benchmarking
- Month vs prior month
- Month vs same month last year
- YTD vs budget
- YTD vs prior year YTD

### Industry Benchmarks (verify for your sector)
| Metric | Services | Tech/SaaS | Manufacturing | Retail |
|---|---|---|---|---|
| Gross Margin | 50–80% | 60–80% | 25–45% | 25–50% |
| EBITDA Margin | 10–25% | 15–40% | 8–15% | 3–8% |
| Current Ratio | 1.5–2.5 | 2.0–4.0 | 1.5–2.5 | 1.0–1.5 |
| Debtor Days | 30–60 | 30–45 | 30–60 | 5–15 |
| D/E Ratio | 0.5–1.5 | 0.2–0.8 | 0.8–2.0 | 1.0–3.0 |

*Always source sector-specific benchmarks — these are illustrative.*

---

## Trend Analysis {#trends}

### Horizontal Analysis (Period-over-Period)
```
Change % = ((Current Period − Prior Period) / Prior Period) × 100
```
Apply to every P&L and balance sheet line.
Flag lines with >10% AND >£1,000 movement for commentary.

### Vertical Analysis (Common Size Statements)
Express every P&L line as % of Revenue:
```
Line % = (Line Amount / Revenue) × 100
```
Allows comparison across years and against competitors regardless of size.

### Rolling 12-Month Trend
Plot each metric on rolling 12-month basis to remove seasonality:
```
Rolling 12M Revenue = Sum of most recent 12 months
```

### Seasonality Adjustment
For businesses with seasonal patterns:
- Index each month: (Month revenue / Average monthly revenue) × 100
- Compare same month year-on-year
- Adjust budgets for seasonal peaks/troughs

---

## Ratio Interpretation Guide {#interpretation}

### When Ratios Flash Warning Signs

| Ratio Trend | What It Might Mean | Action |
|---|---|---|
| Gross margin declining | Rising material/labour costs; pricing pressure | Review pricing; renegotiate supplier terms |
| Debtor days rising | Customers paying slower; collection issues | Chase debtors; tighten credit terms |
| Current ratio falling | Current liabilities growing faster than assets | Review AP terms; AR collections; overdraft |
| Interest cover falling | Profits declining or debt rising | Review debt structure; profitability |
| Inventory days rising | Slow-moving stock; overbuying | Review purchasing; promote slow-movers |
| ROE declining | Profits falling or equity growing without returns | Review cost structure; capital allocation |
| Net debt/EBITDA rising | Taking on more debt relative to earnings | Debt reduction plan; earnings growth |

### Caveat: Ratios Lie Sometimes
- Different accounting policies (depreciation methods, revenue recognition) affect comparisons
- Seasonal businesses: ratios at a point in time may be misleading
- Industry matters: high inventory days in wine is expected; in fashion it's a problem
- Compare to your own history first; industry benchmarks second
- Always read behind the numbers
