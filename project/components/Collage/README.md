Five covers thrown together above a top-five list: either five equal squares overlapping, or five that shrink with rank and lean a few degrees each.

## Markup

```html
<div class="w26-collage w26-collage--tilt">
  <img src="…" alt="" data-reveal="tile">   <!-- rank 1 first -->
  … five in all …
</div>
```

`--grid` for the straight version. Tiles carry `data-reveal="tile"` so `W26.Reveal` pops them in.

## Measured

**Tilted.** Sizes 160, 150, 121, 97.5 and 96.5 pt. Rotations +0.5, +5.7, -3.0, -1.6 and +2.7 degrees. Stacking follows rank: number 5 is on top.

**Straight.** Five 136 pt squares, no rotation, overlapping; stacking order 3, 1, 2, 4, 5 from the back.

- Each tile pops in: scale 0.5 to 1 with a fade, 620 ms on `ease-out`, exactly 100 ms after the one before. The matching list row enters with its tile.
- When the timer line completes, the first tile wiggles once to show it can be tapped: plus and minus 5 degrees at scale 1.2 over 800 ms.
- Recap page: title in display-sm with its baseline near y 160, the collage, a five-row list, then Share and the TOP badge.

## Rules

- Square corners, no borders, no shadows. Overlap does the separating.
- Tilts are small and fixed. Do not randomise them on each visit.
- Five tiles. Fewer looks broken; more hides the first.
