import json
from pathlib import Path
from datetime import datetime


def record_custody(evidence_id, given_by, received_by, purpose):

    # Check whether evidence exists
    evidence_file = Path("data/evidence.json")

    try:
        with open(evidence_file, "r") as file:
            evidence = json.load(file)

    except FileNotFoundError:
        print("Error: Evidence register not found.")
        return

    except json.JSONDecodeError:
        print("Error: Evidence register is invalid.")
        return

    evidence_exists = False

    for item in evidence:
        if item["evidence_id"] == evidence_id:
            evidence_exists = True
            break

    if not evidence_exists:
        print("Error: Evidence ID does not exist!")
        return

    # Read existing custody records
    file_path = Path("data/custody.json")

    try:
        with open(file_path, "r") as file:
            records = json.load(file)

    except FileNotFoundError:
        records = []

    except json.JSONDecodeError:
        print("Error: Custody records file is invalid.")
        return

    # Create a new custody event
    event = {
        "evidence_id": evidence_id,
        "given_by": given_by,
        "received_by": received_by,
        "timestamp": datetime.now().isoformat(),
        "purpose": purpose
    }

    records.append(event)

    try:
        with open(file_path, "w") as file:
            json.dump(records, file, indent=4)

    except PermissionError:
        print("Error: Permission denied while saving custody records.")
        return

    print("Custody event recorded successfully!")


def generate_custody_report(evidence_id):

    file_path = Path("data/custody.json")

    try:
        with open(file_path, "r") as file:
            records = json.load(file)

    except FileNotFoundError:
        print("Error: Custody records not found.")
        return

    except json.JSONDecodeError:
        print("Error: Custody records file is invalid.")
        return

    report = []

    for event in records:
        if event["evidence_id"] == evidence_id:
            report.append(event)

    if not report:
        print("No custody records found for this evidence.")
        return

    report_text = "\n========== CUSTODY REPORT ==========\n"

    for event in report:
        report_text += f"""
Evidence ID: {event['evidence_id']}
Given by: {event['given_by']}
Received by: {event['received_by']}
Timestamp: {event['timestamp']}
Purpose: {event['purpose']}
"""

    report_text += "\n===================================="

    print(report_text)

    reports_folder = Path("reports")
    reports_folder.mkdir(exist_ok=True)

    report_file = reports_folder / f"{evidence_id}_custody_report.txt"

    try:
        with open(report_file, "w") as file:
            file.write(report_text)

    except PermissionError:
        print("Error: Permission denied while saving report.")
        return

    print("\nCustody report saved successfully!")
    print("Report location:", report_file)