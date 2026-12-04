The two summary formats at the end of a sequence: a 9 by 16 poster built for sharing, and a horizontal carousel of dark cards that each hold one top-five list.

## Markup

```html
<div class="w26-sharecard" data-theme="coral">
  <canvas class="w26-sharecard__art" data-w26-field="rings"></canvas><i class="w26-grain"></i>
  <img class="w26-sharecard__photo" src="…" alt="">
  <div class="w26-sharecard__cols"><div><h4>Top Artists</h4><ol><li>1 Kite Season</li>…</ol></div><div>…</div></div>
  <div class="w26-sharecard__stats"><div><h4>Minutes Listened</h4><p class="w26-sharecard__big">32,481</p></div><div>…</div></div>
</div>

<div class="w26-carousel">
  <div class="w26-listcard">…title and a .w26-names list…</div>
</div>
<div class="w26-dots"><i class="is-on"></i><i></i><i></i></div>
```

## Measured

- Share card: 293.4 by 521.3 on the story page, square corners, field art top and bottom, a 171.3 square photo, two columns starting at 7.5% and 52.4% of the width. Column heading body face 13.3 regular; rows 13.3 weight 700, 15.67 apart; the two totals in the display face at 22 pt.
- Carousel: cards 322 wide, 16 apart, 40 from the screen edge, so 24.5 pt of the next card shows. Snaps card by card.
- List card: `radius-card`, a 1 pt `card-stroke` edge, a diagonal band of the theme's `ramp-2` across a dark body, the list set bottom-up from 18 pt above the edge.
- Dots below: 8 pt, active white.
- Closing page: the poster, then a row of destinations, then the key-colour pill.

## Rules

- The share card must read without the app around it: no chrome, no hints, no timer.
- It uses one theme and that theme's art, like any page.
- The carousel is the only horizontal scroll of pages inside a story. Always pair it with dots.
