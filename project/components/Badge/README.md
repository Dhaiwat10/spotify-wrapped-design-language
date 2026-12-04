A 48 pt circle with two lines of tiny heavy capitals that sits at the right of the control row and switches the page's list between its short and its long form.

## Markup

```html
<button class="w26-badge">TOP<b>20</b></button>
<button class="w26-badge is-on">TOP<b>20</b></button>
```

## Measured

- Circle 48, centre (358, 826). Off: fill `scrim-control`, text `white`.
- Text in the display face, weight 900: first line about 10.5 pt, second about 13.5, lines 14.3 to 15.3 apart, centred.
- On: fill `white`, text `on-white`, with a halo `glow-badge`. The fill takes 700 ms; the halo arrives in 330 ms.
- It enters with the Next circle, 160 ms after the pill.

## Rules

- Two lines, at most four characters each.
- It toggles a view. It never navigates and never shares.
