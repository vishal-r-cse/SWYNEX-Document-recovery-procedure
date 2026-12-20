
import hashlib
import json
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
BACKUP_DIR = BASE_DIR / "data" / "backup"
BASELINE_FILE = BASE_DIR / "data" / "baseline" / "task3-cost-worksheet.csv"


def calculate_checksum(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def rollback():
    manifests = sorted(BACKUP_DIR.glob("manifest-*.json"))

    if not manifests:
        raise FileNotFoundError("No backup manifest found.")

    manifest_file = manifests[-1]

    with open(manifest_file, "r", encoding="utf-8") as file:
        manifest = json.load(file)

    backup_file = BACKUP_DIR / manifest["backup_file"]

    if not backup_file.exists():
        raise FileNotFoundError("Backup file is missing.")

    actual_hash = calculate_checksum(backup_file)

    if actual_hash != manifest["sha256"]:
        raise RuntimeError("Backup checksum mismatch. Rollback cancelled.")

    BASELINE_FILE.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(backup_file, BASELINE_FILE)

    restored_hash = calculate_checksum(BASELINE_FILE)

    if restored_hash != manifest["sha256"]:
        raise RuntimeError("Rollback verification failed.")

    print("ROLLBACK COMPLETED SUCCESSFULLY")
    print("--------------------------------")
    print(f"Restored file: {BASELINE_FILE.name}")
    print(f"Backup used: {backup_file.name}")
    print(f"SHA-256: {restored_hash}")
    print("Integrity: VERIFIED")


if __name__ == "__main__":
    rollback()
