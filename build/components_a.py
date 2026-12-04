"""Backgrounds, the story frame, and the entrance grammar."""
C = {}
REPLAY = '<p class="w26-note"><button class="w26-pill w26-pill--sm" data-w26-replay>Replay</button></p>'

C["FieldArt"] = dict(group="Backgrounds", height=530, width=960, subtitle="Blurred intensity fields mapped through the theme ramp",
body="""
<div class="col"><section class="w26-story w26-story--half" data-w26-story data-art="arcs" data-grain data-bar="none"><div class="w26-story__body"><h2 class="w26-h">arcs</h2><p class="w26-body">Mirrored crescents travel out<br>to the top and bottom edges.</p></div></section><p class="cap">arcs · lilac</p></div>
<div class="col"><section class="w26-story w26-story--half" data-w26-story data-art="fan" data-grain data-bar="none"><div class="w26-story__body"><h2 class="w26-h">fan</h2><p class="w26-body">Leaning lobes rise out<br>of the bottom edge.</p></div></section><p class="cap">fan · lilac</p></div>
<div class="col"><section class="w26-story w26-story--half" data-theme="coral" data-w26-story data-art="rings" data-grain data-bar="none"><div class="w26-story__body"><h2 class="w26-h">rings</h2><p class="w26-body">Broad bands sweep through<br>two opposite corners.</p></div></section><p class="cap">rings · coral</p></div>
<div class="col"><section class="w26-story w26-story--half" data-theme="lime" data-w26-story data-art="blobs" data-grain data-bar="none"><div class="w26-story__body"><h2 class="w26-h">blobs</h2><p class="w26-body">Nested contours undulate<br>along two diagonals.</p></div></section><p class="cap">blobs · lime</p></div>
""",
readme="""
The background art of every authored page: a soft intensity field drawn at low resolution, blurred, and mapped through the theme's eight-stop colour ramp, so one shape reads as nested bands of colour.

## Markup

```html
<section class="w26-story" data-theme="coral" data-w26-story data-art="rings" data-grain>…</section>
<!-- or a canvas of your own -->
<canvas class="w26-story__art" data-w26-field="blobs"></canvas>
```

`W26.FieldArt(canvas, {kind, time, animate, res})` returns `{stop, redraw, set}`. Kinds: `arcs`, `fan`, `rings`, `blobs`, `portal`. `rings` and `blobs` accept your own `shapes` list (see `W26.fields` in the bundle) through `data-art-opts` as JSON.

## How it is built

1. A field function returns 0 to 1 for each point of the 402 by 874 frame: 0 is untouched ground, 1 the hottest core.
2. The value indexes a ramp read from `--ground`, then `--ramp-1` to `--ramp-8`, at 0, 10, 24, 38, 48, 58, 72, 88 and 100%.
3. The canvas is 100 px wide and stretched to the frame with a 6 px blur (`.w26-story__art`). Nothing has a hard edge.
4. Film grain goes on top (see Grain).

The canvas reads the ramp from its own computed style, so the nearest `data-theme` decides the palette and a theme change recolours the art within a third of a second.

## Measured behaviour

| Kind | Geometry | Motion |
| --- | --- | --- |
| arcs | Two fans mirrored about the screen centre, born 160 pt from it, 68 pt pitch, widening and heating toward the edges | One pitch per 5.4 s outward, about 12 pt/s; a burst reaches 150 pt/s |
| fan | Lobes on a 112 pt pitch leaning 27 degrees, top edge from y 690 on the left to y 620 on the right | Same drift |
| rings | A ridge 210 pt wide across the top, a soft disc in the bottom-right corner, faint corner hazes | Ripple at 24 pt/s on a 72 pt pitch, a 3.0 s loop |
| blobs | Three contour "eyes" along each of two diagonal bands, top-left and bottom-right | 5 pt/s or less, reversing every 4.6 s |

## Rules

- Keep art out of the text zone. Between y 250 and y 600 the page is flat `ground`; art lives in the top quarter, the bottom third and the corners.
- One ramp per page, the one that belongs to its theme. Never mix ramps or recolour a ramp by hand.
- Art carries no information. It never sits behind body copy and never needs a text alternative.
- Art continues across consecutive pages of a chapter: change `kind` between chapters, not between pages.
- With reduced motion the field draws once and holds.
""")

C["Grain"] = dict(group="Backgrounds", height=350, width=900, subtitle="Monochrome film grain over art, 12 frames a second",
css=".crop { height: 262px; } .crop > .w26-story { top: 0; }",
body="""
<div class="col"><div class="crop"><section class="w26-story" data-theme="coral" data-w26-story data-art="rings" data-bar="none"></section></div><p class="cap">Art alone</p></div>
<div class="col"><div class="crop"><section class="w26-story" data-theme="coral" data-w26-story data-art="rings" data-grain data-bar="none"></section></div><p class="cap">With grain</p></div>
""",
readme="""
A layer of fine monochrome noise over field art, glows and 3D renders; it gives flat gradients the texture of film and hides banding.

## Markup

```html
<i class="w26-grain"></i>   <!-- inside .w26-story, after the art; or data-grain on a Story -->
```

`W26.Grain(el)` paints a 128 px noise tile, shown at 90 px so one speck is 0.7 pt, and moves it to a random offset 12 times a second.

## Measured

- Luminance only, never coloured. Standard deviation 2.3 of 255 on `ground`, 5.5 on saturated art: the layer uses `mix-blend-mode: overlay`, which scales it with what lies beneath.
- A new pattern every 5 frames (83 ms, `loop-grain`). The art below keeps moving at 60 fps.
- Speck size 0.7 pt.

## Rules

- Grain goes on art and on type set over art. Never on photographs, album covers, video, or the chrome.
- Do not raise its opacity to make it a feature. On `ground` it should be barely visible.
- With reduced motion the pattern holds still.
""")

C["Streaks"] = dict(group="Backgrounds", height=560, subtitle="Comet streaks from a vanishing point, with a warp",
body="""
<div class="col"><section class="w26-story w26-story--half" data-w26-story data-grain data-bar="none"><canvas class="w26-story__art w26-story__art--sharp" data-w26-streaks id="st"></canvas><div class="w26-story__body"><p class="w26-label">Travelling back to</p><p class="w26-hero w26-hero--year">2019</p></div></section>
<p class="cap"><button class="w26-pill w26-pill--sm" id="warp">Warp</button></p></div>
""",
script="""
var on = false, btn = document.getElementById('warp'), cv = document.getElementById('st');
btn.addEventListener('click', function () { on = !on; if (cv.__w26 && cv.__w26.warp) cv.__w26.warp(on); btn.textContent = on ? 'Stop' : 'Warp'; });
""",
readme="""
Comet-shaped streaks that fly out of a vanishing point: the background of the time-travel chapter, slow at rest and violent during a jump.

## Markup

```html
<canvas class="w26-story__art w26-story__art--sharp" data-w26-streaks></canvas>
```

`W26.Streaks(canvas, {count, cx, cy})` returns `{warp(on), stop}`.

## Measured

- Vanishing point (201, 446), a little below the screen centre.
- Each streak has a rounded head at the outer end and tapers to a point toward the centre. Its length is about the distance of its tail from the vanishing point; its width is 7 to 8% of the head's distance.
- Nested bands inside each streak take `ramp-1`, `ramp-2`, `ramp-3`, `ramp-5` and `ramp-7`, outside to core.
- At rest the streaks creep outward at 20 to 30 pt/s.
- `warp(true)`: speed ramps with the square of time for 1.1 s; tails reach 4,100 pt/s. The source holds the warp for 2.0 s.
- `warp(false)`: an ease-out stop in 200 ms.

## Rules

- Use a warp only for a jump the person asked for (choosing a year). It is the loudest motion in the system.
- Pair a warp with an edge glow pulse (see EdgeGlow) and swap the content while the streaks cover it.
- With reduced motion the streaks draw once and do not move; change the content with a plain fade.
""")

C["EdgeGlow"] = dict(group="Backgrounds", height=600, width=760, subtitle="Tinted light at the corners and edges of the screen",
body="""
<div class="col"><section class="w26-story w26-story--half" data-w26-story data-glows data-grain data-bar="none"><i class="w26-edgeglow"></i><div class="w26-story__body"><h2 class="w26-h">Lilac</h2></div></section></div>
<div class="col"><section class="w26-story w26-story--half" data-theme="coral" data-w26-story data-glows data-grain data-bar="none"><i class="w26-edgeglow"></i><div class="w26-story__body"><h2 class="w26-h">Coral</h2></div></section></div>
<div class="col"><section class="w26-story w26-story--half" data-theme="lime" data-w26-story data-glows data-grain data-bar="none"><i class="w26-edgeglow"></i><div class="w26-story__body"><h2 class="w26-h">Lime</h2></div></section></div>
<p class="w26-note"><button class="w26-pill w26-pill--sm" id="pulse">Pulse</button></p>
""",
script="""
document.getElementById('pulse').addEventListener('click', function () {
  var g = document.querySelectorAll('.w26-edgeglow');
  g.forEach(function (e) { e.classList.add('is-peak'); });
  setTimeout(function () { g.forEach(function (e) { e.classList.remove('is-peak'); }); }, 300);
});
""",
readme="""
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
""")

C["Portal"] = dict(group="Backgrounds", height=530, subtitle="A capsule window with a double neon outline",
body="""
<div class="col"><section class="w26-story w26-story--half" data-theme="lime" data-w26-story data-art="portal" data-grain data-bar="none"><div class="w26-portal"></div><div class="w26-story__body"><h2 class="w26-h">One artist<br>opened a door<br>and you walked<br>right through</h2><p class="w26-body">Step inside.</p></div></section></div>
""",
readme="""
A tall capsule outlined twice in neon, with ramp-coloured bands radiating from it: a frame that turns one page into a doorway.

## Markup

```html
<section class="w26-story" data-theme="lime" data-w26-story data-art="portal" data-grain>
  <div class="w26-portal"></div>
  <div class="w26-story__body">…</div>
</section>
```

## Measured

- Outline centre line from (46.3, 140.7) to (361.5, 748): 315.2 by 607.3 pt, corner radius half the width.
- Two strokes: 4 pt inside in violet `#7b61e2`, 6 pt outside in red `#e03639`, with a 10 pt outer falloff. About 16 pt in total.
- Outside, blurred bands follow the contour and fade by 150 pt (FieldArt kind `portal`), using the lime ramp. A colour wave runs from the top down both sides at about 200 pt/s.
- Inside is flat `ground`. Up to six lines of headline and one line of body sit inside it.
- The portal does not open or zoom. The page leaves by the ordinary push.

## Rules

- One portal per story sequence, at the moment a chapter turns.
- Text stays inside the capsule with at least 24 pt to the outline.
""")

C["Story"] = dict(group="Story frame", height=580, width=760, subtitle="The 402 by 874 page and its fixed chrome",
body="""
<div class="col"><section class="w26-story w26-story--half" data-w26-story data-w26-play data-art="arcs" data-grain data-now="Slow Orbit|Kite Season" data-timer="3000" data-next data-share="Share this story" data-badge="TOP|20"><div class="w26-story__body"><p class="w26-eyebrow" data-reveal>Your top song</p><h2 class="w26-h" data-reveal>Slow Orbit</h2><p class="w26-body" data-reveal="fade">You played it <b>212 times</b>.</p></div></section><p class="cap">Type on field art</p></div>
<div class="col"><section class="w26-story w26-story--half" data-theme="coral" data-w26-story data-w26-play data-timer="4200" data-next><div class="w26-story__media w26-ph w26-ph--5"></div><i class="w26-scrim"></i><div class="w26-story__body w26-story__body--bottom"><p class="w26-eyebrow" data-reveal="pop">On January 1 at</p><h2 class="w26-h w26-h--date" data-reveal="pop">3:38 PM</h2><p class="w26-body" data-reveal="pop">The first song you played this year.</p></div></section><p class="cap">Type over video, on the scrim</p></div>
<div class="col"><section class="w26-story w26-story--half" data-theme="lime" data-w26-story data-w26-play data-glows data-grain data-dots="2/4" data-cta="See your playlist"><div class="w26-story__body"><h2 class="w26-h" data-reveal>That’s a wrap</h2><p class="w26-body" data-reveal="fade">Everything is saved for you.</p></div></section><p class="cap">Closing page: key-colour pill, dots</p></div>
<p class="w26-note"><button class="w26-pill w26-pill--sm" data-w26-replay>Replay</button></p>
""",
readme="""
The page itself: a 402 by 874 pt frame on `ground`, one key colour for all its copy, and a fixed set of white controls that arrive only after the page has said its piece.

## Markup

```html
<section class="w26-story" data-theme="coral" data-w26-story data-w26-play
         data-art="rings" data-grain data-now="Slow Orbit|Kite Season"
         data-timer="3000" data-next data-share="Share this story" data-badge="TOP|20">
  <div class="w26-story__body">
    <p class="w26-eyebrow" data-reveal>Your top song</p>
    <h2 class="w26-h" data-reveal>Slow Orbit</h2>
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
""")

C["NowPlaying"] = dict(group="Story frame", height=170, width=760, stage="w26-stage--center", subtitle="The mark that opens into a track pill",
css="body.w26-stage { background: linear-gradient(120deg, var(--ramp-2), var(--ground) 60%); gap: 40px; }",
body="""
<div class="col"><div class="w26-nowplaying is-closed" id="a"></div><p class="cap">Nothing playing: the mark</p></div>
<div class="col"><div class="w26-nowplaying"><span class="w26-eq"></span><span class="w26-nowplaying__text"><span><b>Slow Orbit</b><span> · Kite Season</span></span></span></div><p class="cap">Fits: no motion</p></div>
<div class="col"><div class="w26-nowplaying" id="c"><span class="w26-eq"></span><span class="w26-nowplaying__text"><span><b>The Long Way Home (Monsoon Version)</b><span> · Asha &amp; the Loop</span></span></span></div><p class="cap">Too long: holds, slides once, stops</p></div>
<p class="w26-note"><button class="w26-pill w26-pill--sm" id="tg">Open / close</button></p>
""",
script="""
document.getElementById('tg').addEventListener('click', function () {
  var a = document.getElementById('a'), c = document.getElementById('c');
  if (a.classList.contains('is-closed')) a.__w26.open('Midnight Chai', 'Neon Mango'); else a.__w26.close();
  c.__w26.close(); setTimeout(function () { c.__w26.open(); }, 500);
});
""",
readme="""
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
""")

C["Timer"] = dict(group="Story frame", height=290, width=900, subtitle="The line that fills, then lets the controls in",
css=".crop { height: 130px; } .crop > .w26-story { bottom: 0; }",
body="""
<div class="col"><div class="crop"><section class="w26-story" data-w26-story data-w26-play data-art="arcs" data-grain data-bar="none" data-timer="1800" data-next></section></div><p class="cap">1.8 s, a teaser page</p></div>
<div class="col"><div class="crop"><section class="w26-story" data-theme="coral" data-w26-story data-w26-play data-art="rings" data-grain data-bar="none" data-timer="4200" data-next data-share="Share this story" data-badge="TOP|20"></section></div><p class="cap">4.2 s, a page with a reveal</p></div>
""" + REPLAY,
readme="""
A thin white line at the foot of a page that fills at a constant rate while the page plays, then collapses and hands over to the controls.

## Markup

```html
<div class="w26-timer" data-duration="3000"><span class="w26-timer__fill"></span></div>
<div class="w26-controls">…</div>
```

`W26.Timer(el, {duration, onDone})` returns `{stop}`. It finds `.w26-controls` in the same story and adds `.is-in` when it is done.

## Measured

- x 24 to 378, y 824 to 828: 354 by 4 pt, round ends. Fill `white`, track `track`.
- Strictly linear (`ease-linear`).
- Durations in the source: 0.8, 1.3, 1.8, 2.0, 2.5, 2.8, 3.0, 3.3, 3.8, 4.1, 4.2, 4.7, 6.0, 7.0 and 7.5 s. Each is set so the line completes just after the page's last element has arrived: 1.8 s for a headline and one line, 3 to 4 s for a page with data, 7.5 s for the staged count-up.
- On completion the line fades and thins to nothing in 110 ms. The controls start to enter immediately after.
- On a fresh page the line slides up 8 pt and fades in over 100 ms once the push has started.

## Rules

- The timer never advances the page. It only tells the person when the page has finished and reveals Next and Share. The person moves on by swiping or tapping Next.
- Pages whose main event is a count-up have no timer: the count is the timer, and the controls enter 250 ms after it ends.
- Do not show the controls before the line completes, and do not show a line and a pagination dot row on the same page.
""")

C["Pager"] = dict(group="Story frame", height=530, subtitle="One page pushes the next off the top",
css=".w26-pager { zoom: 0.5; outline: none; }",
body="""
<div class="col"><div class="w26-pager" data-w26-pager id="pg">
  <section class="w26-story" data-w26-story data-bar="none" data-art="arcs" data-grain data-timer="1800" data-next><div class="w26-story__body"><h2 class="w26-h" data-reveal="title">New year, same<br>old favourites?</h2><p class="w26-body" data-reveal="fade">Let’s take a look.</p></div></section>
  <section class="w26-story" data-theme="coral" data-w26-story data-bar="none" data-art="rings" data-grain data-timer="1800" data-next><div class="w26-story__body"><h2 class="w26-h w26-h--light" data-reveal="title">You wandered through<br><b>214 genres</b></h2><p class="w26-body" data-reveal="fade">Your calves must be sore.</p></div></section>
  <section class="w26-story" data-theme="lime" data-w26-story data-bar="none" data-art="blobs" data-grain data-timer="1800" data-next><div class="w26-story__body"><h2 class="w26-h" data-reveal="title">You listened a lot<br>this year</h2><p class="w26-body" data-reveal="fade">We kept a tally.</p></div></section>
</div><p class="cap">Scroll, swipe, use the arrow keys, or tap Next</p></div>
""",
script="""
var pg = document.getElementById('pg'); if (window.W26) pg.appendChild(W26.TopBar().el);
""",
readme="""
The story sequence: full-height pages stacked vertically, each pushed off the top by the next, under a top bar that never moves.

## Markup

```html
<div class="w26-pager" data-w26-pager>
  <section class="w26-story" data-w26-story data-bar="none" …>…</section>
  <section class="w26-story" data-w26-story data-bar="none" …>…</section>
  <!-- one top bar for the whole pager -->
</div>
```

`W26.Pager(el, {start, onChange})` returns `{go(i), next(), prev(), index(), pages}`. Append `W26.TopBar().el` to the pager for the shared bar. A page is reset when it leaves and played from its first frame when it lands.

## Measured

- Travel: the full 874 pt. Both pages move together as one strip; there is no parallax, fade or scale.
- Time: 367 to 400 ms (`dur-push`, 380 ms) on `ease-push`. Fitted to the frames: 40% of the height after 67 ms, 70% after 133 ms, 87% after 200 ms, then a soft tail. Peak speed 4,500 to 5,500 pt/s.
- Each page carries its own background, so the art is cut by the seam as it passes.
- The incoming page starts empty. Its first element enters as the push settles; a headline that opens a page rises 85 to 108 pt (`rise-title`) instead of the usual 48.
- A drag that ends below half the height snaps back in about 300 ms.

## Rules

- Vertical only. Horizontal movement is reserved for things inside a page: card stacks, the crate, carousels, the year chips.
- Never cross-fade pages.
- Keep the top bar outside the moving strip.
""")

C["Reveal"] = dict(group="Motion", height=250, width=900, subtitle="The entrance grammar: rise, fade, pop, scale",
css="#rv { display: flex; gap: 14px; flex-wrap: wrap; justify-content: center; } #rv > div { width: 108px; height: 108px; display: grid; place-items: center; border: 1px solid var(--card-stroke); border-radius: var(--radius-card); background: var(--surface); } #rv .w26-ph { background-color: transparent; }",
body="""
<div id="rv">
  <div data-reveal="rise"><span class="w26-h w26-h--sm">rise</span></div>
  <div data-reveal="rise"><span class="w26-h w26-h--sm">rise</span></div>
  <div data-reveal="title"><span class="w26-h w26-h--sm">title</span></div>
  <div data-reveal="scale"><span class="w26-h w26-h--sm">scale</span></div>
  <div data-reveal="tile" style="--tilt: 5.7deg"><span class="w26-h w26-h--sm">tile</span></div>
  <div data-reveal="pop"><span class="w26-h w26-h--sm">pop</span></div>
  <div data-reveal="fade"><span class="w26-h w26-h--sm">fade</span></div>
</div>
<p class="w26-note"><button class="w26-pill w26-pill--sm" id="again">Replay</button></p>
""",
script="""
var rv = document.getElementById('rv');
function run() { W26.Reveal.reset(rv); setTimeout(function () { W26.Reveal(rv); }, 80); }
document.getElementById('again').addEventListener('click', run);
if (window.W26) W26.Reveal(rv);
""",
readme="""
How anything arrives on a page: a small set of entrances with fixed distances, one curve, and a strict order.

## Markup

```html
<h2 class="w26-h" data-reveal>Headline</h2>            <!-- rise: fade and 48 pt up -->
<h2 class="w26-h" data-reveal="title">Headline</h2>    <!-- the first headline of a fresh page: 90 pt -->
<p class="w26-body" data-reveal="fade">Body</p>        <!-- opacity only, starts 800 ms in -->
<img data-reveal="tile" style="--tilt: 5.7deg">        <!-- collage tile: scale from 0.5 -->
<button class="w26-pill" data-reveal="scale">…</button>
<h2 data-reveal="pop">Over video</h2>                  <!-- no fade: appears and stays -->
```

`W26.Reveal(root, {stagger, delay})` plays every `[data-reveal]` under `root` in DOM order. `data-delay` (ms) overrides one element's start. `W26.Reveal.reset(root)` returns them to their first frame.

## Measured

| Entrance | What moves | Time and curve |
| --- | --- | --- |
| rise | opacity 0 to 1, 48 pt up (`rise`) | 650 ms (`dur-enter`), `ease-out` |
| title | opacity, 85 to 108 pt up (`rise-title`) | 650 ms, `ease-out` |
| fade | opacity only | 770 ms (`dur-fade`), near linear |
| scale | opacity, scale 0.8 to 1 (`scale-from`) | 600 ms, `ease-out` |
| tile | opacity, scale 0.5 to 1, keeps its tilt | 620 ms, `ease-out` |
| slide | opacity, 320 pt in from the right | 900 ms, `ease-out` |
| pop | appears with no fade; in the source it also rises 50 pt | 630 ms |

- `ease-out` is fitted to the frames: 32% of the way after 83 ms, 55% after 167 ms, 82% after 333 ms, 96% after 500 ms.
- Siblings start 100 ms apart (`stagger`): title, then cover, then song, then artist; list row by list row.
- Body copy and data do not travel. They fade, starting about 800 ms after the first element (`stagger-body`).
- Chrome comes last, after the timer line (see Story and Timer).

## Rules

- Nothing overshoots, bounces or springs. Things decelerate into place and stop.
- Primary things move and fade; secondary things only fade. Do not make body copy travel.
- Text over video or a photograph pops: an opacity fade over moving footage looks like a rendering fault.
- Things leave faster than they arrive: 83 ms for content at a theme change, 110 ms for the timer line.
- With reduced motion every element is simply present.
""")
