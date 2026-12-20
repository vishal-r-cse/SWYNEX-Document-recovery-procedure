
import hashlib
import json
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
BACKUP_DIR = BASE_DIR / "data" / "backup"
BASELINE_DIR = BASE_DIR / "data" / "baseline"
RECOVERED_DIR = BASE_DIR / "data" / "recovered"

BASELINE = BASELINE_DIR / "task3-cost-worksheet.csv"


def checksum(path):
    sha = hashlib.sha256()
    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha.update(chunk)
    return sha.hexdigest()


results = []


def record(test_id, test_case, expected, observed, passed, evidence):
    results.append({
        "test_id": test_id,
        "test_case": test_case,
        "expected": expected,
        "observed": observed,
        "pass_fail": "PASS" if passed else "FAIL",
        "evidence": evidence
    })


# T01: Normal backup and recovery
try:
    manifests = sorted(BACKUP_DIR.glob("manifest-*.json"))
    manifest = json.loads(manifests[-1].read_text(encoding="utf-8"))
    backup = BACKUP_DIR / manifest["backup_file"]

    valid = checksum(backup) == manifest["sha256"]

    shutil.copy2(backup, RECOVERED_DIR / "validation-normal.csv")
    recovered = RECOVERED_DIR / "validation-normal.csv"

    passed = valid and checksum(recovered) == manifest["sha256"]

    record(
        "T01",
        "Normal backup and recovery",
        "Backup and recovered file checksums match",
        "Checksums match" if passed else "Checksum mismatch",
        passed,
        "Normal recovery checksum verified"
    )
except Exception as error:
    record("T01", "Normal backup and recovery",
           "Successful recovery", str(error), False, "Exception")


# T02: Missing baseline file
try:
    if not BASELINE.exists():
        recovered = RECOVERED_DIR / "recovered-cost-worksheet.csv"
        shutil.copy2(recovered, BASELINE)

    passed = BASELINE.exists() and BASELINE.stat().st_size > 0

    record(
        "T02",
        "Missing baseline file",
        "Baseline restored from recovered file",
        "Baseline restored" if passed else "Baseline unavailable",
        passed,
        "Baseline existence and size checked"
    )
except Exception as error:
    record("T02", "Missing baseline file",
           "Baseline restored", str(error), False, "Exception")


# T03: Corrupted backup detection
try:
    manifests = sorted(BACKUP_DIR.glob("manifest-*.json"))
    manifest = json.loads(manifests[-1].read_text(encoding="utf-8"))
    backup = BACKUP_DIR / manifest["backup_file"]

    original_bytes = backup.read_bytes()

    try:
        backup.write_bytes(original_bytes + b"\nCORRUPTED_TEST_DATA")

        detected = checksum(backup) != manifest["sha256"]

        record(
            "T03",
            "Corrupted backup file",
            "Corrupted backup rejected by checksum",
            "Corruption detected" if detected else "Corruption not detected",
            detected,
            "SHA-256 mismatch detected"
        )
    finally:
        backup.write_bytes(original_bytes)

except Exception as error:
    record("T03", "Corrupted backup file",
           "Corruption detected", str(error), False, "Exception")


# Save validation results
import csv

output = BASE_DIR / "validation" / "validation-results.csv"

with open(output, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("\nTASK 4 RECOVERY VALIDATION")
print("--------------------------")

for result in results:
    print(
        result["test_id"],
        "|",
        result["test_case"],
        "|",
        result["pass_fail"]
    )

print("--------------------------")
print(f"Total tests: {len(results)}")
print(f"Passed: {sum(r['pass_fail'] == 'PASS' for r in results)}")
print(f"Failed: {sum(r['pass_fail'] == 'FAIL' for r in results)}")
print(f"Results saved: {output}")
