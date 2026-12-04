The background art of every authored page: a soft intensity field drawn at low resolution, blurred, and mapped through the theme's eight-stop colour ramp, so one shape reads as nested bands of colour.

## Markup

```html
<section class="w26-story" data-theme="coral" data-w26-story data-art="rings" data-grain>…</section>
<!-- or a canvas of your own -->
<canvas class="w26-story__art" data-w26-field="blobs"></canvas>
```

`W26.FieldArt(canvas, {kind, time, animate, res})` returns `{stop, redraw, set}`. Kinds: `arcs`, `fan`, `rings`, `blobs`, `portal`. `rings` and `blobs` accept your own `shapes` list (see `W26.fields` in the bundle) through `data-art-opts` as JSON.

## How it is built

1. A field function returns 0 to 1 for each point of the 402 by 874 frame: 0 is untouched ground, 1 the hottest core.
2. The value indexes a ramp read from `--ground`, then `--ramp-1` to `--ramp-8`, at 0, 10, 24, 38, 48, 58, 72, 88 and 100%.
3. The canvas is 100 px wide and stretched to the frame with a 6 px blur (`.w26-story__art`). Nothing has a hard edge.
4. Film grain goes on top (see Grain).

The canvas reads the ramp from its own computed style, so the nearest `data-theme` decides the palette and a theme change recolours the art within a third of a second.

## Measured behaviour

| Kind | Geometry | Motion |
| --- | --- | --- |
| arcs | Two fans mirrored about the screen centre, born 160 pt from it, 68 pt pitch, widening and heating toward the edges | One pitch per 5.4 s outward, about 12 pt/s; a burst reaches 150 pt/s |
| fan | Lobes on a 112 pt pitch leaning 27 degrees, top edge from y 690 on the left to y 620 on the right | Same drift |
| rings | A ridge 210 pt wide across the top, a soft disc in the bottom-right corner, faint corner hazes | Ripple at 24 pt/s on a 72 pt pitch, a 3.0 s loop |
| blobs | Three contour "eyes" along each of two diagonal bands, top-left and bottom-right | 5 pt/s or less, reversing every 4.6 s |

## Rules

- Keep art out of the text zone. Between y 250 and y 600 the page is flat `ground`; art lives in the top quarter, the bottom third and the corners.
- One ramp per page, the one that belongs to its theme. Never mix ramps or recolour a ramp by hand.
- Art carries no information. It never sits behind body copy and never needs a text alternative.
- Art continues across consecutive pages of a chapter: change `kind` between chapters, not between pages.
- With reduced motion the field draws once and holds.
