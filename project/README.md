Wrapped ’26 Study is a design system reverse-engineered from one screen recording of Spotify Wrapped 2026: 13,987 frames at 60 fps on a 402 by 874 pt phone. Every frame was looked at; sizes, colours and timings below were measured from those frames. It is a private study to build new work on. It is unofficial: it is not Spotify's own system, it is not affiliated with Spotify, and it ships none of Spotify's typeface, logo, artwork or copy.

## The idea in five rules

1. **One dark ground.** Every page sits on `ground` (#1C1C1C). Nothing is ever lighter than `surface` behind text.
2. **One key colour per page.** Headline, body, numbers, list rows and rules all take `key`. A chapter picks `lilac`, `coral` or `lime` and keeps it until the chapter ends.
3. **White belongs to the frame.** `white` is for chrome (top bar icons, timer, Next, Share), for hints, and for the one active row of a list. Never set a headline in white.
4. **Colour lives in the art, at the edges.** Background art is a blurred field mapped through `ramp-1` to `ramp-8`. It stays in the top band, the bottom band or the corners. The middle third of the page is ground, and text goes there.
5. **Things arrive, then hold still.** Text fades and rises once, with no overshoot, and then does not move. Only the art and the grain keep moving.

## Colour

Set the theme with `data-theme="lilac"`, `"coral"` or `"lime"` on any ancestor. Everything themed follows.

| Token | Lilac | Coral | Lime | Use |
|---|---|---|---|---|
| `key` | #968EF1 | #EB7D81 | #C9F56C | All page text and data |
| `key-glow` | #422E8E | #8F3842 | #526527 | Edge glow at its peak |
| `key-glow-rest` | #2E2454 | #382124 | #303621 | Edge glow at rest, corner glows |
| `ramp-1` … `ramp-8` | indigo to gold | maroon to ice | moss to sky | Field art only |

- Use `on-key` (#1C1C1C) for text on a `key` fill, and `on-white` for text on a white pill.
- Use `scrim-control` behind every floating control. It has no blur and no stroke.
- Use `white-muted` only for the artist half of the now-playing line and for captions.
- Do not mix two key colours on one page. The only exception is the minutes count, which steps through `tier-1`, `tier-2`, lilac `key` and lime `key` as it climbs.
- Ramp colours never colour text or controls. Card, foil, ring and chrome colours (`card-*`, `foil-*`, `ring-*`, `chrome-*`) belong to their objects and nowhere else.
- Contrast on `ground`: lilac 6.0:1, coral 6.3:1, lime 13.6:1, white 17:1.

## Type

Three roles, two hosted families. The recording's display face is a proprietary variable grotesque with wide, regular and condensed widths; this system stands in **Archivo** (width axis) for it and **Figtree** for the text face. Both load from Google Fonts.

| Role | Family token | Settings | Used for |
|---|---|---|---|
| Display | `font-display` | `font-stretch: var(--stretch-display)` (125%), weight 900 | Headlines, numbers, list rows, chips, card labels |
| Display light | `font-display` | same width, weight 450, tracking 0.05em | Eyebrows, labels, the non-data words of a stat headline |
| Condensed | `font-condensed` | `font-stretch: var(--stretch-condensed)` (62%), weight 700 to 800 | Trading card names and values, pack title, vertical lockup |
| Text | `font-body` | weight 400, 700 for data | Body, hints, now-playing, captions |

- Always pair `font-stretch` with `font-size-adjust: var(--cap-adjust)` on display and condensed text. The source face has a 0.72 em cap height; this keeps the stand-in at the measured size.
- The two giant count numerals (`display-hero`, `display-stat`) use `stretch-hero` (90%), because the source's heaviest figures are narrower than its letters.
- Headlines are `display-md` (24/29). Do not go bigger for emphasis. The only larger sizes are `display-reveal` (29), `display-row` (31), `display-date` (32), `display-tile` (41), `display-year` (50), `display-stat` (82) and `display-hero` (218), each tied to one template.
- In a sentence headline, set the data in weight 900 and the rest in `display-md-light`. Same colour, same size.
- Body is `text-body` (16/22). Bold (`text-body-strong`) marks data only: a number, a name, a day.
- Centre everything on story pages. Left-align only inside ranked lists and cards.
- Sentence case everywhere. All-caps appears only in `display-caps` card labels and the badge.

## Layout

- The frame is `frame-w` by `frame-h` (402 by 874). Build pages at that size and scale the whole frame; do not reflow.
- Top bar: 40 pt controls centred on y 88 (`bar-top` 68). Back at the left, sound at the right, the mark or the now-playing pill between.
- Bottom cluster: timer line at y 824 to 828, inset `space-6`; Next (`size-control-lg`) bottom-left; Share pill centred; badge bottom-right. All sit `controls-bottom` (24) from the edge.
- Text block: centred on y 437. A headline and its one-line body are `space-7` (27) apart.
- Lists: inset `space-4`, rank numeral at x 24, name at x 50, `size-rule` dividers. Rows are 79 high; the active row grows to 114.
- Radii: `radius-none` for covers and the pack, `radius-video` for video tiles, `radius-card` for cards and chips, `radius-arch` for the one arched corner of a trading card, `radius-pill` for every control.

## Backgrounds and grain

See **Backgrounds** for the five field kinds and how to draw them. In short: pick one field per page, keep it out of the middle, let it loop slowly (`loop-field`), and lay monochrome grain over the art at 12 fps (`loop-grain`). Never put grain over photos, covers or video.

## Motion

See **Motion** for every measured timing. The short version:

- Enter with fade and rise: `rise` (48), `dur-enter`, `ease-out`. Page titles rise `rise-title` (90).
- Stagger siblings by `stagger` (100 ms). The body line fades in alone, `stagger-body` (800 ms) after the headline, over `dur-fade`.
- Change pages with a vertical push: `dur-push`, `ease-push`. The top bar does not move.
- The timer line runs linear and ends when the page's last beat lands. Then the controls arrive.
- No bounce, no overshoot, no spring wobble anywhere. One exception is documented in Motion.

## Voice

- Second person, present or past tense, short. A teaser page is one line of five to eight words plus one short follow-up line.
- A stat page states the number, then one sentence that gives it meaning.
- Hints are white, lower-case after the first word, and name the gesture: tap, swipe, drag.
- No exclamation marks in headlines. Humour comes from the wording, not punctuation.

## What you bring

- **Your own mark.** The system shows a plain white 32 pt disc where a logo goes. Replace it with yours.
- **Your own data and media.** Covers, photos and video are yours to supply. Previews use gradient placeholders. The artist, song and album names in them are real; every number is invented.
- **Your own copy.** Sample lines here are placeholders written for this study.
- **A licence if you change fonts.** The stand-ins are open source. If you swap in another variable grotesque, reset `stretch-display`, `stretch-condensed`, `stretch-hero` and `cap-adjust` to match it.

## How to use it

1. Load `tokens.css`, then `components/bundle.css`, then `components/bundle.js`.
2. Put `data-theme` on the root and build pages from `.w26-story` (see the Story component).
3. Call `W26.mount()` once. It wires every `data-w26-*` hook; each component's page lists its hooks.

## Measured or estimated

| Measured from frames | Estimated or substituted |
|---|---|
| Colours, ramps and alphas (sampled, averaged over grain) | Typefaces (stand-ins, metrics matched) |
| Sizes, positions and radii, to about 0.3 pt | Field-art formulas (drawn to match stills, not recovered) |
| Durations and delays, to one frame (16.7 ms) | Easing curves (cubic-beziers fitted to per-frame positions) |
| Stagger, order and distance of every entrance | Card and foil gradients (stops sampled, blend guessed) |

Documented but not rebuilt as components: the intro mark animation, the globe, the 3D chrome objects, the photo panorama, the heart iris and impact flash, and the full number 1 card reveal. Their timings are in **Storyboard** and **Motion**.
