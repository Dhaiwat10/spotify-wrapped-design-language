A silver foil pack with a tear strip across the top and a huge condensed title; swiping it tears the strip away and the pack drops to reveal the card stack.

## Markup

```html
<div class="w26-pack">
  <div class="w26-pack__strip"></div>
  <div class="w26-pack__body">
    <h3 class="w26-pack__title">Your<br>Top 5<br>Artists</h3>
    <span class="w26-pack__lockup">2026 <em>RECAP</em></span>
    <p class="w26-pack__caption">Card pack<span>#1-5</span></p>
  </div>
</div>
```

Add `.is-ripped` to play the opening.

## Measured

- Pack 353 by 524, square corners; tear strip 17 tall; crimped bands top and bottom.
- Foil: `foil-silver` base with a mint and teal streak through the centre, lavender fields and orchid streaks. Everything printed is `foil-ink`.
- Title: condensed face, weight 800, 130 pt, cap height 95.5, leading 0.86 (`cond-pack`).
- Lockup: condensed heavy italic, 66 pt, turned a quarter turn clockwise at the right edge; year solid, word outlined.
- Caption: display capitals 15 pt.
- Hint under the pack: white 16/22, two lines in the source, the second an aside in asterisks.

## The rip

| Time | What happens |
| --- | --- |
| 0 ms | The strip separates with a hard cut. |
| 0 to 417 ms | The strip lifts 100 pt and turns to -6 degrees on `ease-out`; the pack recoils to 0.87 (450 ms). |
| 0 to 1050 ms | A lilac beam fades in behind (450 ms), holds 600 ms. |
| 1017 ms | The strip exits upward in 333 ms; the pack falls off the bottom in 433 ms, both on `ease-in`. The beam fades over 383 ms. |
| 1017 ms on | The cards rise and scale from 0.87 to 1 over 583 ms. |

## Rules

- The pack is an object, not a button. It responds to a swipe along the strip; a tap is only a fallback.
- Nothing on the pack is in the key colour. The foil is the colour.
- One pack per sequence.
