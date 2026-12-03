import hashlib
from pathlib import Path


def calculate_sha256(file_path):
    try:
        sha256_hash = hashlib.sha256()

        with open(file_path, "rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256_hash.update(chunk)

        return sha256_hash.hexdigest()

    except FileNotFoundError:
        print("Error: Evidence file not found.")

    except PermissionError:
        print("Error: Permission denied.")

    return None


def verify_integrity(file_path, original_hash):
    current_hash = calculate_sha256(file_path)

    if current_hash is None:
        return False

    if current_hash == original_hash:
        print("Evidence integrity verified.")
        return True

    print("WARNING: Evidence file has been changed!")
    return False


if __name__ == "__main__":
    file_path = "sample_evidence/sample1.txt"

    result = calculate_sha256(file_path)

    if result:
        print("File:", file_path)
        print("SHA-256 Hash:", result)
if __name__ == "__main__":
    file_path = "sample_evidence/sample1.txt"

    original_hash = "7196759772d724e0aadf966f9ec75ba2b6054123618ffe5012b985e35f3ba649"

    verify_integrity(file_path, original_hash)