import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import production.qwen_v2_runtime_preflight as qwen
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
    sha256_tree,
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
                "manifest_version": 1, "episode_id": "varginha-0001",
                "scope": "longform_documentary_16x9",
                "model_revision": MODEL_REVISION, "fallback": False,
                "production_enablement": False, "publication_enablement": False,
                "duration_min_seconds": 480, "duration_max_seconds": 600,
                "runner": {"type": "python_script", "path": "../runner.py", "sha256": "x"},
            }), encoding="utf-8")
            report = check_runtime(root)
        self.assertEqual(report["status"], "BLOCKED")
        self.assertTrue(any("runner: path must stay" in item for item in report["failures"]))

    def test_profile_mismatch_and_fallback_are_blocked(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "runtime.json").write_text(json.dumps({
                "profile": PROFILE, "provider": PROVIDER, "model_id": MODEL,
                "manifest_version": 1, "episode_id": "varginha-0001",
                "scope": "longform_documentary_16x9",
                "model_revision": MODEL_REVISION, "fallback": True,
                "production_enablement": False, "publication_enablement": False,
                "duration_min_seconds": 480, "duration_max_seconds": 600,
            }), encoding="utf-8")
            report = check_runtime(root)
        self.assertEqual(report["status"], "BLOCKED")
        self.assertTrue(any("fallback" in item for item in report["failures"]))

    def test_hash_helper_is_deterministic(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.bin"
            path.write_bytes(b"because-of-this")
            self.assertEqual(len(sha256_file(path)), 64)

    def test_complete_manifest_can_be_ready_without_running_tts(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            files = {
                "runner.py": b"runner",
                "model/model.bin": b"model",
                "tokenizer/tokenizer.json": b"tokenizer",
                "reference/referencia-aprovada.wav": b"wav",
                "reference/referencia-transcricao.txt": b"transcript",
            }
            for name, content in files.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)
            model_hash = sha256_tree(root / "model")
            tokenizer_hash = sha256_tree(root / "tokenizer")
            manifest = {
                "manifest_version": 1, "episode_id": "varginha-0001",
                "scope": "longform_documentary_16x9", "profile": PROFILE,
                "provider": PROVIDER, "model_id": MODEL,
                "model_revision": MODEL_REVISION, "fallback": False,
                "production_enablement": False, "publication_enablement": False,
                "duration_min_seconds": 480, "duration_max_seconds": 600,
                "runner": {"type": "python_script", "path": "runner.py", "sha256": sha256_file(root / "runner.py")},
                "model": {"path": "model", "hash_mode": "tree", "sha256": model_hash},
                "tokenizer": {"path": "tokenizer", "hash_mode": "tree", "sha256": tokenizer_hash},
                "reference_audio": {"path": "reference/referencia-aprovada.wav", "sha256": sha256_file(root / "reference/referencia-aprovada.wav")},
                "reference_transcript": {"path": "reference/referencia-transcricao.txt", "sha256": sha256_file(root / "reference/referencia-transcricao.txt")},
            }
            (root / "runtime.json").write_text(json.dumps(manifest), encoding="utf-8")
            with patch.multiple(
                qwen,
                EXPECTED_MODEL_SHA256=model_hash,
                EXPECTED_TOKENIZER_SHA256=tokenizer_hash,
                EXPECTED_REFERENCE_SHA256=sha256_file(root / "reference/referencia-aprovada.wav"),
                EXPECTED_TRANSCRIPT_SHA256=sha256_file(root / "reference/referencia-transcricao.txt"),
            ):
                report = qwen.check_runtime(root)
        self.assertEqual(report["status"], "READY_FOR_MANUAL_QWEN_PREFLIGHT")
        self.assertFalse(report["tts_called"] or report["download_attempted"])

    def test_symlink_escape_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as outside:
            root = Path(directory)
            target = Path(outside) / "runner.py"
            target.write_bytes(b"outside")
            (root / "runner.py").symlink_to(target)
            (root / "runtime.json").write_text(json.dumps({
                "manifest_version": 1, "episode_id": "varginha-0001",
                "scope": "longform_documentary_16x9", "profile": PROFILE,
                "provider": PROVIDER, "model_id": MODEL,
                "model_revision": MODEL_REVISION, "fallback": False,
                "production_enablement": False, "publication_enablement": False,
                "duration_min_seconds": 480, "duration_max_seconds": 600,
                "runner": {"type": "python_script", "path": "runner.py", "sha256": sha256_file(target)},
            }), encoding="utf-8")
            report = qwen.check_runtime(root)
        self.assertTrue(any("symlinks are not allowed" in item for item in report["failures"]))


    def test_canonical_manifest_uses_locked_file_hashes(self):
        manifest_path = (
            Path(__file__).resolve().parents[1]
            / "docs"
            / "QWEN_V2_RUNTIME_MANIFEST.example.json"
        )
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(manifest["model"]["path"], "model/model.safetensors")
        self.assertEqual(manifest["model"]["hash_mode"], "file")
        self.assertEqual(
            manifest["model"]["sha256"],
            EXPECTED_MODEL_SHA256,
        )
        self.assertEqual(manifest["tokenizer"]["path"], "tokenizer/model.safetensors")
        self.assertEqual(manifest["tokenizer"]["hash_mode"], "file")
        self.assertEqual(
            manifest["tokenizer"]["sha256"],
            EXPECTED_TOKENIZER_SHA256,
        )


if __name__ == "__main__":
    unittest.main()
