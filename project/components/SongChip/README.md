A small card naming one track, pinned to a spot in a photographic scene; the chip nearest the centre of the screen lifts, darkens and picks up a neon outline, and its track plays.

## Markup

```html
<div class="w26-songchip is-active">
  <img class="w26-thumb" src="…" alt="">
  <span><b>Not Like Us</b><span>Kendrick Lamar</span></span>
</div>
```

## Measured

- 64 tall, hugs its content, corner radius 12 (`radius-card`), padding 12, thumbnail 40 with a 4 pt radius, 12 between thumbnail and text.
- Title display face 13.5 pt weight 900; artist body face 12.5 pt regular; baselines 28 and 44.3 from the top.
- At rest: white at 8% fill, no stroke.
- Active: lifts 8 pt in 190 ms on `ease-out`; fill `#1d1713`; a 3 pt violet stroke `#9279ee` with a soft glow; two coloured light spills below, pink `#ca627b` then green `#5a7129`.

## Rules

- This is the one place a rounded thumbnail appears: it is a control, not artwork.
- Only one chip is active at a time, chosen by position, not by tap.
- Use chips only over a photograph or 3D scene the person can pan. On a plain page use a list.
