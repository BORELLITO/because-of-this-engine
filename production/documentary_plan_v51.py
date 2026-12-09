"""Local evidence guard for Master V5. Never renders or grants release."""
from __future__ import annotations

import hashlib
import json
import re

VERSION = "documentary-plan-v5.1"
LANE = "VARGINHA_LONGFORM_QWEN_V2"
CLASSES = {"ARCHIVE", "GEOGRAPHIC_CONTEXT", "ORIGINAL_GRAPHIC", "RECONSTRUCTION"}
FACTS = {"FACT", "TESTIMONY", "ALLEGATION", "HYPOTHESIS", "CONTRADICTION", "GAP"}
CONTROLS = ("montage", "photography", "vfx_roto", "motion_25d_3d", "motion_graphics",
            "color", "sound_design", "mix", "render", "continuity")


def hash_ok(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def text_ok(value):
    return isinstance(value, str) and bool(value.strip())


def plan_digest(plan):
    raw = json.dumps(plan, sort_keys=True, ensure_ascii=False, allow_nan=False,
                     separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


# Channel-level rules; the episode profile supplies the case-specific details.
CHANNEL_VERSION = "because-of-this-editorial-v1"
CHANNEL_PALETTE = {"base": "#1A1A1A", "text": "#F5F5F5", "accent": "#F04444"}
CHANNEL_CHECKS = ("brand_graphics", "visual_intent_and_reuse", "caption_safe_zone",
                  "picture_transition", "voice_and_music_continuity", "facts_and_rights")


def inspect_channel_review(review, *, episode_id=None, fps=None, frame_count=None):
    """Validate coverage and evidence metadata only, not the content of any media."""
    errors, pending = [], []

    def result():
        return {"status": "BLOCKED" if errors else "HOLD" if pending else "COVERAGE_CHECKED",
                "errors": errors, "pending": pending, "can_start_engine": False,
                "can_render": False, "can_publish": False}

    if not isinstance(review, dict) or review.get("policy") != CHANNEL_VERSION:
        errors.append("wrong_channel_policy")
        return result()
    case = review.get("episode_id")
    if not isinstance(case, str) or re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", case) is None:
        errors.append("invalid_episode_id")
    if episode_id is not None and case != episode_id:
        errors.append("review_episode_mismatch")
    rate, total = review.get("fps"), review.get("frame_count")
    if (type(rate) is not int or not 1 <= rate <= 120 or type(total) is not int
            or total < 1 or (fps is not None and rate != fps)
            or (frame_count is not None and total != frame_count)):
        errors.append("review_timebase_mismatch")
        return result()
    if review.get("palette") != CHANNEL_PALETTE:
        errors.append("channel_graphics_palette_mismatch")
    if not hash_ok(review.get("review_export_sha256")):
        pending.append("review_export_hash_missing")
    windows = review.get("windows")
    if not isinstance(windows, list) or not windows:
        pending.append("review_windows_missing")
        return result()
    cursor = 0
    for i, window in enumerate(windows, 1):
        if not isinstance(window, dict):
            errors.append(f"invalid_review_window:{i}")
            continue
        start, stop = window.get("in_frame"), window.get("out_frame")
        if (type(start) is not int or type(stop) is not int or start != cursor
                or not start < stop <= total):
            errors.append(f"review_gap_or_overlap:{i}")
            continue
        cursor = stop
        checks = window.get("checks")
        for name in CHANNEL_CHECKS:
            check = checks.get(name) if isinstance(checks, dict) else None
            if not isinstance(check, dict) or not hash_ok(check.get("evidence_sha256")):
                pending.append(f"review_evidence_missing:{i}:{name}")
            if isinstance(check, dict) and check.get("status") == "FAIL":
                errors.append(f"review_check_failed:{i}:{name}")
            elif not isinstance(check, dict) or check.get("status") != "PASS":
                pending.append(f"review_check_not_passed:{i}:{name}")
    if cursor != total:
        errors.append("review_end_mismatch")
    return result()


def inspect_plan(plan, *, require_evidence=False):
    """Check structure and evidence declarations, never independently grant rights."""
    errors, pending = [], []
    def result():
        return {"status": "BLOCKED" if errors else "HOLD" if pending else "PLAN_CHECKED",
                "errors": errors, "pending": pending, "can_start_engine": False,
                "can_render": False, "can_publish": False}

    if not isinstance(plan, dict) or plan.get("schema") != VERSION or plan.get("lane_id") != LANE:
        errors.append("wrong_schema_or_lane")
        return result()
    if plan.get("episode_id") != "varginha-0001" or plan.get("language") != "en-US":
        errors.append("wrong_episode_or_language")
    total = plan.get("frame_count")
    if type(plan.get("fps")) is not int or plan["fps"] != 60 or type(total) is not int or not 28800 <= total <= 36000:
        errors.append("invalid_timebase")
        return result()
    anchors = plan.get("frozen")
    if not isinstance(anchors, dict) or any(not hash_ok(anchors.get(k))
            for k in ("intro_sha256", "script_sha256", "narration_sha256", "score_sha256")):
        pending.append("frozen_evidence_missing")
    continuity = plan.get("continuity")
    if not isinstance(continuity, dict) or not all(text_ok(continuity.get(k))
            for k in ("current_version", "last_decision", "preserve", "pending", "next_step")):
        pending.append("continuity_record_missing")
    controls = plan.get("controls")
    for control in CONTROLS:
        value = controls.get(control) if isinstance(controls, dict) else None
        if not isinstance(value, dict) or value.get("state") not in ("PLANNED", "TESTED", "NOT_NEEDED") or not text_ok(value.get("evidence")):
            pending.append("control:" + control)
        elif require_evidence and (value["state"] == "PLANNED" or
                (value["state"] == "NOT_NEEDED" and control not in {"vfx_roto", "motion_25d_3d", "motion_graphics"})):
            pending.append("control_not_tested:" + control)

    assets = plan.get("assets", {})
    if not isinstance(assets, dict):
        errors.append("invalid_assets")
        return result()
    for aid, asset in assets.items():
        if not text_ok(aid) or not isinstance(asset, dict) or asset.get("kind") not in tuple(CLASSES):
            errors.append("invalid_asset:" + str(aid))
            continue
        if asset.get("state") == "REJECTED":
            continue
        if asset.get("state") != "CLEARED" or asset.get("commercial_use") is not True or (
            asset.get("modified") is True and asset.get("adaptation_allowed") is not True
        ) or type(asset.get("modified")) is not bool or not all(text_ok(asset.get(k))
              for k in ("source", "author", "date", "license", "license_evidence", "credit", "allowed_context")
        ) or not hash_ok(asset.get("sha256")):
            pending.append("rights_unverified:" + aid)

    shots = plan.get("shots")
    if not isinstance(shots, list) or not shots:
        errors.append("missing_shots")
        return result()
    cursor, ids = 0, set()
    for i, s in enumerate(shots, 1):
        if not isinstance(s, dict):
            errors.append(f"invalid_shot:{i}")
            continue
        sid, a, b = s.get("id"), s.get("in_frame"), s.get("out_frame")
        if not text_ok(sid) or sid in ids:
            errors.append(f"missing_or_duplicate_shot_id:{i}")
        else:
            ids.add(sid)
        if type(a) is not int or type(b) is not int or a != cursor or b <= a:
            errors.append(f"timeline_gap_or_overlap:{i}")
        if type(b) is int:
            cursor = b
        if not all(text_ok(s.get(k)) for k in ("purpose", "narrated_idea", "cut_reason", "caption_zone")):
            pending.append(f"editorial_intent_missing:{i}")
        if s.get("classification") not in tuple(FACTS) or not text_ok(s.get("claim_source")):
            pending.append(f"claim_trace_missing:{i}")
        used = s.get("asset_ids")
        if not isinstance(used, list) or not used or not all(map(text_ok, used)):
            pending.append(f"shot_asset_missing:{i}")
            continue
        if len(set(used)) != len(used):
            errors.append(f"duplicate_shot_assets:{i}")
        for aid in used:
            asset = assets.get(aid)
            if not isinstance(asset, dict):
                errors.append(f"unknown_asset:{i}:{aid}")
            elif asset.get("state") == "REJECTED":
                errors.append(f"rejected_asset:{i}:{aid}")
            elif asset.get("kind") == "RECONSTRUCTION" and (
                    not text_ok(s.get("on_screen_disclosure"))
                    or s["on_screen_disclosure"].strip().casefold() in {"none", "n/a", "sem aviso", "nenhum"}):
                errors.append(f"unlabelled_reconstruction:{i}:{aid}")
    if cursor != total:
        errors.append("timeline_end_mismatch")
    return result()



def check(record, *, trusted_main, trusted_intro, documentary_plan=None, require_master_v5=True):
    """Use the immutable longform gate, then enforce V5.1 evidence bindings."""
    from production.varginha_longform_preflight_v21 import check as canonical_check

    base = canonical_check(record, trusted_main=trusted_main, trusted_intro=trusted_intro)

    def stop(status, reason, details=None):
        result = {**base, "status": status, "reason": reason, "next": "timeline",
                  "can_start_engine": False, "can_render": False, "can_publish": False}
        result.pop("review_candidate_sha256", None)
        if details is not None:
            result["documentary_plan"] = details
        return result

    if not require_master_v5 and documentary_plan is None:
        return base
    if base["status"] == "BLOCKED":
        return base
    if documentary_plan is None:
        return stop("HOLD", "documentary_plan_required")
    if base.get("next") not in {"reviewer", "render_preparation_gate"}:
        return base
    result = inspect_plan(documentary_plan, require_evidence=True)
    if result["status"] != "PLAN_CHECKED":
        return stop(result["status"], "documentary_plan_not_ready", result)
    anchors, voice = documentary_plan["frozen"], record["voice_evidence"]
    if (anchors["intro_sha256"] != trusted_intro
            or anchors["script_sha256"] != voice["script_sha256"]
            or anchors["narration_sha256"] != voice["audio_sha256"]
            or abs(documentary_plan["frame_count"] / 60 - voice["duration_seconds"]) > 0.05):
        return stop("BLOCKED", "documentary_plan_anchor_mismatch")
    evidence = {row["stage"]: row["evidence"] for row in record["receipts"]}
    rights_by_id = {asset["id"]: asset["sha256"] for asset in evidence["rights"]["assets"]}
    used_ids = {aid for shot in documentary_plan["shots"] for aid in shot["asset_ids"]}
    if (not used_ids <= rights_by_id.keys()
            or any(documentary_plan["assets"].get(aid, {}).get("sha256") != digest
                   for aid, digest in rights_by_id.items())):
        return stop("BLOCKED", "documentary_plan_asset_hash_mismatch")
    if (evidence["timeline"].get("documentary_plan_sha256") != plan_digest(documentary_plan)
            or evidence["timeline"]["narration_sha256"] != voice["audio_sha256"]):
        return stop("BLOCKED", "documentary_plan_not_bound_to_timeline")
    channel = documentary_plan.get("channel_review")
    if channel is None:
        return stop("HOLD", "channel_review_required")
    channel_result = inspect_channel_review(channel, episode_id=documentary_plan["episode_id"],
                                            fps=documentary_plan["fps"],
                                            frame_count=documentary_plan["frame_count"])
    if channel_result["status"] != "COVERAGE_CHECKED":
        return stop(channel_result["status"], "channel_review_not_ready", channel_result)
    if (evidence["timeline"].get("documentary_review_export_sha256") != channel["review_export_sha256"]
            or evidence["timeline"].get("score_sha256") != anchors["score_sha256"]):
        return stop("BLOCKED", "channel_review_or_score_not_bound_to_timeline")
    return {**base, "documentary_plan": result, "channel_review": channel_result,
            "can_start_engine": False, "can_render": False, "can_publish": False}


def main():
    import argparse
    from pathlib import Path

    def reject_constant(value):
        raise ValueError(value)

    def parse(path):
        return json.loads(path.read_text(encoding="utf-8"), parse_constant=reject_constant)

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path, nargs="?")
    parser.add_argument("--main-sha")
    parser.add_argument("--intro-sha256")
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--documentary-plan", type=Path)
    inputs.add_argument("--channel-review", type=Path)
    args = parser.parse_args()
    if args.record and (not args.main_sha or not args.intro_sha256):
        parser.error("--main-sha and --intro-sha256 are required with a production record")
    if args.record and args.channel_review:
        parser.error("--channel-review is diagnostic only and cannot be combined with a production record")
    try:
        if args.channel_review:
            report = inspect_channel_review(parse(args.channel_review))
            print(json.dumps(report, ensure_ascii=False))
            return 0 if report["status"] == "COVERAGE_CHECKED" else 2
        plan = parse(args.documentary_plan)
        report = (check(parse(args.record), trusted_main=args.main_sha, trusted_intro=args.intro_sha256,
                        documentary_plan=plan) if args.record else inspect_plan(plan))
    except (OSError, ValueError, TypeError, KeyError, RecursionError):
        report = {"status": "BLOCKED", "reason": "invalid_record_or_plan",
                  "can_start_engine": False, "can_render": False, "can_publish": False}
    print(json.dumps(report, ensure_ascii=False))
    return 0 if report["status"] in {"APROVADO", "PLAN_CHECKED"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
