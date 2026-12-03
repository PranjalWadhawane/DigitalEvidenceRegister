from custody import record_custody, generate_custody_report

from evidence_manager import (
    register_case,
    register_evidence,
    search_case,
    search_evidence,
    check_evidence_integrity
)

print("===================================")
print("       DIGITAL EVIDENCE REGISTER")
print("===================================")

print("\n1. Register Case")
print("2. Register Evidence")
print("3. Record Custody Transfer")
print("4. Search Case")
print("5. Search Evidence")
print("6. Verify Evidence Integrity")
print("7. Generate Custody Report")

choice = input("\nEnter your choice: ")

if choice == "1":
    case_id = input("Enter Case ID: ")
    submitted_by = input("Submitted by: ")
    description = input("Case description: ")
    register_case(case_id, submitted_by, description)

elif choice == "2":
    evidence_id = input("Enter Evidence ID: ")
    case_id = input("Enter Case ID: ")
    file_path = input("Enter Evidence File Path: ").strip()
    register_evidence(evidence_id, case_id, file_path)

elif choice == "3":
    evidence_id = input("Enter Evidence ID: ")
    given_by = input("Given by: ")
    received_by = input("Received by: ")
    purpose = input("Purpose of transfer: ")
    record_custody(evidence_id, given_by, received_by, purpose)

elif choice == "4":
    case_id = input("Enter Case ID: ")
    search_case(case_id)

elif choice == "5":
    evidence_id = input("Enter Evidence ID: ")
    search_evidence(evidence_id)

elif choice == "6":
    evidence_id = input("Enter Evidence ID: ")
    file_path = input("Enter Evidence File Path: ").strip()
    check_evidence_integrity(evidence_id, file_path)

elif choice == "7":
    evidence_id = input("Enter Evidence ID: ")
    generate_custody_report(evidence_id)

else:
    print("Invalid choice!")
