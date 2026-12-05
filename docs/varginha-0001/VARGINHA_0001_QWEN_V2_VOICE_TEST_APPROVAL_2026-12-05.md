# Varginha 0001 — Qwen V2 Voice Test Approval

**Recorded:** 2026-12-05 (client date)  
**Episode:** `varginha-0001`  
**Candidate:** longform restart, American English, target 8–10 minutes (working target: ~9 minutes)  
**Engine:** V2.1, single serial queue  
**Approval scope:** the short Qwen V2 audio test only

## Decision

The user explicitly approved the generated Qwen V2 voice test as the canonical vocal reference for this restart.

This approval does **not** promote the test to a longform narration master, does not authorize a new TTS run, and does not authorize render, dispatch, publication, spending, or changes to approved visual assets.

## Evidence

| Field | Recorded value |
|---|---|
| Audio file | `VARGINHA_0001_Qwen_V2_Teste.wav` |
| Persistent artifact | ChatGPT Library `libfile_d2ed90ac789c8191838db26020af012f` |
| Technical receipt | ChatGPT Library `libfile_a7a3b9d4f70c81918839bc6eed94c047` |
| QA report | ChatGPT Library `libfile_46a69111705c8191a78991c7ff809115` |
| Profile | `bot-longform-en-us-qwen-v2` |
| Provider | `qwen3_tts_local` |
| Model | `Qwen/Qwen3-TTS-12Hz-1.7B-Base` |
| Model revision | `fd4b254389122332181a7c3db7f27e918eec64e3` |
| Duration | 71.2 seconds |
| Format | PCM16 WAV, mono, 24 kHz |
| Frames | 1,708,800 |
| File size | 3,417,644 bytes |
| Audio SHA-256 | `cb609ffab6fe8bde52913e75652b085f6fe98d4e5d34690605cbb71d22ff6e8a` |
| Fallback | disabled / not used |
| Production enablement | false |
| Publication enablement | false |

The original technical QA report remains historical evidence. Its automatic text-similarity warning is preserved; the user's explicit approval is the final approval for this short test artifact only.

## Voice lock

- **Canonical reference:** Qwen V2.
- **Onyx:** historical/rejected for this restart; never use as a silent fallback.
- **Charon or any other voice:** not authorized for this candidate.
- **Fallback voice substitution:** prohibited.
- **Voice changes:** require a new explicit user decision and a new receipt.

## Status

- **IMPLEMENTADO:** approval record and state reconciliation prepared in the canonical repository branch.
- **TESTADO:** receipt fields, technical probe values, and audio SHA-256 recorded from the generated test artifact.
- **VALIDADO:** scope is limited to the approved short test; no clips, introduction, logo, montage, or other approved assets were altered.
- **APROVADO:** Qwen V2 short audio test as the vocal reference.
- **HOLD:** full 8–10 minute narration master, complete script-to-audio mapping, and final mix.
- **BLOCKED:** longform TTS dispatch, timeline, captions, render, release, and publication until the master narration receipt and the remaining longform gates are complete.

## Required continuation

The next safe action is to keep this voice lock in the Engine V2.1 state and prepare the longform production package without changing the approved test or importing historical Onyx/Charon assets. Any full narration must produce a new `NARRATION_MASTER` receipt with the script hash, provider/model/voice parameters, duration, probe data, and audio SHA-256.
