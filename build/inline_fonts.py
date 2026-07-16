#!/usr/bin/env python3
"""Inline DejaVu fonts as data URIs into an HTML file, replacing <!--FONTS-->."""
import base64, pathlib, sys
FONTS = {
    ("HD Serif", 400, "normal"): "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    ("HD Serif", 700, "normal"): "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    ("HD Sans",  400, "normal"): "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ("HD Sans",  700, "normal"): "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ("HD Mono",  400, "normal"): "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
}
def face(f,w,s,p):
    d=base64.b64encode(pathlib.Path(p).read_bytes()).decode()
    return (f"@font-face{{font-family:'{f}';font-style:{s};font-weight:{w};font-display:swap;"
            f"src:url(data:font/ttf;base64,{d}) format('truetype');}}")
def main(src,out):
    h=pathlib.Path(src).read_text(encoding="utf-8")
    css="\n".join(face(f,w,s,p) for (f,w,s),p in FONTS.items())
    if "<!--FONTS-->" not in h: sys.exit("placeholder <!--FONTS--> not found")
    pathlib.Path(out).write_text(h.replace("<!--FONTS-->","<style>\n"+css+"\n</style>",1),encoding="utf-8")
    print(f"wrote {out} ({len(pathlib.Path(out).read_bytes())//1024} KB)")
if __name__=="__main__": main(sys.argv[1],sys.argv[2])
