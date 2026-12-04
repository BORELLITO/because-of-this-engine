import hashlib
import unittest

from openai_onyx_longform_preflight_v1 import (
    MAX_INPUT_CHARACTERS,
    OnyxPreflightError,
    build_plan,
)


class OnyxLongformPreflightTests(unittest.TestCase):
    def test_preserves_text_and_hashes_each_segment(self):
        text = "First sentence. Second sentence? Third sentence!"
        report = build_plan(text, model="gpt-4o-mini-tts")
        self.assertEqual(report["status"], "BLOCKED")
        self.assertFalse(report["network_called"])
        self.assertFalse(report["audio_generated"])
        self.assertEqual(report["source_sha256"], report["reconstructed_sha256"])
        self.assertEqual("".join(item["text"] for item in report["segments"]), text)
        for item in report["segments"]:
            self.assertEqual(item["character_count"], len(item["text"]))
            self.assertEqual(item["sha256"], hashlib.sha256(item["text"].encode()).hexdigest())

    def test_packs_only_at_sentence_boundaries(self):
        text = "A. B. C. D."
        report = build_plan(text, model="gpt-4o-mini-tts", max_characters=4)
        self.assertEqual([item["text"] for item in report["segments"]], ["A. ", "B. ", "C. ", "D."])
        self.assertTrue(all(item["character_count"] <= 4 for item in report["segments"]))

    def test_oversized_sentence_fails_closed(self):
        with self.assertRaises(OnyxPreflightError):
            build_plan("A very long sentence without a safe boundary.", max_characters=10)

    def test_fallback_is_rejected(self):
        with self.assertRaises(OnyxPreflightError):
            build_plan("No fallback.", model="gpt-4o-mini-tts", fallback="Charon")

    def test_contract_defaults_are_explicit(self):
        report = build_plan("Onyx remains on hold.")
        self.assertEqual(report["provider"], "openai_speech")
        self.assertEqual(report["voice"], "onyx")
        self.assertEqual(report["language_code"], "en-US")
        self.assertEqual(report["max_input_characters"], MAX_INPUT_CHARACTERS)
        self.assertIn("MODEL_NOT_PINNED", report["reason_codes"])

    def test_blocked_plan_cannot_look_ready_for_execution(self):
        report = build_plan("No provider call.", model="gpt-4o-mini-tts")
        self.assertEqual(report["status"], "BLOCKED")
        self.assertEqual(report["estimated_cost_cents"], 0)
        self.assertFalse(report["network_called"])
        self.assertFalse(report["audio_generated"])


if __name__ == "__main__":
    unittest.main()
