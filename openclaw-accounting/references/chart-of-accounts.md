# Chart of Accounts — Open Claw Research

## Table of Contents
1. [Account Code Structure](#structure)
2. [Fixed Assets (0000–0999)](#fixed-assets)
3. [Current Assets (1000–1999)](#current-assets)
4. [Liabilities (2000–2999)](#liabilities)
5. [Equity (3000–3999)](#equity)
6. [Income (4000–4999)](#income)
7. [Cost of Sales (5000–5999)](#cost-of-sales)
8. [Overhead / Operating Expenses (6000–7999)](#overhead)
9. [Other / Non-Operating (8000–8999)](#other)
10. [Suspense / Control (9000–9999)](#control)

---

## Account Code Structure {#structure}

Format: `NNNN — Account Name [Type]`

Types:
- **BS** = Balance Sheet account (Asset, Liability, or Equity)
- **P&L** = Profit & Loss account (Income or Expense)
- **CTRL** = Control / clearing account

Sub-types:
- `A` = Asset
- `L` = Liability
- `E` = Equity
- `I` = Income
- `COS` = Cost of Sales
- `OE` = Operating Expense
- `NOP` = Non-Operating

---

## Fixed Assets (0000–0999) {#fixed-assets}

### Tangible Fixed Assets
| Code | Name | Type | Notes |
|---|---|---|---|
| 0010 | Land & Buildings | BS/A | Freehold property |
| 0020 | Leasehold Improvements | BS/A | Amortise over lease term |
| 0030 | Plant & Machinery | BS/A | Depreciate — see policy |
| 0040 | Office Equipment | BS/A | Computers, furniture, printers |
| 0050 | Vehicles | BS/A | Company vehicles |
| 0060 | IT Hardware | BS/A | Servers, networking |

### Accumulated Depreciation (contra-asset — credit balance)
| Code | Name | Type | Notes |
|---|---|---|---|
| 0110 | Acc. Dep. — Land & Buildings | BS/A | Credit balance |
| 0130 | Acc. Dep. — Plant & Machinery | BS/A | Credit balance |
| 0140 | Acc. Dep. — Office Equipment | BS/A | Credit balance |
| 0150 | Acc. Dep. — Vehicles | BS/A | Credit balance |
| 0160 | Acc. Dep. — IT Hardware | BS/A | Credit balance |

### Intangible Fixed Assets
| Code | Name | Type | Notes |
|---|---|---|---|
| 0200 | Goodwill | BS/A | Amortise or impairment test |
| 0210 | Patents & IP | BS/A | Amortise over protection period |
| 0220 | Software Licenses | BS/A | Capitalise if >threshold |
| 0230 | Development Costs | BS/A | R&D capitalised per IAS 38 |
| 0290 | Acc. Amortisation — Intangibles | BS/A | Credit balance |

### Depreciation Policy (default — customise per entity)
| Asset Class | Method | Rate/Life |
|---|---|---|
| Buildings | Straight-line | 2% p.a. (50 years) |
| Plant & Machinery | Reducing balance | 25% p.a. |
| Office Equipment | Straight-line | 33% p.a. (3 years) |
| Vehicles | Straight-line | 25% p.a. (4 years) |
| IT Hardware | Straight-line | 33% p.a. (3 years) |
| Software | Straight-line | 33–50% p.a. |
| Goodwill | Impairment test annually | or 10 years if useful life unknown |

---

## Current Assets (1000–1999) {#current-assets}

| Code | Name | Type | Notes |
|---|---|---|---|
| 1000 | Cash — Main Current Account | BS/A | Primary operating bank |
| 1005 | Cash — Secondary Current Account | BS/A | Second operating account |
| 1010 | Cash — Savings Account | BS/A | Reserve / emergency |
| 1015 | Cash — Foreign Currency Account | BS/A | USD, EUR etc. |
| 1020 | Petty Cash | BS/A | Physical cash on hand |
| 1030 | Cash in Transit | BS/A | Clearing — payments not yet landed |
| 1100 | Accounts Receivable (Trade Debtors) | BS/A | Money owed by customers |
| 1105 | Allowance for Doubtful Debts | BS/A | Contra — credit balance |
| 1110 | Other Debtors | BS/A | Non-trade receivables |
| 1120 | Prepayments | BS/A | Expenses paid in advance |
| 1130 | Accrued Income | BS/A | Income earned, not yet invoiced |
| 1200 | Stock / Inventory | BS/A | Goods held for resale |
| 1210 | Work in Progress | BS/A | Partially completed work |
| 1300 | VAT Recoverable | BS/A | Input VAT owed back by HMRC |
| 1310 | Corporation Tax Recoverable | BS/A | Overpaid CT |
| 1320 | Other Tax Recoverable | BS/A | |
| 1400 | Director's Loan Account (Debit) | BS/A | DLA in credit to company |
| 1500 | Intercompany Receivable | BS/A | Amounts owed by group companies |
| 1900 | Other Current Assets | BS/A | |

---

## Liabilities (2000–2999) {#liabilities}

### Current Liabilities (due within 12 months)
| Code | Name | Type | Notes |
|---|---|---|---|
| 2000 | Accounts Payable (Trade Creditors) | BS/L | Invoices owed to suppliers |
| 2010 | Accruals | BS/L | Expenses incurred, not yet invoiced |
| 2020 | Deferred Income | BS/L | Cash received, not yet earned |
| 2030 | Other Creditors | BS/L | Non-trade payables |
| 2100 | Credit Card — Main | BS/L | Outstanding credit card balance |
| 2105 | Credit Card — Secondary | BS/L | |
| 2200 | VAT Control Account | BS/L | Net VAT owed to HMRC |
| 2205 | VAT Output (collected) | CTRL | VAT charged on sales |
| 2210 | VAT Input (reclaimable) | CTRL | VAT on purchases |
| 2300 | PAYE/NI Control | BS/L | PAYE & NI owed to HMRC |
| 2310 | PAYE Payable | BS/L | |
| 2320 | Employee NI Payable | BS/L | |
| 2330 | Employer NI Payable | BS/L | |
| 2340 | Income Tax Payable | BS/L | Self-assessment |
| 2350 | Corporation Tax Payable | BS/L | |
| 2400 | Pension Payable | BS/L | Auto-enrolment contributions |
| 2500 | Short-term Loan | BS/L | Loans due <12 months |
| 2510 | Overdraft | BS/L | Bank overdraft |
| 2600 | Director's Loan Account (Credit) | BS/L | DLA — company owes director |
| 2700 | Intercompany Payable | BS/L | |
| 2800 | Dividends Payable | BS/L | Declared but unpaid dividends |
| 2900 | Other Current Liabilities | BS/L | |

### Non-Current Liabilities (due after 12 months)
| Code | Name | Type | Notes |
|---|---|---|---|
| 2950 | Long-term Loan | BS/L | Bank loans, mortgages |
| 2960 | Finance Lease Liability | BS/L | IFRS 16 right-of-use |
| 2970 | Deferred Tax Liability | BS/L | |
| 2980 | Provisions | BS/L | Legal claims, warranties |
| 2990 | Other Long-term Liabilities | BS/L | |

---

## Equity (3000–3999) {#equity}

| Code | Name | Type | Notes |
|---|---|---|---|
| 3000 | Share Capital — Ordinary | BS/E | Issued share capital |
| 3010 | Share Capital — Preference | BS/E | Preference shares |
| 3020 | Share Premium | BS/E | Amount above par on share issue |
| 3100 | Retained Earnings / Profit b/f | BS/E | Cumulative retained profit |
| 3110 | Current Year Profit / (Loss) | BS/E | Transfers at year-end |
| 3200 | Owner's Capital (sole trader) | BS/E | |
| 3210 | Owner's Drawings | BS/E | Debit balance — reduces equity |
| 3300 | Revaluation Reserve | BS/E | Asset revaluation gains |
| 3400 | General Reserve | BS/E | |
| 3500 | Dividends Paid | BS/E | Debit balance — reduces equity |

---

## Income (4000–4999) {#income}

| Code | Name | Type | Notes |
|---|---|---|---|
| 4000 | Sales — Products | P&L/I | Product revenue |
| 4010 | Sales — Services | P&L/I | Service/consulting revenue |
| 4020 | Sales — Subscriptions | P&L/I | Recurring subscription income |
| 4030 | Sales — Licences | P&L/I | Licence fees |
| 4040 | Sales — Other | P&L/I | |
| 4100 | Interest Received | P&L/I | Bank interest, investment income |
| 4110 | Dividends Received | P&L/I | From investments |
| 4200 | Grant Income | P&L/I | Government / research grants |
| 4210 | R&D Tax Credit | P&L/I | HMRC R&D relief cash payment |
| 4300 | Rental Income | P&L/I | Property or equipment rental |
| 4400 | Refunds Received | CTRL | Post to contra of original expense |
| 4500 | Currency Gain | P&L/I | FX realised gains |
| 4900 | Other Income | P&L/I | Miscellaneous |

---

## Cost of Sales (5000–5999) {#cost-of-sales}

| Code | Name | Type | Notes |
|---|---|---|---|
| 5000 | Direct Materials | P&L/COS | Raw materials, components |
| 5010 | Direct Labour | P&L/COS | Wages directly on production |
| 5020 | Subcontractor Costs | P&L/COS | External direct labour |
| 5030 | Delivery / Postage Outward | P&L/COS | Shipping goods to customers |
| 5040 | Packaging | P&L/COS | |
| 5050 | Commission — Outward | P&L/COS | Sales commission |
| 5100 | Opening Stock | P&L/COS | Year-opening inventory value |
| 5110 | Closing Stock | P&L/COS | Year-closing inventory (credit) |
| 5200 | Cost of Services | P&L/COS | Direct costs of delivering services |
| 5900 | Other Direct Costs | P&L/COS | |

**Gross Profit = Revenue (4000s) − Cost of Sales (5000s)**

---

## Overhead / Operating Expenses (6000–7999) {#overhead}

### Premises & Occupancy (6000–6099)
| Code | Name | Type | Notes |
|---|---|---|---|
| 6000 | Rent | P&L/OE | |
| 6010 | Business Rates | P&L/OE | UK non-domestic rates |
| 6020 | Water & Sewage | P&L/OE | |
| 6030 | Electricity | P&L/OE | |
| 6040 | Gas | P&L/OE | |
| 6050 | Building Insurance | P&L/OE | |
| 6060 | Cleaning | P&L/OE | |
| 6070 | Security | P&L/OE | |
| 6080 | Repairs & Maintenance — Premises | P&L/OE | |

### Staff Costs (6100–6199)
| Code | Name | Type | Notes |
|---|---|---|---|
| 6100 | Gross Wages & Salaries | P&L/OE | Pre-tax wages |
| 6110 | Employer's National Insurance | P&L/OE | |
| 6120 | Employer's Pension Contributions | P&L/OE | |
| 6130 | Staff Training & Development | P&L/OE | |
| 6140 | Staff Recruitment | P&L/OE | Agencies, job boards |
| 6150 | Staff Welfare & Benefits | P&L/OE | Healthcare, gym etc. |
| 6160 | Directors' Remuneration | P&L/OE | Salary drawn by directors |
| 6170 | IR35 / Contractor Costs | P&L/OE | Off-payroll workers |

### IT & Technology (6200–6299)
| Code | Name | Type | Notes |
|---|---|---|---|
| 6200 | Software Subscriptions | P&L/OE | SaaS, cloud tools |
| 6210 | Hardware & Equipment (below cap threshold) | P&L/OE | Expensed IT |
| 6220 | Hosting & Server Costs | P&L/OE | Cloud compute, VPS |
| 6230 | Telecoms & Internet | P&L/OE | Broadband, phone |
| 6240 | IT Support & Maintenance | P&L/OE | |
| 6250 | Cybersecurity | P&L/OE | |
| 6260 | Domain & SSL Costs | P&L/OE | |

### Marketing & Sales (6300–6399)
| Code | Name | Type | Notes |
|---|---|---|---|
| 6300 | Advertising | P&L/OE | PPC, display, print |
| 6310 | Marketing Materials | P&L/OE | Brochures, assets |
| 6320 | PR & Communications | P&L/OE | |
| 6330 | Events & Exhibitions | P&L/OE | |
| 6340 | Sponsorship | P&L/OE | |
| 6350 | Website Costs | P&L/OE | Design, SEO |
| 6360 | Market Research | P&L/OE | |

### Professional & Legal (6400–6499)
| Code | Name | Type | Notes |
|---|---|---|---|
| 6400 | Accountancy Fees | P&L/OE | External accountant |
| 6410 | Legal & Professional Fees | P&L/OE | Solicitors |
| 6420 | Audit Fees | P&L/OE | |
| 6430 | Consultancy Fees | P&L/OE | Non-direct consultants |
| 6440 | Patent & IP Costs | P&L/OE | Filing, renewal |
| 6450 | Company Secretarial | P&L/OE | Filing agents, CS services |

### Office & Admin (6500–6599)
| Code | Name | Type | Notes |
|---|---|---|---|
| 6500 | Office Supplies & Stationery | P&L/OE | |
| 6510 | Postage & Courier | P&L/OE | Inward |
| 6520 | Printing | P&L/OE | |
| 6530 | Books & Subscriptions | P&L/OE | Journals, trade press |
| 6540 | Bank Charges | P&L/OE | Account fees, transaction fees |
| 6550 | Currency Loss | P&L/OE | FX realised losses |
| 6560 | Bad Debt Written Off | P&L/OE | Irrecoverable debt |
| 6570 | Sundry Expenses | P&L/OE | Petty miscellaneous |

### Travel & Entertainment (6600–6699)
| Code | Name | Type | Notes |
|---|---|---|---|
| 6600 | Business Travel — Rail | P&L/OE | |
| 6610 | Business Travel — Air | P&L/OE | |
| 6620 | Business Travel — Mileage | P&L/OE | HMRC approved rate |
| 6630 | Business Travel — Accommodation | P&L/OE | Hotels |
| 6640 | Business Travel — Subsistence | P&L/OE | Meals on business travel |
| 6650 | Client Entertainment | P&L/OE | Not VAT reclaimable |
| 6660 | Staff Entertainment | P&L/OE | Exempt up to £150/head |
| 6670 | Vehicle Running Costs | P&L/OE | Fuel, servicing (company car) |

### Insurance (6700–6749)
| Code | Name | Type | Notes |
|---|---|---|---|
| 6700 | Public Liability Insurance | P&L/OE | |
| 6710 | Professional Indemnity Insurance | P&L/OE | |
| 6720 | Employers' Liability Insurance | P&L/OE | Legal requirement |
| 6730 | Contents Insurance | P&L/OE | |
| 6740 | Cyber Insurance | P&L/OE | |
| 6750 | Directors' & Officers' Insurance | P&L/OE | |
| 6760 | Other Insurance | P&L/OE | |

### Depreciation & Amortisation (7000–7099)
| Code | Name | Type | Notes |
|---|---|---|---|
| 7000 | Depreciation — Plant & Machinery | P&L/OE | |
| 7010 | Depreciation — Office Equipment | P&L/OE | |
| 7020 | Depreciation — Vehicles | P&L/OE | |
| 7030 | Depreciation — IT Hardware | P&L/OE | |
| 7040 | Depreciation — Buildings | P&L/OE | |
| 7100 | Amortisation — Intangibles | P&L/OE | |
| 7110 | Amortisation — Goodwill | P&L/OE | |

### Finance Costs (7200–7299)
| Code | Name | Type | Notes |
|---|---|---|---|
| 7200 | Loan Interest | P&L/OE | |
| 7210 | Finance Lease Interest | P&L/OE | |
| 7220 | Overdraft Interest | P&L/OE | |
| 7230 | Late Payment Penalties | P&L/OE | |

### R&D Expenditure (7300–7399)
| Code | Name | Type | Notes |
|---|---|---|---|
| 7300 | R&D — Staff Costs | P&L/OE | Qualifying staff costs |
| 7310 | R&D — Subcontractor Costs | P&L/OE | 65% qualifying |
| 7320 | R&D — Materials & Consumables | P&L/OE | |
| 7330 | R&D — Software | P&L/OE | |
| 7340 | R&D — Utilities | P&L/OE | Proportion |
| 7350 | R&D — Cloud & Data Centre | P&L/OE | SME/RDEC |

---

## Other / Non-Operating (8000–8999) {#other}

| Code | Name | Type | Notes |
|---|---|---|---|
| 8000 | Profit on disposal of assets | P&L/NOP | |
| 8010 | Loss on disposal of assets | P&L/NOP | |
| 8100 | Corporation Tax Charge | P&L/NOP | |
| 8200 | Deferred Tax Movement | P&L/NOP | |
| 8300 | Exceptional Items | P&L/NOP | Material, one-off |

---

## Control & Suspense (9000–9999) {#control}

| Code | Name | Type | Notes |
|---|---|---|---|
| 9000 | Suspense Account | CTRL | Temporary — clear monthly |
| 9010 | Opening Balances | CTRL | Conversion entry only |
| 9100 | Payroll Control | CTRL | Clears on payroll posting |
| 9200 | Intercompany Clearing | CTRL | |
| 9999 | Mispostings | CTRL | Review and reclassify weekly |

---

## Account Mapping Rules

### Never use these for normal transactions:
- `9000` Suspense — clear within 7 days maximum
- `9999` Mispostings — review weekly
- `3110` Current Year P&L — set by system automatically

### Always separate:
- `2200` VAT Control from `2205/2210` — the control is net; sub-accounts are gross
- `6100` Gross Wages from `6110` Employer NI — different tax treatment
- `1100` Trade Debtors from `1110` Other Debtors — different ageing rules

### Capital vs Revenue expenditure threshold (default):
- Items costing **≥ £500** AND with useful life **> 1 year** → capitalise to 0000s
- Items **< £500** OR consumable → expense to appropriate 6000s code
- Review threshold annually; document policy decision
