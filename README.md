# Digital Evidence Intake and Chain-of-Custody Register

## 1. Problem Statement

Digital forensic laboratories receive storage devices and digital files for investigation. Maintaining accurate evidence records and tracking custody transfers is important.

This project provides a Python-based Digital Evidence Register to record cases and evidence details, calculate SHA-256 hashes, track custody transfers, and generate custody reports.

This is an academic administrative prototype. It is not a forensic acquisition tool or a replacement for validated forensic procedures.

## 2. Features

- Register cases with a unique Case ID, received date/time, submitting person, and description.
- Register digital evidence with a unique Evidence ID.
- Store Case ID, original filename, file size, and SHA-256 hash.
- Calculate SHA-256 hash using Python's hashlib module.
- Record evidence custody transfers.
- Validate Evidence IDs before recording custody transfers.
- Search cases and evidence records.
- Verify evidence integrity by comparing SHA-256 hashes.
- Generate and save custody reports.
- Store records in JSON files.
- Handle missing files, duplicate IDs, and invalid records.
- Automated testing using Python unittest.

## 3. Technologies Used

- Python 3
- hashlib
- json
- pathlib
- datetime
- unittest

## 4. Project Structure

```text
DigitalEvidenceRegister/
│
├── main.py
├── evidence_manager.py
├── custody.py
├── hashing.py
├── README.md
├── AI_Verification_Log.md
│
├── data/
│   ├── cases.json
│   ├── evidence.json
│   └── custody.json
│
├── sample_evidence/
│   ├── sample1.txt
│   └── sample2.txt
│
├── reports/
│   └── EVD002_custody_report.txt
│
└── tests/
    └── test_evidence.py
```

### Description of Important Files

- **main.py:** Runs the application and displays the menu.
- **evidence_manager.py:** Handles case and evidence registration and searching.
- **hashing.py:** Calculates and verifies SHA-256 hashes.
- **custody.py:** Records custody transfers and generates custody reports.
- **data/:** Stores case, evidence, and custody records in JSON format.
- **sample_evidence/:** Contains sample files used for testing.
- **reports/:** Stores generated custody reports.
- **tests/:** Contains automated unit tests.
- **AI_Verification_Log.md:** Records verification of technical claims.

## 5. Requirements

- Python 3.x
- No external Python packages are required.

## 6. How to Run the Project

Open the terminal and navigate to the project folder:

```bash
cd ~/Desktop/DigitalEvidenceRegister
```

Run the application:

```bash
python main.py
```

## 7. Application Menu

The application provides seven options:

1. Register Case
2. Register Evidence
3. Record Custody Transfer
4. Search Case
5. Search Evidence
6. Verify Evidence Integrity
7. Generate Custody Report

Select an option and provide the requested information.

## 8. How to Run Automated Tests

Run the following command:

```bash
python -m unittest discover -s tests -v
```

The project contains eight automated test cases covering:

- SHA-256 calculation
- Duplicate Evidence ID
- Invalid custody Evidence ID
- Missing evidence file
- Evidence registration
- Valid custody transfer
- Changed file detection
- Unchanged file verification

## 9. Data Storage

The application uses JSON files:

- `cases.json` stores case information.
- `evidence.json` stores evidence details and recorded hashes.
- `custody.json` stores custody transfer events.

Generated custody reports are saved in the `reports` folder.

## 10. Limitations

- This is an academic administrative prototype.
- It does not perform forensic acquisition of storage devices.
- It does not provide user authentication or role-based access control.
- JSON records are not protected against unauthorized modification.
- SHA-256 verifies content consistency but cannot prove who handled evidence or establish legal admissibility.
- Real forensic laboratories require validated procedures, secure access controls, backups, and appropriate audit mechanisms.

## 11. Conclusion

The Digital Evidence Intake and Chain-of-Custody Register demonstrates how Python can be used to manage digital evidence records, calculate SHA-256 hashes, track custody transfers, and verify file integrity.f