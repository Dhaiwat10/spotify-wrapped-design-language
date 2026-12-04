Three ways to set a ranked top five: songs with artwork that shrinks as the rank falls, centred single-line names, and left-aligned title-and-artist pairs.

## Markup

```html
<ol class="w26-tracklist">
  <li><span class="w26-tracklist__n">1</span><img class="w26-thumb" src="…" alt="">
      <span class="w26-tracklist__text"><span class="w26-tracklist__t">Slow Orbit</span><span class="w26-tracklist__a">Kite Season</span></span></li>
</ol>

<ol class="w26-names"><li><i>1</i>Kite Season</li>…</ol>

<ol class="w26-pairs"><li><i>1</i><div><b>Saffron Sky</b><span>Kite Season</span></div></li>…</ol>
```

## Measured

**Stepped artwork.** Thumbnails are flush-stacked squares with their left edge at x 50.7: 123.3, 111, 98.7, 86.3 and 74 pt (100, 90, 80, 70, 60%). Rank numeral 18 pt regular in a 26.7 column. Title in the display face, 19 pt weight 900; artist in the body face, 17 pt regular; text 16 right of the artwork, centred on it.

**Centred names.** Display face 20 pt weight 900 (18.5 on a recap page), rank in the body face at weight 300 with a 10.3 gap, rows 37.3 apart (33.7 on a recap page).

**Pairs.** Rank 16 pt at x 24.3; title display face 16 pt weight 900 at x 43.3, cut with an ellipsis at x 330; artist body face 16 pt regular 25 below; rows 53.3 apart.

## Rules

- Artwork is square with square corners (`radius-none`) and touches its neighbours. No gaps, no shadows, no rounded thumbnails.
- Rank is always the lightest thing in the row.
- Titles never wrap in a list. Cut them with an ellipsis.
- A list is exactly five rows unless the badge has switched it to its long form.
