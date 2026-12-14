---
name: reel-pipeline
description: Orchestrates the full flow - detect the input (topic, own script, podcast link/video file, or folder of clips), run the matching path, then review and schedule. The script is optional. Used by /reel; load it whenever the user asks to make and post videos.
---

# Ab ReelStudio pipeline

Work folder: `./ab-reelstudio-runs/<YYYY-MM-DD-slug>/` with `scripts/`, `source/`, `videos/`, `review/`.

## 0. Profile
Read `.ab-reelstudio/profile.json`. Missing or no accounts connected → run `reel-setup` first, then continue.
Relevant fields: `palette` + `paletteMode` (colors, see `palette-603010`), `theme` (optional, default none; see `visual-themes`), `quality` (`ask|standard|cinematic`, default `ask`), `checkpoint` (default true), `teaser` (default false), `voice.method` (`own|tts|clone|none`), `generators`, `rules[]`, `accounts[]`.

## 1. Detect the input (the script is optional)

| Input | Detect | Path |
|---|---|---|
| **Topic** | short text, no URL, no path | **A** |
| **Own script** | `--script <file or text>`, or a long multi-sentence text | **B** |
| **Link or video file** | URL (`http...`), or `--from <file>` pointing to a video/audio file | **C** |
| **Folder of clips/images** | `--from <folder>`, or a path that is a directory | **D** |
| **Quran recitation** | `--quran <surah[:from-to]>` | **E** |

If it is ambiguous, ask once with AskUserQuestion. Flags override detection: `--script`, `--from`, `--quran`, `--reciter`, `--quality standard|cinematic`, `--style`, `--theme gta6|underwater` (opt-in visual theme, see `visual-themes`), `--count`, `--account`, `--voice own|tts|clone|none`, `--teaser`, `--ai`, `--no-checkpoint`.
Resolve topic/style/count/account from args + profile; ask only for what is missing.

## 1b. Quality: Standard or Cinematic (paths A and B only)
Decide this before writing the script. Paths C, D and E never ask; if `--quality` is given there, ignore it and say so.

| Option shown to the user | What it means |
|---|---|
| **Standard** | The usual animated styles (any style except `vfx-motion`). Faster to render. |
| **Cinematic** | `vfx-motion` (EffectCraft): particles, explosions, glow, 3D. Slow: 15+ minutes for a heavy 30 s reel, one video at a time. This is not the `cinematic-film` style. |

Take the first that applies, and do not ask when one of these decides it:
1. `--style <name>`: use that style (`vfx-motion` = Cinematic, anything else = Standard). It beats `--quality`.
2. `--quality`, or the user's plain words ("cinematic", "high quality", "use EffectCraft" = Cinematic; "standard", "normal", "quick" = Standard).
3. Profile `quality` set to `standard` or `cinematic`, or `styleMode: fixed:<name>` (read `<name>` as in rule 1).
4. Nobody to answer (scheduled or unattended run): Standard.

Otherwise ask ONCE per request, never per video, with AskUserQuestion. Say that both export at 1080x1920 and the difference is the look and the render time. Put the recommended option first:
- Space, science, energy, VFX-heavy topic, single video → recommend Cinematic.
- Everything else (tips, steps, numbers, stories) → recommend Standard.
- More than one video → recommend Standard, and add a third option, **Mix**: the strongest one Cinematic, the rest Standard.

Cinematic needs the `effectcraft-motion` skill and `effectcraft-cli`. If either is missing, say so and offer: install it (`install-styles` skill) or continue with Standard. Never switch silently; in an unattended run, continue with Standard and report it.

Then pick the style: Cinematic → `vfx-motion`; Standard → `video-styles` as usual, leaving out `vfx-motion`. Record the choice and pass the style to the `video-producer`.

## 2. Paths

### A. Topic
1. `script-writer` (Sonnet), mode `write` → `scripts/NN-slug.json`.
2. Checkpoint (if `checkpoint`): show the hooks, one line each; user vetoes/edits.
3. Voice per `voice.method` (see below).
4. `video-producer` (Opus), mode `build`.

### B. Own script
1. `script-writer`, mode `check` on the user's text: length, hook, caption, hashtags. Suggest fixes; never rewrite without the user's OK. Save as `scripts/NN-slug.json` with `voiceoverFull` = the user's text unchanged.
2. Checkpoint (if on): show the checked hook and any suggestions.
3. Voice, then `video-producer` mode `build`.

### C. Link or video file (no script)
Run the `source-reels` skill: rights check → download → transcribe → `script-writer` mode `pick-moments` → checkpoint on the clip picks (if on) → `video-producer` mode `edit`.
The speaker's original audio is kept (no voice step).

### D. Folder of clips
1. Scan the clips (`source-reels`, footage section): best moment per clip, audio beat if there is music.
2. Optional: `script-writer` mode `captions` only if the user wants text over the clips.
3. Checkpoint on the plan (if on), then `video-producer` mode `edit`.

### E. Quran recitation
Run the `quran-reels` skill (needs the Tarteel connector). Text and audio come from the connector; no script is written; no music or effects. Then review and schedule as usual.

## 3. Voice (paths A, B, D)
- `own`: ask the user to record or provide the audio; trim and time it to words.
- `clone`: narration in the user's own cloned voice, generated locally with VoiceStudio (see `voice-clone`; needs the app running, licences accepted by the user, a cleaned sample, and the user's approval of the first result before scheduling).
- `tts`: `video-producer` generates narration in the profile language/dialect (installed TTS, or AI Studio through the user's Chrome per `ai-generators`).
- `none`: captions and music only (unless rules say no music).

## 4. Optional extras (any path)
- `--teaser` or profile `teaser: true`: producer cuts a 3-second cold open of the strongest moment, then a white flash into the full clip.
- `generators` enabled: producer may add a hook clip or B-roll (see `ai-generators`); skip on quota errors.

## 5. Videos
One `video-producer` per video; independent videos may run in parallel (max 3), except `vfx-motion` (EffectCraft), which renders one at a time. Use a different style per video when the user chose "rotate" or the series has more than one video.

## 6. Review
Run `review-gallery`. Per video: approve / change (with note) / reject. "Change" goes back to a `video-producer` with the note. Loop until all are approved or rejected.

## 7. Schedule
Only approved videos, via `schedule-posts`. Confirm the final list (video, account, time) before the first write; report each post id.

## Hard rules
- Nothing is posted or scheduled before the user approves that exact video.
- Path C only after the user confirms they own the content or have permission.
- Profile `rules[]` beat every default (music, SFX, branding, voice, CTA).
- Model split: Sonnet picks/writes, Opus builds. Do not swap them.
- No personal data in repo files or in prompts to outside services beyond what Zernio calls need.
