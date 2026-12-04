Comet-shaped streaks that fly out of a vanishing point: the background of the time-travel chapter, slow at rest and violent during a jump.

## Markup

```html
<canvas class="w26-story__art w26-story__art--sharp" data-w26-streaks></canvas>
```

`W26.Streaks(canvas, {count, cx, cy})` returns `{warp(on), stop}`.

## Measured

- Vanishing point (201, 446), a little below the screen centre.
- Each streak has a rounded head at the outer end and tapers to a point toward the centre. Its length is about the distance of its tail from the vanishing point; its width is 7 to 8% of the head's distance.
- Nested bands inside each streak take `ramp-1`, `ramp-2`, `ramp-3`, `ramp-5` and `ramp-7`, outside to core.
- At rest the streaks creep outward at 20 to 30 pt/s.
- `warp(true)`: speed ramps with the square of time for 1.1 s; tails reach 4,100 pt/s. The source holds the warp for 2.0 s.
- `warp(false)`: an ease-out stop in 200 ms.

## Rules

- Use a warp only for a jump the person asked for (choosing a year). It is the loudest motion in the system.
- Pair a warp with an edge glow pulse (see EdgeGlow) and swap the content while the streaks cover it.
- With reduced motion the streaks draw once and do not move; change the content with a plain fade.
