A layer of fine monochrome noise over field art, glows and 3D renders; it gives flat gradients the texture of film and hides banding.

## Markup

```html
<i class="w26-grain"></i>   <!-- inside .w26-story, after the art; or data-grain on a Story -->
```

`W26.Grain(el)` paints a 128 px noise tile, shown at 90 px so one speck is 0.7 pt, and moves it to a random offset 12 times a second.

## Measured

- Luminance only, never coloured. Standard deviation 2.3 of 255 on `ground`, 5.5 on saturated art: the layer uses `mix-blend-mode: overlay`, which scales it with what lies beneath.
- A new pattern every 5 frames (83 ms, `loop-grain`). The art below keeps moving at 60 fps.
- Speck size 0.7 pt.

## Rules

- Grain goes on art and on type set over art. Never on photographs, album covers, video, or the chrome.
- Do not raise its opacity to make it a feature. On `ground` it should be barely visible.
- With reduced motion the pattern holds still.
