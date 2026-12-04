A full-screen grid of album covers, dim and small, with a lens of full-size covers roaming across it; when the page is ready the lens locks on one cover and the camera flies through it into the next page.

## Markup

```html
<div class="w26-covergrid"></div>
```

`W26.CoverGrid(el, {covers, onDone})` returns `{lock(index), reset(), stop()}`. `covers` is a list of image URLs; without it the grid shows placeholders.

## Measured

- Five columns on an 82 pt pitch (`size-cover-grid`), centred; eleven rows.
- A resting cover is drawn at 25 pt and 11 to 14% opacity. Within 40 pt of the lens it is the full 82; from 40 to 175 pt it is 82 minus 0.42 times the distance beyond 40.
- The lens travels at about 460 pt/s from cover to cover.
- Lock: the lens settles on the chosen cover; the camera pushes in to 2x over 617 ms (`dur-zoom`) on `ease-in-out` so the cover is 197 wide; holds 367 ms; then scales a further 2.2x while fading out in 300 ms with a quadratic ease-in.
- Behind the grid: `ground` with a maroon vignette creeping in from the corners (`key-glow-rest`, coral theme).
- The next page (video in the source) is revealed by the fade. An impact flash may follow: 5 white frames, 8 inverted, then a 50% dim.

## Rules

- The grid is anticipation. Keep it under five seconds and always end it on one cover.
- The chosen cover must be the subject of the next page.
- No text over the grid except the top bar.
- With reduced motion show the grid still, with the chosen cover at full size, then cut.
