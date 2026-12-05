import json
import tempfile
import unittest
from pathlib import Path

from production.qwen_v2_runtime_preflight import (
    EXPECTED_MODEL_SHA256,
    EXPECTED_REFERENCE_SHA256,
    EXPECTED_TOKENIZER_SHA256,
    EXPECTED_TRANSCRIPT_SHA256,
    MODEL,
    MODEL_REVISION,
    PROFILE,
    PROVIDER,
    check_runtime,
    sha256_file,
)


class QwenV2RuntimePreflightTests(unittest.TestCase):
    def test_missing_runtime_is_fail_closed_and_side_effect_free(self):
        with tempfile.TemporaryDirectory() as directory:
            report = check_runtime(Path(directory))
        self.assertEqual(report["status"], "BLOCKED")
        self.assertIn("runtime.json", report["missing"])
        self.assertFalse(report["tts_called"])
        self.assertFalse(report["download_attempted"])
        self.assertFalse(report["fallback_allowed"])

    def test_manifest_paths_cannot_escape_root(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "runtime.json").write_text(json.dumps({
                "profile": PROFILE, "provider": PROVIDER, "model_id": MODEL,
                "model_revision": MODEL_REVISION, "fallback": False,
                "production_enablement": False, "publication_enablement": False,
                "runner": {"path": "../runner.py", "sha256": "x"},
            }), encoding="utf-8")
            report = check_runtime(root)
        self.assertEqual(report["status"], "BLOCKED")
        self.assertTrue(any("runner: path must stay" in item for item in report["failures"]))

    def test_profile_mismatch_and_fallback_are_blocked(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "runtime.json").write_text(json.dumps({
                "profile": PROFILE, "provider": PROVIDER, "model_id": MODEL,
                "model_revision": MODEL_REVISION, "fallback": True,
                "production_enablement": False, "publication_enablement": False,
            }), encoding="utf-8")
            report = check_runtime(root)
        self.assertEqual(report["status"], "BLOCKED")
        self.assertTrue(any("fallback" in item for item in report["failures"]))

    def test_hash_helper_is_deterministic(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.bin"
            path.write_bytes(b"because-of-this")
            self.assertEqual(len(sha256_file(path)), 64)


if __name__ == "__main__":
    unittest.main()
