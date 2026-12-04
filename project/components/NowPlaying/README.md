The centre of the top bar: a plain white disc while nothing plays, a dark pill with a three-bar equaliser, the track title in bold and the artist in grey when a page starts a song.

## Markup

```html
<div class="w26-nowplaying">
  <span class="w26-eq"></span>
  <span class="w26-nowplaying__text"><span><b>Slow Orbit</b><span> · Kite Season</span></span></span>
</div>
<div class="w26-nowplaying is-closed"></div>   <!-- the mark -->
```

`W26.NowPlaying(el)` returns `{open(title, artist), close(), toggle()}`. `W26.Equalizer(el)` and `W26.Marquee(el)` are also available on their own.

## Measured

- Pill: 38.7 tall, hugs its text between 196 and 230 wide, fill `scrim-control`, padding 13 left and 12.3 right, 10 between equaliser and text.
- Text: 13/16, title weight 700 in white, then " · " and the artist at weight 400 in `white-muted`.
- Equaliser: three bars 2.67 wide and 2.67 apart. Each takes a new random height between 3 and 14.7 every 267 ms and ramps to it linearly.
- Opening: disc to pill in 250 ms (`dur-morph`), the width growing at a steady rate, the bars arriving in the last 50 ms. Closing takes 180 ms.
- On closing, the disc settles 40, 32, 33.3, 32.7: a 1.3 pt overshoot, the only one in the whole system. It is not rebuilt here; the disc simply lands.
- Overflowing text holds for 0.7 to 1.1 s, slides to its end on a sine ease at 26 pt/s on average (40 at the peak), and stops. It does not loop. A 10 pt fade marks only the side that is clipped.

## Rules

- Open the pill only when sound actually starts; close it when the page that started the sound leaves.
- Never put anything but a track in it.
