#!/usr/bin/env python3
"""
validate_transactions.py — Open Claw Research Accounting Skill
Validates a CSV of transactions against classification rules.

Usage:
    python validate_transactions.py transactions.csv [--report output.txt]

CSV Expected Columns:
    date, reference, description, account_code, debit, credit, vat_code, notes

Exit codes:
    0 = no errors
    1 = warnings only
    2 = errors found
"""

import csv
import sys
import argparse
from datetime import datetime
from dataclasses import dataclass, field
from typing import List, Optional


# ─────────────────────────────────────────────────────────────────────────────
# VALID ACCOUNT CODES (from chart-of-accounts.md)
# ─────────────────────────────────────────────────────────────────────────────

ASSET_ACCOUNTS = set(range(0, 2000))
LIABILITY_ACCOUNTS = set(range(2000, 3000))
EQUITY_ACCOUNTS = set(range(3000, 4000))
INCOME_ACCOUNTS = set(range(4000, 5000))
COS_ACCOUNTS = set(range(5000, 6000))
OVERHEAD_ACCOUNTS = set(range(6000, 8000))
OTHER_ACCOUNTS = set(range(8000, 9000))
CONTROL_ACCOUNTS = set(range(9000, 10000))

VALID_ACCOUNT_RANGES = {
    "Fixed Assets": (0, 999),
    "Current Assets": (1000, 1999),
    "Liabilities": (2000, 2999),
    "Equity": (3000, 3999),
    "Income": (4000, 4999),
    "Cost of Sales": (5000, 5999),
    "Overhead": (6000, 7999),
    "Other": (8000, 8999),
    "Control": (9000, 9999),
}

VALID_CODES = set()
for lo, hi in VALID_ACCOUNT_RANGES.values():
    VALID_CODES.update(range(lo, hi + 1))

# Specific known codes from the chart of accounts
KNOWN_CODES = {
    # Fixed Assets
    10, 20, 30, 40, 50, 60, 110, 130, 140, 150, 160, 200, 210, 220, 230, 290,
    # Current Assets
    1000, 1005, 1010, 1015, 1020, 1030, 1100, 1105, 1110, 1120, 1130,
    1200, 1210, 1300, 1310, 1320, 1400, 1500, 1900,
    # Liabilities
    2000, 2010, 2020, 2030, 2100, 2105, 2200, 2205, 2210, 2300,
    2310, 2320, 2330, 2340, 2350, 2400, 2500, 2510, 2600, 2700, 2800, 2900,
    2950, 2960, 2970, 2980, 2990,
    # Equity
    3000, 3010, 3020, 3100, 3110, 3200, 3210, 3300, 3400, 3500,
    # Income
    4000, 4010, 4020, 4030, 4040, 4100, 4110, 4200, 4210, 4300, 4400, 4500, 4900,
    # COS
    5000, 5010, 5020, 5030, 5040, 5050, 5100, 5110, 5200, 5900,
    # Overhead
    6000, 6010, 6020, 6030, 6040, 6050, 6060, 6070, 6080,
    6100, 6110, 6120, 6130, 6140, 6150, 6160, 6170,
    6200, 6210, 6220, 6230, 6240, 6250, 6260,
    6300, 6310, 6320, 6330, 6340, 6350, 6360,
    6400, 6410, 6420, 6430, 6440, 6450,
    6500, 6510, 6520, 6530, 6540, 6550, 6560, 6570,
    6600, 6610, 6620, 6630, 6640, 6650, 6660, 6670,
    6700, 6710, 6720, 6730, 6740, 6750, 6760,
    7000, 7010, 7020, 7030, 7040, 7100, 7110,
    7200, 7210, 7220, 7230,
    7300, 7310, 7320, 7330, 7340, 7350,
    # Other
    8000, 8010, 8100, 8200, 8300,
    # Control
    9000, 9010, 9100, 9200, 9999,
}

VALID_VAT_CODES = {"S", "R", "Z", "E", "O", "PU", "BK", "RC", "PVA", ""}

# Blocked input VAT accounts — should never have vat_code "S" on debit side
BLOCKED_INPUT_VAT_ACCOUNTS = {6650, 6660}  # client entertainment, staff entertainment

# Suspense accounts — should clear quickly
SUSPENSE_ACCOUNTS = {9000, 9999}


# ─────────────────────────────────────────────────────────────────────────────
# DATA STRUCTURES
# ─────────────────────────────────────────────────────────────────────────────

@dataclass
class Transaction:
    line: int
    date: str
    reference: str
    description: str
    account_code: str
    debit: float
    credit: float
    vat_code: str
    notes: str


@dataclass
class ValidationResult:
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    info: List[str] = field(default_factory=list)

    @property
    def has_errors(self):
        return len(self.errors) > 0

    @property
    def has_warnings(self):
        return len(self.warnings) > 0


# ─────────────────────────────────────────────────────────────────────────────
# VALIDATORS
# ─────────────────────────────────────────────────────────────────────────────

def validate_date(tx: Transaction, result: ValidationResult):
    """Date must be parseable and not in the future by more than 7 days."""
    if not tx.date:
        result.errors.append(f"Line {tx.line}: Missing date on transaction '{tx.reference}'")
        return
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            parsed = datetime.strptime(tx.date, fmt)
            today = datetime.today()
            if parsed > today.replace(hour=23, minute=59):
                result.warnings.append(
                    f"Line {tx.line}: Future date {tx.date} on '{tx.reference}' — is this correct?"
                )
            if parsed.year < 2000:
                result.warnings.append(
                    f"Line {tx.line}: Date {tx.date} is before 2000 — possible year error?"
                )
            return
        except ValueError:
            continue
    result.errors.append(f"Line {tx.line}: Cannot parse date '{tx.date}' on '{tx.reference}'")


def validate_reference(tx: Transaction, result: ValidationResult):
    """Reference should follow naming convention."""
    valid_prefixes = ("SI-", "PI-", "JNL-", "BR-", "BP-", "CN-", "PAY-", "DEP-", "ACR-", "PRE-")
    if not tx.reference:
        result.warnings.append(f"Line {tx.line}: Missing reference on transaction dated {tx.date}")
        return
    if not any(tx.reference.upper().startswith(p) for p in valid_prefixes):
        result.info.append(
            f"Line {tx.line}: Reference '{tx.reference}' does not follow naming convention "
            f"(expected prefix like SI-, PI-, JNL-, etc.)"
        )


def validate_account_code(tx: Transaction, result: ValidationResult):
    """Account code must be a valid integer in a recognised range."""
    if not tx.account_code:
        result.errors.append(f"Line {tx.line}: Missing account code on '{tx.reference}'")
        return
    try:
        code = int(tx.account_code)
    except ValueError:
        result.errors.append(
            f"Line {tx.line}: Account code '{tx.account_code}' on '{tx.reference}' is not a number"
        )
        return

    if code not in VALID_CODES:
        result.errors.append(
            f"Line {tx.line}: Account code {code} on '{tx.reference}' is out of valid range. "
            f"Check chart of accounts."
        )
        return

    if code not in KNOWN_CODES:
        result.warnings.append(
            f"Line {tx.line}: Account code {code} on '{tx.reference}' is in a valid range "
            f"but is not a standard code in the chart of accounts — is this correct?"
        )


def validate_amounts(tx: Transaction, result: ValidationResult):
    """Debit and credit cannot both be non-zero. One of them must be zero."""
    if tx.debit < 0:
        result.errors.append(
            f"Line {tx.line}: Negative debit {tx.debit} on '{tx.reference}' — "
            f"use credit column for credit entries"
        )
    if tx.credit < 0:
        result.errors.append(
            f"Line {tx.line}: Negative credit {tx.credit} on '{tx.reference}' — "
            f"use debit column for debit entries"
        )
    if tx.debit > 0 and tx.credit > 0:
        result.errors.append(
            f"Line {tx.line}: Both debit ({tx.debit}) and credit ({tx.credit}) are non-zero "
            f"on '{tx.reference}' — a transaction line has one side only"
        )
    if tx.debit == 0 and tx.credit == 0:
        result.warnings.append(
            f"Line {tx.line}: Both debit and credit are zero on '{tx.reference}' — "
            f"is this a null entry?"
        )
    amount = tx.debit or tx.credit
    if amount > 1_000_000:
        result.warnings.append(
            f"Line {tx.line}: Very large amount £{amount:,.2f} on '{tx.reference}' — "
            f"please verify"
        )


def validate_vat_code(tx: Transaction, result: ValidationResult):
    """VAT code must be in the valid set."""
    if tx.vat_code.upper() not in {v.upper() for v in VALID_VAT_CODES}:
        result.errors.append(
            f"Line {tx.line}: Invalid VAT code '{tx.vat_code}' on '{tx.reference}'. "
            f"Valid codes: {', '.join(VALID_VAT_CODES) or '(blank)'}"
        )


def validate_classification_rules(tx: Transaction, result: ValidationResult):
    """Apply bookkeeping classification rules."""
    try:
        code = int(tx.account_code)
    except (ValueError, TypeError):
        return

    # VAT control accounts should never be used directly for normal transactions
    if code in (2200,) and (tx.debit or tx.credit):
        result.warnings.append(
            f"Line {tx.line}: Posting directly to 2200 VAT Control on '{tx.reference}'. "
            f"Usually you should post to 2205 Output or 1300 Input, not the control account directly."
        )

    # Entertainment with VAT code S — should be BK (blocked)
    if code in BLOCKED_INPUT_VAT_ACCOUNTS and tx.vat_code.upper() == "S" and tx.debit > 0:
        result.warnings.append(
            f"Line {tx.line}: Account {code} (entertainment) has VAT code 'S' (standard-rated) "
            f"on '{tx.reference}'. Input VAT on client/staff entertainment is BLOCKED — "
            f"use VAT code 'BK' and do NOT post to 1300."
        )

    # Suspense accounts — flag for review
    if code in SUSPENSE_ACCOUNTS:
        result.warnings.append(
            f"Line {tx.line}: Posting to suspense account {code} on '{tx.reference}'. "
            f"Suspense must be cleared within 7 days — investigate and reclassify."
        )

    # VAT on income accounts — should be S/R/Z/E
    if 4000 <= code <= 4999 and tx.credit > 0 and not tx.vat_code:
        result.info.append(
            f"Line {tx.line}: Income account {code} on '{tx.reference}' has no VAT code. "
            f"Ensure this is intentional (e.g., exempt income or outside scope)."
        )

    # Capital accounts expensed below threshold
    if 6000 <= code <= 7999 and (tx.debit or tx.credit) > 500:
        result.info.append(
            f"Line {tx.line}: Expense amount £{tx.debit or tx.credit:,.2f} on account {code}. "
            f"If this is a fixed asset costing >£500 with useful life >1 year, "
            f"it should be capitalised to a 0000-series account."
        )

    # Payroll — check against expected payroll accounts
    if code in (6100, 6110, 6120) and tx.vat_code.upper() not in ("O", ""):
        result.warnings.append(
            f"Line {tx.line}: Payroll account {code} on '{tx.reference}' has VAT code "
            f"'{tx.vat_code}'. Payroll is outside scope of VAT — use code 'O' or leave blank."
        )


# ─────────────────────────────────────────────────────────────────────────────
# TRIAL BALANCE CHECK
# ─────────────────────────────────────────────────────────────────────────────

def check_trial_balance(transactions: List[Transaction]) -> ValidationResult:
    """Check that total debits equal total credits across all transactions."""
    result = ValidationResult()
    total_debit = sum(tx.debit for tx in transactions)
    total_credit = sum(tx.credit for tx in transactions)
    difference = round(total_debit - total_credit, 2)

    if abs(difference) < 0.01:
        result.info.append(
            f"✓ Trial balance: Debits (£{total_debit:,.2f}) = Credits (£{total_credit:,.2f})"
        )
    else:
        result.errors.append(
            f"✗ TRIAL BALANCE FAILS: Total debits £{total_debit:,.2f} ≠ "
            f"Total credits £{total_credit:,.2f}. Difference: £{difference:,.2f}. "
            f"This means entries are not in balance — double-check for single-sided postings."
        )
    return result


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────

def parse_amount(value: str) -> float:
    """Parse a monetary amount string to float."""
    if not value or value.strip() in ("", "-", "n/a", "N/A"):
        return 0.0
    cleaned = value.replace("£", "").replace(",", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def load_transactions(filepath: str) -> List[Transaction]:
    """Load transactions from CSV file."""
    transactions = []
    with open(filepath, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=2):  # line 1 = header
            tx = Transaction(
                line=i,
                date=row.get("date", "").strip(),
                reference=row.get("reference", "").strip(),
                description=row.get("description", "").strip(),
                account_code=row.get("account_code", "").strip(),
                debit=parse_amount(row.get("debit", "")),
                credit=parse_amount(row.get("credit", "")),
                vat_code=row.get("vat_code", "").strip(),
                notes=row.get("notes", "").strip(),
            )
            transactions.append(tx)
    return transactions


def validate_all(transactions: List[Transaction]) -> ValidationResult:
    """Run all validators over all transactions."""
    combined = ValidationResult()

    for tx in transactions:
        r = ValidationResult()
        validate_date(tx, r)
        validate_reference(tx, r)
        validate_account_code(tx, r)
        validate_amounts(tx, r)
        validate_vat_code(tx, r)
        validate_classification_rules(tx, r)
        combined.errors.extend(r.errors)
        combined.warnings.extend(r.warnings)
        combined.info.extend(r.info)

    tb = check_trial_balance(transactions)
    combined.errors.extend(tb.errors)
    combined.info.extend(tb.info)

    return combined


def print_report(result: ValidationResult, filepath: str, count: int):
    lines = [
        "=" * 70,
        f"TRANSACTION VALIDATION REPORT",
        f"File: {filepath}",
        f"Transactions checked: {count}",
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "=" * 70,
    ]

    if result.errors:
        lines.append(f"\n❌ ERRORS ({len(result.errors)}) — Must fix:")
        for e in result.errors:
            lines.append(f"   • {e}")

    if result.warnings:
        lines.append(f"\n⚠️  WARNINGS ({len(result.warnings)}) — Should review:")
        for w in result.warnings:
            lines.append(f"   • {w}")

    if result.info:
        lines.append(f"\nℹ️  INFO ({len(result.info)}):")
        for i in result.info:
            lines.append(f"   • {i}")

    if not result.has_errors and not result.has_warnings:
        lines.append("\n✅ All validations passed!")

    lines.append("\n" + "=" * 70)
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Validate accounting transactions CSV")
    parser.add_argument("filepath", help="Path to transactions CSV file")
    parser.add_argument("--report", help="Save report to this file", default=None)
    args = parser.parse_args()

    try:
        transactions = load_transactions(args.filepath)
    except FileNotFoundError:
        print(f"Error: File not found: {args.filepath}")
        sys.exit(2)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(2)

    if not transactions:
        print("No transactions found in file.")
        sys.exit(0)

    result = validate_all(transactions)
    report = print_report(result, args.filepath, len(transactions))
    print(report)

    if args.report:
        with open(args.report, "w") as f:
            f.write(report)
        print(f"\nReport saved to: {args.report}")

    if result.has_errors:
        sys.exit(2)
    elif result.has_warnings:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()
