#!/usr/bin/env python3
"""
reconcile.py — Open Claw Research Accounting Skill
Bank reconciliation matcher: matches book transactions against bank statement.

Usage:
    python reconcile.py --books books.csv --bank bank_statement.csv [--tolerance 0.01]

books.csv columns:    date, reference, description, amount, account_code
bank_statement.csv:   date, description, amount, balance

Positive amount = receipt (debit to bank account)
Negative amount = payment (credit to bank account)
"""

import csv
import sys
import argparse
from datetime import datetime, timedelta
from dataclasses import dataclass, field
from typing import List, Optional, Tuple


@dataclass
class Entry:
    line: int
    date: datetime
    description: str
    amount: float
    reference: str = ""
    matched: bool = False
    match_ref: str = ""


def parse_amount(value: str) -> float:
    if not value or value.strip() in ("", "-", "n/a"):
        return 0.0
    cleaned = value.replace("£", "").replace(",", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def parse_date(value: str) -> Optional[datetime]:
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%m/%d/%Y"):
        try:
            return datetime.strptime(value.strip(), fmt)
        except ValueError:
            continue
    return None


def load_entries(filepath: str, date_col: str, desc_col: str, amount_col: str,
                 ref_col: Optional[str] = None) -> List[Entry]:
    entries = []
    with open(filepath, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=2):
            date = parse_date(row.get(date_col, ""))
            if not date:
                print(f"  Warning line {i}: Could not parse date '{row.get(date_col, '')}' — skipping")
                continue
            amount = parse_amount(row.get(amount_col, ""))
            entries.append(Entry(
                line=i,
                date=date,
                description=row.get(desc_col, "").strip(),
                amount=amount,
                reference=row.get(ref_col, "").strip() if ref_col else "",
            ))
    return entries


def match_entries(books: List[Entry], bank: List[Entry],
                  tolerance: float = 0.01,
                  date_window_days: int = 5) -> Tuple[List[Tuple], List[Entry], List[Entry]]:
    """
    Match book entries to bank statement entries.
    Returns: (matched_pairs, unmatched_books, unmatched_bank)
    """
    matched_pairs = []
    unmatched_bank = list(bank)

    for book_entry in books:
        best_match = None
        best_score = -1

        for bank_entry in unmatched_bank:
            if bank_entry.matched:
                continue

            # Amount must match within tolerance
            if abs(book_entry.amount - bank_entry.amount) > tolerance:
                continue

            # Date must be within window
            date_diff = abs((book_entry.date - bank_entry.date).days)
            if date_diff > date_window_days:
                continue

            # Score: closer date = better match
            score = date_window_days - date_diff
            # Bonus for description similarity
            book_words = set(book_entry.description.lower().split())
            bank_words = set(bank_entry.description.lower().split())
            common = len(book_words & bank_words)
            score += common * 2

            if score > best_score:
                best_score = score
                best_match = bank_entry

        if best_match:
            book_entry.matched = True
            best_match.matched = True
            best_match.match_ref = book_entry.reference
            matched_pairs.append((book_entry, best_match))
            unmatched_bank = [e for e in unmatched_bank if not e.matched]

    unmatched_books = [e for e in books if not e.matched]
    unmatched_bank_final = [e for e in bank if not e.matched]

    return matched_pairs, unmatched_books, unmatched_bank_final


def format_entry(entry: Entry, width: int = 40) -> str:
    return (f"  {entry.date.strftime('%d %b %Y')}  "
            f"{entry.description[:width]:<{width}}  "
            f"£{entry.amount:>10,.2f}  "
            f"{entry.reference}")


def generate_reconciliation_report(
    books: List[Entry],
    bank: List[Entry],
    matched: List[Tuple],
    unmatched_books: List[Entry],
    unmatched_bank: List[Entry],
    books_path: str,
    bank_path: str,
) -> str:
    lines = []
    lines.append("=" * 70)
    lines.append("  BANK RECONCILIATION REPORT")
    lines.append(f"  Generated: {datetime.now().strftime('%d %b %Y %H:%M')}")
    lines.append(f"  Books: {books_path}")
    lines.append(f"  Bank Statement: {bank_path}")
    lines.append("=" * 70)

    # Totals
    total_books = sum(e.amount for e in books)
    total_bank = sum(e.amount for e in bank)
    total_matched_books = sum(b.amount for b, _ in matched)
    total_matched_bank = sum(s.amount for _, s in matched)

    lines.append(f"\n  Book entries:      {len(books):>5}   Total: £{total_books:>12,.2f}")
    lines.append(f"  Bank entries:      {len(bank):>5}   Total: £{total_bank:>12,.2f}")
    lines.append(f"  Matched pairs:     {len(matched):>5}")
    lines.append(f"  Unmatched books:   {len(unmatched_books):>5}")
    lines.append(f"  Unmatched bank:    {len(unmatched_bank):>5}")

    # Reconciliation statement
    lines.append("\n" + "-" * 70)
    lines.append("  RECONCILIATION STATEMENT")
    lines.append("-" * 70)

    bank_closing = sum(e.amount for e in bank)  # simplified; ideally from statement
    outstanding_deposits = sum(e.amount for e in unmatched_books if e.amount > 0)
    outstanding_payments = sum(e.amount for e in unmatched_books if e.amount < 0)
    unposted_receipts = sum(e.amount for e in unmatched_bank if e.amount > 0)
    unposted_payments = sum(e.amount for e in unmatched_bank if e.amount < 0)

    lines.append(f"  Sum of matched bank entries:           £{total_matched_bank:>12,.2f}")
    lines.append(f"  + Outstanding deposits (in books):     £{outstanding_deposits:>12,.2f}")
    lines.append(f"  + Outstanding payments (in books):     £{outstanding_payments:>12,.2f}")
    lines.append(f"  = Adjusted book balance:               £{total_matched_books + outstanding_deposits + outstanding_payments:>12,.2f}")
    lines.append(f"\n  Unposted receipts (bank not in books): £{unposted_receipts:>12,.2f}  ← Post these")
    lines.append(f"  Unposted payments (bank not in books): £{unposted_payments:>12,.2f}  ← Post these")

    # Matched
    if matched:
        lines.append("\n" + "-" * 70)
        lines.append(f"  ✓ MATCHED TRANSACTIONS ({len(matched)})")
        lines.append("-" * 70)
        for book_e, bank_e in matched[:20]:  # show first 20
            lines.append(
                f"  BOOK:  {book_e.date.strftime('%d %b')}  "
                f"{book_e.description[:35]:<35}  £{book_e.amount:>10,.2f}"
            )
            lines.append(
                f"  BANK:  {bank_e.date.strftime('%d %b')}  "
                f"{bank_e.description[:35]:<35}  £{bank_e.amount:>10,.2f}"
            )
            lines.append("")
        if len(matched) > 20:
            lines.append(f"  ... and {len(matched) - 20} more matched pairs")

    # Unmatched books
    if unmatched_books:
        lines.append("\n" + "-" * 70)
        lines.append(f"  ⏳ IN BOOKS, NOT ON BANK STATEMENT ({len(unmatched_books)}) — Outstanding / Timing")
        lines.append("-" * 70)
        lines.append("  These are in your accounting system but haven't appeared on the bank statement yet.")
        lines.append("  If >30 days old: investigate — may be an error.\n")
        for e in sorted(unmatched_books, key=lambda x: x.date):
            age = (datetime.today() - e.date).days
            flag = " ← INVESTIGATE" if age > 30 else ""
            lines.append(
                f"  {e.date.strftime('%d %b %Y')}  "
                f"{e.description[:40]:<40}  "
                f"£{e.amount:>10,.2f}  ({age}d old){flag}"
            )

    # Unmatched bank
    if unmatched_bank:
        lines.append("\n" + "-" * 70)
        lines.append(f"  ⚠️  ON BANK STATEMENT, NOT IN BOOKS ({len(unmatched_bank)}) — MUST POST")
        lines.append("-" * 70)
        lines.append("  These are on the bank statement but haven't been entered in your books.")
        lines.append("  Post each one with the correct account code and category.\n")
        for e in sorted(unmatched_bank, key=lambda x: x.date):
            lines.append(
                f"  {e.date.strftime('%d %b %Y')}  "
                f"{e.description[:40]:<40}  "
                f"£{e.amount:>10,.2f}  ← POST THIS"
            )

    # Summary verdict
    lines.append("\n" + "=" * 70)
    if not unmatched_books and not unmatched_bank:
        lines.append("  ✅ RECONCILIATION COMPLETE — All transactions matched")
    elif not unmatched_bank:
        lines.append(f"  ⏳ RECONCILIATION PENDING — {len(unmatched_books)} outstanding items in books (timing differences)")
    else:
        lines.append(f"  ❌ ACTION REQUIRED — {len(unmatched_bank)} bank transactions not yet posted")
    lines.append("=" * 70)

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Bank reconciliation matcher")
    parser.add_argument("--books", required=True, help="Books/accounting system CSV")
    parser.add_argument("--bank", required=True, help="Bank statement CSV")
    parser.add_argument("--tolerance", type=float, default=0.01, help="Amount match tolerance")
    parser.add_argument("--window", type=int, default=5, help="Date match window (days)")
    parser.add_argument("--output", help="Save report to file", default=None)
    # Column name overrides
    parser.add_argument("--books-date", default="date")
    parser.add_argument("--books-desc", default="description")
    parser.add_argument("--books-amount", default="amount")
    parser.add_argument("--books-ref", default="reference")
    parser.add_argument("--bank-date", default="date")
    parser.add_argument("--bank-desc", default="description")
    parser.add_argument("--bank-amount", default="amount")
    args = parser.parse_args()

    print(f"Loading books from: {args.books}")
    books = load_entries(args.books, args.books_date, args.books_desc,
                         args.books_amount, args.books_ref)
    print(f"  {len(books)} entries loaded")

    print(f"Loading bank statement from: {args.bank}")
    bank = load_entries(args.bank, args.bank_date, args.bank_desc, args.bank_amount)
    print(f"  {len(bank)} entries loaded")

    print("Matching transactions...")
    matched, unmatched_books, unmatched_bank = match_entries(
        books, bank, tolerance=args.tolerance, date_window_days=args.window
    )

    report = generate_reconciliation_report(
        books, bank, matched, unmatched_books, unmatched_bank,
        args.books, args.bank
    )
    print("\n" + report)

    if args.output:
        with open(args.output, "w") as f:
            f.write(report)
        print(f"\nReport saved to: {args.output}")

    sys.exit(0 if not unmatched_bank else 1)


if __name__ == "__main__":
    main()
