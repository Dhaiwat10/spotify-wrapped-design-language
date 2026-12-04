A stack of square record sleeves seen from the front; the person drags the front one aside to reach the next, and the title block below changes with it.

## Markup

```html
<div class="w26-crate">
  <img src="…" alt="">   <!-- back of the stack -->
  …
  <img src="…" alt="">   <!-- front sleeve: last child -->
</div>
<div class="w26-songmeta">…</div>
```

`W26.Crate(el, {meta, onChange})` returns `{next(), nudge(), index()}`.

## Measured

- Front sleeve 257 square at (72.5, 236.7), square corners.
- Each sleeve behind sits 7.3 pt higher, with a fixed jitter of up to 1 degree and 5 to 9 pt sideways that belongs to the slot, not the sleeve. Soft contact shadows (`shadow-stack`).
- Drag follows the finger one to one, tilting 0.05 degrees per point.
- On release past the threshold the sleeve accelerates away and fades in 170 ms; the next settles from 8 pt right, 8 pt up and 1 degree off in 250 ms on `ease-out`.
- The text below fades out in 83 ms, stays blank for 130 ms, and fades in over 367 ms. Opacity only.
- Hint: when the timer completes the front sleeve nudges 10 pt left, 10 pt right and back, with 1 degree of tilt, over 1.15 s, above the line "Swipe to browse" in white 13 pt.

## Rules

- The text block does not move when the sleeve changes. Only its opacity does.
- Jitter is fixed per slot so the stack does not shimmer as sleeves cycle.
- Up to about ten sleeves; show at most five edges behind the front one.
