#!/usr/bin/env python3
"""Inline DejaVu fonts as data URIs into the prospectus HTML, replacing <!--FONTS-->."""
import base64, pathlib, sys

FONTS = {
    ("HD Serif", 400, "normal"): "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    ("HD Serif", 700, "normal"): "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    ("HD Sans",  400, "normal"): "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ("HD Sans",  700, "normal"): "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ("HD Mono",  400, "normal"): "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
}

def face(fam, wt, style, path):
    data = base64.b64encode(pathlib.Path(path).read_bytes()).decode()
    return (f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{wt};"
            f"font-display:swap;src:url(data:font/ttf;base64,{data}) format('truetype');}}")

def main(src, out):
    html = pathlib.Path(src).read_text(encoding="utf-8")
    css = "\n".join(face(f, w, s, p) for (f, w, s), p in FONTS.items())
    block = "<style>\n" + css + "\n</style>"
    if "<!--FONTS-->" not in html:
        sys.exit("placeholder <!--FONTS--> not found")
    html = html.replace("<!--FONTS-->", block, 1)
    pathlib.Path(out).write_text(html, encoding="utf-8")
    kb = len(html.encode("utf-8")) / 1024
    print(f"wrote {out} ({kb:.0f} KB, {len(FONTS)} faces embedded)")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
