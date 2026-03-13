#!/usr/bin/env python3
"""
vat_return.py — Open Claw Research Accounting Skill
Computes VAT return boxes from transactions CSV.

Usage:
    python vat_return.py transactions.csv --start 2025-01-01 --end 2025-03-31

CSV Expected Columns:
    date, reference, description, account_code, debit, credit, vat_code, vat_amount, net_amount

VAT Codes used:
    S   = Standard-rated (20%)
    R   = Reduced-rated (5%)
    Z   = Zero-rated
    E   = Exempt
    O   = Outside scope
    BK  = Blocked (entertainment/cars — input VAT not reclaimable)
    RC  = Reverse charge
    PVA = Postponed VAT Accounting (imports)
"""

import csv
import sys
import argparse
from datetime import datetime
from dataclasses import dataclass, field
from typing import List, Optional
from collections import defaultdict


@dataclass
class VATTransaction:
    date: datetime
    reference: str
    description: str
    account_code: int
    net_amount: float    # excluding VAT
    vat_amount: float    # VAT amount
    gross_amount: float  # net + VAT
    vat_code: str
    is_sale: bool        # True = output VAT; False = input VAT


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


def is_sale_account(code: int) -> bool:
    """Accounts in income range are sales (output VAT)."""
    return 4000 <= code <= 4999


def load_vat_transactions(filepath: str, start: Optional[datetime],
                          end: Optional[datetime]) -> List[VATTransaction]:
    transactions = []
    with open(filepath, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            date = parse_date(row.get("date", ""))
            if not date:
                continue
            if start and date < start:
                continue
            if end and date > end:
                continue

            code_str = row.get("account_code", "").strip()
            try:
                code = int(code_str)
            except (ValueError, TypeError):
                continue

            vat_code = row.get("vat_code", "").strip().upper()
            if vat_code not in ("S", "R", "Z", "E", "O", "BK", "RC", "PVA"):
                continue  # Skip if no VAT code

            # Try to get VAT amount directly; otherwise calculate from net
            vat_amount = parse_amount(row.get("vat_amount", ""))
            net_amount = parse_amount(row.get("net_amount", ""))

            # If not split out, try to derive from debit/credit
            if net_amount == 0 and vat_amount == 0:
                debit = parse_amount(row.get("debit", ""))
                credit = parse_amount(row.get("credit", ""))
                gross = debit or credit
                if vat_code == "S":
                    vat_amount = round(gross * 20 / 120, 2)
                    net_amount = gross - vat_amount
                elif vat_code == "R":
                    vat_amount = round(gross * 5 / 105, 2)
                    net_amount = gross - vat_amount
                else:
                    net_amount = gross
                    vat_amount = 0.0

            gross_amount = net_amount + vat_amount
            is_sale = is_sale_account(code)

            transactions.append(VATTransaction(
                date=date,
                reference=row.get("reference", ""),
                description=row.get("description", ""),
                account_code=code,
                net_amount=net_amount,
                vat_amount=vat_amount,
                gross_amount=gross_amount,
                vat_code=vat_code,
                is_sale=is_sale,
            ))

    return transactions


def compute_vat_boxes(transactions: List[VATTransaction]):
    """Compute the 9 VAT return boxes."""

    # Box 1: VAT due on sales (output VAT — all VAT charged on sales)
    box1 = sum(t.vat_amount for t in transactions
               if t.is_sale and t.vat_code in ("S", "R", "RC", "PVA"))

    # Box 2: VAT due on EC acquisitions (post-Brexit, mainly N/A for most)
    box2 = 0.0  # Update if you have EC acquisitions

    # Box 3: Total VAT due = Box 1 + Box 2
    box3 = box1 + box2

    # Box 4: VAT reclaimed (input VAT — reclaimable purchases)
    # Excludes BK (blocked) and E/O (exempt/outside scope)
    box4 = sum(t.vat_amount for t in transactions
               if not t.is_sale and t.vat_code in ("S", "R", "RC", "PVA"))

    # Box 5: Net VAT payable (or reclaimable if negative)
    box5 = box3 - box4

    # Box 6: Total value of sales, excluding VAT
    box6 = sum(t.net_amount for t in transactions
               if t.is_sale and t.vat_code not in ("O",))

    # Box 7: Total value of purchases, excluding VAT
    box7 = sum(t.net_amount for t in transactions
               if not t.is_sale and t.vat_code not in ("O",))

    # Box 8: Goods supplied to EU (post-Brexit: NI only)
    box8 = 0.0

    # Box 9: Goods acquired from EU (post-Brexit: NI only)
    box9 = 0.0

    return {
        1: box1,
        2: box2,
        3: box3,
        4: box4,
        5: box5,
        6: box6,
        7: box7,
        8: box8,
        9: box9,
    }


def compute_vat_breakdown(transactions: List[VATTransaction]):
    """Break down transactions by VAT code for review."""
    by_code = defaultdict(lambda: {"count": 0, "net": 0.0, "vat": 0.0, "gross": 0.0})
    for t in transactions:
        key = f"{'OUTPUT' if t.is_sale else 'INPUT'}-{t.vat_code}"
        by_code[key]["count"] += 1
        by_code[key]["net"] += t.net_amount
        by_code[key]["vat"] += t.vat_amount
        by_code[key]["gross"] += t.gross_amount
    return dict(by_code)


def print_vat_return(boxes: dict, breakdown: dict, period_label: str,
                     transactions: List[VATTransaction]) -> str:
    lines = []
    lines.append("=" * 65)
    lines.append("  VAT RETURN — OPEN CLAW RESEARCH")
    lines.append(f"  Period: {period_label}")
    lines.append(f"  Transactions processed: {len(transactions)}")
    lines.append(f"  Generated: {datetime.now().strftime('%d %b %Y %H:%M')}")
    lines.append("=" * 65)

    lines.append("\n  VAT RETURN BOXES")
    lines.append("-" * 65)
    box_descriptions = {
        1: "VAT due on sales and other outputs",
        2: "VAT due on acquisitions from EU member states",
        3: "Total VAT due (Box 1 + Box 2)",
        4: "VAT reclaimed on purchases and other inputs",
        5: "Net VAT to pay HMRC (positive) or reclaim (negative)",
        6: "Total value of sales and outputs (excl. VAT)",
        7: "Total value of purchases and inputs (excl. VAT)",
        8: "Total value of goods supplied to EU",
        9: "Total value of goods acquired from EU",
    }

    for box_num in range(1, 10):
        val = boxes[box_num]
        desc = box_descriptions[box_num]
        if box_num == 5:
            action = "→ PAY HMRC" if val > 0 else "→ RECLAIM FROM HMRC"
            lines.append(f"\n  BOX {box_num}: {desc}")
            lines.append(f"         £{val:>12,.2f}  {action}")
        else:
            lines.append(f"  BOX {box_num}: {desc}")
            lines.append(f"         £{val:>12,.2f}")

    lines.append("\n" + "-" * 65)
    lines.append("  BREAKDOWN BY VAT CODE")
    lines.append("-" * 65)
    lines.append(f"  {'Category':<20} {'Count':>6} {'Net (£)':>14} {'VAT (£)':>14} {'Gross (£)':>14}")
    lines.append(f"  {'-'*20} {'-'*6} {'-'*14} {'-'*14} {'-'*14}")
    for key in sorted(breakdown.keys()):
        b = breakdown[key]
        lines.append(
            f"  {key:<20} {b['count']:>6} "
            f"{b['net']:>14,.2f} {b['vat']:>14,.2f} {b['gross']:>14,.2f}"
        )

    lines.append("\n" + "-" * 65)
    lines.append("  VALIDATION CHECKS")
    lines.append("-" * 65)

    # Check: Box 3 = Box 1 + Box 2
    if abs(boxes[3] - (boxes[1] + boxes[2])) < 0.01:
        lines.append("  ✓ Box 3 = Box 1 + Box 2")
    else:
        lines.append("  ✗ Box 3 ≠ Box 1 + Box 2 — CALCULATION ERROR")

    # Check: Box 5 = Box 3 - Box 4
    if abs(boxes[5] - (boxes[3] - boxes[4])) < 0.01:
        lines.append("  ✓ Box 5 = Box 3 − Box 4")
    else:
        lines.append("  ✗ Box 5 ≠ Box 3 − Box 4 — CALCULATION ERROR")

    # Warning if large reclaim
    if boxes[5] < -10000:
        lines.append(f"  ⚠  Large repayment claim of £{abs(boxes[5]):,.2f} — HMRC may enquire")

    # Warning if blocked VAT transactions exist
    blocked = [t for t in transactions if t.vat_code == "BK"]
    if blocked:
        blocked_vat = sum(t.vat_amount for t in blocked)
        lines.append(
            f"  ℹ  {len(blocked)} blocked VAT transactions (entertainment/cars) — "
            f"£{blocked_vat:,.2f} VAT NOT claimed (correct — do not include in Box 4)"
        )

    lines.append("\n" + "=" * 65)
    lines.append("  NEXT STEPS:")
    lines.append(f"  1. Review all figures above carefully")
    lines.append(f"  2. Cross-check Box 6 against P&L income for period")
    lines.append(f"  3. Cross-check Box 7 against P&L costs for period")
    lines.append(f"  4. Submit via MTD-compatible software")
    if boxes[5] > 0:
        lines.append(f"  5. Pay £{boxes[5]:,.2f} to HMRC by due date")
    else:
        lines.append(f"  5. Claim repayment of £{abs(boxes[5]):,.2f} from HMRC")
    lines.append("=" * 65)

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Compute VAT return from transactions CSV")
    parser.add_argument("filepath", help="Path to transactions CSV file")
    parser.add_argument("--start", required=True, help="VAT period start date YYYY-MM-DD")
    parser.add_argument("--end", required=True, help="VAT period end date YYYY-MM-DD")
    parser.add_argument("--period", help="Period label (e.g., Q1 2025)")
    parser.add_argument("--output", help="Save report to file")
    args = parser.parse_args()

    start = datetime.strptime(args.start, "%Y-%m-%d")
    end = datetime.strptime(args.end, "%Y-%m-%d")
    period_label = args.period or f"{start.strftime('%d %b %Y')} to {end.strftime('%d %b %Y')}"

    try:
        transactions = load_vat_transactions(args.filepath, start, end)
    except FileNotFoundError:
        print(f"Error: File not found: {args.filepath}")
        sys.exit(1)

    if not transactions:
        print(f"No VAT transactions found for period {period_label}")
        sys.exit(0)

    boxes = compute_vat_boxes(transactions)
    breakdown = compute_vat_breakdown(transactions)
    report = print_vat_return(boxes, breakdown, period_label, transactions)
    print(report)

    if args.output:
        with open(args.output, "w") as f:
            f.write(report)
        print(f"\nReport saved to: {args.output}")


if __name__ == "__main__":
    main()
