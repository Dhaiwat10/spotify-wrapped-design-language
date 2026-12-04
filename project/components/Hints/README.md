The three small white aids that tell a person what a page can do: a one-time swipe hint, a "Look around" line on a pannable scene, and pagination dots under a carousel.

## Markup

```html
<div class="w26-swipehint is-in">
  <div class="w26-swipehint__touch"><svg>…hand…</svg></div>
  <p>Swipe up for more</p>
</div>

<p class="w26-lookhint"><svg>…</svg>Look around<svg>…</svg></p>

<div class="w26-dots"><i></i><i class="is-on"></i><i></i></div>
<p class="w26-hint">Tap to explore</p>
```

## Measured

- Swipe hint: full-screen `scrim-hint`; a touch circle of radius 27 in white at 19%, growing in 300 ms starting 480 ms after the dim; a hand glyph 46 by 41; the label 20/24 weight 700 in white. It appears 3.85 s after the first page's timer completes, fades in over 267 ms and out over 283 ms.
- Look-around hint: white at 88%, 16 pt regular, arrows 16 by 15.3 with a 1.5 pt stroke, centred at (201, 477). Fades in over 670 ms; fades out over 370 ms once the person has panned for 0.6 s.
- Dots: 8 pt, 17.5 from centre to centre; active `white`, others `dot-off`.
- Inline hints ("Tap to explore", "Swipe to rip open", "Tap to change tracks") are white, body face, 16/22 or 13/16.

## Rules

- Hints are white, never the key colour: they are the interface talking, not the story.
- Show the swipe hint once per person, on the first page only.
- A hint leaves as soon as the person does the thing.
- A hint may wiggle its subject once (a collage tile turns 5 degrees, a record sleeve nudges 10 pt) when the timer completes. Once, not on a loop.
