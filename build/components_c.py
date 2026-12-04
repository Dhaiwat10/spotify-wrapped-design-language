"""Media and cards."""
C = {}
REPLAY = '<p class="w26-note"><button class="w26-pill w26-pill--sm" data-w26-replay>Replay</button></p>'

C["SongCard"] = dict(group="Lists and media", height=600, subtitle="One song: cover, title, artist, a line of data",
body="""
<div class="col"><section class="w26-story w26-story--half" data-w26-story data-w26-play data-glows data-grain data-now="Slow Orbit|Kite Season" data-timer="4100" data-next data-share="Share this story"><div class="w26-story__body w26-story__body--top" style="padding-top:190px"><div class="w26-cover w26-ph w26-ph--4" data-reveal style="margin-bottom:34px"></div><div class="w26-songmeta"><p class="w26-eyebrow" data-reveal>Your top song</p><h2 class="w26-h" data-reveal>Slow Orbit</h2><p class="w26-body w26-body--strong" data-reveal>Kite Season</p><p class="w26-body" data-reveal="fade" data-delay="650">You played it <b>212 times</b>, mostly<br>on <b>Sunday evenings</b>.</p></div></div></section></div>
""" + REPLAY,
readme="""
The page for a single song or album: a large square cover, then a label, the title, the artist and one sentence of data, stacked and centred.

## Markup

```html
<img class="w26-cover" src="…" alt="Slow Orbit by Kite Season">
<div class="w26-songmeta">
  <p class="w26-eyebrow">Your top song</p>
  <h2 class="w26-h">Slow Orbit</h2>
  <p class="w26-body w26-body--strong">Kite Season</p>
  <p class="w26-body">You played it <b>212 times</b>.</p>
</div>
```

## Measured

- Cover: 338 square (`size-cover`), 32 from each side, square corners.
- Baselines below it: label at y 577, title at 612, artist at 643, body at 689 and 711.
- Label 16 pt light display; title display-md, up to two lines; artist body face 17 pt weight 700; body 16/22 with bold data.
- Order of arrival, exactly 100 ms apart: label, cover, title, artist. Body fades in 650 ms after the first.
- On the first-song page the cover instead fades and scales from 0.5 over 580 ms, and the three text blocks rise 46 to 50 pt with no fade.

## Rules

- The cover is the only image on the page and the only thing not in the key colour.
- Never round, tilt, frame or shadow a hero cover.
- One sentence of data. Bold the numbers and names in it, nothing else.
- Start the song when the page lands and open the now-playing pill with it.
""")

C["SongChip"] = dict(group="Lists and media", height=200, width=760, stage="w26-stage--center", subtitle="A track hotspot pinned inside a scene",
css="body.w26-stage { background: linear-gradient(160deg, #3b2a22, #1b1414 70%); gap: 28px; }",
body="""
<div class="col" data-theme="coral"><div class="w26-songchip"><span class="w26-thumb w26-ph w26-ph--2"></span><span><b>Glass Harbor</b><span>Velvet Static</span></span></div><p class="cap">At rest</p></div>
<div class="col" data-theme="coral"><div class="w26-songchip is-active" id="sc"><span class="w26-thumb w26-ph w26-ph--5"></span><span><b>Midnight Chai</b><span>Neon Mango</span></span></div><p class="cap">Nearest the centre: lifted and lit</p></div>
""",
script="""
document.getElementById('sc').addEventListener('click', function () { this.classList.toggle('is-active'); });
""",
readme="""
A small card naming one track, pinned to a spot in a photographic scene; the chip nearest the centre of the screen lifts, darkens and picks up a neon outline, and its track plays.

## Markup

```html
<div class="w26-songchip is-active">
  <img class="w26-thumb" src="…" alt="">
  <span><b>Midnight Chai</b><span>Neon Mango</span></span>
</div>
```

## Measured

- 64 tall, hugs its content, corner radius 12 (`radius-card`), padding 12, thumbnail 40 with a 4 pt radius, 12 between thumbnail and text.
- Title display face 13.5 pt weight 900; artist body face 12.5 pt regular; baselines 28 and 44.3 from the top.
- At rest: white at 8% fill, no stroke.
- Active: lifts 8 pt in 190 ms on `ease-out`; fill `#1d1713`; a 3 pt violet stroke `#9279ee` with a soft glow; two coloured light spills below, pink `#ca627b` then green `#5a7129`.

## Rules

- This is the one place a rounded thumbnail appears: it is a control, not artwork.
- Only one chip is active at a time, chosen by position, not by tap.
- Use chips only over a photograph or 3D scene the person can pan. On a plain page use a list.
""")

C["CoverGrid"] = dict(group="Lists and media", height=560, subtitle="A wall of covers under a roaming lens, then a zoom through one",
body="""
<div class="col"><section class="w26-story w26-story--half" data-theme="coral" data-w26-story data-glows data-grain><div class="w26-covergrid" id="cg"></div></section>
<p class="cap"><button class="w26-pill w26-pill--sm" id="lock">Lock on a cover</button></p></div>
""",
script="""
var grid = window.W26 && W26.CoverGrid(document.getElementById('cg'), { onDone: function () { setTimeout(function () { grid.reset(); }, 900); } });
document.getElementById('lock').addEventListener('click', function () { if (grid) grid.lock(27); });
""",
readme="""
A full-screen grid of album covers, dim and small, with a lens of full-size covers roaming across it; when the page is ready the lens locks on one cover and the camera flies through it into the next page.

## Markup

```html
<div class="w26-covergrid"></div>
```

`W26.CoverGrid(el, {covers, onDone})` returns `{lock(index), reset(), stop()}`. `covers` is a list of image URLs; without it the grid shows placeholders.

## Measured

- Five columns on an 82 pt pitch (`size-cover-grid`), centred; eleven rows.
- A resting cover is drawn at 25 pt and 11 to 14% opacity. Within 40 pt of the lens it is the full 82; from 40 to 175 pt it is 82 minus 0.42 times the distance beyond 40.
- The lens travels at about 460 pt/s from cover to cover.
- Lock: the lens settles on the chosen cover; the camera pushes in to 2x over 617 ms (`dur-zoom`) on `ease-in-out` so the cover is 197 wide; holds 367 ms; then scales a further 2.2x while fading out in 300 ms with a quadratic ease-in.
- Behind the grid: `ground` with a maroon vignette creeping in from the corners (`key-glow-rest`, coral theme).
- The next page (video in the source) is revealed by the fade. An impact flash may follow: 5 white frames, 8 inverted, then a 50% dim.

## Rules

- The grid is anticipation. Keep it under five seconds and always end it on one cover.
- The chosen cover must be the subject of the next page.
- No text over the grid except the top bar.
- With reduced motion show the grid still, with the chosen cover at full size, then cut.
""")

C["Collage"] = dict(group="Lists and media", height=420, width=860, subtitle="Five overlapping covers, straight or tilted",
css=".w26-collage > :not([data-reveal]) { transform: rotate(var(--tilt, 0deg)); }",
body="""
<div class="col"><div class="w26-collage w26-collage--tilt" id="c1"><div class="w26-ph w26-ph--4" data-reveal="tile"></div><div class="w26-ph w26-ph--2" data-reveal="tile"></div><div class="w26-ph w26-ph--5" data-reveal="tile"></div><div class="w26-ph w26-ph--3" data-reveal="tile"></div><div class="w26-ph w26-ph--6" data-reveal="tile"></div></div><p class="cap">Tilted: sizes fall with rank</p></div>
<div class="col"><div class="w26-collage w26-collage--grid" id="c2"><div class="w26-ph w26-ph--1" data-reveal="tile"></div><div class="w26-ph w26-ph--5" data-reveal="tile"></div><div class="w26-ph w26-ph--2" data-reveal="tile"></div><div class="w26-ph w26-ph--6" data-reveal="tile"></div><div class="w26-ph w26-ph--4" data-reveal="tile"></div></div><p class="cap">Straight: five equal squares</p></div>
<p class="w26-note"><button class="w26-pill w26-pill--sm" id="again">Replay</button> <button class="w26-pill w26-pill--sm" id="wig">Wiggle the first</button></p>
""",
script="""
var cs = [document.getElementById('c1'), document.getElementById('c2')];
function run() { cs.forEach(function (c) { W26.Reveal.reset(c); }); setTimeout(function () { cs.forEach(function (c) { W26.Reveal(c); }); }, 80); }
document.getElementById('again').addEventListener('click', run);
document.getElementById('wig').addEventListener('click', function () { cs.forEach(function (c) { var t = c.firstElementChild; t.classList.remove('is-wiggle'); void t.offsetWidth; t.classList.add('is-wiggle'); }); });
if (window.W26) cs.forEach(function (c) { W26.Reveal(c); });
""",
readme="""
Five covers thrown together above a top-five list: either five equal squares overlapping, or five that shrink with rank and lean a few degrees each.

## Markup

```html
<div class="w26-collage w26-collage--tilt">
  <img src="…" alt="" data-reveal="tile">   <!-- rank 1 first -->
  … five in all …
</div>
```

`--grid` for the straight version. Tiles carry `data-reveal="tile"` so `W26.Reveal` pops them in.

## Measured

**Tilted.** Sizes 160, 150, 121, 97.5 and 96.5 pt. Rotations +0.5, +5.7, -3.0, -1.6 and +2.7 degrees. Stacking follows rank: number 5 is on top.

**Straight.** Five 136 pt squares, no rotation, overlapping; stacking order 3, 1, 2, 4, 5 from the back.

- Each tile pops in: scale 0.5 to 1 with a fade, 620 ms on `ease-out`, exactly 100 ms after the one before. The matching list row enters with its tile.
- When the timer line completes, the first tile wiggles once to show it can be tapped: plus and minus 5 degrees at scale 1.2 over 800 ms.
- Recap page: title in display-sm with its baseline near y 160, the collage, a five-row list, then Share and the TOP badge.

## Rules

- Square corners, no borders, no shadows. Overlap does the separating.
- Tilts are small and fixed. Do not randomise them on each visit.
- Five tiles. Fewer looks broken; more hides the first.
""")

C["Crate"] = dict(group="Lists and media", height=520, subtitle="Flick through record sleeves",
body="""
<div class="col" style="width:402px"><div class="w26-crate" id="cr"><div class="w26-ph w26-ph--6"></div><div class="w26-ph w26-ph--3"></div><div class="w26-ph w26-ph--5"></div><div class="w26-ph w26-ph--2"></div><div class="w26-ph w26-ph--4"></div></div>
<div class="w26-songmeta" id="sm" style="margin-top:26px"><p class="w26-eyebrow">Your #1 album</p><h2 class="w26-h" id="ti">Saffron Sky</h2><p class="w26-body w26-body--strong" id="ar">Kite Season</p></div>
<p class="cap">Drag the front sleeve aside · <button class="w26-pill w26-pill--sm" id="nx">Next</button> <button class="w26-pill w26-pill--sm" id="ng">Nudge</button></p></div>
""",
script="""
var albums = [['Saffron Sky', 'Kite Season'], ['Night Bus Home', 'Neon Mango'], ['Static Bloom', 'Velvet Static'], ['Marigold Hour', 'Asha & the Loop'], ['Low Tide', 'Low Tide Radio']];
var crate = window.W26 && W26.Crate(document.getElementById('cr'), { meta: document.getElementById('sm'), onChange: function (i) {
  document.getElementById('ti').textContent = albums[i][0]; document.getElementById('ar').textContent = albums[i][1];
  document.querySelector('#sm .w26-eyebrow').textContent = 'Your #' + (i + 1) + ' album';
} });
document.getElementById('nx').addEventListener('click', function () { crate.next(); });
document.getElementById('ng').addEventListener('click', function () { crate.nudge(); });
""",
readme="""
A stack of square record sleeves seen from the front; the person drags the front one aside to reach the next, and the title block below changes with it.

## Markup

```html
<div class="w26-crate">
  <img src="…" alt="">   <!-- back of the stack -->
  …
  <img src="…" alt="">   <!-- front sleeve: last child -->
</div>
<div class="w26-songmeta">…</div>
```

`W26.Crate(el, {meta, onChange})` returns `{next(), nudge(), index()}`.

## Measured

- Front sleeve 257 square at (72.5, 236.7), square corners.
- Each sleeve behind sits 7.3 pt higher, with a fixed jitter of up to 1 degree and 5 to 9 pt sideways that belongs to the slot, not the sleeve. Soft contact shadows (`shadow-stack`).
- Drag follows the finger one to one, tilting 0.05 degrees per point.
- On release past the threshold the sleeve accelerates away and fades in 170 ms; the next settles from 8 pt right, 8 pt up and 1 degree off in 250 ms on `ease-out`.
- The text below fades out in 83 ms, stays blank for 130 ms, and fades in over 367 ms. Opacity only.
- Hint: when the timer completes the front sleeve nudges 10 pt left, 10 pt right and back, with 1 degree of tilt, over 1.15 s, above the line "Swipe to browse" in white 13 pt.

## Rules

- The text block does not move when the sleeve changes. Only its opacity does.
- Jitter is fixed per slot so the stack does not shimmer as sleeves cycle.
- Up to about ten sleeves; show at most five edges behind the front one.
""")

C["Avatar"] = dict(group="Lists and media", height=200, stage="w26-stage--center", subtitle="A portrait in a chromatic ring",
css="body.w26-stage { gap: 44px; }",
body="""
<div class="col"><div class="w26-avatar"><span class="w26-ph w26-ph--4"></span></div><p class="cap">91 pt, 9 pt ring</p></div>
<div class="col"><div class="w26-avatar" style="--size:64px"><span class="w26-ph w26-ph--2"></span></div><p class="cap">Any size: set --size</p></div>
""",
readme="""
A circular portrait wrapped in a soft ring that runs through five colours from the inside out, used for a person or an artist when two of them are being compared.

## Markup

```html
<div class="w26-avatar"><img src="…" alt="Kite Season"></div>
<div class="w26-avatar" style="--size: 64px">…</div>
```

## Measured

- Disc 91 pt (`size-avatar`). The ring adds 9 pt around it.
- Ring bands from the photo outward: `ring-ice`, `ring-cyan`, `ring-periwinkle`, `ring-magenta`, `ring-red`, the last fading out over 2 pt. The bands blur into each other; there are no hard edges.
- Connection discs in the same chapter are 100 pt with a periwinkle stroke of 4, a red stroke of 3 to 4 and a green glow of 6 to 8, joined by a gooey neck. Those are not rebuilt here.

## Rules

- The ring colours are fixed. They do not follow the page theme.
- Use the ring for people and artists only, never for album covers, which stay square.
- At most two ringed avatars on a page.
""")

FRONT = """<div class="w26-card__face">
  <div class="w26-card__photo"><span class="w26-ph w26-ph--%(ph)s"></span></div>
  <div class="w26-card__spine"><span class="w26-card__disc"></span><span class="w26-card__lockup">2026 <em>RECAP</em></span><span class="w26-card__role">TOP ARTIST</span><span class="w26-card__score">NO. %(rank)s</span></div>
  <h3 class="w26-card__name">%(name)s</h3><i class="w26-card__rule"></i>
  <dl class="w26-card__stats"><div><dt>Minutes</dt><dd>%(mins)s</dd></div><div><dt>Top fan</dt><dd>%(fan)s<small>%%</small></dd></div></dl>%(glitter)s
</div>
<div class="w26-card__face w26-card__face--back">
  <div class="w26-card__spine"><span class="w26-card__disc"></span><span class="w26-card__lockup">2026 <em>RECAP</em></span><span class="w26-card__role">TOP ARTIST</span><span class="w26-card__score">NO. %(rank)s</span></div>
  <h3 class="w26-card__name">%(name2)s</h3><i class="w26-card__rule"></i>
  <dl class="w26-card__stats"><div><dt>First played</dt><dd>%(first)s</dd></div><div><dt>Songs played</dt><dd>%(songs)s</dd></div><div><dt>Longest streak</dt><dd>%(streak)s<span class="w26-card__tag">TIED</span></dd></div><div><dt>Peak month</dt><dd>%(month)s</dd></div></dl>
</div>"""
cards = [
 dict(ph=4, rank=1, name="Kite Season", name2="Kite<br>Season", mins="20,736", fan="0.5", first="Jan 3", songs="148", streak="41 days", month="July", glitter='<i class="w26-card__glitter"></i>'),
 dict(ph=2, rank=2, name="Neon Mango", name2="Neon<br>Mango", mins="12,410", fan="2", first="Feb 14", songs="96", streak="19 days", month="March", glitter=""),
 dict(ph=5, rank=3, name="Velvet Static", name2="Velvet<br>Static", mins="9,082", fan="4", first="Jan 1", songs="71", streak="12 days", month="October", glitter=""),
]
C["TradingCard"] = dict(group="Cards", height=640, width=900, subtitle="An arched card with a spine; tap to flip, swipe to deal",
css=".zone { display: flex; flex-direction: column; align-items: center; }",
body="""
<div class="zone"><p class="w26-eyebrow w26-eyebrow--rank" id="rk" style="color:var(--key)">#1</p><div class="w26-cardscene w26-cardscene--stack" id="stack"><i class="w26-sparkle" style="left:-26px;top:150px;z-index:60"></i><i class="w26-sparkle" style="right:-34px;top:372px;z-index:60;transform:scale(0.7)"></i><i class="w26-sparkle" style="right:-18px;top:96px;z-index:60;transform:scale(0.45)"></i>
""" + "\n".join('<div class="w26-card">' + FRONT % c + '</div>' for c in cards) + """
</div><p class="w26-hint w26-hint--sm">Tap to flip · swipe left for the next · <button class="w26-pill w26-pill--sm" id="rs">Reset</button></p></div>
<div class="zone"><p class="w26-eyebrow w26-eyebrow--rank" style="color:var(--key)">&nbsp;</p><div class="w26-cardscene" style="margin-bottom:39px"><div class="w26-card w26-card--locked"><div class="w26-card__face"><div class="w26-card__spine"></div></div></div></div><p class="cap">Before the reveal: matte black, spine only</p></div>
""",
script="""
var stack = window.W26 && W26.CardStack(document.getElementById('stack'), { onChange: function (i) { document.getElementById('rk').textContent = '#' + (i + 1); } });
document.getElementById('rs').addEventListener('click', function (e) { e.stopPropagation(); stack.reset(); document.getElementById('rk').textContent = '#1'; });
""",
readme="""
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
""")

C["CardPack"] = dict(group="Cards", height=600, subtitle="A foil pack that rips open",
css=".w26-pack { zoom: 0.85; } .wrap { height: 470px; overflow: hidden; padding: 0 30px; }",
body="""
<div class="col"><div class="wrap"><div class="w26-pack" id="pk"><div class="w26-pack__strip"></div><div class="w26-pack__body"><h3 class="w26-pack__title">Your<br>Top 5<br>Artists</h3><span class="w26-pack__lockup">2026 <em>RECAP</em></span><p class="w26-pack__caption">Card pack<span>#1-5</span></p></div></div></div>
<p class="w26-hint" style="margin-top:14px">Swipe to rip open</p><p class="cap"><button class="w26-pill w26-pill--sm" id="rip">Rip</button> <button class="w26-pill w26-pill--sm" id="rst">Reset</button></p></div>
""",
script="""
var pk = document.getElementById('pk');
document.getElementById('rip').addEventListener('click', function () { pk.classList.add('is-ripped'); });
document.getElementById('rst').addEventListener('click', function () { pk.classList.remove('is-ripped'); });
pk.addEventListener('click', function () { pk.classList.toggle('is-ripped'); });
""",
readme="""
A silver foil pack with a tear strip across the top and a huge condensed title; swiping it tears the strip away and the pack drops to reveal the card stack.

## Markup

```html
<div class="w26-pack">
  <div class="w26-pack__strip"></div>
  <div class="w26-pack__body">
    <h3 class="w26-pack__title">Your<br>Top 5<br>Artists</h3>
    <span class="w26-pack__lockup">2026 <em>RECAP</em></span>
    <p class="w26-pack__caption">Card pack<span>#1-5</span></p>
  </div>
</div>
```

Add `.is-ripped` to play the opening.

## Measured

- Pack 353 by 524, square corners; tear strip 17 tall; crimped bands top and bottom.
- Foil: `foil-silver` base with a mint and teal streak through the centre, lavender fields and orchid streaks. Everything printed is `foil-ink`.
- Title: condensed face, weight 800, 130 pt, cap height 95.5, leading 0.86 (`cond-pack`).
- Lockup: condensed heavy italic, 66 pt, turned a quarter turn clockwise at the right edge; year solid, word outlined.
- Caption: display capitals 15 pt.
- Hint under the pack: white 16/22, two lines in the source, the second an aside in asterisks.

## The rip

| Time | What happens |
| --- | --- |
| 0 ms | The strip separates with a hard cut. |
| 0 to 417 ms | The strip lifts 100 pt and turns to -6 degrees on `ease-out`; the pack recoils to 0.87 (450 ms). |
| 0 to 1050 ms | A lilac beam fades in behind (450 ms), holds 600 ms. |
| 1017 ms | The strip exits upward in 333 ms; the pack falls off the bottom in 433 ms, both on `ease-in`. The beam fades over 383 ms. |
| 1017 ms on | The cards rise and scale from 0.87 to 1 over 583 ms. |

## Rules

- The pack is an object, not a button. It responds to a swipe along the strip; a tap is only a fallback.
- Nothing on the pack is in the key colour. The foil is the colour.
- One pack per sequence.
""")

C["ShareCard"] = dict(group="Cards", height=640, width=900, subtitle="The summary poster and the carousel of list cards",
css=".w26-listcard .w26-h { margin: 0 0 14px; color: var(--key); } .w26-sharecard__art { position: absolute; }",
body="""
<div class="col" data-theme="coral"><div class="w26-sharecard"><canvas class="w26-sharecard__art" data-w26-field="rings"></canvas><i class="w26-grain"></i><span class="w26-sharecard__photo w26-ph w26-ph--4"></span>
<div class="w26-sharecard__cols"><div><h4>Top Artists</h4><ol><li>1 Kite Season</li><li>2 Neon Mango</li><li>3 Velvet Static</li><li>4 Asha &amp; the Loop</li><li>5 Low Tide Radio</li></ol></div><div><h4>Top Songs</h4><ol><li>1 Slow Orbit</li><li>2 Midnight Chai</li><li>3 Glass Harbor</li><li>4 Second Monsoon</li><li>5 Paper Rooftops</li></ol></div></div>
<div class="w26-sharecard__stats"><div><h4>Minutes Listened</h4><p class="w26-sharecard__big">32,481</p></div><div><h4>Top Genre</h4><p class="w26-sharecard__big">Dream Pop</p></div></div><span class="w26-sharecard__foot">RECAP 2026</span></div><p class="cap">Share card, 9 by 16</p></div>
<div class="col" style="width:402px"><div class="w26-carousel" id="car">
<div class="w26-listcard"><h3 class="w26-h w26-h--sm">Your top artists</h3><ol class="w26-names"><li><i>1</i>Kite Season</li><li><i>2</i>Neon Mango</li><li><i>3</i>Velvet Static</li><li><i>4</i>Asha &amp; the Loop</li><li><i>5</i>Low Tide Radio</li></ol></div>
<div class="w26-listcard"><h3 class="w26-h w26-h--sm">Your top songs</h3><ol class="w26-names"><li><i>1</i>Slow Orbit</li><li><i>2</i>Midnight Chai</li><li><i>3</i>Glass Harbor</li><li><i>4</i>Second Monsoon</li><li><i>5</i>Paper Rooftops</li></ol></div>
<div class="w26-listcard"><h3 class="w26-h w26-h--sm">Your top genres</h3><ol class="w26-names"><li><i>1</i>Dream Pop</li><li><i>2</i>Soft Rock</li><li><i>3</i>Indie Folk</li><li><i>4</i>City Pop</li><li><i>5</i>Lo-fi Beats</li></ol></div>
</div><div class="w26-dots" id="dots" style="margin-top:18px"><i class="is-on"></i><i></i><i></i></div><p class="cap">Carousel of list cards: drag sideways</p></div>
""",
script="""
var car = document.getElementById('car'), dots = document.getElementById('dots').children;
car.addEventListener('scroll', function () { var i = Math.round(car.scrollLeft / 338); [].forEach.call(dots, function (d, j) { d.classList.toggle('is-on', j === i); }); });
""",
readme="""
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
""")
