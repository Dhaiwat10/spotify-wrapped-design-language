The story sequence: full-height pages stacked vertically, each pushed off the top by the next, under a top bar that never moves.

## Markup

```html
<div class="w26-pager" data-w26-pager>
  <section class="w26-story" data-w26-story data-bar="none" …>…</section>
  <section class="w26-story" data-w26-story data-bar="none" …>…</section>
  <!-- one top bar for the whole pager -->
</div>
```

`W26.Pager(el, {start, onChange})` returns `{go(i), next(), prev(), index(), pages}`. Append `W26.TopBar().el` to the pager for the shared bar. A page is reset when it leaves and played from its first frame when it lands.

## Measured

- Travel: the full 874 pt. Both pages move together as one strip; there is no parallax, fade or scale.
- Time: 367 to 400 ms (`dur-push`, 380 ms) on `ease-push`. Fitted to the frames: 40% of the height after 67 ms, 70% after 133 ms, 87% after 200 ms, then a soft tail. Peak speed 4,500 to 5,500 pt/s.
- Each page carries its own background, so the art is cut by the seam as it passes.
- The incoming page starts empty. Its first element enters as the push settles; a headline that opens a page rises 85 to 108 pt (`rise-title`) instead of the usual 48.
- A drag that ends below half the height snaps back in about 300 ms.

## Rules

- Vertical only. Horizontal movement is reserved for things inside a page: card stacks, the crate, carousels, the year chips.
- Never cross-fade pages.
- Keep the top bar outside the moving strip.
