A horizontal row of year chips where the chosen one is filled with the key colour and always sits in the centre; choosing another changes the page's theme and content in one beat.

## Markup

```html
<div class="w26-chips">
  <div class="w26-chips__row">
    <button class="w26-chip">2018</button>
    <button class="w26-chip" aria-pressed="true">2019</button>
    <button class="w26-chip">2020</button>
  </div>
</div>
```

`W26.YearChips(el, {start, themes, themeTarget, onChange})` returns `{select(i), index()}`. It sets `data-theme` on the nearest `.w26-story` and flares its `.w26-edgeglow`.

## Measured

- Chip: 32 tall (`size-control-sm`), side padding 12.3, fully round, 82 to 84 pt from one chip's centre to the next.
- Unselected: fill `scrim-control`, label display face 14 pt weight 400, near white. Selected: fill `key`, label `on-key`, weight 900.
- The theme rotates lilac, coral, lime with the index of the year.
- Year numeral: display-year, digit height 36, at `stretch-display`.

## The change, frame by frame

| Time | What happens |
| --- | --- |
| 0 ms | Chip fill, edge glow and hue cut to the new theme. No cross-fade. |
| 0 to 83 ms | Old content fades out where it stands. |
| 0 to 470 ms | Streaks burst outward and ease back. |
| 0 to 300 ms | The row scrolls one pitch on `ease-in-out`; the glow holds its peak. |
| 280 to 720 ms | New content fades in over 430 ms; the picture also scales from 0.93. |
| 300 to 1300 ms | The edge glow decays to rest. |

## Rules

- The hue never tweens. It cuts, and the glow makes the cut feel intended.
- The selected chip is the centre of the screen. The row moves, the selection does not.
- Use the three themes in order. Do not assign a theme to a meaning (no "red for old").
