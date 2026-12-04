A ranked list of five names in the large display face, separated by hairlines; one row is active, which turns it white, makes it taller and swaps its play triangle for an equaliser.

## Markup

```html
<ol class="w26-ranklist">
  <li class="is-active">
    <span class="w26-ranklist__n">1</span>
    <span class="w26-ranklist__t">Jazz Pop</span>
    <svg class="w26-ranklist__icon" viewBox="0 0 15 17.3"><path d="M0 0l15 8.65L0 17.3z"/></svg>
    <span class="w26-eq w26-eq--row"></span>
    <span class="w26-ranklist__hint">Tap to change tracks</span>
  </li>
  <li>…</li>
</ol>
```

## Photo rows

Add `w26-ranklist--photos` for a list of people, such as top artists: each row carries a round picture between the rank and the name, and no row is active.

```html
<ol class="w26-ranklist w26-ranklist--photos">
  <li>
    <span class="w26-ranklist__n">1</span>
    <span class="w26-thumb" style="background-image:url(…)"></span>
    <span class="w26-ranklist__t">Laufey</span>
  </li>
  <li>…</li>
</ol>
```

Rows are 106 tall, pictures 88 across and fully round, names 22 pt so a fourteen-letter name fits. This variant was composed for the showcase film from the list and the thumb; it was not measured from the recording.

## Measured

- List 370 wide, 16 from each screen edge. Title above it in display-sm, cap top at y 219.
- Rules 1 pt (`size-rule`) in `key`, full list width.
- Row: 79 from rule to rule. Name cap top 32 below the rule, cap height 22, 24 below it to the next rule.
- Rank numeral: body face, 24 pt, weight 400, centred at x 28. Name: display-row, 31 pt weight 900, starting at x 50.
- Play triangle 15 by 17.3, right edge at x 383.
- Active row: 114 tall; name, numeral, hint and both bounding rules in `white`; hint 13.5 pt, baseline 20 below the name's.
- Row equaliser: three bars 4 wide and 4 apart stepping through 4, 10, 16 and 22 every 250 ms.
- Rows enter one by one, 100 ms apart, each rising 48 pt.

## Rules

- The active row is not bigger type. It is the same size in white, with more room.
- The numeral is deliberately light against the heavy name. Do not bold it.
- Five rows. A longer list becomes a TrackList or a carousel card.
- Exactly one row is active while the page is on screen.
