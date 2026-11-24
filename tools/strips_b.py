#!/usr/bin/env python3
"""Cut a rendered page into overlapping horizontal strips trimmed to the ink box (pass B helper).
Usage: python3 tools/strips_b.py IN.png OUTPREFIX N"""
import sys
from PIL import Image, ImageOps
im = Image.open(sys.argv[1]).convert('L')
n = int(sys.argv[3])
bbox = ImageOps.invert(im).point(lambda v: 255 if v > 80 else 0).getbbox()
x0, y0, x1, y1 = bbox
x0 = max(0, x0 - 15); x1 = min(im.width, x1 + 15); y0 = max(0, y0 - 15); y1 = min(im.height, y1 + 15)
h = (y1 - y0) / n
for i in range(n):
    a = int(y0 + i * h - 110) if i else y0
    b = int(y0 + (i + 1) * h + 110) if i < n - 1 else y1
    im.crop((x0, max(y0, a), x1, min(y1, b))).save(f"{sys.argv[2]}-{i+1}.png")
print(bbox)
