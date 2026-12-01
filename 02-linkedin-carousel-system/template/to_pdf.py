#!/usr/bin/env python3
"""Merge slide-N.png in a draft folder into carousel.pdf (one 1200x1500 page per slide), using Chrome."""
import glob, os, re, subprocess, sys, tempfile

d = os.path.abspath(sys.argv[1])
pngs = sorted(glob.glob(os.path.join(d, "slide-*.png")), key=lambda p: int(re.findall(r"\d+", os.path.basename(p))[0]))
if not pngs:
    sys.exit("no slide-*.png in " + d)
html = ("<html><head><style>@page{size:1200px 1500px;margin:0}body{margin:0}"
        "img{display:block;width:1200px;height:1500px;page-break-after:always}</style></head><body>"
        + "".join(f'<img src="file://{p}">' for p in pngs) + "</body></html>")
with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
    f.write(html)
out = os.path.join(d, "carousel.pdf")
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu",
                "--no-pdf-header-footer", "--allow-file-access-from-files", f"--print-to-pdf={out}", "file://" + f.name],
               check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
os.unlink(f.name)
print(out)
