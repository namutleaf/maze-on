#!/usr/bin/env python3
"""Turn a coloring-page PNG into a story page for index.html (STORY_PICS).

  python3 tools/trace_story.py page.png [--out DIR] [--close 2] [--speck 40]

Steps: grayscale -> threshold -> drop small ink specks and tiny white holes ->
close small gaps in the lines -> trace with potrace -> scale to a 100x100 path.
Then the page is split into white regions the same way the game does it
(1024px, luminance < 170 is ink) and every region is reported, so leaks
(two areas that should be separate but touch) and crumbs (regions too small
to tap) can be fixed before the page goes in.

Writes to DIR: line.png (cleaned bitmap), page.svg (traced), regions.png
(each region a random color, to eyeball leaks) and d.txt (the path for `d:`).
Needs: potrace, numpy, scipy, pillow.
"""
import argparse, os, re, subprocess, tempfile
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

N = 1024  # COLOR_N in index.html


def clean(img, close, speck):
    g = np.asarray(img.convert('L').resize((N, N), Image.LANCZOS), dtype=np.float32)
    ink = g < 128
    if close:
        st = ndi.generate_binary_structure(2, 1)
        ink = ndi.binary_closing(ink, st, iterations=close)
    lab, n = ndi.label(ink)                      # drop loose specks of ink
    sizes = ndi.sum(ink, lab, range(1, n + 1))
    ink &= np.isin(lab, np.nonzero(sizes >= speck)[0] + 1)
    lab, n = ndi.label(~ink)                      # fill pinholes inside lines
    sizes = ndi.sum(~ink, lab, range(1, n + 1))
    ink |= np.isin(lab, np.nonzero(sizes < speck)[0] + 1)
    return ink


def trace(ink):
    with tempfile.TemporaryDirectory() as t:
        pbm = os.path.join(t, 'a.pbm')
        Image.fromarray(np.where(ink, 0, 255).astype(np.uint8)).convert('1').save(pbm)
        svg = subprocess.run(['potrace', pbm, '-s', '-o', '-', '-t', '4', '-a', '1', '-O', '0.4',
                              '--flat', '-W', '100pt', '-H', '100pt'], capture_output=True, text=True, check=True).stdout
    # potrace writes coordinates in tenths of the page (scale .1, flipped y); bake that into the numbers
    m = re.search(r'transform="translate\(([-\d.]+),([-\d.]+)\) scale\(([-\d.]+),([-\d.]+)\)"', svg)
    tx, ty, sx, sy = map(float, m.groups())
    k = 100 / 100  # page is 100pt wide, viewBox 0..100
    d = ' '.join(re.findall(r'<path d="([^"]+)"', svg))
    out, nums, cmd, rel, cur, start, i = [], [], None, False, [0.0, 0.0], [0.0, 0.0], 0
    # potrace emits M/m, l, c and z: convert all to absolute and transform
    toks = re.findall(r'[MmLlCcZz]|-?\d*\.?\d+(?:e-?\d+)?', d)

    def tp(x, y):
        return (tx + sx * x) * k, (ty + sy * y) * k

    while i < len(toks):
        t = toks[i]
        if t in 'MmLlCcZz':
            cmd = t; i += 1
            if t in 'Zz':
                out.append('Z'); cur = start[:]
            continue
        n = {'M': 2, 'm': 2, 'L': 2, 'l': 2, 'C': 6, 'c': 6}[cmd]
        v = list(map(float, toks[i:i + n])); i += n
        if cmd.islower():
            v = [v[j] + cur[j % 2] for j in range(n)]
        pts = [tp(v[j], v[j + 1]) for j in range(0, n, 2)]
        letter = cmd.upper()
        out.append(letter + ' '.join(f'{x:.2f} {y:.2f}' for x, y in pts))
        cur = v[-2:]
        if letter == 'M':
            start = cur[:]; cmd = 'l' if cmd == 'm' else 'L'
    return ''.join(out).replace(' -', '-')


def regions(d, out):
    svg = os.path.join(out, 'page.svg')
    with open(svg, 'w') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="{N}" height="{N}">'
                f'<rect width="100" height="100" fill="#fff"/><path fill="#3a2e4a" fill-rule="evenodd" d="{d}"/></svg>')
    png = os.path.join(out, 'traced.png')
    subprocess.run(['node', '-e', '''
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:%d,height:%d}});await p.goto('file://'+process.argv[1]);
await p.screenshot({path:process.argv[2]});await b.close();})();''' % (N, N), svg, png], check=True)
    g = np.asarray(Image.open(png).convert('RGB'), dtype=np.float32)
    lum = g[..., 0] * .3 + g[..., 1] * .59 + g[..., 2] * .11
    lab, n = ndi.label(lum >= 170)
    sizes = ndi.sum(np.ones_like(lab), lab, range(1, n + 1)).astype(int)
    rng = np.random.default_rng(1)
    pal = np.vstack([[58, 46, 74], rng.integers(90, 255, (n, 3))]).astype(np.uint8)
    Image.fromarray(pal[lab]).save(os.path.join(out, 'regions.png'))
    tiny = int((sizes < 150).sum())
    print(f'{n} regions; {tiny} crumbs under 150px (hard to tap); largest {sorted(sizes)[-3:]}')
    for r in np.argsort(-sizes)[:40]:
        ys, xs = np.nonzero(lab == r + 1)
        print(f'  region {r + 1:3d}: {sizes[r]:7d}px  center ({xs.mean() / N * 100:.1f}, {ys.mean() / N * 100:.1f})')


def main():
    a = argparse.ArgumentParser()
    a.add_argument('png'); a.add_argument('--out', default='story-out')
    a.add_argument('--close', type=int, default=2, help='close gaps up to about 2x this many px (at 1024)')
    a.add_argument('--speck', type=int, default=40, help='drop ink blobs / white holes smaller than this (px)')
    o = a.parse_args()
    os.makedirs(o.out, exist_ok=True)
    ink = clean(Image.open(o.png), o.close, o.speck)
    Image.fromarray(np.where(ink, 0, 255).astype(np.uint8)).save(os.path.join(o.out, 'line.png'))
    d = trace(ink)
    open(os.path.join(o.out, 'd.txt'), 'w').write(d)
    print(f'path: {len(d)} chars')
    regions(d, o.out)


if __name__ == '__main__':
    main()
