"""Type and data, actions, lists."""
C = {}
REPLAY = '<p class="w26-note"><button class="w26-pill w26-pill--sm" data-w26-replay>Replay</button></p>'

C["Headline"] = dict(group="Type and data", height=290, width=1290, subtitle="The copy block: eyebrow, headline, one line of body",
css=".crop { height: 200px; } .crop > .w26-story { top: -337px; }",
body="""
<div class="col"><div class="crop"><section class="w26-story" data-w26-story data-bar="none"><div class="w26-story__body"><h2 class="w26-h">New year, same<br>old favourites?</h2><p class="w26-body">Let’s take a look.</p></div></section></div><p class="cap">Teaser: display-md, then body</p></div>
<div class="col"><div class="crop"><section class="w26-story" data-theme="coral" data-w26-story data-bar="none"><div class="w26-story__body"><h2 class="w26-h w26-h--light">You wandered through<br><b>214 genres</b></h2><p class="w26-body">Your calves must be sore.</p></div></section></div><p class="cap">Statistic: only the number is heavy</p></div>
<div class="col"><div class="crop"><section class="w26-story" data-theme="lime" data-w26-story data-bar="none"><div class="w26-story__body"><p class="w26-eyebrow">Your club this year</p><h2 class="w26-h w26-h--reveal">The Night Shift</h2><p class="w26-body">You pressed play after midnight on <b>212 days</b>.</p></div></section></div><p class="cap">Reveal: eyebrow, display-reveal, body with bold data</p></div>
""",
readme="""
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
""")

C["CountUp"] = dict(group="Type and data", height=600, width=560, subtitle="A hero number that counts, with praise tiers",
body="""
<div class="col"><section class="w26-story w26-story--half" data-w26-story data-w26-play data-art="arcs" data-grain data-next data-share="Share this story"><div class="w26-story__body w26-story__body--count"><div class="w26-count"><p class="w26-label" data-reveal>Your taste, in years</p><p class="w26-hero" data-w26-count="64" data-reveal>0</p></div><p class="w26-body" data-reveal="fade" data-delay="1400">A few years added, very normal of you. You<br>leaned on songs from the <b>late 90s</b>.</p></div></section><p class="cap">One stage, 1.95 s</p></div>
<div class="col"><section class="w26-story w26-story--half" data-theme="lime" data-w26-story data-w26-play data-art="blobs" data-art-opts='{"shapes":[{"x":40,"y":40,"rx":260,"ry":120,"rot":-0.4,"amp":1},{"x":330,"y":800,"rx":300,"ry":130,"rot":0.45,"amp":1.05},{"x":150,"y":880,"rx":260,"ry":110,"rot":0.3,"amp":0.8}]}' data-grain data-timer="7470" data-next data-share="Share this story"><div class="w26-story__body w26-story__body--top" style="padding-top:319px"><div class="w26-count"><p class="w26-label w26-label--praise" data-count-label>Solid</p><p class="w26-hero w26-hero--stat" data-w26-count="32481" data-preset="minutes">0</p><p class="w26-h">minutes listened</p></div><p class="w26-body" data-reveal="fade" data-delay="6400">That beats <b>91%</b> of listeners near you.</p></div></section><p class="cap">Four stages on a one-second clock</p></div>
""" + REPLAY,
readme="""
The giant number of a statistics page, counting up from zero; on the minutes page it climbs in four stages while a praise word and the colour of the whole block step up with it.

## Markup

```html
<div class="w26-count">
  <p class="w26-label">Your taste, in years</p>
  <p class="w26-hero" data-w26-count="64">0</p>
</div>

<div class="w26-count">
  <p class="w26-label w26-label--praise" data-count-label>Solid</p>
  <p class="w26-hero w26-hero--stat" data-w26-count="32481" data-preset="minutes">0</p>
  <p class="w26-h">minutes listened</p>
</div>
```

`W26.CountUp(el, {to, duration, stages, tiers, format, onDone})`. `W26.CountUp.minutes(final, labels)` returns the measured stages and tiers. `W26.play(story)` starts every `[data-w26-count]` on the page.

## Measured: single count

- Label 20 pt light, baseline at y 275. Number 40 below: figure height 160, `stretch-hero`, about two thirds of the screen wide, proportional figures, re-centred on every tick. Body 40 below the number.
- 0 to 64 in 1.95 s (`dur-count`) on `ease-count`. Whole numbers only.
- Body fades in at 73% of the count. The controls enter 250 ms after it ends. The page has no timer line.
- A halo `glow-hero` sits behind the number and breathes: 1.4 s up, 0.5 s hold, down.

## Measured: staged count

| Clock | Number | Word and colour |
| --- | --- | --- |
| 0.0 s | 0 to 500 in 1.69 s | "Solid", `tier-1` |
| 1.0 s | | "Well done", `tier-2` |
| 2.0 s | 500 to 2,000 in 0.70 s | "Superb", lilac `key` |
| 3.0 s | 2,000 to 10,000 in 0.68 s | "Outstanding", lime `key` |
| 4.0 s | 10,000 to the total in 2.0 s | |

- About 0.3 s of rest between stages. Colour changes take 350 ms and apply to number, word and unit together.
- The word swaps by fading out in 100 ms; the new one fades in and scales from 0.73 in 300 ms. The number never scales.
- Number: 82 pt, figure height 60. Word 21 pt at weight 500, 52 above the number. Unit in display-md, 54 below.
- Half a second after the total lands, the number blooms: `glow-hero` rises over 1.3 s, holds 0.6 s, fades slowly.
- The timer line (7.47 s) completes 1.4 s after the count; the body copy fades in after that.

## Rules

- One counting number per page.
- Count only to a real total. Never loop or replay it without the person asking.
- Thousands take a comma. No decimals, no abbreviations (32,481, not 34.7K).
- With reduced motion the final number and the last tier are shown at once.
""")

C["StatGrid"] = dict(group="Type and data", height=220, stage="w26-stage--center", subtitle="Label over value, two by two, no boxes",
body="""
<div data-theme="coral" style="width:330px"><dl class="w26-stats"><div><dt>Shared artists</dt><dd>41</dd></div><div><dt>Top genre</dt><dd>Jazz Pop</dd></div><div><dt>Both loved</dt><dd>From the Start</dd></div><div><dt>Match</dt><dd>87%</dd></div></dl></div>
""",
readme="""
A small set of facts as a two-by-two grid of label and value, with no boxes, rules or icons.

## Markup

```html
<dl class="w26-stats">
  <div><dt>Shared artists</dt><dd>41</dd></div>
  <div><dt>Top genre</dt><dd>Jazz Pop</dd></div>
  …
</dl>
```

## Measured

- Label: body face, 16.5/20, weight 400. Value: display face, 17/19, weight 900, 4 below its label.
- Two equal columns, centred text; 26 between rows.
- All in `key`.

## Rules

- Four cells, or two. For more facts use a list.
- Values are short: a number, a name, a percentage. If a value wraps, it does not belong in the grid.
- The label is lighter and plainer than the value. Never bold both.
""")

C["Roll"] = dict(group="Type and data", height=190, stage="w26-stage--center", subtitle="Clock groups that roll to a new value",
body="""
<div data-theme="coral" class="col"><p class="w26-eyebrow w26-eyebrow--strong" style="color:var(--key)">On January 1 at</p><p class="w26-h w26-h--date" style="color:var(--key)"><span class="w26-roll" id="hh">3</span>:<span class="w26-roll" id="mm">38</span> <span class="w26-roll" id="ap">PM</span></p>
<p class="cap"><button class="w26-pill w26-pill--sm" id="tick">Next time</button></p></div>
""",
script="""
var times = [['3', '38', 'PM'], ['11', '02', 'PM'], ['6', '15', 'AM'], ['12', '47', 'AM']], k = 0;
document.getElementById('tick').addEventListener('click', function () {
  k = (k + 1) % times.length; var t = times[k];
  W26.Roll(document.getElementById('hh'), t[0]);
  setTimeout(function () { W26.Roll(document.getElementById('mm'), t[1]); }, 110);
  setTimeout(function () { W26.Roll(document.getElementById('ap'), t[2]); }, 220);
});
""",
readme="""
A value that changes by rolling: the old text slides up and out while the new one comes up from below, group by group.

## Markup

```html
<p class="w26-h w26-h--date"><span class="w26-roll">3</span>:<span class="w26-roll">38</span> <span class="w26-roll">PM</span></p>
```

`W26.Roll(el, text)`.

## Measured

- Each group (hours, minutes, AM or PM) rolls on its own: 250 ms (`dur-morph`) on `ease-in-out`.
- Groups start 100 to 117 ms apart, left to right. The colon does not move.
- Date and time are display-date, 32 pt, cap height 22.

## Rules

- Roll only values that are the same kind of thing: a time to a time, a rank to a rank.
- Do not roll a hero count. Counts tick in place (see CountUp).
""")

C["Pill"] = dict(group="Actions", height=150, width=900, stage="w26-stage--center", subtitle="The only button shape",
css="body.w26-stage { gap: 20px; }",
body="""
<button class="w26-pill">Share this story</button>
<span data-theme="lime"><button class="w26-pill w26-pill--key">See your playlist</button></span>
<button class="w26-pill w26-pill--done" disabled>Added to Your Library</button>
<button class="w26-pill w26-pill--sm">Replay</button>
<button class="w26-iconbtn" aria-label="Next" id="ib"></button>
""",
script="""
if (window.W26) document.getElementById('ib').innerHTML = W26.icons.down;
""",
readme="""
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
""")

C["Badge"] = dict(group="Actions", height=150, stage="w26-stage--center", subtitle="A round two-line toggle",
css="body.w26-stage { background: linear-gradient(100deg, var(--ground) 30%, var(--ramp-2)); gap: 28px; }",
body="""
<div class="col"><button class="w26-badge" id="b1">TOP<b>20</b></button><p class="cap">Off</p></div>
<div class="col"><button class="w26-badge is-on" id="b2">TOP<b>20</b></button><p class="cap">On</p></div>
""",
script="""
['b1', 'b2'].forEach(function (id) { var b = document.getElementById(id); b.addEventListener('click', function () { b.classList.toggle('is-on'); }); });
""",
readme="""
A 48 pt circle with two lines of tiny heavy capitals that sits at the right of the control row and switches the page's list between its short and its long form.

## Markup

```html
<button class="w26-badge">TOP<b>20</b></button>
<button class="w26-badge is-on">TOP<b>20</b></button>
```

## Measured

- Circle 48, centre (358, 826). Off: fill `scrim-control`, text `white`.
- Text in the display face, weight 900: first line about 10.5 pt, second about 13.5, lines 14.3 to 15.3 apart, centred.
- On: fill `white`, text `on-white`, with a halo `glow-badge`. The fill takes 700 ms; the halo arrives in 330 ms.
- It enters with the Next circle, 160 ms after the pill.

## Rules

- Two lines, at most four characters each.
- It toggles a view. It never navigates and never shares.
""")

C["YearChips"] = dict(group="Actions", height=560, subtitle="Pick a year; the theme, glow and content change together",
body="""
<div class="col"><section class="w26-story w26-story--half" id="ys" data-w26-story data-glows data-grain><canvas class="w26-story__art w26-story__art--sharp" data-w26-streaks id="st"></canvas><i class="w26-edgeglow"></i>
<div class="w26-story__body w26-story__body--top" style="padding-top:200px"><p class="w26-label" style="margin-bottom:18px">Your top song of</p><p class="w26-hero w26-hero--year" id="yr">2019</p><div class="w26-cover w26-ph w26-ph--1" id="cv" style="width:196px;height:196px;margin-top:30px"></div><p class="w26-h w26-h--sm" id="sg" style="margin-top:22px">Blinding Lights</p></div>
<div class="w26-chips" id="chips" style="position:absolute;left:0;bottom:118px;z-index:3"><div class="w26-chips__row"><button class="w26-chip">2016</button><button class="w26-chip">2017</button><button class="w26-chip">2018</button><button class="w26-chip">2019</button><button class="w26-chip">2020</button><button class="w26-chip">2021</button><button class="w26-chip">2022</button><button class="w26-chip">2023</button><button class="w26-chip">2024</button><button class="w26-chip">2025</button></div></div>
</section><p class="cap">Tap a year</p></div>
""",
script="""
var songs = ['Starboy', 'HUMBLE.', 'All the Stars', 'Blinding Lights', 'Dákiti', 'Yonaguni', 'Pasoori', 'From the Start', 'Not Like Us', 'DtMF'];   // one per year chip, 2016 to 2025
var yr = document.getElementById('yr'), sg = document.getElementById('sg'), cv = document.getElementById('cv'), st = document.getElementById('st'), box = [yr, sg, cv];
if (window.W26) W26.YearChips(document.getElementById('chips'), { start: 3, onChange: function (i, chip, instant) {
  function fill() { yr.textContent = chip.textContent; sg.textContent = songs[i]; cv.className = 'w26-cover w26-ph w26-ph--' + (i % 6 + 1); }
  if (instant) { fill(); return; }
  box.forEach(function (e) { e.style.transition = 'opacity 83ms linear'; e.style.opacity = 0; });
  if (st.__w26 && st.__w26.warp) { st.__w26.warp(true); setTimeout(function () { st.__w26.warp(false); }, 470); }
  setTimeout(function () { fill(); box.forEach(function (e) { e.style.transition = 'opacity 430ms linear'; e.style.opacity = 1; }); }, 280);
} });
""",
readme="""
A horizontal row of year chips where the chosen one is filled with the key colour and always sits in the centre; choosing another changes the page's theme and content in one beat.

## Markup

```html
<div class="w26-chips">
  <div class="w26-chips__row">
    <button class="w26-chip">2018</button>
    <button class="w26-chip" aria-pressed="true">2019</button>
    <button class="w26-chip">2020</button>
  </div>
</div>
```

`W26.YearChips(el, {start, themes, themeTarget, onChange})` returns `{select(i), index()}`. It sets `data-theme` on the nearest `.w26-story` and flares its `.w26-edgeglow`.

## Measured

- Chip: 32 tall (`size-control-sm`), side padding 12.3, fully round, 82 to 84 pt from one chip's centre to the next.
- Unselected: fill `scrim-control`, label display face 14 pt weight 400, near white. Selected: fill `key`, label `on-key`, weight 900.
- The theme rotates lilac, coral, lime with the index of the year.
- Year numeral: display-year, digit height 36, at `stretch-display`.

## The change, frame by frame

| Time | What happens |
| --- | --- |
| 0 ms | Chip fill, edge glow and hue cut to the new theme. No cross-fade. |
| 0 to 83 ms | Old content fades out where it stands. |
| 0 to 470 ms | Streaks burst outward and ease back. |
| 0 to 300 ms | The row scrolls one pitch on `ease-in-out`; the glow holds its peak. |
| 280 to 720 ms | New content fades in over 430 ms; the picture also scales from 0.93. |
| 300 to 1300 ms | The edge glow decays to rest. |

## Rules

- The hue never tweens. It cuts, and the glow makes the cut feel intended.
- The selected chip is the centre of the screen. The row moves, the selection does not.
- Use the three themes in order. Do not assign a theme to a meaning (no "red for old").
""")

C["Hints"] = dict(group="Actions", height=560, width=560, subtitle="First-run swipe hint, look-around hint, page dots",
body="""
<div class="col"><section class="w26-story w26-story--half" data-w26-story data-art="arcs" data-grain><div class="w26-story__body"><h2 class="w26-h">Here we go,<br>listener</h2></div><div class="w26-swipehint is-in"><div class="w26-swipehint__touch" id="hand"></div><p>Swipe up for more</p></div></section><p class="cap">Swipe hint, 3.85 s after the first timer</p></div>
<div class="col"><section class="w26-story w26-story--half" data-theme="coral" data-w26-story data-dots="2/5"><div class="w26-story__media w26-ph w26-ph--5"></div><div class="w26-story__body"><p class="w26-lookhint"><svg viewBox="0 0 16 15.3"><path d="M7.4 1.2 1 7.65l6.4 6.45M1 7.65h14"/></svg>Look around<svg viewBox="0 0 16 15.3"><path d="M8.600 1.200 15 7.650l-6.400 6.450M15 7.650H1"/></svg></p></div></section><p class="cap">Look-around hint; dots under a carousel</p></div>
""",
script="""
if (window.W26) document.getElementById('hand').innerHTML = W26.icons.hand;
""",
readme="""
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
""")

C["RankList"] = dict(group="Lists and media", height=760, width=900, stage="w26-stage--center", subtitle="Five ruled rows: one playing, or each with a photo",
css="#rk { display: flex; gap: 64px; align-items: flex-start; justify-content: center; }",
body="""
<div id="rk">
<div data-theme="coral" class="col" style="width:370px"><h2 class="w26-h w26-h--sm" style="color:var(--key);margin-bottom:27px">Your top genres</h2><ol class="w26-ranklist" id="rl"></ol><p class="cap">Tap a row</p></div>
<div data-theme="coral" class="col" style="width:370px"><h2 class="w26-h w26-h--sm" style="color:var(--key);margin-bottom:27px">Your top artists</h2><ol class="w26-ranklist w26-ranklist--photos" id="rp"></ol><p class="cap">.w26-ranklist--photos</p></div>
</div>
""",
script="""
var names = ['Jazz Pop', 'Hip-Hop', 'Pakistani Pop', 'Synth-Pop', 'Reggaeton'], rl = document.getElementById('rl');
var artists = ['Laufey', 'Kendrick Lamar', 'Ali Sethi', 'The Weeknd', 'Bad Bunny'], tint = [4, 2, 5, 3, 6];
document.getElementById('rp').innerHTML = artists.map(function (n, i) { return '<li><span class="w26-ranklist__n">' + (i + 1) + '</span><span class="w26-thumb w26-ph w26-ph--' + tint[i] + '"></span><span class="w26-ranklist__t">' + n + '</span></li>'; }).join('');
if (window.W26) {
  rl.innerHTML = names.map(function (n, i) { return '<li tabindex="0"' + (i ? '' : ' class="is-active"') + '><span class="w26-ranklist__n">' + (i + 1) + '</span><span class="w26-ranklist__t">' + n + '</span>' + W26.icons.play + '<span class="w26-eq w26-eq--row"></span><span class="w26-ranklist__hint">Tap to change tracks</span></li>'; }).join('');
  rl.addEventListener('click', function (e) { var li = e.target.closest('li'); if (!li) return; [].forEach.call(rl.children, function (c) { c.classList.toggle('is-active', c === li); }); });
}
""",
readme="""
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
""")

C["TrackList"] = dict(group="Lists and media", height=600, width=1290, subtitle="Stepped artwork, centred names, two-line rows",
css=".w26-tracklist .w26-thumb { width: var(--thumb); height: var(--thumb); }",
body="""
<div class="col" data-theme="coral" style="width:370px"><ol class="w26-tracklist">
<li><span class="w26-tracklist__n">1</span><span class="w26-thumb w26-ph w26-ph--2"></span><span class="w26-tracklist__text"><span class="w26-tracklist__t">From the Start</span><span class="w26-tracklist__a">Laufey</span></span></li>
<li><span class="w26-tracklist__n">2</span><span class="w26-thumb w26-ph w26-ph--4"></span><span class="w26-tracklist__text"><span class="w26-tracklist__t">Not Like Us</span><span class="w26-tracklist__a">Kendrick Lamar</span></span></li>
<li><span class="w26-tracklist__n">3</span><span class="w26-thumb w26-ph w26-ph--5"></span><span class="w26-tracklist__text"><span class="w26-tracklist__t">Pasoori</span><span class="w26-tracklist__a">Ali Sethi</span></span></li>
<li><span class="w26-tracklist__n">4</span><span class="w26-thumb w26-ph w26-ph--1"></span><span class="w26-tracklist__text"><span class="w26-tracklist__t">Blinding Lights</span><span class="w26-tracklist__a">The Weeknd</span></span></li>
<li><span class="w26-tracklist__n">5</span><span class="w26-thumb w26-ph w26-ph--6"></span><span class="w26-tracklist__text"><span class="w26-tracklist__t">DtMF</span><span class="w26-tracklist__a">Bad Bunny</span></span></li>
</ol><p class="cap">.w26-tracklist: artwork steps down with rank</p></div>
<div class="col" style="width:330px;justify-content:center"><ol class="w26-names"><li><i>1</i>Laufey</li><li><i>2</i>Kendrick Lamar</li><li><i>3</i>Ali Sethi</li><li><i>4</i>The Weeknd</li><li><i>5</i>Bad Bunny</li></ol><p class="cap">.w26-names: centred, one line each</p></div>
<div class="col" data-theme="lime" style="width:330px;justify-content:center"><ol class="w26-pairs"><li><i>1</i><div><b>Bewitched</b><span>Laufey</span></div></li><li><i>2</i><div><b>GNX</b><span>Kendrick Lamar</span></div></li><li><i>3</i><div><b>Love Language</b><span>Ali Sethi</span></div></li><li><i>4</i><div><b>After Hours</b><span>The Weeknd</span></div></li><li><i>5</i><div><b>Un Verano Sin Ti</b><span>Bad Bunny</span></div></li></ol><p class="cap">.w26-pairs: title over artist, left aligned</p></div>
""",
readme="""
Three ways to set a ranked top five: songs with artwork that shrinks as the rank falls, centred single-line names, and left-aligned title-and-artist pairs.

## Markup

```html
<ol class="w26-tracklist">
  <li><span class="w26-tracklist__n">1</span><img class="w26-thumb" src="…" alt="">
      <span class="w26-tracklist__text"><span class="w26-tracklist__t">From the Start</span><span class="w26-tracklist__a">Laufey</span></span></li>
</ol>

<ol class="w26-names"><li><i>1</i>Laufey</li>…</ol>

<ol class="w26-pairs"><li><i>1</i><div><b>Bewitched</b><span>Laufey</span></div></li>…</ol>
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
""")
