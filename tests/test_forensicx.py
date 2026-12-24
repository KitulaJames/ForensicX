
import unittest
import tempfile
import json
import os
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src" / "forensicx")
)

from hashing import calculate_hashes
from identifier import identify_file
from metadata import extract_metadata
from integrity import verify_integrity
from carver import carve_files
from reporter import generate_report


class TestForensicX(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)

        self.folder = Path(self.temp.name)
        self.evidence = self.folder / "evidence.txt"
        self.evidence.write_bytes(b"abc")

        self.original_hash = (
            "ba7816bf8f01cfea414140de5dae2223"
            "b00361a396177a9cb410ff61f20015ad"
        )

    def test_md5(self):
        hashes = calculate_hashes(self.evidence)

        self.assertEqual(
            hashes["MD5"],
            "900150983cd24fb0d6963f7d28e17f72"
        )

    def test_sha256(self):
        hashes = calculate_hashes(self.evidence)

        self.assertEqual(
            hashes["SHA256"],
            self.original_hash
        )

    def test_file_identification(self):
        sample = self.folder / "fake.pdf"
        sample.write_bytes(b"\x89PNG\r\n\x1a\n")

        self.assertEqual(
            identify_file(sample),
            "PNG Image"
        )

    def test_metadata(self):
        metadata = extract_metadata(self.evidence)

        self.assertEqual(
            metadata["Size (Bytes)"], 3
        )

        self.assertEqual(
            metadata["File Name"], "evidence.txt"
        )

    def test_integrity_match(self):
        result = verify_integrity(
            self.evidence, self.original_hash
        )

        self.assertTrue(result["Verified"])

    def test_integrity_mismatch(self):
        self.evidence.write_bytes(b"modified")

        result = verify_integrity(
            self.evidence, self.original_hash
        )

        self.assertFalse(result["Verified"])

    def test_invalid_hash(self):
        with self.assertRaises(ValueError):
            verify_integrity(
                self.evidence, "invalid_hash"
            )

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            calculate_hashes(
                self.folder / "missing.txt"
            )

    def test_file_carving(self):
        image = self.folder / "disk.img"
        jpeg = b"\xff\xd8\xffTEST\xff\xd9"

        image.write_bytes(
            b"\x00" * 16 + jpeg
        )

        results = carve_files(
            image, self.folder / "recovered"
        )

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["Start Offset"], 16)

        recovered = Path(results[0]["File"])

        self.assertEqual(
            recovered.read_bytes(), jpeg
        )

    def test_report_generation(self):
        previous_dir = Path.cwd()

        try:
            os.chdir(self.folder)

            txt_path, json_path = generate_report(
                self.evidence, "Test Investigator"
            )

            self.assertTrue(Path(txt_path).exists())
            self.assertTrue(Path(json_path).exists())

            with open(json_path, encoding="utf-8") as file:
                report = json.load(file)

            self.assertEqual(
                report["Hashes"]["SHA256"],
                self.original_hash
            )

        finally:
            os.chdir(previous_dir)


if __name__ == "__main__":
    unittest.main()
