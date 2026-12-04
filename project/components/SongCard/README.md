The page for a single song or album: a large square cover, then a label, the title, the artist and one sentence of data, stacked and centred.

## Markup

```html
<img class="w26-cover" src="…" alt="Slow Orbit by Kite Season">
<div class="w26-songmeta">
  <p class="w26-eyebrow">Your top song</p>
  <h2 class="w26-h">Slow Orbit</h2>
  <p class="w26-body w26-body--strong">Kite Season</p>
  <p class="w26-body">You played it <b>212 times</b>.</p>
</div>
```

## Measured

- Cover: 338 square (`size-cover`), 32 from each side, square corners.
- Baselines below it: label at y 577, title at 612, artist at 643, body at 689 and 711.
- Label 16 pt light display; title display-md, up to two lines; artist body face 17 pt weight 700; body 16/22 with bold data.
- Order of arrival, exactly 100 ms apart: label, cover, title, artist. Body fades in 650 ms after the first.
- On the first-song page the cover instead fades and scales from 0.5 over 580 ms, and the three text blocks rise 46 to 50 pt with no fade.

## Rules

- The cover is the only image on the page and the only thing not in the key colour.
- Never round, tilt, frame or shadow a hero cover.
- One sentence of data. Bold the numbers and names in it, nothing else.
- Start the song when the page lands and open the now-playing pill with it.
