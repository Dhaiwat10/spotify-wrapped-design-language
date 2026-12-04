The page itself: a 402 by 874 pt frame on `ground`, one key colour for all its copy, and a fixed set of white controls that arrive only after the page has said its piece.

## Markup

```html
<section class="w26-story" data-theme="coral" data-w26-story data-w26-play
         data-art="rings" data-grain data-now="From the Start|Laufey"
         data-timer="3000" data-next data-share="Share this story" data-badge="TOP|20">
  <div class="w26-story__body">
    <p class="w26-eyebrow" data-reveal>Your top song</p>
    <h2 class="w26-h" data-reveal>From the Start</h2>
    <p class="w26-body" data-reveal="fade">You played it <b>212 times</b>.</p>
  </div>
</section>
```

`W26.Story(el)` builds the chrome from the attributes; `W26.play(el)` runs the page from its first frame. Attributes: `data-art`, `data-glows`, `data-grain`, `data-now="Title|Artist"`, `data-bar="none"`, `data-timer` (ms), `data-next`, `data-share`, `data-cta`, `data-badge="TOP|20"`, `data-dots="2/4"`. Body alignment: `.w26-story__body` centres on y 437; `--top` starts at y 142; `--bottom` ends 152 pt above the bottom; `--count` puts a count label's baseline at y 275.

## Anatomy (points from the top-left)

| Part | Position | Size |
| --- | --- | --- |
| Back | centre (32, 88) | 40 circle, `scrim-control`, chevron 10.7 by 19.3, 2 pt stroke |
| Mark or now-playing pill | centre (201, 88) | 32 disc, or pill 38.7 tall and up to 230 wide |
| Sound | centre (370, 88) | 40 circle |
| Copy | centred on y 437 | 24 pt side margins |
| Timer line | x 24 to 378, y 824 to 828 | 4 thick, round ends |
| Next | circle at (20, 802), label 12 above | 48 circle, label 11 pt |
| Share pill | centred, y 802 to 850 | 48 tall, 24.5 side padding |
| Badge | centre (358, 826) | 48 circle |

## Rules

- Everything the person reads is in `key`. White is for the chrome, hints and the one active row of a list. Never set body copy in white.
- One theme per chapter. Consecutive pages share it; a new chapter may change it.
- Copy over video or a photograph needs `.w26-scrim` under it. The scrim starts at 10% of the height and reaches 0.87 at 64%.
- The controls enter last: pill (fade and scale from 0.8, 600 ms), Next label (fade and 8 pt rise), then the Next circle and badge 160 ms later. They appear when the timer line completes, never before.
- The top bar does not move during a page change.
- The plain white disc stands in for the product mark. This study does not include the logo: place your own mark in the 32 pt disc.
