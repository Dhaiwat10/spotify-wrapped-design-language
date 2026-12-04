The quiet background: soft light in the key colour's family at the corners of a page, and an inner glow that follows the screen edge and flares when the theme changes.

## Markup

```html
<section class="w26-story" data-theme="coral">
  <div class="w26-glows"></div>      <!-- corner light, at rest -->
  <i class="w26-edgeglow"></i>       <!-- inner edge glow; add .is-peak to flare -->
  …
</section>
```

## Measured

- Corner glows: `key-glow-rest` fading to nothing over 150 to 170 pt, brighter (`key-glow`) in the bottom-right corner. No hard shapes.
- Edge glow: follows a 40 pt screen corner radius; falls off over 16 pt at the sides and 35 pt at the bottom. Peak colour `key-glow`, resting colour `key-glow-rest`.
- At a theme change the glow cuts to its peak with the new hue, holds 300 ms, then decays over 1000 ms (`dur-glow`).
- The lime corner glow breathes on a 3.8 s cycle in the source; that is not rebuilt here.

## Rules

- Use glows where a page shows an object or a card: trading cards, the year browser, reveal pages. Use field art for pages that are only type.
- A glow is always the page's own key hue, darkened. Never a second colour.
- Flare the edge glow only together with a theme change.
