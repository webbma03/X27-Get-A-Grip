#!/usr/bin/env python3
"""
generate_report.py — Open Claw Research Accounting Skill
Generates P&L, Balance Sheet summary, and cash-flow from transactions CSV.

Usage:
    python generate_report.py transactions.csv [--period "Jan 2025"]
    python generate_report.py transactions.csv --start 2025-01-01 --end 2025-01-31

CSV Expected Columns:
    date, reference, description, account_code, debit, credit, vat_code, notes
"""

import csv
import sys
import argparse
from datetime import datetime
from collections import defaultdict
from typing import Dict, Tuple, Optional


# ─────────────────────────────────────────────────────────────────────────────
# ACCOUNT CLASSIFICATIONS
# ─────────────────────────────────────────────────────────────────────────────

def classify_account(code: int) -> str:
    if 0 <= code <= 999:
        return "fixed_assets"
    elif 1000 <= code <= 1999:
        return "current_assets"
    elif 2000 <= code <= 2999:
        return "liabilities"
    elif 3000 <= code <= 3999:
        return "equity"
    elif 4000 <= code <= 4999:
        return "income"
    elif 5000 <= code <= 5999:
        return "cos"
    elif 6000 <= code <= 7999:
        return "overhead"
    elif 8000 <= code <= 8999:
        return "other"
    elif 9000 <= code <= 9999:
        return "control"
    return "unknown"


ACCOUNT_LABELS = {
    # Income
    4000: "Sales — Products",
    4010: "Sales — Services",
    4020: "Sales — Subscriptions",
    4030: "Sales — Licences",
    4040: "Sales — Other",
    4100: "Interest Received",
    4110: "Dividends Received",
    4200: "Grant Income",
    4210: "R&D Tax Credit",
    4300: "Rental Income",
    4500: "Currency Gain",
    4900: "Other Income",
    # COS
    5000: "Direct Materials",
    5010: "Direct Labour",
    5020: "Subcontractor Costs",
    5030: "Delivery / Postage",
    5040: "Packaging",
    5050: "Commission Outward",
    5200: "Cost of Services",
    5900: "Other Direct Costs",
    # Overhead groups
    6000: "Rent",
    6010: "Business Rates",
    6020: "Water & Sewage",
    6030: "Electricity",
    6040: "Gas",
    6100: "Gross Wages",
    6110: "Employer's NI",
    6120: "Employer's Pension",
    6130: "Training",
    6200: "Software Subscriptions",
    6210: "Hardware (expensed)",
    6220: "Hosting & Servers",
    6230: "Telecoms & Internet",
    6300: "Advertising",
    6310: "Marketing Materials",
    6400: "Accountancy Fees",
    6410: "Legal Fees",
    6430: "Consultancy",
    6500: "Office Supplies",
    6540: "Bank Charges",
    6560: "Bad Debt Written Off",
    6600: "Travel — Rail",
    6610: "Travel — Air",
    6620: "Travel — Mileage",
    6630: "Travel — Hotels",
    6640: "Travel — Subsistence",
    6650: "Client Entertainment",
    6660: "Staff Entertainment",
    6700: "Insurance",
    7000: "Depreciation",
    7100: "Amortisation",
    7200: "Loan Interest",
    # Other
    8000: "Profit on Asset Disposal",
    8010: "Loss on Asset Disposal",
    8100: "Corporation Tax Charge",
}

def get_label(code: int) -> str:
    if code in ACCOUNT_LABELS:
        return ACCOUNT_LABELS[code]
    cls = classify_account(code)
    return f"Account {code} ({cls})"


# ─────────────────────────────────────────────────────────────────────────────
# DATA LOADING
# ─────────────────────────────────────────────────────────────────────────────

def parse_amount(value: str) -> float:
    if not value or value.strip() in ("", "-", "n/a"):
        return 0.0
    cleaned = value.replace("£", "").replace(",", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def parse_date(value: str) -> Optional[datetime]:
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(value.strip(), fmt)
        except ValueError:
            continue
    return None


def load_transactions(filepath: str, start: Optional[datetime] = None, end: Optional[datetime] = None):
    """Load and optionally filter transactions by date range."""
    balances: Dict[int, float] = defaultdict(float)  # code → net balance (debit positive)
    transactions = []

    with open(filepath, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            date = parse_date(row.get("date", ""))
            if start and date and date < start:
                continue
            if end and date and date > end:
                continue

            code_str = row.get("account_code", "").strip()
            if not code_str:
                continue
            try:
                code = int(code_str)
            except ValueError:
                continue

            debit = parse_amount(row.get("debit", ""))
            credit = parse_amount(row.get("credit", ""))
            net = debit - credit
            balances[code] += net
            transactions.append({
                "date": date,
                "code": code,
                "debit": debit,
                "credit": credit,
                "description": row.get("description", ""),
                "reference": row.get("reference", ""),
            })

    return balances, transactions


# ─────────────────────────────────────────────────────────────────────────────
# REPORT GENERATION
# ─────────────────────────────────────────────────────────────────────────────

def fmt(amount: float, width: int = 12) -> str:
    """Format an amount with comma separator, right-aligned."""
    if amount == 0:
        return " " * width
    formatted = f"£{abs(amount):>10,.2f}"
    if amount < 0:
        formatted = f"({formatted.strip()})"
    return formatted.rjust(width)


def generate_pl(balances: Dict[int, float], period_label: str) -> str:
    """Generate P&L report from account balances."""
    lines = []
    lines.append("=" * 65)
    lines.append(f"  PROFIT & LOSS STATEMENT")
    lines.append(f"  Period: {period_label}")
    lines.append("=" * 65)

    # Income (4000–4999): normal balance is credit → negative net balance means income
    income_codes = {k: v for k, v in balances.items() if 4000 <= k <= 4999}
    total_income = 0.0
    if income_codes:
        lines.append("\nINCOME")
        for code in sorted(income_codes):
            val = -balances[code]  # credit balance = positive income
            if abs(val) > 0.005:
                lines.append(f"  {get_label(code):<40} {fmt(val)}")
                total_income += val
        lines.append(f"  {'TOTAL REVENUE':<40} {fmt(total_income)}")
        lines.append(f"  {'-'*52}")

    # COS (5000–5999): debit balance = cost
    cos_codes = {k: v for k, v in balances.items() if 5000 <= k <= 5999}
    total_cos = 0.0
    if cos_codes:
        lines.append("\nCOST OF SALES")
        for code in sorted(cos_codes):
            val = balances[code]  # debit balance = cost
            if abs(val) > 0.005:
                lines.append(f"  {get_label(code):<40} ({fmt(val).strip()})")
                total_cos += val
        lines.append(f"  {'TOTAL COST OF SALES':<40} ({fmt(total_cos).strip()})")

    gross_profit = total_income - total_cos
    gp_margin = (gross_profit / total_income * 100) if total_income else 0
    lines.append(f"\n  {'GROSS PROFIT':<40} {fmt(gross_profit)}")
    lines.append(f"  {'Gross Margin':<40} {gp_margin:>11.1f}%")
    lines.append(f"  {'='*52}")

    # Overhead (6000–7999)
    oh_codes = {k: v for k, v in balances.items() if 6000 <= k <= 7999}
    total_oh = 0.0
    if oh_codes:
        lines.append("\nOPERATING EXPENSES")
        for code in sorted(oh_codes):
            val = balances[code]
            if abs(val) > 0.005:
                lines.append(f"  {get_label(code):<40} ({fmt(val).strip()})")
                total_oh += val
        lines.append(f"  {'TOTAL OPERATING EXPENSES':<40} ({fmt(total_oh).strip()})")

    ebit = gross_profit - total_oh
    ebit_margin = (ebit / total_income * 100) if total_income else 0
    lines.append(f"\n  {'OPERATING PROFIT (EBIT)':<40} {fmt(ebit)}")
    lines.append(f"  {'EBIT Margin':<40} {ebit_margin:>11.1f}%")

    # Other (8000–8999)
    other_codes = {k: v for k, v in balances.items() if 8000 <= k <= 8999}
    total_other = 0.0
    if other_codes:
        lines.append("\nOTHER ITEMS")
        for code in sorted(other_codes):
            val = balances[code]
            if abs(val) > 0.005:
                is_income_account = code == 8000
                if is_income_account:
                    display = fmt(-val)
                    total_other += -val
                else:
                    display = f"({fmt(val).strip()})"
                    total_other -= val
                lines.append(f"  {get_label(code):<40} {display}")

    pbt = ebit + total_other
    lines.append(f"\n  {'PROFIT BEFORE TAX':<40} {fmt(pbt)}")

    ct = balances.get(8100, 0)
    lines.append(f"  {'Corporation Tax':<40} ({fmt(abs(ct)).strip()})")
    pat = pbt - abs(ct)
    lines.append(f"  {'PROFIT AFTER TAX':<40} {fmt(pat)}")
    lines.append("=" * 65)

    return "\n".join(lines)


def generate_balance_sheet(balances: Dict[int, float], period_label: str) -> str:
    """Generate simplified Balance Sheet from account balances."""
    lines = []
    lines.append("=" * 65)
    lines.append(f"  BALANCE SHEET")
    lines.append(f"  As at: {period_label}")
    lines.append("=" * 65)

    # Fixed Assets
    fa_codes = {k: v for k, v in balances.items() if 0 <= k <= 999}
    total_fa = sum(fa_codes.values())
    if fa_codes:
        lines.append("\nFIXED ASSETS")
        for code in sorted(fa_codes):
            val = balances[code]
            if abs(val) > 0.005:
                lines.append(f"  {get_label(code):<40} {fmt(val)}")
        lines.append(f"  {'TOTAL FIXED ASSETS':<40} {fmt(total_fa)}")

    # Current Assets
    ca_codes = {k: v for k, v in balances.items() if 1000 <= k <= 1999}
    total_ca = sum(ca_codes.values())
    if ca_codes:
        lines.append("\nCURRENT ASSETS")
        for code in sorted(ca_codes):
            val = balances[code]
            if abs(val) > 0.005:
                lines.append(f"  {get_label(code) or f'Account {code}':<40} {fmt(val)}")
        lines.append(f"  {'TOTAL CURRENT ASSETS':<40} {fmt(total_ca)}")

    # Current Liabilities
    cl_codes = {k: v for k, v in balances.items() if 2000 <= k <= 2899}
    total_cl = sum(cl_codes.values())
    if cl_codes:
        lines.append("\nCURRENT LIABILITIES")
        for code in sorted(cl_codes):
            val = -balances[code]  # liabilities have credit balance
            if abs(val) > 0.005:
                lines.append(f"  {get_label(code) or f'Account {code}':<40} ({fmt(abs(val)).strip()})")
        lines.append(f"  {'TOTAL CURRENT LIABILITIES':<40} ({fmt(abs(total_cl)).strip()})")

    working_capital = total_ca + total_cl  # CL is negative
    lines.append(f"\n  {'NET CURRENT ASSETS':<40} {fmt(working_capital)}")

    # Long-term Liabilities
    lt_codes = {k: v for k, v in balances.items() if 2900 <= k <= 2999}
    total_lt = sum(lt_codes.values())
    if lt_codes:
        lines.append("\nLONG-TERM LIABILITIES")
        for code in sorted(lt_codes):
            val = -balances[code]
            if abs(val) > 0.005:
                lines.append(f"  {get_label(code) or f'Account {code}':<40} ({fmt(abs(val)).strip()})")
        lines.append(f"  {'TOTAL LONG-TERM LIABILITIES':<40} ({fmt(abs(total_lt)).strip()})")

    net_assets = total_fa + working_capital + total_lt
    lines.append(f"\n  {'NET ASSETS':<40} {fmt(net_assets)}")
    lines.append(f"  {'='*52}")

    # Equity
    eq_codes = {k: v for k, v in balances.items() if 3000 <= k <= 3999}
    total_eq = -sum(eq_codes.values())  # equity has credit balance
    if eq_codes:
        lines.append("\nEQUITY")
        for code in sorted(eq_codes):
            val = -balances[code]
            if abs(val) > 0.005:
                lines.append(f"  {get_label(code) or f'Account {code}':<40} {fmt(val)}")
        lines.append(f"  {'TOTAL EQUITY':<40} {fmt(total_eq)}")

    lines.append(f"\n  Net Assets: {fmt(net_assets)}  |  Total Equity: {fmt(total_eq)}")
    diff = round(net_assets - total_eq, 2)
    if abs(diff) < 0.02:
        lines.append("  ✓ Balance Sheet BALANCES")
    else:
        lines.append(f"  ✗ Balance Sheet DOES NOT BALANCE — difference: £{diff:,.2f}")
    lines.append("=" * 65)

    return "\n".join(lines)


def generate_cash_summary(balances: Dict[int, float], transactions: list, period_label: str) -> str:
    """Generate a cash movement summary."""
    lines = []
    lines.append("=" * 65)
    lines.append(f"  CASH SUMMARY")
    lines.append(f"  Period: {period_label}")
    lines.append("=" * 65)

    bank_accounts = {k: v for k, v in balances.items() if 1000 <= k <= 1030}
    total_cash = sum(bank_accounts.values())

    lines.append("\nCASH BALANCES")
    for code in sorted(bank_accounts):
        val = bank_accounts[code]
        label = {
            1000: "Main Current Account",
            1005: "Secondary Current Account",
            1010: "Savings Account",
            1015: "Foreign Currency Account",
            1020: "Petty Cash",
            1030: "Cash in Transit",
        }.get(code, f"Account {code}")
        lines.append(f"  {label:<40} {fmt(val)}")
    lines.append(f"  {'TOTAL CASH':<40} {fmt(total_cash)}")
    lines.append("=" * 65)

    return "\n".join(lines)


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Generate financial reports from transactions CSV")
    parser.add_argument("filepath", help="Path to transactions CSV file")
    parser.add_argument("--period", help='Period label for report headers (e.g., "January 2025")', default=None)
    parser.add_argument("--start", help="Start date filter YYYY-MM-DD", default=None)
    parser.add_argument("--end", help="End date filter YYYY-MM-DD", default=None)
    parser.add_argument("--output", help="Save reports to this file", default=None)
    args = parser.parse_args()

    start = datetime.strptime(args.start, "%Y-%m-%d") if args.start else None
    end = datetime.strptime(args.end, "%Y-%m-%d") if args.end else None

    period_label = args.period
    if not period_label:
        if start and end:
            period_label = f"{start.strftime('%d %b %Y')} to {end.strftime('%d %b %Y')}"
        elif start:
            period_label = f"from {start.strftime('%d %b %Y')}"
        else:
            period_label = f"All periods (as at {datetime.today().strftime('%d %b %Y')})"

    try:
        balances, transactions = load_transactions(args.filepath, start, end)
    except FileNotFoundError:
        print(f"Error: File not found: {args.filepath}")
        sys.exit(1)

    if not balances:
        print("No transactions found for the specified period.")
        sys.exit(0)

    pl = generate_pl(balances, period_label)
    bs = generate_balance_sheet(balances, period_label)
    cs = generate_cash_summary(balances, transactions, period_label)

    output = "\n\n".join([pl, bs, cs])
    print(output)

    if args.output:
        with open(args.output, "w") as f:
            f.write(output)
        print(f"\nReports saved to: {args.output}")


if __name__ == "__main__":
    main()
