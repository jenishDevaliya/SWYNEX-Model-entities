import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "data" / "original" / "practice-data.csv"
OUTPUT = ROOT / "evidence" / "validation-results.csv"
REQUIRED = ["sku", "name", "quantity", "warehouse", "role"]
ALLOWED_ROLES = {"owner", "agent", "requester"}


def validate_row(row):
    errors = []
    if not row:
        return ["record is empty"]
    for field in REQUIRED:
        if field not in row or row[field] is None or str(row[field]).strip() == "":
            errors.append(f"{field} is required")
    if errors:
        return errors
    try:
        quantity = int(row["quantity"])
    except (TypeError, ValueError):
        errors.append("quantity must be a whole number")
    else:
        if quantity < 0:
            errors.append("quantity must be greater than or equal to 0")
    if row["role"] not in ALLOWED_ROLES:
        errors.append("role must be owner, agent, or requester")
    return errors


with INPUT.open(newline="", encoding="utf-8") as source:
    reader = csv.DictReader(source)
    rows = list(reader)
    header_ok = reader.fieldnames == REQUIRED

normal_pass = header_ok and len(rows) == 24 and all(not validate_row(r) for r in rows)
missing_pass = bool(validate_row({"sku": "SKU-MISSING", "name": "Sample", "warehouse": "WH-A", "role": "owner"}))
negative_pass = bool(validate_row({"sku": "SKU-NEG", "name": "Sample", "quantity": "-1", "warehouse": "WH-A", "role": "owner"}))

results = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "expected": "24 supplied rows accepted; all required fields valid",
        "observed": f"{len(rows)} rows read; header valid={header_ok}; invalid rows={sum(bool(validate_row(r)) for r in rows)}",
        "pass_fail": "PASS" if normal_pass else "FAIL",
        "evidence": "validation-run.txt: T01",
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "expected": "A record missing quantity is rejected",
        "observed": "Rejected: quantity is required" if missing_pass else "Not rejected",
        "pass_fail": "PASS" if missing_pass else "FAIL",
        "evidence": "validation-run.txt: T02",
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "expected": "Negative quantity is rejected",
        "observed": "Rejected: quantity must be greater than or equal to 0" if negative_pass else "Not rejected",
        "pass_fail": "PASS" if negative_pass else "FAIL",
        "evidence": "validation-run.txt: T03",
    },
]
with OUTPUT.open("w", newline="", encoding="utf-8") as target:
    writer = csv.DictWriter(target, fieldnames=list(results[0].keys()))
    writer.writeheader()
    writer.writerows(results)

log = [
    "SWYNEX Task 1 validation harness",
    f"Input: {INPUT.relative_to(ROOT)}",
    f"Rows read: {len(rows)}",
    f"Headers: {', '.join(REQUIRED)}",
]
for result in results:
    log.append(f'{result["test_id"]}: {result["pass_fail"]} | expected={result["expected"]} | observed={result["observed"]}')
log.append("Note: These are input-rule harness results, not Django ORM/database execution.")
(ROOT / "evidence" / "validation-run.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
print("\n".join(log))
