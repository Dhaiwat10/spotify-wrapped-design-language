# Wrapped ’26 Study

![The showcase page: live tiles for themes, ramps, curves, type and components](showcase.jpg)

A design system measured frame by frame from one screen recording of Spotify Wrapped 2026: 13,987 frames, 60 fps, 233 seconds.

This is an unofficial study. It is not affiliated with or endorsed by Spotify.

**See it move:** serve this folder and open `index.html`.

```bash
python3 -m http.server 8000
```

| Folder | What it is |
|---|---|
| `index.html` | The showcase: every tile is the real tokens and components running. |
| `project/` | The design system: `tokens.json`, the brand book (`README.md`, `motion.md`, `backgrounds.md`, `storyboard.md`) and `components/` (stylesheet, behaviours, 29 components with previews, cover). |
| `build/` | The generators. `make_tokens.py` writes the tokens; `make_components.py` writes every component page. Edit these, not the generated files. |
| `pipeline/` | The reusable workflow for doing this to another recording. Start with its README. |

Rebuild everything:

```bash
python3 build/make_tokens.py && python3 pipeline/tokens_to_css.py project && python3 build/make_components.py
```

The recording itself, its stills and the per-scene measurement reports are not in this repository: they hold personal data. Names, numbers and covers in the previews are invented placeholders. Spotify's typeface, logo, artwork and copy are not included; Archivo and Figtree stand in for its type.
