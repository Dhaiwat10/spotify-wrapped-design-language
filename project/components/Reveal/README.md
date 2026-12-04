How anything arrives on a page: a small set of entrances with fixed distances, one curve, and a strict order.

## Markup

```html
<h2 class="w26-h" data-reveal>Headline</h2>            <!-- rise: fade and 48 pt up -->
<h2 class="w26-h" data-reveal="title">Headline</h2>    <!-- the first headline of a fresh page: 90 pt -->
<p class="w26-body" data-reveal="fade">Body</p>        <!-- opacity only, starts 800 ms in -->
<img data-reveal="tile" style="--tilt: 5.7deg">        <!-- collage tile: scale from 0.5 -->
<button class="w26-pill" data-reveal="scale">…</button>
<h2 data-reveal="pop">Over video</h2>                  <!-- no fade: appears and stays -->
```

`W26.Reveal(root, {stagger, delay})` plays every `[data-reveal]` under `root` in DOM order. `data-delay` (ms) overrides one element's start. `W26.Reveal.reset(root)` returns them to their first frame.

## Measured

| Entrance | What moves | Time and curve |
| --- | --- | --- |
| rise | opacity 0 to 1, 48 pt up (`rise`) | 650 ms (`dur-enter`), `ease-out` |
| title | opacity, 85 to 108 pt up (`rise-title`) | 650 ms, `ease-out` |
| fade | opacity only | 770 ms (`dur-fade`), near linear |
| scale | opacity, scale 0.8 to 1 (`scale-from`) | 600 ms, `ease-out` |
| tile | opacity, scale 0.5 to 1, keeps its tilt | 620 ms, `ease-out` |
| slide | opacity, 320 pt in from the right | 900 ms, `ease-out` |
| pop | appears with no fade; in the source it also rises 50 pt | 630 ms |

- `ease-out` is fitted to the frames: 32% of the way after 83 ms, 55% after 167 ms, 82% after 333 ms, 96% after 500 ms.
- Siblings start 100 ms apart (`stagger`): title, then cover, then song, then artist; list row by list row.
- Body copy and data do not travel. They fade, starting about 800 ms after the first element (`stagger-body`).
- Chrome comes last, after the timer line (see Story and Timer).

## Rules

- Nothing overshoots, bounces or springs. Things decelerate into place and stop.
- Primary things move and fade; secondary things only fade. Do not make body copy travel.
- Text over video or a photograph pops: an opacity fade over moving footage looks like a rendering fault.
- Things leave faster than they arrive: 83 ms for content at a theme change, 110 ms for the timer line.
- With reduced motion every element is simply present.
