import unittest

from production.voice_decision_gate_v21 import validate_voice_decision


AUDIO = "b" * 64
SCRIPT = "a" * 64


def receipt(**overrides):
    value = dict(
        reviewer_agent_id="qa_release_reviewer",
        decision_version="voice-decision-v21",
        profile="Qwen V2",
        audio_sha256=AUDIO,
        script_sha256=SCRIPT,
        pronunciation_targets=["Varginha"],
        decision="APROVADO",
        decision_reason="All independent voice signals passed.",
        evidence=dict(
            asr_consensus="PASS",
            phonetic_match="PASS",
            audio_quality="PASS",
            naturalness="PASS",
        ),
        fallback_used=False,
        human_review_required=False,
    )
    value.update(overrides)
    return value


class VoiceDecisionGate(unittest.TestCase):
    def test_all_pass_is_approved(self):
        self.assertEqual(validate_voice_decision(receipt(), audio_sha256=AUDIO), (None, None))

    def test_missing_receipt_is_hold(self):
        self.assertEqual(
            validate_voice_decision(None, audio_sha256=AUDIO),
            ("HOLD", "voice_reviewer_decision_required"),
        )

    def test_inconclusive_signal_stays_hold(self):
        value = receipt(
            decision="HOLD",
            evidence=dict(
                asr_consensus="HOLD",
                phonetic_match="PASS",
                audio_quality="PASS",
                naturalness="PASS",
            ),
        )
        self.assertEqual(
            validate_voice_decision(value, audio_sha256=AUDIO),
            ("HOLD", "voice_reviewer_hold"),
        )

    def test_hard_failure_is_blocked(self):
        value = receipt(
            decision="BLOCKED",
            evidence=dict(
                asr_consensus="BLOCKED",
                phonetic_match="PASS",
                audio_quality="PASS",
                naturalness="PASS",
            ),
        )
        self.assertEqual(
            validate_voice_decision(value, audio_sha256=AUDIO),
            ("BLOCKED", "voice_reviewer_blocked"),
        )

    def test_approval_cannot_overstate_ambiguity(self):
        value = receipt(
            evidence=dict(
                asr_consensus="HOLD",
                phonetic_match="PASS",
                audio_quality="PASS",
                naturalness="PASS",
            ),
        )
        self.assertEqual(
            validate_voice_decision(value, audio_sha256=AUDIO),
            ("HOLD", "voice_decision_overstates_ambiguity"),
        )

    def test_wrong_reviewer_is_blocked(self):
        self.assertEqual(
            validate_voice_decision(
                receipt(reviewer_agent_id="factual_reviewer"),
                audio_sha256=AUDIO,
            ),
            ("BLOCKED", "voice_decision_wrong_reviewer"),
        )

    def test_hash_mismatch_is_blocked(self):
        self.assertEqual(
            validate_voice_decision(receipt(audio_sha256="c" * 64), audio_sha256=AUDIO),
            ("BLOCKED", "voice_decision_audio_hash_mismatch"),
        )

    def test_human_review_requirement_prevents_approval(self):
        self.assertEqual(
            validate_voice_decision(receipt(human_review_required=True), audio_sha256=AUDIO),
            ("HOLD", "voice_decision_still_requires_human_review"),
        )


if __name__ == "__main__":
    unittest.main()
