Every action on a story is a white pill with a dark bold label; the closing page alone gets a pill in the key colour.

## Markup

```html
<button class="w26-pill">Share this story</button>
<button class="w26-pill w26-pill--key">See your playlist</button>
<button class="w26-pill w26-pill--done" disabled>Added to Your Library</button>
<button class="w26-pill w26-pill--sm">Replay</button>
<button class="w26-iconbtn" aria-label="Next">…</button>
```

## Measured

- Height 48 (`size-control-lg`), side padding 24.5, fully round. "Share this story" is 163.3 wide.
- Fill `white`, label `on-white` in the body face, 16/20, weight 700.
- Key pill: fill `key`, label `on-key`. Seen in lime on the last page only.
- Done pill: fill `pill-done`, same dark label, about 210 wide. It replaces the pill it reports on, in place.
- Small pill: 32 tall. Pressed: scale 0.95 and fill `#bebebe` for 67 ms.
- Icon buttons are circles in `scrim-control`: 40 in the top bar, 48 for Next, with a 2 pt round-stroke glyph.
- Entrance in the control row: fade and scale from 0.8 over 600 ms.

## Rules

- One pill per page, centred in the control row. A page that needs two actions gets a pill and the badge, not two pills.
- Labels are a verb and its object, sentence case, no punctuation: "Share this story", "Add to Your Library".
- No outlines, no ghost buttons, no icons inside a pill, no text links.
- The key pill is for the last page of a sequence. Everywhere else the pill is white.
