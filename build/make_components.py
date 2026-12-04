#!/usr/bin/env python3
"""Writes project/components/<Comp>/{README.md,preview.html} and local copies under verify/previews/ that
load tokens.css, bundle.css and bundle.js the way the design-system page's preview frame does."""
import os, sys, importlib
sys.path.insert(0, os.path.dirname(__file__))
C = {}
for mod in ("components_a", "components_b", "components_c"):
    C.update(importlib.import_module(mod).C)

HEAD = """<!-- @dsCard group="{group}" height={height}{width} subtitle="{subtitle}" -->
<!doctype html>
<html lang="en" data-theme="lilac">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name}</title>
{local}<style>
.cap {{ margin: 8px 0 0; font: 400 12px/16px var(--font-body); color: var(--white-muted); text-align: center; }}
.col {{ display: flex; flex-direction: column; align-items: center; }}
.crop {{ position: relative; width: 402px; overflow: hidden; flex: none; background: var(--ground); }}
.crop > .w26-story {{ position: absolute; left: 0; }}
{css}</style>
</head>
<body class="w26-stage{stage}">
{body}
<script>
{script}
if (window.W26) W26.mount();
</script>
</body>
</html>
"""
LOCAL = '<link rel="stylesheet" href="../../project/tokens.css"><link rel="stylesheet" href="../../project/components/bundle.css"><script src="../../project/components/bundle.js"></script>\n'

os.makedirs("verify/previews", exist_ok=True)
for name, c in C.items():
    d = "project/components/%s" % name
    os.makedirs(d, exist_ok=True)
    args = dict(name=name, group=c["group"], height=c["height"], width=(" width=%d" % c["width"]) if c.get("width") else "",
                subtitle=c["subtitle"], css=c.get("css", ""), stage=" " + c["stage"] if c.get("stage") else "",
                body=c["body"].strip(), script=c.get("script", "").strip())
    html = HEAD.format(local="", **args)
    assert "<iframe" not in html and len(html) < 256000
    open(d + "/preview.html", "w").write(html)
    open(d + "/README.md", "w").write(c["readme"].strip() + "\n")
    open("verify/previews/%s.html" % name, "w").write(HEAD.format(local=LOCAL, **args))
idx = ['<!doctype html><meta charset="utf-8"><title>previews</title><body style="background:#111;color:#ccc;font:14px system-ui">']
for name, c in C.items():
    idx.append('<p><a style="color:#9cf" href="%s.html">%s</a> · %s · %s</p>' % (name, name, c["group"], c["height"]))
open("verify/previews/index.html", "w").write("\n".join(idx))
print(len(C), "components:", ", ".join(C))
