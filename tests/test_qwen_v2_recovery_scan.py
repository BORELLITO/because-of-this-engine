import json
import tempfile
import unittest
from pathlib import Path

from production.qwen_v2_recovery_scan import MODEL_NAME, scan


class QwenV2RecoveryScanTests(unittest.TestCase):
    def test_scanner_is_read_only_and_finds_candidates(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            model = root / f"models--Qwen--{MODEL_NAME}" / "snapshots" / "locked"
            model.mkdir(parents=True)
            (model / "model.safetensors").write_bytes(b"model")
            (model / "runner.py").write_text("raise SystemExit('must not run')", encoding="utf-8")
            before = (model / "model.safetensors").read_bytes()
            report = scan([root])
            after = (model / "model.safetensors").read_bytes()
        self.assertEqual(report["status"], "FOUND_CANDIDATES")
        self.assertTrue(any(item["kind"] == "model_weights" for item in report["candidates"]))
        self.assertTrue(any(item["kind"] == "runner" for item in report["candidates"]))
        self.assertEqual(before, after)
        self.assertFalse(report["network_used"])
        self.assertFalse(report["files_copied"])
        self.assertFalse(report["files_executed"])

    def test_missing_roots_return_not_found_without_network(self):
        with tempfile.TemporaryDirectory() as directory:
            report = scan([Path(directory) / "missing"])
        self.assertEqual(report["status"], "NOT_FOUND")
        self.assertEqual(report["candidates"], [])
        self.assertFalse(report["network_used"])


if __name__ == "__main__":
    unittest.main()
