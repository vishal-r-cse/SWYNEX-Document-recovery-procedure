
import hashlib
import json
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
BACKUP_DIR = BASE_DIR / "data" / "backup"
RECOVERED_DIR = BASE_DIR / "data" / "recovered"


def calculate_checksum(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def recover():
    manifests = sorted(BACKUP_DIR.glob("manifest-*.json"))

    if not manifests:
        raise FileNotFoundError("No backup manifest available.")

    with open(manifests[-1], "r", encoding="utf-8") as file:
        manifest = json.load(file)

    backup_file = BACKUP_DIR / manifest["backup_file"]

    if not backup_file.exists():
        raise FileNotFoundError("Backup file not found.")

    if calculate_checksum(backup_file) != manifest["sha256"]:
        raise RuntimeError("Backup integrity check failed.")

    RECOVERED_DIR.mkdir(parents=True, exist_ok=True)

    recovered_file = RECOVERED_DIR / "recovered-cost-worksheet.csv"

    shutil.copy2(backup_file, recovered_file)

    recovered_hash = calculate_checksum(recovered_file)

    if recovered_hash != manifest["sha256"]:
        raise RuntimeError("Recovered file verification failed.")

    print("RECOVERY COMPLETED SUCCESSFULLY")
    print("--------------------------------")
    print(f"Recovered file: {recovered_file.name}")
    print(f"Backup used: {backup_file.name}")
    print(f"SHA-256: {recovered_hash}")
    print("Integrity: VERIFIED")


if __name__ == "__main__":
    recover()
