A value that changes by rolling: the old text slides up and out while the new one comes up from below, group by group.

## Markup

```html
<p class="w26-h w26-h--date"><span class="w26-roll">3</span>:<span class="w26-roll">38</span> <span class="w26-roll">PM</span></p>
```

`W26.Roll(el, text)`.

## Measured

- Each group (hours, minutes, AM or PM) rolls on its own: 250 ms (`dur-morph`) on `ease-in-out`.
- Groups start 100 to 117 ms apart, left to right. The colon does not move.
- Date and time are display-date, 32 pt, cap height 22.

## Rules

- Roll only values that are the same kind of thing: a time to a time, a rank to a rank.
- Do not roll a hero count. Counts tick in place (see CountUp).
