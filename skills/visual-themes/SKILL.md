---
name: visual-themes
description: Two opt-in visual themes for reels and videos - GTA6 Sunset (cinematic coastal city at sunset, peach/violet) and Underwater Sunken City (drowned city seen from below the surface, deep blue). Use ONLY when the user names a theme (/reel --theme gta6|underwater, or "make it GTA6 Sunset") or the profile sets a theme. Otherwise you may suggest them but never apply or render a sample.
---

# Visual themes (opt-in, suggest only)

A theme is a LOOK: palette, type, materials, light and motion feel. It sits on top of the render style chosen from `video-styles` (HyperFrames, Remotion, Lemo-Opuscar, EffectCraft, templates...). The style skill still draws the video; the theme tells it what colors, light and mood to use.

## Rules
- **Suggest, don't start.** You may name and describe these themes as options in setup, script routing or when the user asks for ideas. Never apply a theme, and never render a sample of one, until the user explicitly asks (`--theme`, or plain words like "use GTA6 Sunset") or the profile has `theme` set.
- Each theme carries its own palette. Do not swap in a `palette-603010` palette unless the user asks; the profile `palette` is ignored while a theme is active (rules in the profile still win).
- **Original art only.** No game logos, wordmarks, characters, weapons, copied artwork, shots, music or logo animation. These themes are a personal visual preference inspired by a cinematic look, not an official guide of any game or company.
- **Real products and brands stay exact.** Only the world around them changes: keep their logo and colors; the theme changes light and atmosphere. In `edit` mode (user footage) apply the theme only to captions, hook card, lower thirds, overlays and the end card; never recolor the footage.
- Captions follow the plugin rules (keep clear of platform UI: top ~8%, bottom ~20%). Check every caption pair with `palette-603010/scripts/contrast.py`; captions over video must reach 4.5:1 (add a theme-colored plate or outline if needed).

## Theme 1: GTA6 Sunset (`--theme gta6`)
**Look:** cinematic, lived-in coastal city at sunset. Confident foreground subject in the lower half, top 30-40% open sky for the headline. One palm silhouette, one neon Art Deco building, one prop or vehicle for framing; depth = foreground subject, midground street/pool/ledge/car, hazy skyline. The horizon is the hottest point (amber/orange) and the sky turns violet upward.

| Token | Hex | Use |
|---|---|---|
| Sunset peach | #FFB58E | warm sky |
| Coral glow | #FF7F8D | horizon, rim light |
| Electric pink | #F044B5 | neon / focal accent |
| Orchid | #B25FD5 | pink to violet |
| Twilight violet | #694A9A | shadow sky |
| Midnight indigo | #211C38 | deep shadow, text backing |
| Lagoon blue | #277DA8 | water |
| Pool cyan | #54C4D1 | tiny cool highlight |
| Amber | #FFCF7D | sun, windows |
| Warm ivory | #FFF3E8 | type |

Sky gradient: #694A9A, #B25FD5, #F044B5, #FF7F8D, #FFCF7D. Balance about 55% violet/indigo, 30% peach/coral, 10% pink/orchid, 5% aqua/amber.

**Type:** heavy condensed display (Anton, Bebas Neue or Archivo Black, or the brand face; not bundled, fall back to a bold condensed sans), ivory headline with a hard indigo outline/shadow, key word electric pink. Body Inter/Arial. One headline, one line, one pill CTA. Never recreate any game wordmark.

**Scene modes (one dominant per scene):**
| Mode | Light and color | Use |
|---|---|---|
| Sunset key art | peach/coral horizon, lavender sky, violet shadows | hooks, hero, covers |
| Sunlit city | hazy blue/cream sky, natural tones | product realism, street action |
| Neon night | indigo base, selective pink/aqua signs | reveals, closing |

**Motion arc:** establish place, reveal subject, quick varied details, payoff, clean dark end card. Calm place-setting open, push or track to the subject, a foreground crossing for depth, accelerate, payoff. Restrained glow, parallax and reflections; no constant glitch. Warm highlights, violet shadows, keep skin and product color accurate. Mix aerial/skyline with low street angles and close details; let early shots breathe, then cut faster.

**Layout rule:** keep palms and tall buildings below the headline/caption zone (no fronds over the title; keep palms about a third of the frame height) and keep sign text unobstructed.

**Look:** illustrated key art by default (semi-realistic painted, clean dark edge accents, orange rim light, a few believable aqua/pink neon reflections). Alternate: cinematic street realism (low camera, sun glare). No weapons, police or crime imagery unless the brief asks.

**Scene prompt (for generated backgrounds; composite the real product afterwards):**
> Create an original vertical [subject] campaign illustration in a cinematic coastal-city sunset style. One dominant [subject] in the foreground, confident three-quarter composition, layered urban depth with selective palm silhouettes and Art Deco or modern buildings where appropriate. A peach-to-coral horizon rises into pink and violet twilight; warm rim light meets indigo shadows, with a few believable aqua and magenta neon reflections. Semi-realistic painted rendering, clean dark edge accents, simplified distant architecture, ample clear space for a short headline. Keep the real subject and brand accurate. No game logos, game characters, or copied artwork.

## Theme 2: Underwater Sunken City (`--theme underwater`)
**Look:** a drowned city seen from below the surface. Product or subject in the lower-middle, resting on a mossy stone ledge, a toppled column or the sandy seabed. Behind: silhouettes of a submerged skyline or ruined arches fading into blue haze. Light shafts (god rays) fall from the surface at the top. The open water in the top 30-40% holds the headline. Depth: foreground coral, kelp or rubble at the edges; midground ruins; far city in haze.

| Token | Hex | Use |
|---|---|---|
| Abyss navy | #04162B | bottom, deep shadow |
| Ocean teal | #0B4F6C | mid water |
| Lagoon | #1A8FA8 | upper-mid water |
| Surface shimmer | #8FE3F0 | top light |
| Aqua-white | #E8FBFF | type |
| Bioluminescent cyan | #3FE0E8 | key word, accents (or the brand accent) |

**Type:** clean bold sans (or the brand font) in aqua-white with a soft deep-navy glow; key word cyan; one short headline, one support line, a pill CTA with a faint glow.

**Materials:** cinematic painted realism. Caustic light ripples on surfaces, drifting particles and small bubbles, soft volumetric rays, a few bioluminescent accents (jellyfish, glowing windows in the ruins). Generate the scene empty, then composite the real product with a cool rim light and a contact shadow.

**Motion notes:** slow, weightless. Open with light shafts and haze, a slow push-in or gentle descent toward the subject, parallax between coral/ruins/far city, caustics rippling in a seamless loop, particles drifting upward, small bioluminescent pulses on the beat of the cut. Keep fish and creatures small so they don't compete with the hero. No shake.

**Quality check:** product and logo stay sharp and true in color; keep the blue cast off the product itself; don't put the bright surface shimmer #8FE3F0 behind the headline or captions (pale text fails contrast): start the text zone at lagoon #1A8FA8 or darker and keep the shimmer to a thin top line and light rays; draw ruins with arches, broken columns and domes so they read as a sunken city, not a modern skyline; don't bury text in particles; no copied film or game art.

## Applying a theme
1. Confirm the user asked for it (flag, words, or profile `theme`). If not, stop; at most suggest it in one line.
2. Tell the chosen style skill (via `video-producer`) the palette, type, materials, light and motion above; they override its defaults.
3. Report `theme used` in the producer's final message. Show the palette swatches in the review page as for any palette.
