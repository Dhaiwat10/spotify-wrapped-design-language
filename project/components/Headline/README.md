The block of copy at the centre of a page: an optional eyebrow, a headline of one to three lines in the wide display face, and one or two lines of body, all in the page's key colour.

## Markup

```html
<p class="w26-eyebrow">Your club this year</p>
<h2 class="w26-h">New year, same<br>old favourites?</h2>
<h2 class="w26-h w26-h--light">You wandered through<br><b>214 genres</b></h2>
<p class="w26-body">You pressed play after midnight on <b>212 days</b>.</p>
```

Sizes: `.w26-h` 24/28.7 (display-md); `--lg` 28/33.7 for the opening line; `--reveal` 29/34 for an answer; `--sm` 20.5/24 for list titles; `--date` 32/47 over video. `.w26-eyebrow` is 16/20 in the light weight; `--strong` for a timestamp; `--rank` is the italic "#5" above a card.

## Measured (teaser template)

- The block is centred on y 437. With a two-line headline and one line of body: headline cap top at y 395, baselines at 412.3 and 441, body cap top at 468.
- Headline lines 28.7 apart. Body 16/22, starting 16 below the headline's line box.
- Eyebrow to headline: 14.
- Side margins 24; a headline line rarely exceeds 300 pt and is broken by hand for balance.

## Rules

- Emphasis is weight, never colour or size. In a sentence headline only the statistic is weight 900 and the rest is the light weight (`.w26-h--light` with `<b>`). In body copy only data is bold.
- One key colour for the whole block. No white, no second hue, no underline.
- Sentence case. Headlines carry no full stop unless they are two sentences; body lines do.
- Centre everything on a story page. Left alignment is for lists and cards only.
- Two or three short lines beat one long one. Break lines by hand.
