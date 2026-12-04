A collectable card for a top artist: a portrait in a chrome ring, a huge condensed name, two statistics, and a paler spine down one side carrying the year lockup; it flips to a back with four more facts.

## Markup

```html
<div class="w26-cardscene w26-cardscene--stack">
  <div class="w26-card">
    <div class="w26-card__face">
      <div class="w26-card__photo"><img src="…" alt=""></div>
      <div class="w26-card__spine">
        <span class="w26-card__disc"></span>
        <span class="w26-card__lockup">2026 <em>RECAP</em></span>
        <span class="w26-card__role">TOP ARTIST</span>
        <span class="w26-card__score">NO. 1</span>
      </div>
      <h3 class="w26-card__name">Kite Season</h3><i class="w26-card__rule"></i>
      <dl class="w26-card__stats"><div><dt>Minutes</dt><dd>20,736</dd></div>…</dl>
      <i class="w26-card__glitter"></i>
    </div>
    <div class="w26-card__face w26-card__face--back">…</div>
  </div>
  … next cards, top first …
</div>
```

`W26.CardStack(scene, {onChange})` returns `{flip(), next(), reset(), index()}`. `.w26-card--locked` is the black card before its reveal.

## Measured

- Card 325 by 455 (5 to 7). One corner is a quarter circle of radius 120 (`radius-arch`): top-left on the front, top-right on the back. The others are 12.
- Portrait: a 225 circle inset 21.5 from the top-left, in a 3.5 pt chrome ring.
- Spine: 59.6 wide beside the portrait, narrowing through an S-curve between y 170 and y 205 to 39.3. It is the card gradient with 22% white over it; everything printed on it is `card-ink`.
- Lockup on the spine: condensed, heavy, italic, 33 pt, turned a quarter turn clockwise; the year solid, the word after it outlined.
- Name: condensed, weight 700, 60/60, cap height 44, a gradient from `card-name-from` to `card-name-to`, at (17.9, 279). On the back it breaks one word per line.
- Hairline `card-rule` 40 below the name's baseline.
- Statistics: label in display capitals 9 pt (`display-caps`), value in the condensed face 30 pt (26 on the back), all `card-text`; columns 106.7 apart on the front, 129 on the back.
- Card colour: gold in the arch, through mint, sky and periwinkle to a deep indigo behind the name, violet behind the statistics, teal in the bottom-right corner (the `card-*` tokens). It does not follow the page theme.

## Motion

- Flip: 180 degrees about the vertical axis in 320 ms (`dur-flip`), edge-on after 67 ms, a short ease-in and a long settle with no overshoot. Perspective 1750 pt.
- Stack: each card behind is offset 9.2 right and 9 down; shadow `shadow-stack`.
- Deal: the top card flies off to the left in 167 ms, rising 14.5 pt and turning up to 6 degrees; the rest step forward in 283 ms.
- Number 1 reveal: the black card turns once in 1200 ms while growing to 1.25, turns again in 1100 ms while returning to 1; the colour floods in over 1667 ms; glitter and four-point sparkles (`.w26-sparkle`) arrive; the name fades over 1800 ms, the statistics over 1500 ms, the pill last. Only the stills of this are rebuilt.

## Rules

- The card has its own palette and its own condensed face. Do not restyle it per theme and do not use the condensed face anywhere else.
- The arch is always on the outer top corner, opposite the spine.
- A name is one line on the front. If it does not fit at 60 pt, reduce the size, never the width.
- Glitter and sparkles are for the number 1 card only.
