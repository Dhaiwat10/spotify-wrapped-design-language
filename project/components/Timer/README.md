A thin white line at the foot of a page that fills at a constant rate while the page plays, then collapses and hands over to the controls.

## Markup

```html
<div class="w26-timer" data-duration="3000"><span class="w26-timer__fill"></span></div>
<div class="w26-controls">…</div>
```

`W26.Timer(el, {duration, onDone})` returns `{stop}`. It finds `.w26-controls` in the same story and adds `.is-in` when it is done.

## Measured

- x 24 to 378, y 824 to 828: 354 by 4 pt, round ends. Fill `white`, track `track`.
- Strictly linear (`ease-linear`).
- Durations in the source: 0.8, 1.3, 1.8, 2.0, 2.5, 2.8, 3.0, 3.3, 3.8, 4.1, 4.2, 4.7, 6.0, 7.0 and 7.5 s. Each is set so the line completes just after the page's last element has arrived: 1.8 s for a headline and one line, 3 to 4 s for a page with data, 7.5 s for the staged count-up.
- On completion the line fades and thins to nothing in 110 ms. The controls start to enter immediately after.
- On a fresh page the line slides up 8 pt and fades in over 100 ms once the push has started.

## Rules

- The timer never advances the page. It only tells the person when the page has finished and reveals Next and Share. The person moves on by swiping or tapping Next.
- Pages whose main event is a count-up have no timer: the count is the timer, and the controls enter 250 ms after it ends.
- Do not show the controls before the line completes, and do not show a line and a pagination dot row on the same page.
