# Backgrounds

All background art is one idea: a soft intensity field, mapped through an eight-stop colour ramp, sitting on `ground`. Low intensity shows `ramp-1` (a dark halo that melts into the ground). High intensity climbs through the ramp to `ramp-8` at the hottest core. The result looks like a thermal image or a contour map with blurred bands.

## The ramps

| Stop | Lilac | Coral | Lime |
|---|---|---|---|
| `ramp-1` | #2B234B indigo halo | #4F262A maroon halo | #2C4423 moss halo |
| `ramp-2` | #5138C7 violet | #A03936 red | #4E792A green |
| `ramp-3` | #6A82DF periwinkle | #B76038 orange | #856A3D rust |
| `ramp-4` | #6BA584 teal | #849B3D olive | #C34D5F red |
| `ramp-5` | #568320 green | #3AD457 green | #A85597 magenta |
| `ramp-6` | #6F9B41 leaf | #2EAF9B teal | #7E69F0 violet |
| `ramp-7` | #BDEFE8 mint | #4891EE blue | #A1BCF8 periwinkle |
| `ramp-8` | #E3C976 gold | #A9FFFA ice | #B5E4FB sky |

The ramp never matches the key colour's hue all the way through. That is the point: lilac pages glow gold and green at their cores, coral pages glow blue, lime pages glow violet and red.

## Five field kinds

`W26.FieldArt(canvas, { kind })` draws all of them.

| Kind | What it looks like | Where it was used |
|---|---|---|
| `arcs` | Concentric ripples born at the top and bottom edges, drifting toward the middle and fading | Teaser pages, the closing lockup |
| `rings` | A huge ring crossing the top and a disc rising from a bottom corner, bands contracting slowly | Stat pages, playlist pages |
| `blobs` | Nested contour "eyes" strung along a diagonal, undulating | Tally pages, album pages |
| `fan` | Leaning petals across the top band, pitch about 112 pt | Listening-age teaser |
| `portal` | A stadium outline, 315 by 607, with bands following its contour and a colour wave running round it | The portal page |

Two lighter treatments use no field at all:

- **Corner glows** (`.w26-glows`): two or three large radial glows in `key-glow-rest`, in opposite corners.
- **Edge glow** (`.w26-edgeglow`): an inner glow that hugs the screen edge, 16 pt on the sides and 35 pt at the bottom, pulsing to `key-glow` on a change.

## Placement rules

- Keep the band between y 300 and y 600 clear. If art must pass behind text, dim it to about 12% first.
- One field kind per page. Consecutive pages in a chapter may share one running field; the art then carries across the push.
- Art does not react to touch. It loops on its own clock (`loop-field`).
- Blur is part of the look. Draw the field at low resolution and let it scale up; do not sharpen it.

## Grain

Monochrome noise, one to two device pixels, laid over the art with an overlay blend. It re-rolls 12 times a second (`loop-grain`). Measured strength: a standard deviation of about 2.5 of 255 on dark areas and 3 to 5.5 on colour.

- Grain goes on field art and on text set over it in authored scenes.
- Grain never goes on photos, album covers, video or the control chrome.

## Video and photos

- Full-bleed video gets `scrim-video-top` to `scrim-video` from 10% to 64% of the height, so text sits on near-black.
- A video tile inside a page uses `radius-video`. A cover is always square with `radius-none`.
- Photos arrive sharp, then blur and take top and bottom scrims before text appears.

## Streaks

The warp scene swaps the field for comet streaks radiating from a vanishing point at (201, 446): rounded head, tail tapering to a point, width 7 to 8% of the head's distance from centre. Idle drift is 20 to 30 pt/s. In warp, tails reach 4100 pt/s. `W26.Streaks(canvas)` returns `warp(on)` to switch between the two.
