The giant number of a statistics page, counting up from zero; on the minutes page it climbs in four stages while a praise word and the colour of the whole block step up with it.

## Markup

```html
<div class="w26-count">
  <p class="w26-label">Your taste, in years</p>
  <p class="w26-hero" data-w26-count="64">0</p>
</div>

<div class="w26-count">
  <p class="w26-label w26-label--praise" data-count-label>Solid</p>
  <p class="w26-hero w26-hero--stat" data-w26-count="32481" data-preset="minutes">0</p>
  <p class="w26-h">minutes listened</p>
</div>
```

`W26.CountUp(el, {to, duration, stages, tiers, format, onDone})`. `W26.CountUp.minutes(final, labels)` returns the measured stages and tiers. `W26.play(story)` starts every `[data-w26-count]` on the page.

## Measured: single count

- Label 20 pt light, baseline at y 275. Number 40 below: figure height 160, `stretch-hero`, about two thirds of the screen wide, proportional figures, re-centred on every tick. Body 40 below the number.
- 0 to 64 in 1.95 s (`dur-count`) on `ease-count`. Whole numbers only.
- Body fades in at 73% of the count. The controls enter 250 ms after it ends. The page has no timer line.
- A halo `glow-hero` sits behind the number and breathes: 1.4 s up, 0.5 s hold, down.

## Measured: staged count

| Clock | Number | Word and colour |
| --- | --- | --- |
| 0.0 s | 0 to 500 in 1.69 s | "Solid", `tier-1` |
| 1.0 s | | "Well done", `tier-2` |
| 2.0 s | 500 to 2,000 in 0.70 s | "Superb", lilac `key` |
| 3.0 s | 2,000 to 10,000 in 0.68 s | "Outstanding", lime `key` |
| 4.0 s | 10,000 to the total in 2.0 s | |

- About 0.3 s of rest between stages. Colour changes take 350 ms and apply to number, word and unit together.
- The word swaps by fading out in 100 ms; the new one fades in and scales from 0.73 in 300 ms. The number never scales.
- Number: 82 pt, figure height 60. Word 21 pt at weight 500, 52 above the number. Unit in display-md, 54 below.
- Half a second after the total lands, the number blooms: `glow-hero` rises over 1.3 s, holds 0.6 s, fades slowly.
- The timer line (7.47 s) completes 1.4 s after the count; the body copy fades in after that.

## Rules

- One counting number per page.
- Count only to a real total. Never loop or replay it without the person asking.
- Thousands take a comma. No decimals, no abbreviations (32,481, not 34.7K).
- With reduced motion the final number and the last tier are shown at once.
