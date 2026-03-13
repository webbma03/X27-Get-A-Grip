# Payroll — Open Claw Research (UK)

## Table of Contents
1. [PAYE System Overview](#paye)
2. [NI Rates & Categories](#ni)
3. [Tax Codes](#tax-codes)
4. [Payroll Processing Steps](#processing)
5. [Real Time Information (RTI)](#rti)
6. [Auto-Enrolment & Pensions](#pensions)
7. [Statutory Payments](#statutory)
8. [Benefits in Kind (P11D)](#benefits)
9. [Payroll Year-End](#year-end)
10. [Expenses & Mileage](#expenses)

---

## PAYE System Overview {#paye}

### What is PAYE?
Pay As You Earn — employer deducts income tax and employee NI from gross wages before paying net to employee. Employer also pays Employer NI on top of gross wages.

### Employer Responsibilities
1. Register as employer with HMRC before first payday
2. Run payroll and calculate deductions each pay period
3. Submit RTI (Full Payment Submission) on or before payday
4. Pay HMRC by 22nd of month following (electronic)
5. Issue payslips to employees on each payday
6. Report/pay benefits via P11D (July) or payroll
7. Issue P60 by 31 May each year
8. Issue P45 when employee leaves

---

## NI Rates & Categories {#ni}

### NI Category Letters

| Letter | Who | Notes |
|---|---|---|
| A | Standard employee | Most employees |
| B | Married women / widows (reduced) | Historic right — still some active |
| C | Over State Pension Age | No employee NI; employer NI still due |
| D | Contracted out (historic) | Abolished 2016 |
| H | Apprentice under 25 | Zero employer NI up to UEL |
| J | Deferred NI | Employee has multiple jobs — defer NI |
| M | Under 21 employee | Zero employer NI up to UEL |
| X | No NI due | Earnings below LEL |
| Z | Under 21 deferred | |

### NI Thresholds & Rates (verify annually — rates change)

| Threshold | Weekly | Monthly | Annual | Significance |
|---|---|---|---|---|
| Lower Earnings Limit (LEL) | £123 | £533 | £6,396 | No NI due below; credits state benefits |
| Primary Threshold (PT) | £242 | £1,048 | £12,570 | Employee NI starts here |
| Secondary Threshold (ST) | £175 | £758 | £9,100 | Employer NI starts here |
| Upper Earnings Limit (UEL) | £967 | £4,189 | £50,270 | Employee NI rate changes above |
| Upper Secondary Threshold | £967 | £4,189 | £50,270 | Employer 0% rate for under-21/apprentice up to here |

### NI Rates (Category A — standard)

| Band | Employee Rate | Employer Rate |
|---|---|---|
| Below PT | 0% | 0% |
| PT to UEL | 8% | 13.8% |
| Above UEL | 2% | 13.8% |

*Employer NI starts from Secondary Threshold (ST), not PT.*

### Employment Allowance
- Reduces employer NI bill by up to £5,000 per year
- Eligible: most employers with employer NI bill < £100,000 in prior year
- Not eligible: sole director company with no other employees
- Claim via EPS (Employer Payment Summary)

---

## Tax Codes {#tax-codes}

### Common Tax Codes

| Code | Meaning |
|---|---|
| 1257L | Standard — full personal allowance (£12,570) |
| BR | Basic rate — no allowance (second job or emergency) |
| D0 | Higher rate — no allowance |
| D1 | Additional rate — no allowance |
| NT | No tax (certain foreign nationals, pension transfers) |
| 0T | Zero allowance — emergency or restricted |
| K | Negative allowance — benefits exceed allowance |
| M | Marriage Allowance received |
| N | Marriage Allowance transferred |
| S | Scottish taxpayer |
| W1/M1 | Week 1/Month 1 — non-cumulative emergency basis |
| T | Under review |

### How Tax Codes Work
- Number = annual allowance ÷ 10 (e.g., 1257 = £12,570 allowance)
- Letter indicates adjustments and tax treatment
- Cumulative basis: PAYE adjusted throughout year
- Week 1 / Month 1: Tax calculated on each pay period independently

### Getting a Tax Code
- P45 from previous employer → use Week 1/Month 1 initially
- Starter declaration (A/B/C) if no P45:
  - **A** = First job since 6 April → use 1257L cumulative
  - **B** = Another job / pension, this is main job → use 1257L W1/M1
  - **C** = Have another job → use BR (basic rate, no allowance)

---

## Payroll Processing Steps {#processing}

### Per Pay Period (usually monthly)

**Step 1 — Gather Pay Data**
- Agreed salaries / hourly rates × hours worked
- Any bonuses or commission
- Any statutory payments (SSP, SMP, SPP)
- Any deductions (salary sacrifice, court orders)
- Any adjustments (holiday overpay/underpay, corrections)

**Step 2 — Calculate Gross Pay**
```
Gross Pay = Basic Salary + Overtime + Bonus + Statutory Payments
```

**Step 3 — Calculate Income Tax**
```
Taxable Pay = Gross Pay − Pre-tax deductions (pension salary sacrifice, etc.)
Tax-free amount = Annual allowance from tax code ÷ 12 (or ÷ 52 for weekly)
Taxable income in period = Taxable Pay − Tax-free amount
Income Tax = Apply tax bands to taxable income in period
```

**Step 4 — Calculate Employee NI**
```
NI-able pay = Gross Pay − NI exempt items (e.g., employer pension, some benefits)
Employee NI = 8% on earnings PT to UEL + 2% above UEL
```

**Step 5 — Calculate Employer NI**
```
Employer NI = 13.8% on NI-able pay above ST
Less Employment Allowance (if applicable)
```

**Step 6 — Pension Contributions**
```
Auto-enrolment minimum:
  Total minimum: 8% of qualifying earnings
  Employer minimum: 3%
  Employee: 5% (or balance after employer)
  
Qualifying earnings: £6,240 – £50,270 (current band — verify annually)
```

**Step 7 — Calculate Net Pay**
```
Net Pay = Gross Pay − Income Tax − Employee NI − Employee Pension − Other deductions
```

**Step 8 — Produce Payslip**
Required content:
- Employee name
- Pay period
- Gross pay breakdown
- Tax deducted + tax code
- Employee NI deducted + NI category
- Employee pension deduction
- Any other deductions (itemised)
- **Net Pay**

**Step 9 — Post Payroll Journal**
See `references/bookkeeping-rules.md` — Payroll Journals section.

**Step 10 — Submit RTI**
See RTI section below.

---

## Real Time Information (RTI) {#rti}

### Submission Types

| Submission | When | Content |
|---|---|---|
| **FPS** (Full Payment Submission) | On or before payday | Every payment to every employee |
| **EPS** (Employer Payment Summary) | By 19th following month | Recoveries (SMP/SSP), Employment Allowance, no payment indicator |
| **NVR** (Nil Employer Liability) | If paying no employees | Replaces EPS if no employees in period |
| **EYU** (Earlier Year Update) | After year-end only | Correct prior year data |

### FPS — Required Data Per Employee
- Employee name, NI number, date of birth, address
- Payroll ID
- Tax code and basis (cumulative/W1M1)
- NI category
- Payment date
- Gross pay this period + year to date
- Tax this period + YTD
- Employee NI this period + YTD
- Employer NI this period + YTD
- Pension contributions (if via RTI)
- Starter/leaver indicator if applicable

### Late FPS Penalties
- By employee count per late submission:
  - 1–9 employees: £100/month
  - 10–49: £200/month
  - 50–249: £300/month
  - 250+: £400/month
- No penalty for occasional one-off lateness (first in a tax year often excused)

---

## Auto-Enrolment & Pensions {#pensions}

### Eligible Workers
Must auto-enrol into pension if ALL of:
- Aged 22 to State Pension Age
- Earning > £10,000/year (auto-enrolment threshold)
- Working in UK

Non-eligible jobholders (16–74, earning £6,240–£10,000): Can opt in.
Entitled workers (any age, earning < £6,240): Can join but no employer contribution required.

### Employer Duties
1. Assess workers at staging date (or on joining)
2. Auto-enrol eligible workers into qualifying pension scheme
3. Contribute minimum employer contributions
4. Re-enrol opted-out workers every 3 years
5. Maintain records of enrolment, opt-outs
6. Register with The Pensions Regulator (TPR)
7. Submit Declaration of Compliance to TPR

### Qualifying Pension Schemes
- NEST (National Employment Savings Trust) — free, always accepts
- NOW: Pensions, Smart Pension, Peoples Pension — popular alternatives
- Must meet minimum quality requirements

### Salary Sacrifice for Pension
- Employee agrees to reduce gross salary by pension amount
- Both employer and employee save NI on sacrificed amount
- Employer passes their NI saving to employee pension (best practice)
- Must have valid salary sacrifice agreement; cannot reduce below National Minimum Wage

---

## Statutory Payments {#statutory}

### Statutory Sick Pay (SSP)
- Rate: £116.75/week (verify current rate)
- Qualifying: Employee earning ≥ LEL, off sick ≥ 4 consecutive days
- Waiting days: First 3 qualifying days — no SSP
- Duration: Up to 28 weeks
- Employer pays: cannot reclaim from HMRC (except very small employers in specific schemes)

### Statutory Maternity Pay (SMP)
- Qualifying: 26 weeks continuous employment, earning ≥ LEL
- Rate:
  - First 6 weeks: 90% of average weekly earnings (AWE)
  - Remaining 33 weeks: Lower of £184.03/week or 90% AWE
- Duration: 39 weeks total
- Employer pays and reclaims 92% from HMRC (103% if eligible small employer)

### Statutory Paternity Pay (SPP)
- Rate: £184.03/week (or 90% AWE if lower)
- Duration: 1 or 2 weeks
- Qualifying: Same as SMP essentially

### Statutory Shared Parental Pay (ShPP)
- Rate: Same as SMP weeks 7–39 (£184.03/week)
- Can share up to 50 weeks, 37 weeks paid, between parents

### Statutory Parental Bereavement Pay (SPBP)
- Rate: £184.03/week
- For parents who lose a child under 18 or suffer stillbirth after 24 weeks

*All rates change annually — always verify before processing.*

---

## Benefits in Kind (P11D) {#benefits}

### What is a Benefit in Kind?
Non-cash benefit provided to employee or director that has taxable value.

### Common Taxable Benefits

| Benefit | Taxable Value |
|---|---|
| Company car (non-electric) | % of list price × CO2 band |
| Electric company car | 2–5% of list price (low rate) |
| Private fuel (company car) | Fixed multiplier × CO2 % |
| Living accommodation | Annual value or 4% of cost if >£75k |
| Private medical insurance | Employer's cost |
| Interest-free / cheap loans | If >£10,000, interest on the balance |
| Vouchers (non-trivial) | Face value |
| Gifts and entertainment above trivial | Cost |

### Exempt Benefits (no P11D needed)
- Mobile phone (one per employee)
- Annual staff parties up to £150/head
- Trivial benefits: ≤ £50, not cash or voucher, not performance reward, not contractual
- Cycle-to-work scheme
- Canteen meals (available to all staff)
- Work-related training
- Pension contributions
- Childcare vouchers (pre-October 2018 schemes)
- Eye tests and glasses for VDU use
- Long-service awards: ≤ £50/year of service, ≥ 20 years, no prior award in 10 years

### P11D Process
1. Identify all benefits provided in tax year (6 April – 5 April)
2. Calculate taxable value per benefit per employee
3. Submit P11D for each employee with benefits by **6 July**
4. Submit P11D(b) — Class 1A NI return — by **6 July**
5. Pay Class 1A NI by **22 July** (electronic) or **19 July** (cheque)
6. Give copy of P11D to each employee

### Payrolling Benefits (alternative to P11D)
- Register with HMRC before tax year start
- Include benefit value in payroll each month
- Employee pays tax on benefit through PAYE monthly
- No P11D needed for payrolled benefits
- Still need P11D(b) for Class 1A NI

---

## Payroll Year-End {#year-end}

### Timeline

| Date | Action |
|---|---|
| **5 April** | Tax year ends |
| **19 April** | Final FPS or EPS for tax year |
| **31 May** | Issue P60 to all current employees |
| **6 July** | File P11D and P11D(b) |
| **19/22 July** | Pay Class 1A NI |

### P60 Requirements
- Must provide to every employee employed on 5 April
- Shows total pay and deductions for the tax year
- Employee uses for self-assessment and tax credit claims

### Final Submission
- Mark final FPS with "Yes" in Final Submission indicator
- OR submit EPS with "Final submission for year" indicator

---

## Expenses & Mileage {#expenses}

### HMRC Approved Mileage Rates (AMAPs)
| Vehicle | First 10,000 miles | Over 10,000 miles |
|---|---|---|
| Car / van | 45p per mile | 25p per mile |
| Motorcycle | 24p per mile | 24p per mile |
| Bicycle | 20p per mile | 20p per mile |

- Pay up to AMAP rate with no tax/NI
- Pay above AMAP: excess is taxable benefit (P11D) and NI-able
- Pay below AMAP: employee can claim tax relief on shortfall via self-assessment

### Subsistence Rates (Benchmark Scale Rates — check current HMRC guidance)
| Absence | Amount |
|---|---|
| 5+ hours away from home/normal workplace | £5 |
| 10+ hours away | £10 |
| 15+ hours (and still away at 8pm) | £25 additional |
| Overnight absence | Actual reasonable cost or agreed rate |

### Dispensation / PAYE Settlement Agreement (PSA)
- PSA: Agreement with HMRC to pay tax/NI on minor, irregular, or impractical expenses on behalf of employees
- Employer pays one lump sum per year
- Employees do not need to report these on self-assessment
- Must be agreed annually with HMRC by 5 July following tax year
