#!/usr/bin/env python3
"""Writes project/tokens.json. Every value is a measurement from the recording unless its usage says 'estimate'."""
import json, os
T = lambda n, v, u: {"name": n, "value": v, "usage": u}
th = lambda l, c, m: {"lilac": l, "coral": c, "lime": m}
color = [
 T("ground", "#1c1c1c", "The page. Every story sits on this near-black; it never changes with the theme. Measured on every scene (reads #1b1b1b to #1d1d1d under grain)."),
 T("surface", "#232323", "Raised panel behind a share card or sheet outside the story flow."),
 T("key", th("#968ef1", "#eb7d81", "#c9f56c"), "The one text colour of a page: headline, body, numbers, list rows, rules, selected chip fill. 6.0:1, 6.3:1 and 13.6:1 on ground."),
 T("lilac", "#968ef1", "The lilac key as a fixed value, for the rare surface that shows more than one theme at once: a theme picker, the cover. Pages use key."),
 T("coral", "#eb7d81", "The coral key as a fixed value. Same rule as lilac: pages use key."),
 T("lime", "#c9f56c", "The lime key as a fixed value. Same rule as lilac: pages use key."),
 T("on-key", "#1c1c1c", "Label on a key-colour fill (selected year chip, lime call to action)."),
 T("key-glow", th("#422e8e", "#8f3842", "#526527"), "Peak of the tinted light that hugs screen edges and corners (edge glow at a theme change, floor light behind a hero object)."),
 T("key-glow-rest", th("#2e2454", "#382124", "#303621"), "The same edge and corner light at rest. Soft, 60 to 150 pt falloff."),
 T("white", "#ffffff", "Chrome only: top-bar icons, timer line, Next, utility pill fill, active list row, hints. Never body copy."),
 T("on-white", "#1c1c1c", "Label on a white pill or an active badge."),
 T("white-muted", "rgba(255,255,255,0.62)", "Artist name in the now-playing pill; secondary chrome text. 7.6:1 on ground."),
 T("scrim-control", "rgba(28,28,28,0.65)", "Fill of every floating control: 40 pt top-bar circles, now-playing pill, 48 pt Next circle, badge, unselected chip. Invisible on ground, a dark plate over art or video."),
 T("scrim-video-top", "rgba(18,18,18,0)", "Top of the scrim over full-bleed video, at 10% of the height."),
 T("scrim-video", "rgba(18,18,18,0.87)", "Bottom of the video scrim: 0.69 at 43% of the height, 0.81 at 54%, 0.87 from 64% down. Key-colour text needs it."),
 T("scrim-hint", "rgba(0,0,0,0.73)", "Full-screen dim behind the first-run swipe hint, and the dim on video after an impact flash (0.5 there)."),
 T("track", "rgba(255,255,255,0.15)", "Unfilled part of the timer line. Only reads over bright art."),
 T("pill-done", "rgba(255,255,255,0.27)", "Fill of a pill that reports a finished action (Added to Your Library). Label is on-white."),
 T("dot-off", "rgba(255,255,255,0.30)", "Inactive pagination dot. Active dot is white."),
 T("card-stroke", "rgba(255,255,255,0.07)", "1 pt edge of a dark carousel card."),
 T("tier-1", "#abfaf2", "Count-up praise, first tier (number and label). Tiers step one second apart; tier 3 is lilac key, tier 4 is lime key."),
 T("tier-2", "#4fc9c3", "Count-up praise, second tier."),
 T("ramp-1", th("#2b234b", "#4f262a", "#2c4423"), "Field-art ramp, coolest stop: the halo where art meets ground. Field art is a blurred intensity field mapped through ramp-1 to ramp-8."),
 T("ramp-2", th("#5138c7", "#a03936", "#4e792a"), "Ramp stop 2. Lilac theme: violet. Coral: red. Lime: green."),
 T("ramp-3", th("#6a82df", "#b76038", "#856a3d"), "Ramp stop 3. Periwinkle / orange / olive."),
 T("ramp-4", th("#6ba584", "#849b3d", "#c34d5f"), "Ramp stop 4. Teal / yellow-green / red."),
 T("ramp-5", th("#568320", "#3ad457", "#a85597"), "Ramp stop 5. Green / vivid green / magenta."),
 T("ramp-6", th("#6f9b41", "#2eaf9b", "#7e69f0"), "Ramp stop 6. Leaf / teal / violet."),
 T("ramp-7", th("#bdefe8", "#4891ee", "#a1bcf8"), "Ramp stop 7. Mint / blue / pale periwinkle."),
 T("ramp-8", th("#e3c976", "#a9fffa", "#b5e4fb"), "Ramp stop 8, the hottest core. Only the arcs nearest the screen edge reach it. Peach / ice / sky."),
 T("card-gold", "#e9c572", "Trading card gradient, top-left arch."),
 T("card-mint", "#d0e5d1", "Trading card gradient, top right."),
 T("card-sky", "#89b6ed", "Trading card gradient, upper middle."),
 T("card-periwinkle", "#646fbd", "Trading card gradient, middle."),
 T("card-indigo", "#362286", "Trading card gradient, the darkest band, behind the name."),
 T("card-violet", "#5b48c3", "Trading card gradient, behind the stats."),
 T("card-teal", "#5e9281", "Trading card gradient, bottom-right corner."),
 T("card-text", "#ddfae8", "Labels and values printed on a trading card."),
 T("card-name-from", "#d8f8f5", "Left end of the gradient on a trading card name."),
 T("card-name-to", "#e8dbf7", "Right end of the gradient on a trading card name."),
 T("card-rule", "#e1dfff", "Hairline divider on a trading card."),
 T("card-ink", "#101214", "Type and marks printed on the lighter card spine."),
 T("card-locked", "#121212", "The un-revealed card: matte black body before the colour floods in."),
 T("card-locked-spine", "#3a3a3a", "Spine of the un-revealed card."),
 T("foil-silver", "#e0e7e7", "Pack foil, base."),
 T("foil-mint", "#b0f8ee", "Pack foil, mint streak through the centre."),
 T("foil-teal", "#78c1ca", "Pack foil, central teal streak."),
 T("foil-lavender", "#d0c7d3", "Pack foil, broad lavender areas."),
 T("foil-orchid", "#c578c8", "Pack foil, magenta streaks."),
 T("foil-ink", "#080808", "Everything printed on the foil pack."),
 T("ring-ice", "#bae4ed", "Chromatic avatar ring, innermost band."),
 T("ring-cyan", "#39c9c4", "Chromatic avatar ring, inner band at the sides."),
 T("ring-periwinkle", "#9491f6", "Chromatic avatar ring, middle band."),
 T("ring-magenta", "#b6528b", "Chromatic avatar ring, transition band."),
 T("ring-red", "#c44862", "Chromatic avatar ring, outer band; fades out over 2 pt."),
 T("chrome-pink", "#e05b8e", "3D object material, highlight band."),
 T("chrome-red", "#d93b3a", "3D object material, mid band."),
 T("chrome-olive", "#868547", "3D object material, transition band."),
 T("chrome-blue", "#277ec7", "3D object material, rim light and cool band."),
]
fam = {"display": "Archivo, \"Arial Black\", system-ui, sans-serif",
       "body": "Figtree, system-ui, -apple-system, sans-serif",
       "condensed": "Archivo, \"Arial Narrow\", sans-serif"}
S = lambda n, fs, lh, w, ls, sample, usage, **kw: dict({"name": n, "fontSize": "%spx" % fs, "lineHeight": "%spx" % lh, "fontWeight": w, "letterSpacing": ls, "sample": sample, "usage": usage}, **kw)
groups = [
 {"name": "Display (wide)", "family": "display", "styles": [
  S("display-hero", 218, 200, 900, "-0.02em", "64", "The one giant number of a count-up page. Figure height 160 pt, two thirds of the screen width. Every display style is set at stretch-display with cap-adjust; this specimen shows the family at its normal width."),
  S("display-stat", 82, 88, 900, "-0.01em", "32,481", "The minutes total and other five-figure counts. Digit height 60 pt; never scales while counting."),
  S("display-year", 50, 56, 900, "-0.01em", "2019", "Year numeral in the year browser. Digit height 36 pt."),
  S("display-tile", 41, 41, 900, "-0.01em", "Your Top Songs", "Title printed on a playlist cover. Leading equals size."),
  S("display-date", 32, 38, 900, "-0.01em", "January 1", "Date and time over video. Cap height 22 pt."),
  S("display-row", 31, 36, 900, "-0.01em", "Dream Pop", "Row name in a tappable ranked list. Cap height 22 pt; same size active or not."),
  S("display-reveal", 29, 34, 900, "-0.01em", "It’s a long story", "The answer on a reveal page. Cap height 20.7 pt."),
  S("display-lg", 28, 34, 900, "-0.01em", "Here we go,", "Opening headline. Cap height 20 pt."),
  S("display-md", 24, 29, 900, "-0.01em", "You wandered through", "The standard page headline, song title, caption. Cap height 17.3 pt, x-height 12.7. Two lines sit 28.7 pt apart."),
  S("display-md-light", 24, 29, 450, "0.05em", "songs in your year", "The rest of a headline sentence when one statistic is set in display-md. Weight is the only change."),
  S("display-sm", 20, 24, 900, "-0.01em", "Your top genres", "List and carousel titles, names in a compact ranked list. Cap height 14.3 pt."),
  S("display-sm-light", 20, 24, 450, "0.05em", "Your taste, in years", "Label above a hero number or year. The praise label above a count is 21 px at weight 500."),
  S("display-xs", 17, 20, 900, "0", "Night owl", "Value in a stat grid, rank eyebrow such as #2. Cap height 12 pt."),
  S("display-eyebrow", 16, 20, 450, "0.05em", "Your top song", "Eyebrow above a headline: the regular weight of the wide face. Cap height 11.5 pt."),
  S("display-chip", 14, 16, 900, "0", "2019", "Selected year chip, second line of the badge. Unselected chips use weight 400."),
  S("display-caps", 9, 10, 900, "0.02em", "TOP FAN %", "Capital labels on trading cards and packs; first badge line at 11 px."),
 ]},
 {"name": "Body (normal width)", "family": "body", "styles": [
  S("text-hint-lg", 20, 24, 700, "0", "Swipe up for more", "Label of the first-run swipe hint, white."),
  S("text-rank", 24, 28, 400, "0", "1", "Rank numeral beside a display-row name: deliberately light against the heavy name. 18 px beside thumbnails, 20 px in compact lists."),
  S("text-body-strong", 17, 22, 700, "0", "Kite Season, Neon Mango", "Artist line under a song title; weight 400 inside a list."),
  S("text-body", 16, 22, 400, "0", "Most of it after midnight, on Sundays.", "Every sentence of body copy, in the key colour, centred. Cap height 11.5 pt, x-height 8.5. Data values inside it are weight 700, same colour."),
  S("text-button", 16, 20, 700, "0", "Share this story", "Pill label."),
  S("text-hint", 13.5, 16, 400, "0", "Tap to change tracks", "Hint line inside an active row."),
  S("text-now-playing", 13, 16, 700, "0", "Slow Orbit", "Track title in the now-playing pill; the artist follows at weight 400 in white-muted."),
  S("text-caption", 11, 14, 400, "0", "Next", "The Next caption above its arrow button."),
 ]},
 {"name": "Condensed (cards and packs)", "family": "condensed", "styles": [
  S("cond-pack", 130, 111, 800, "-0.01em", "Top 5", "Title printed on a card pack. Cap height 95.5 pt, leading 0.86. Set at font-stretch 62%."),
  S("cond-name", 60, 60, 700, "0", "Kite Season", "Artist name on a trading card. Cap height 44 pt, one word per line on the back."),
  S("cond-lockup", 33, 33, 800, "0", "2026", "The year lockup on a card spine, always italic and rotated a quarter turn clockwise; the word after it is outlined, not filled.", fontStyle="italic"),
  S("cond-value", 30, 32, 700, "0", "20,736", "Statistic on a trading card front; 26 px on the back."),
 ]},
]
tok = {
 "name": "Wrapped '26 Study", "version": 1,
 "color": {"themes": [{"id": "lilac", "name": "Lilac"}, {"id": "coral", "name": "Coral"}, {"id": "lime", "name": "Lime"}], "tokens": color},
 "type": {"fonts": [], "families": fam, "groups": groups},
 "spacing": {"tokens": [
  T("space-1", "4px", "Hairline gaps: equaliser bars, badge lines."),
  T("space-2", "8px", "Icon to label inside the now-playing pill; rank inset from a rule."),
  T("space-3", "12px", "Top-bar side inset; pill inner padding left."),
  T("space-4", "16px", "List inset, carousel gap, thumbnail to text, card padding."),
  T("space-5", "20px", "Next button from the left edge; hint below its row name."),
  T("space-6", "24px", "Timer line side margin, pill side padding, bottom margin of the control row."),
  T("space-7", "27px", "Headline baseline to the cap top of its sub line."),
  T("space-8", "40px", "Above and below a hero number; carousel side inset."),
  T("space-9", "62px", "Hero object to the text blocks above and below it."),
  T("line-body", "22px", "Baseline pitch of body copy and hints, everywhere."),
  T("line-display", "28.7px", "Baseline pitch of a two-line display-md headline."),
  T("frame-w", "402px", "Reference frame width. All measurements were taken at 402 by 874 pt."),
  T("frame-h", "874px", "Reference frame height."),
  T("bar-top", "68px", "Top of the 40 pt top bar. Its centre line is y 88."),
  T("controls-bottom", "24px", "Bottom of the control row (Next, pill, badge) above the frame edge. The row is 48 pt tall, centre line y 826."),
 ]},
 "radius": {"tokens": [
  T("radius-none", "0px", "Album covers, photos in lists, share cards, the foil pack. Artwork is never rounded."),
  T("radius-video", "8px", "A video once it has shrunk into a card."),
  T("radius-card", "12px", "Three corners of a trading card; dark carousel cards."),
  T("radius-arch", "120px", "The fourth corner of a trading card: one quarter-circle arch, top-left on the front, top-right on the back."),
  T("radius-pill", "999px", "Every control: pills, chips, circles, the timer line, dots."),
 ]},
 "size": {"tokens": [
  T("size-control-sm", "32px", "Year chip and small utility pill height; mark disc in the top bar."),
  T("size-control", "40px", "Top-bar circle buttons; now-playing pill is 38.7."),
  T("size-control-lg", "48px", "Pills, the Next circle, the badge."),
  T("size-timer", "4px", "Timer line thickness."),
  T("size-rule", "1px", "List rules and card dividers."),
  T("size-dot", "8px", "Pagination dot; 17.5 pt pitch."),
  T("size-icon", "19px", "Chevron and arrow glyphs, 2 pt round stroke."),
  T("size-cover", "338px", "Hero album cover on a song page (frame minus two 32 pt margins)."),
  T("size-cover-grid", "82px", "Cell pitch of the cover grid; a resting cover is 25, a focused one 82."),
  T("size-card-w", "325px", "Trading card width; height 455 (5 to 7)."),
  T("size-avatar", "91px", "Ringed avatar disc; ring adds 9 pt."),
 ]},
 "shadow": {"tokens": [
  T("glow-hero", th("0 0 40px rgba(90,75,230,0.45)", "0 0 32px rgba(235,90,100,0.35)", "0 0 26px rgba(180,245,42,0.28)"), "Bloom behind a hero number once its count lands: grows over 1.3 s, holds 0.6 s, decays slowly. Apply as text-shadow. Lilac and lime measured; coral is an estimate."),
  T("shadow-stack", "4px 4px 6px rgba(0,0,0,0.35)", "Contact shadow of a card or record sleeve on the one beneath it."),
  T("glow-badge", "0 0 6px rgba(255,255,255,0.8)", "Halo of the badge the moment it turns on."),
 ]},
 "fontSetting": {"tokens": [
  T("stretch-display", "125%", "font-stretch of the display styles: Archivo at its widest. Lands within 2% of the width of the source face."),
  T("stretch-condensed", "62%", "font-stretch of the condensed card styles: Archivo at its narrowest."),
  T("stretch-hero", "90%", "font-stretch of the giant count-up numerals only (display-hero, display-stat). The source sets its biggest figures narrower than its headlines; year numerals stay at stretch-display."),
  T("cap-adjust", "cap-height 0.72", "font-size-adjust for display and condensed styles. The source face has a cap height of 0.72 em; this holds any stand-in to it, so the sizes in the type scale stay true to the source."),
 ]},
 "duration": {"tokens": [
  T("dur-flash", "83ms", "Timer line fade on completion; old content leaving at a theme change; one impact-flash frame group."),
  T("dur-push", "380ms", "Page change, a vertical push of one frame height: most of the travel in the first 200 ms, then a soft tail. Measured 367 to 400 ms."),
  T("dur-morph", "250ms", "Mark to now-playing pill and back; clock digit roll; pill width change."),
  T("dur-flip", "320ms", "Card flip, edge-on at 67 ms."),
  T("dur-enter", "650ms", "Rise and fade of a headline, row, cover or number. The workhorse."),
  T("dur-fade", "770ms", "Opacity-only entrance of body copy and data."),
  T("dur-zoom", "620ms", "Camera push into the chosen cover; card slide-in is 900."),
  T("dur-count", "1950ms", "Count-up of a hero number."),
  T("dur-glow", "1000ms", "Edge glow decay after a theme change, following a 300 ms hold."),
  T("stagger", "100ms", "Delay between siblings entering: list rows, title then cover then song then artist."),
  T("stagger-body", "800ms", "Delay from the first element to the body copy fade."),
  T("loop-field", "5400ms", "One period of the arc field at rest. Spectral rings loop in 3000."),
  T("loop-grain", "83ms", "Grain re-randomises every 5 frames (12 per second)."),
 ]},
 "easing": {"tokens": [
  T("ease-out", "cubic-bezier(0.3, 0.95, 0.85, 1)", "Every entrance. Fitted to the frames: 32% of the way at 83 ms, 55% at 167 ms, 82% at 333 ms, 96% at 500 ms. Nothing overshoots."),
  T("ease-in-out", "cubic-bezier(0.65, 0, 0.35, 1)", "Things that travel between two rests: chip row scroll, camera push, clock roll."),
  T("ease-in", "cubic-bezier(0.5, 0, 0.9, 0.4)", "Exits that fall or fly away: zoom through a cover, pack dropping, card thrown off the stack."),
  T("ease-push", "cubic-bezier(0.24, 0.55, 0.37, 1)", "The page push. Fitted to the frames: 40% of the height in the first 67 ms, 70% at 133 ms, 87% at 200 ms, then a soft tail. Both pages move together; the top bar stays put."),
  T("ease-flip", "cubic-bezier(0.25, 0.8, 0.3, 1)", "Card flip: fast through edge-on (67 ms), long settle."),
  T("ease-count", "cubic-bezier(0.45, 0, 0.4, 1)", "The count-up of a hero number."),
  T("ease-linear", "linear", "Timer line fill and body-copy fades."),
 ]},
 "distance": {"tokens": [
  T("rise", "48px", "How far a block travels up as it fades in."),
  T("rise-title", "90px", "Rise of the first headline on a freshly landed page."),
  T("rise-caption", "8px", "Rise of the Next caption."),
  T("scale-from", "0.8", "Starting scale of a pill as it fades in. The Next circle starts at 0.55."),
 ]},
}
os.makedirs("project", exist_ok=True)
json.dump(tok, open("project/tokens.json", "w"), indent=1, ensure_ascii=False)
names = [t["name"] for f, b in tok.items() if isinstance(b, dict) and f != "type" for t in b["tokens"]]
assert len(names) == len(set(names)), [n for n in names if names.count(n) > 1]
print(len(color), "colors;", sum(len(g["styles"]) for g in groups), "type styles;", len(names), "tokens")


# Nested themes: bundle.css repeats the themed values under [data-theme] so a page inside another page can carry its own theme.
def _nested():
    t = json.load(open("project/tokens.json")); out = ["/* @themes:start (generated by build/make_tokens.py from tokens.json) */"]
    for theme in ("lilac", "coral", "lime"):
        rows = []
        for fam in ("color", "shadow"):
            for tok in t[fam]["tokens"]:
                if isinstance(tok["value"], dict): rows.append("--%s: %s;" % (tok["name"], tok["value"][theme]))
        out.append('[data-theme="%s"] { %s }' % (theme, " ".join(rows)))
    out.append("/* @themes:end */")
    p = "project/components/bundle.css"; s = open(p).read(); block = "\n".join(out)
    if "/* @themes:start" in s:
        a = s.index("/* @themes:start"); b = s.index("/* @themes:end */") + len("/* @themes:end */"); s = s[:a] + block + s[b:]
    else:
        k = s.index(":where(:root)"); s = s[:k] + block + "\n" + s[k:]
    open(p, "w").write(s)
_nested()
