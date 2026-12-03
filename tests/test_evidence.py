
import unittest
import json
import tempfile
import os
from pathlib import Path

from hashing import calculate_sha256, verify_integrity
from evidence_manager import register_evidence
from custody import record_custody


class TestDigitalEvidenceRegister(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_dir = os.getcwd()
        os.chdir(self.temp_dir.name)

        Path("data").mkdir()
        Path("sample_evidence").mkdir()

        Path("data/evidence.json").write_text("[]")
        Path("data/custody.json").write_text("[]")

        Path("sample_evidence/sample.txt").write_text(
            "This is a sample evidence file."
        )

    def tearDown(self):
        os.chdir(self.original_dir)
        self.temp_dir.cleanup()

    def test_calculate_sha256(self):
        result = calculate_sha256("sample_evidence/sample.txt")
        self.assertIsNotNone(result)
        self.assertEqual(len(result), 64)

    def test_missing_file(self):
        result = calculate_sha256("missing.txt")
        self.assertIsNone(result)

    def test_register_evidence(self):
        register_evidence(
            "EVD100",
            "CASE001",
            "sample_evidence/sample.txt"
        )

        with open("data/evidence.json", "r") as file:
            evidence = json.load(file)

        self.assertEqual(len(evidence), 1)
        self.assertEqual(evidence[0]["evidence_id"], "EVD100")

    def test_duplicate_evidence_id(self):
        register_evidence(
            "EVD100",
            "CASE001",
            "sample_evidence/sample.txt"
        )

        register_evidence(
            "EVD100",
            "CASE001",
            "sample_evidence/sample.txt"
        )

        with open("data/evidence.json", "r") as file:
            evidence = json.load(file)

        self.assertEqual(len(evidence), 1)

    def test_invalid_custody_evidence_id(self):
        record_custody(
            "INVALID999",
            "Department",
            "Analyst",
            "Testing"
        )

        with open("data/custody.json", "r") as file:
            records = json.load(file)

        self.assertEqual(len(records), 0)

    def test_valid_custody_transfer(self):
        register_evidence(
            "EVD100",
            "CASE001",
            "sample_evidence/sample.txt"
        )

        record_custody(
            "EVD100",
            "Department",
            "Analyst",
            "Evidence examination"
        )

        with open("data/custody.json", "r") as file:
            records = json.load(file)

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["evidence_id"], "EVD100")

    def test_verify_unchanged_file(self):
        file_path = "sample_evidence/sample.txt"
        original_hash = calculate_sha256(file_path)

        result = verify_integrity(file_path, original_hash)

        self.assertTrue(result)

    def test_verify_changed_file(self):
        file_path = "sample_evidence/sample.txt"
        original_hash = calculate_sha256(file_path)

        Path(file_path).write_text("Modified evidence content.")

        result = verify_integrity(file_path, original_hash)

        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
