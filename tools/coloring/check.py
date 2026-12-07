"""python3 check.py render.png [map.png] [x,y=x,y ...]

Split the 1024px render into areas exactly as the game does (luma < 170 is a line, no
widening), print counts, save a random-color map, and for each `a=b` pair of game pixels
say whether the two points are in different areas (they should be, if they are different things).
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
ink = (im[..., 0] * .3 + im[..., 1] * .59 + im[..., 2] * .11) < 170
lab, n = nd.label(~ink)
sz = nd.sum(~ink, lab, range(1, n + 1))
print('areas', int((sz > 60).sum()), 'small (60-400px)', int(((sz > 60) & (sz < 400)).sum()))
args = sys.argv[2:]
if args and not '=' in args[0]:
    rng = np.random.default_rng(5); pal = rng.integers(60, 255, (n + 1, 3)); pal[0] = 0
    out = pal[lab].astype(np.uint8); out[ink] = 0
    Image.fromarray(out).save(args.pop(0))
for pair in args:
    a, b = [tuple(int(v) for v in p.split(',')) for p in pair.split('=')]
    la, lb = lab[a[1], a[0]], lab[b[1], b[0]]
    print(pair, 'on a line' if 0 in (la, lb) else ('SAME AREA (leak?)' if la == lb else 'separate'))
