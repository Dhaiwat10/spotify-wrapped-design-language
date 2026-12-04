#!/usr/bin/env python3
"""Compile project/tokens.json -> project/tokens.css (CSS custom properties + one class per type style).
usage: tokens_to_css.py <project_dir>
Same layout the Design System page compiles: first theme on :root, one [data-theme] block per further theme."""
import json, sys, os, re

proj = sys.argv[1] if len(sys.argv) > 1 else "project"
t = json.load(open(os.path.join(proj, "tokens.json")))
out = ["/* %s — generated from tokens.json */" % t.get("name", "tokens")]
themes = [th["id"] for th in t["color"]["themes"]]


def val(tok, theme):
    v = tok["value"]
    if isinstance(v, dict):
        v = v.get(theme, v.get(themes[0]))
    m = re.fullmatch(r"\{(.+)\}", str(v))
    return "var(--%s)" % m.group(1) if m else v


def block(sel, toks, theme, only_themed=False):
    rows = []
    for k in toks:
        if only_themed and not (isinstance(k["value"], dict) and theme in k["value"]):
            continue
        rows.append("  --%s: %s;" % (k["name"], val(k, theme)))
    return "%s {\n%s\n}" % (sel, "\n".join(rows)) if rows else ""


color = t["color"]["tokens"]
shadow = t.get("shadow", {}).get("tokens", [])
out.append(block(':root, [data-theme="%s"]' % themes[0], color + shadow, themes[0]))
for th in themes[1:]:
    b = block('[data-theme="%s"]' % th, color + shadow, th, only_themed=True)
    if b:
        out.append(b)
rest = []
for fam, body in t.items():
    if fam in ("color", "type", "shadow", "name", "version", "meta") or not isinstance(body, dict):
        continue
    for k in body.get("tokens", []):
        rest.append("  --%s: %s;" % (k["name"], k["value"] if not isinstance(k["value"], (int, float)) else "%spx" % k["value"]))
for key, stack in t["type"].get("families", {}).items():
    rest.append("  --font-%s: %s;" % (key, stack))
out.append(":root {\n%s\n}" % "\n".join(rest))
for g in t["type"].get("groups", []):
    for s in g["styles"]:
        fam = s.get("family", g.get("family"))
        rows = ["  font-family: var(--font-%s);" % fam]
        for css, key in (("font-size", "fontSize"), ("line-height", "lineHeight"), ("font-weight", "fontWeight"), ("letter-spacing", "letterSpacing"), ("font-style", "fontStyle")):
            if key in s:
                rows.append("  %s: %s;" % (css, s[key]))
        out.append(".%s {\n%s\n}" % (s["name"], "\n".join(rows)))
open(os.path.join(proj, "tokens.css"), "w").write("\n".join(out) + "\n")
print("wrote", os.path.join(proj, "tokens.css"), "| themes:", ", ".join(themes), "| colors:", len(color))
