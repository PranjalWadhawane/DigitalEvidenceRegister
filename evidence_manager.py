import json
from pathlib import Path
from datetime import datetime
from hashing import calculate_sha256, verify_integrity
import os
def register_case(case_id, submitted_by, description):

    file_path = Path("data/cases.json")

    try:
        with open(file_path, "r") as file:
            cases = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        cases = []

    for case in cases:
        if case["case_id"] == case_id:
            print("Error: Case ID already exists!")
            return

    new_case = {
        "case_id": case_id,
        "received_date_time": datetime.now().isoformat(),
        "submitted_by": submitted_by,
        "description": description
    }

    cases.append(new_case)

    with open(file_path, "w") as file:
        json.dump(cases, file, indent=4)

    print("Case registered successfully!")
def register_evidence(evidence_id, case_id, file_path):

    path = Path(file_path)

    if not path.exists():
        print("Error: Evidence file not found!")
        return

    if not path.is_file():
        print("Error: Path is not a file!")
        return

    evidence_file = Path("data/evidence.json")

    try:
        with open(evidence_file, "r") as file:
            evidence = json.load(file)
    except json.JSONDecodeError:
        print("Error: Evidence register is malformed!")
        return

    for item in evidence:
        if item["evidence_id"] == evidence_id:
            print("Error: Evidence ID already exists!")
            return

    file_hash = calculate_sha256(path)

    if file_hash is None:
        return

    new_evidence = {
        "evidence_id": evidence_id,
        "case_id": case_id,
        "original_filename": path.name,
        "file_size": os.path.getsize(path),
        "recorded_hash": file_hash
    }

    evidence.append(new_evidence)

    with open(evidence_file, "w") as file:
        json.dump(evidence, file, indent=4)

    print("Evidence registered successfully!")
def search_case(case_id):

    file_path = Path("data/cases.json")

    try:
        with open(file_path, "r") as file:
            cases = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        print("Error: Cannot read case register.")
        return

    for case in cases:
        if case["case_id"] == case_id:
            print("\nCase Found:")
            print(json.dumps(case, indent=4))
            return

    print("Case not found!")
def search_evidence(evidence_id):

    file_path = Path("data/evidence.json")

    try:
        with open(file_path, "r") as file:
            evidence = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        print("Error: Cannot read evidence register.")
        return

    for item in evidence:
        if item["evidence_id"] == evidence_id:
            print("\nEvidence Found:")
            print(json.dumps(item, indent=4))
            return

    print("Evidence not found!")
def check_evidence_integrity(evidence_id, file_path):

    file_path = Path(file_path)

    with open("data/evidence.json", "r") as file:
        evidence = json.load(file)

    for item in evidence:
        if item["evidence_id"] == evidence_id:

            original_hash = item["recorded_hash"]

            verify_integrity(file_path, original_hash)
            return

    print("Evidence not found!")