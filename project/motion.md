# Motion

Every figure here was read off the recording at 60 fps, one frame at a time. One frame is 16.7 ms, so durations are good to about that. Curves are cubic-beziers fitted to measured positions.

## The grammar

A page plays in a fixed order. Learn the order and most pages write themselves.

1. **Push in** (0 ms). The page slides up 874 pt. The previous page's art is cut on the first frame; the new art is already running.
2. **Hero enters.** Headline or object: fade and rise, `dur-enter`, `ease-out`.
3. **Siblings follow** at `stagger` (100 ms) each, in reading order.
4. **Body fades** `stagger-body` (about 800 ms) after the hero, opacity only, `dur-fade`, near linear.
5. **Timer runs** linear along the bottom for the page's reading time.
6. **Timer ends**, thins and fades in `dur-flash`. About 110 ms later the controls arrive: Share (fade and scale from `scale-from`), Next label (fade, rise `rise-caption`), Next disc 150 ms after that.
7. **Hint**, if the page has a gesture, a few seconds later.

Text never moves again after step 4. Art and grain never stop.

## Curves

| Token | Value | Shape | Used for |
|---|---|---|---|
| `ease-out` | cubic-bezier(0.3, 0.95, 0.85, 1) | 32% done at 83 ms, 82% at 333 ms of a 650 ms move | Every entrance |
| `ease-push` | cubic-bezier(0.24, 0.55, 0.37, 1) | Fast from the first frame, long settle | Page push |
| `ease-in-out` | cubic-bezier(0.65, 0, 0.35, 1) | Symmetric | Camera moves, chip row scroll, clock roll |
| `ease-in` | cubic-bezier(0.5, 0, 0.9, 0.4) | Accelerating | Exits: throws, drops, zoom-through |
| `ease-flip` | cubic-bezier(0.25, 0.8, 0.3, 1) | Short attack, long settle | Card flip |
| `ease-count` | cubic-bezier(0.45, 0, 0.4, 1) | Soft S | Number count |
| `ease-linear` | linear | | Timer, opacity-only fades, loops |

## Durations

| Token | Value | What it times |
|---|---|---|
| `dur-flash` | 83 ms | Timer exit, text swap out, hard state cuts |
| `dur-morph` | 250 ms | Mark to now-playing pill and back, clock digit roll, next sleeve settling |
| `dur-flip` | 320 ms | Card flip (edge-on at 67 ms) |
| `dur-push` | 380 ms | Page push, 874 pt |
| `dur-zoom` | 620 ms | Cover pop-in, camera push onto a cover |
| `dur-enter` | 650 ms | Fade and rise |
| `dur-fade` | 770 ms | Opacity-only body fade |
| `dur-glow` | 1000 ms | Glow decay after a change |
| `dur-count` | 1950 ms | Hero count from 0 |
| `stagger` | 100 ms | Between siblings |
| `stagger-body` | 800 ms | Hero to body |
| `loop-field` | 5400 ms | One cycle of field art |
| `loop-grain` | 83 ms | Grain step (12 fps) |

## Entrances by kind

| What | Move | Time |
|---|---|---|
| Headline | Fade, rise 48 | 650 ms `ease-out` |
| Page title on a recap | Fade, rise 90 | 650 ms `ease-out` |
| Text over video | Rise 50, no fade | 630 ms, stagger 100 to 117 ms |
| Body line | Fade only | 770 ms, linear |
| Cover or collage tile | Fade, scale 0.5 to 1 | 620 ms, stagger 100 ms |
| List row | Enters with its tile | Same clock as the tile |
| Card from the side | Slide in from the right | 900 ms `ease-out` |
| Share pill | Fade, scale 0.8 to 1 | 570 to 650 ms |
| Next disc | Fade, scale 0.75 to 1 | 480 ms, 150 ms after its label |

## Page push

The outgoing page was tracked across the swipe at frame 4965 onward. Its offset by frame: 0, 107, 172, 252, 338, 380, 499, 569, 630 pt, then a tail that settles around frame 23. The first frames follow the finger; release hands over to the curve. A drag that stops short of half the screen snaps back in about 300 ms.

## Timer

- 354 pt wide, 4 pt tall, round caps, white on `track`. Linear fill.
- Observed lengths: 0.8, 1.3, 1.8, 2.0, 2.6, 2.8, 3.0, 3.3, 3.8, 4.1, 4.7, 6.0, 7.0 and 7.5 s. Set it to the reading time of the page, ending on the last beat.
- A page whose hero is a count has no timer. The count is the timer.

## Counts

**Hero count** (0 to a two-digit number, 218 pt figures): 1.95 s on `ease-count`, whole numbers only, figures re-centre on each tick. Body fades in at 73% of the count. A glow in `glow-hero` breathes behind it on a 3.5 to 4 s cycle.

**Minutes count** (0 to tens of thousands, 82 pt figures): four stages on a whole-second clock.

| At | Count | Label and colour |
|---|---|---|
| 0.0 s | 0 to 500 in 1.69 s | first label, `tier-1` |
| 1.0 s | | second label, `tier-2` |
| 2.0 s | 500 to 2,000 in 0.70 s | third label, lilac `key` |
| 3.0 s | 2,000 to 10,000 in 0.68 s | fourth label, lime `key` |
| 4.0 s | 10,000 to the total in 2.0 s | |

Colour tweens in 330 to 380 ms. A label swap fades the old word out in about 100 ms and brings the new one in with fade and scale from 0.73 in 300 ms. The number does not scale. After the count, a glow blooms over 1.3 s, holds 0.6 s and decays over 2 s or more.

## Chrome

- **Now-playing pill.** Opens from the mark in 230 ms: glyph to dot, ring, widen, bars last. Closes in 180 ms. The disc settles 40, 32, 33.3, 32.7: a 1.3 pt overshoot, the only one in the system.
- **Marquee.** Holds 1.1 s, then scrolls once on a sine ease at a 40 pt/s peak. It does not loop.
- **Equaliser.** Three bars; each picks a new random height every 267 ms and ramps to it linearly.
- **Badge.** On completion: white fill, dark text, 6 pt white halo over 700 ms.

## Objects

| Object | Motion |
|---|---|
| Cover grid lens | Travels 460 pt/s. Size falls from 82 to 25 between 40 and 175 pt from the focus. Lock: 2x push in 617 ms, hold 367 ms, zoom through 2.2x and fade in 300 ms |
| Collage | Pop-in at 100 ms stagger. When the timer ends, tile 1 wiggles ±5° at scale 1.2 for 800 ms |
| Crate | Drag is 1:1 with 0.05° of tilt per point. Release: throw and fade in 170 ms. Next sleeve settles from (+8, −8, −1°) in 250 ms. Text out 83 ms, blank 130 ms, in 367 ms |
| Pack rip | Strip lifts 78 to 124 pt and turns −2° to −6° in 417 ms, floats 600 ms, leaves in 333 ms. Pack recoils to 0.87 in 450 ms, then drops off-screen in 433 ms |
| Card stack | Cards rise and scale 0.87 to 1 in 583 ms. Flip: 180° in 300 to 330 ms, perspective about 1750 pt. Swipe: fly out left in 167 ms with up to 6° of turn. Stack re-centres 4.6 pt per card in 283 ms |
| Number 1 reveal | Matte black card spins 360° in 1200 ms while scaling to 1.25, a second turn in 1100 ms scaling back; colour arrives over 1667 ms; heading, sparkles, name, body, stats and Share follow in that order |
| Year change | Chip, glow and hue cut at once. Old content fades in 83 ms without moving. Streaks burst for 470 ms. Chip row scrolls one pitch in 300 ms. Glow holds 300 ms, decays over 1000 ms. New content fades in from 280 ms to 720 ms |
| Warp | Streak speed ramps with t² over 1.1 s, holds 2.0 s, brakes in 200 ms |
| Clock roll | Hours, minutes and AM/PM roll as groups, 250 ms each, 100 to 117 ms apart. The colon stays put |
| Swipe hint | Appears 3.85 s after the timer ends. Scrim in 267 ms, out 283 ms; touch ring grows 300 ms |

## Idle

- Field art: 5 to 30 pt/s drift, loops every 3 to 5.4 s.
- Corner and edge glows: breathe on a 3.5 to 4 s cycle between `key-glow-rest` and `key-glow`.
- Floating photos: ±1 pt over about 2 s, neighbours in counter-phase.
- Grain: new pattern every 83 ms.

## Reduced motion

`bundle.js` checks `prefers-reduced-motion`. Entrances become instant, loops stop on one frame, counts jump to their final value. Keep that behaviour in anything you add.
