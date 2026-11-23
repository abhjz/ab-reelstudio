---
name: voice-clone
description: Optional - narrate reels in the user's OWN cloned voice using VoiceStudio, a free local app (voice cloning, no cloud). Use when the profile voice method is "clone", the user passes --voice clone, or asks to clone/use their voice. Covers install check, sample preparation, licence gate, per-line generation with Whisper checking, and consent rules.
---

# Voice clone (optional)

Narration in the user's own voice, generated **locally** by [VoiceStudio](https://voicestudio.sh/) (open source, AGPL, runs on the user's Mac/PC, nothing is uploaded). Profile: `voice: {"method": "clone", "clone": {"sample": "<path to cleaned sample wav>", "language": "ar", "approved": false}}`. Setup fills it (see `reel-setup`).

## Rules (read first)
- **Own voice only.** Clone only the user's own voice, or a voice whose owner gave clear permission. Refuse to clone a third party, a public figure or a voice taken from someone else's content. Ask the user to confirm this once at setup.
- **Licence is the user's decision.** The default model (k2-fsa OmniVoice) is **CC-BY-NC (non-commercial)**, and its tokenizer licence may differ. VoiceStudio blocks generation (`model_licence_required`) until the user accepts the licences in its Model Catalogue. Never accept for them. Say plainly that monetized or client work may need a different model or a licence. Never use a cloned voice for deception or impersonation.
- Local only: never upload the sample or the audio to an online service.
- Profile `rules[]` still win (for example "no music").

## 1. Install check (the user installs, you guide)
1. App present? macOS: `/Applications/VoiceStudio.app`. If missing: download the app from https://voicestudio.sh/ (the user does this; check the file hash against the site if it publishes one). The build may be unsigned/not notarized, so macOS asks the user to right-click, Open. First run downloads large model files (about 10 GB); warn about disk space and time.
2. Running? `curl -s -m 5 http://localhost:3900/health` should return `"status":"ok"`. If empty: ask the user to open the app (macOS: `open -a VoiceStudio`) and poll up to 2 minutes.
3. Licences accepted in the app's Model Catalogue (user does it). A test call returning `model_licence_required` means they have not.

## 2. Prepare the sample (once)
The user records **15 to 30 seconds** of clean speech in the target language/dialect (3 s is the minimum): quiet room, no music, steady pace and energy, ideally a phonetically rich passage. Then clean it:
```bash
ffmpeg -y -i recording.m4a -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-18:TP=-2" -ar 24000 -ac 1 sample.wav
```
Check the length (ffprobe) and listen for noise or clipping. Save the path in the profile `voice.clone.sample`. **Do not send `ref_text`** to the API: long reference text is rejected (`clone_ref_too_long`).

## 3. Generate narration
Use the helper (it checks health, generates one line at a time, optionally scores each line with Whisper and keeps the best seed, then joins the lines):
```bash
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/voice_clone.py --sample <sample.wav> --lines <lines.txt> --out <run>/vo --lang ar
```
- `lines.txt`: one short sentence per line (the script's `voiceoverFull` split at sentence breaks). For Arabic, give the voweled text (tashkeel) to the generator and keep a plain copy for checking: `--plain <plain.txt>` (same line count).
- Output: `c1.wav, c2.wav, ...`, `vo_raw.wav` (24 kHz mono, 0.25 s gaps) and `tts_check.json` (score per line).
- Generation settings that worked: `speed=0.9`, `num_step=32`, seeds 7 to 10 (the helper tries them until a line scores 0.85 or better).
- **One request at a time.** Two parallel `/generate` calls hang the app.
- Short lines. Long bare lines make the model drop or garble words. Re-run any line scoring under 0.8 with other seeds (`--seeds 11,12,13,14`). Numbers are transcribed as digits, so low scores on lines with numbers are usually fine.
- Then trim each chunk's lead/tail silence, cap inner pauses (about 0.12 s) and, if the voice runs slow, `atempo` up to 1.25 to land on the target length. Transcribe the final track for word timings and captions.

## 4. First-use approval
The first video made with the clone must be approved by the user (they listen to it) before anything is scheduled. Set `voice.clone.approved: true` only after they say the voice is good. Until then render and show, but do not schedule.

## Fallbacks
App not running, licences not accepted, or a line keeps failing: tell the user, and offer `voice: tts` (AI Studio via `ai-generators`) or captions-only. Never silently switch voices.
