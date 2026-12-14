---
name: video-styles
description: Catalog of the video styles ab-reelstudio can drive, how to detect which video skills are installed, which style fits which topic, licence cautions and fallbacks. Used by setup, script-writer routing and video-producer.
---

# Video style catalog

ab-reelstudio bundles NO third-party video skills. It drives whichever of these the user has installed. Detect by checking the available skills list (and the Skill tool) for the skill names below. Show missing ones with the install hint; install only with the user's consent.

| Style id | Skill to invoke | Best for | Licence / caution | Install hint |
|---|---|---|---|---|
| `motion-graphics` | `hyperframes` (+ `hyperframes-registry`, `media-use`) | Explainers, step-by-step, numbers, charts, captions, any topic. **Default and fallback.** | Apache-2.0 | `claude plugin marketplace add heygen-com/hyperframes` then `claude plugin install hyperframes@hyperframes` |
| `remotion` | `remotion-best-practices` | React-coded videos, data-driven series | Remotion licence applies to companies; check `remotion-license` | see Remotion docs |
| `cinematic-film` | `lemo-opuscar` | Story, documentary feel, art styles (oil, watercolor, ukiyo-e...). Slow, token-heavy. | Library demos CC BY 4.0; credit if reusing | `claude plugin marketplace add lemomo-ai/lemo-opuscar` then `claude plugin install lemo-opuscar@lemolab` |
| `one-take` | `onetake` | Launch/teaser clips from screenshots | **PolyForm Noncommercial. Do NOT use for monetized or business accounts.** Ask the user to confirm non-commercial use every time. | `git clone https://github.com/feitangyuan/onetake.git ~/.claude/skills/onetake` |
| `vfx-motion` | `effectcraft-motion` | After Effects-style motion graphics: space, science, explosions, particles, glow, 3D orbs, kinetic text, animated charts. Vertical 9:16, 70 themes. Slow to render (a 30 s reel with heavy effects can take 15+ minutes). | Skill MIT, engine MIT / Apache-2.0 | `install-styles.sh effectcraft`, plus the engine from [effectcraft.org](https://effectcraft.org) |
| `style-episode` | `style-sampling` | A known episode format (collage, finance, science, 3D brand, true crime) on any topic | follows HyperFrames | via HyperFrames |
| `reverse-copy` | `reverse-any-video` | Rebuild a reference video the user owns/has rights to | Only with rights to the source | via HyperFrames |
| `footage-cut` | the `source-reels` skill, plus any installed editing skill (for example `podcast-video`, `montage-video`, `video-ad-editor`) or plain ffmpeg | The user supplies footage (podcast, interview, clips) and wants reels cut from it | Only footage the user has rights to | n/a |
| `podcast-engine` | `video-ad-editor` / `podcast-video` / `montage-video` (plugin `majed-video`, MIT) | Cutting podcasts and interviews into captioned vertical reels with word-timed Arabic captions and hook cards | MIT | `install-styles.sh podcast-engine` |
| `quran-ayah` | the `quran-reels` skill + `templates/quran` (sky, mushaf, moon) | Quran recitation reels, verse by verse, no music; a different look each reel | text and audio from the Tarteel connector | add the Tarteel connector via `/mcp` |
| `code-explainer` | `templates/explainer` (dark and light looks) rendered with puppeteer | Animated step-by-step explainers (for example brewing) with live counters, cards, word-timed captions and a comment-question ending. Light look uses real photo cutouts made with Nano Banana. | none (MIT, shipped with the plugin) | `install-styles.sh render-tools`, then `npm i puppeteer-core` |
| `ai-footage` | `ai-generators` skill | Real-looking footage/images/voice: Google Flow (Veo), Nano Banana, AI Studio TTS, or Higgsfield. Combine with any style above as B-roll or hook clips. | Needs the user's own paid account; respect quotas | see `ai-generators` |
| `ffmpeg-basic` | none | Absolute fallback: images/clips + captions + audio | none | ffmpeg |

## Shipped templates
The plugin ships its own templates under `${CLAUDE_PLUGIN_ROOT}/templates/`:
- `explainer/`: dark (style A) and light (style B) how-to explainers. Read `explainer/README.md`, copy `example_dark.py`, change chunks/scene/phases.
- `quran/`: three calm looks plus `build_quran.py`. Read `quran/README.md`.
Copy a template into the run folder before editing it; never edit the files inside the plugin.

## Choosing a style (when mode is ask/rotate/auto)
- Numbers, steps, tutorials, product → `motion-graphics`
- `vfx-motion` is used only when the quality is Cinematic or the user named it (see `reel-pipeline`, Quality). Leave it out of every automatic pick and rotation below.
- Story / emotional / art direction → `cinematic-film`
- Abstract concept or history → `style-episode` or AI footage (see `ai-generators`)
- User footage given → `footage-cut`
- Series of N videos → rotate through enabled styles, never the same style twice in a row.

## EffectCraft notes (`vfx-motion`)
- One render at a time: never run two EffectCraft previews or renders in parallel, even when the pipeline runs several producers.
- Run everything through `ecm`, and look at the preview sheet before rendering.
- Narration is not part of the render: add it afterwards with ffmpeg, and set each scene's `duration` from the narration's word timings so the visuals match the voice.
- Arabic: use a font with Arabic glyphs, and check word order on the preview when Arabic and Latin text share a line.

## Visual themes (opt-in, suggest only)
Two themes change the LOOK of any style above: `gta6` (GTA6 Sunset, cinematic coastal city at sunset) and `underwater` (Underwater Sunken City). Details in the `visual-themes` skill. You may suggest them; apply one only when the user asks (`--theme gta6|underwater`, plain words, or profile `theme`). A theme carries its own palette and replaces the book palette while active.

## Colors
Colors follow the `palette-603010` skill (60% base, 30% support, 10% accent). Use the profile `palette` if set; otherwise start from these and adjust to the topic:

| Style | Try first | Alternative |
|---|---|---|
| `motion-graphics` | Teal Brand | Navy Idea |
| `remotion` | Navy Idea | Midnight Neon |
| `cinematic-film` | Monochrome Brown | Petrol Gaming |
| `one-take` | Midnight Neon | Sky Fresh |
| `vfx-motion` | Midnight Neon | Navy Idea |
| `style-episode` / `reverse-copy` | follow the reference | Petrol Gaming |
| `footage-cut` / `podcast-engine` | Petrol Gaming (captions + hook card only) | Mauve Loud |
| `quran-ayah` | Petrol Gaming (accent kept very light) | Navy Idea |
| `code-explainer` | Petrol Gaming | Olive Standout |
| `ai-footage` | match the generated footage | Monochrome Brown |
| `ffmpeg-basic` | Midnight Neon | Sky Fresh |

Series: keep base and support fixed, swap only the accent per episode.

## Rules for the producer
1. Invoke the chosen skill with the Skill tool and follow its own contract.
2. If it is missing: fall back to `motion-graphics`, then `ffmpeg-basic`. Tell the user which fallback was used.
3. Profile `rules[]` always override a style's defaults (music, SFX, branding, voice).
4. Respect licence cautions above before rendering.

## Adding a style
Add a row here (id, skill name, best for, licence, install hint). No other code change is needed.
