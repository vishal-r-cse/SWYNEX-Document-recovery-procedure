
import hashlib
import json
import shutil
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SOURCE_FILE = BASE_DIR / "data" / "baseline" / "task3-cost-worksheet.csv"
BACKUP_DIR = BASE_DIR / "data" / "backup"


def calculate_checksum(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def create_backup():
    if not SOURCE_FILE.exists():
        raise FileNotFoundError("Source worksheet not found.")

    BACKUP_DIR.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = BACKUP_DIR / f"cost-worksheet-backup-{timestamp}.csv"

    shutil.copy2(SOURCE_FILE, backup_file)

    original_hash = calculate_checksum(SOURCE_FILE)
    backup_hash = calculate_checksum(backup_file)

    if original_hash != backup_hash:
        raise RuntimeError("Backup integrity verification failed.")

    manifest = {
        "backup_file": backup_file.name,
        "source_file": str(SOURCE_FILE.relative_to(BASE_DIR)),
        "created_at": datetime.now().isoformat(),
        "sha256": backup_hash,
        "integrity": "VERIFIED"
    }

    manifest_file = BACKUP_DIR / f"manifest-{timestamp}.json"

    with open(manifest_file, "w", encoding="utf-8") as file:
        json.dump(manifest, file, indent=4)

    print("BACKUP COMPLETED SUCCESSFULLY")
    print("--------------------------------")
    print(f"Source: {SOURCE_FILE.name}")
    print(f"Backup: {backup_file.name}")
    print(f"SHA-256: {backup_hash}")
    print("Integrity: VERIFIED")


if __name__ == "__main__":
    create_backup()
