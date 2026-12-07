"""Helpers for coloring-book story pages: clean line art, trace it, pick seed colors.

A page is a square ink bitmap (True = ink). It ends up in index.html as
STORY_PICS entry { key, name, seeds, d }: one ink path in a 0..100 viewBox,
plus seed points that color one area each for the small example picture.
"""
import json, math
import numpy as np
import potrace
from PIL import Image, ImageDraw
from scipy import ndimage as nd


def load_ink(path, thresh=140, speck=150):
    """Dark pixels of a picture as ink; specks smaller than `speck` pixels are dropped."""
    im = np.asarray(Image.open(path).convert('L')).astype(int)
    ink = im < thresh
    if speck:
        lab, n = nd.label(ink)
        sz = nd.sum(ink, lab, range(1, n + 1))
        for i, s in enumerate(sz):
            if s < speck:
                ink[lab == i + 1] = False
    return ink


def stroke(ink, pts, w):
    """Draw a round-capped line through `pts` (pixel coordinates) into `ink`."""
    m = Image.new('L', (ink.shape[1], ink.shape[0]), 0)
    d = ImageDraw.Draw(m)
    d.line(pts, fill=255, width=w, joint='curve')
    for x, y in (pts[0], pts[-1]):
        d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=255)
    ink[np.asarray(m) > 0] = True


def arc(cx, cy, r, a0, a1, n=12):
    """Points along a circle, angles in degrees (0 = right, 90 = down)."""
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def trace(ink, crop=None):
    """Ink bitmap -> one SVG path in a 0..100 viewBox (use with fill-rule evenodd)."""
    if crop:
        x0, x1, y0, y1 = crop
        ink = ink[y0:y1, x0:x1]
    S = 100 / ink.shape[1]
    pl = potrace.Bitmap(~ink).trace(turdsize=20, alphamax=1.0, opticurve=True, opttolerance=0.3)
    f = lambda v: ('%.2f' % (v * S)).rstrip('0').rstrip('.')
    P = lambda p: f(p.x) + ' ' + f(p.y)
    out = []
    for c in pl:
        s = 'M' + P(c.start_point)
        for g in c.segments:
            s += ('L' + P(g.c) + 'L' + P(g.end_point)) if g.is_corner else ('C' + P(g.c1) + ' ' + P(g.c2) + ' ' + P(g.end_point))
        out.append(s + 'Z')
    return ''.join(out)


def seeds_from_color(ink, color_png):
    """One seed per area: its deepest point, colored as in a color render of the same picture."""
    C = np.asarray(Image.open(color_png).convert('RGB'))
    lab, n = nd.label(~nd.binary_dilation(ink, iterations=2))
    dist = nd.distance_transform_edt(lab > 0)
    S = 100 / ink.shape[1]
    seeds = []
    for i in range(1, n + 1):
        m = lab == i
        if m.sum() < 200:
            continue
        y, x = np.unravel_index(np.where(m, dist, 0).argmax(), m.shape)
        r, g, b = C[y, x]
        if min(r, g, b) > 245:
            continue   # white stays white
        seeds.append([round(x * S, 1), round(y * S, 1), '#%02x%02x%02x' % (r, g, b)])
    return seeds


def save(path, d, seeds):
    json.dump({'d': d, 'seeds': seeds}, open(path, 'w'), ensure_ascii=False)
    print(path, 'path', len(d), 'seeds', len(seeds))
