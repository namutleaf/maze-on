"""당근 뽑는 토끼: drawn by an image model (bunny-garden.png), tidied here."""
import sys, os
import numpy as np
from scipy import ndimage as nd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from storylib import load_ink, stroke, arc, trace, save

here = os.path.dirname(__file__)
ink = load_ink(os.path.join(here, 'bunny-garden.png'))

# fence rail: remove its end cap and run both rail lines on behind the carrot leaves (sky leaked into the grass)
ink[704:743, 205:227] = False
def run(y0, y1, x0):
    for y in range(y0, y1):
        x = x0
        while ink[y, x]: x += 1
        while x < 600 and not ink[y, x]: ink[y, x] = True; x += 1
run(693, 704, 190); run(743, 754, 190)

# right fence post: carry both of its sides down behind the watering can (the post leaked into the ground)
def down(x0, x1, y0):
    for x in range(x0, x1):
        y = y0
        while ink[y, x]: y += 1
        while y < y0 + 120 and not ink[y, x]: ink[y, x] = True; y += 1
down(950, 960, 790); down(1021, 1032, 790)

# snail: head top and the right antenna stalk (it had a gap)
ink[1026:1064, 962:1012] = False
stroke(ink, [(956, 1048), (970, 1045), (985, 1046), (998, 1050), (1010, 1056), (1018, 1062)], 11)
stroke(ink, [(992, 1020), (992, 1048)], 9)
# a spike sticking into the shell from its left edge
ink[1088:1120, 1039:1054] = False
# the knot where the shell meets the tail
ink[1108:1150, 1150:1196] = False
stroke(ink, arc(1107, 1082, 71, 8, 40), 11)
stroke(ink, [(1146, 1147), (1165, 1144), (1180, 1141), (1192, 1140), (1203, 1143)], 10)
# the shell's left side: a clean arc of the shell's own circle
yy, xx = np.mgrid[0:ink.shape[0], 0:ink.shape[1]]
r = np.hypot(xx - 1104.3, yy - 1081.3); a = np.degrees(np.arctan2(yy - 1081.3, xx - 1104.3)) % 360
ink[(r > 65) & (r < 82) & (a > 135) & (a < 218)] = False
ink[(r > 65) & (r < 100) & (a > 140) & (a < 192)] = False   # the body's back line that hugged the shell
ink[(r > 79.5) & (r < 100) & (a > 75) & (a <= 140)] = False   # a bulge under the shell
stroke(ink, arc(1104.3, 1081.3, 73.3, 40, 222, 40), 12)
stroke(ink, [(1004, 1052), (1018, 1056), (1036, 1058)], 11)   # the head's back line meets the shell
# smooth the snail's edges a little, and fill pinholes by the shell (not the eyes)
k = np.hypot(*np.mgrid[-5:6, -5:6]) <= 4.6
b = ink[990:1200, 920:1230]
b = nd.binary_opening(nd.binary_closing(np.pad(b, 6), k), k)[6:-6, 6:-6]
l, n = nd.label(~b); s = nd.sum(~b, l, range(1, n + 1))
for i, v in enumerate(s):
    ys, xs = np.where(l == i + 1)
    if v < 40 and xs.mean() + 920 > 1030: b[l == i + 1] = True
ink[990:1200, 920:1230] = b

# example colors, by hand: (x, y) in source pixels
G = '#a9da8c'; W = '#e8c48f'; B = '#8fd47a'; P = '#ff8fb1'; Y = '#ffd45c'
S = [(300, 420, '#cdeeff'), (660, 200, '#f9b8c8'), (950, 250, '#f9b8c8'), (485, 495, '#f7a1b5'), (840, 565, '#f7a1b5'), (650, 550, '#e0607a'),
     (800, 880, '#6fa8e8'), (640, 880, '#9cc6f2'), (650, 820, Y), (795, 825, Y), (640, 945, Y), (808, 760, '#6fa8e8'), (790, 1000, '#6fa8e8'),
     (430, 920, '#ff9a3c'), (300, 600, '#5cbf5a'), (510, 660, '#7fd36a'), (380, 760, '#5cbf5a'), (500, 760, '#7fd36a'),
     (90, 720, W), (990, 700, W), (1180, 700, W), (30, 715, W), (870, 720, W), (1080, 720, W), (1236, 715, W), (160, 715, W),
     (60, 600, B), (1180, 600, B), (150, 790, B), (250, 1040, B),
     (100, 1150, G), (230, 800, G), (40, 780, G), (1220, 800, G), (1225, 905, G), (1080, 760, G), (1236, 800, G), (600, 1000, G),
     (1150, 900, P), (1110, 800, P), (1000, 870, P), (975, 815, Y), (1104, 866, Y), (980, 1110, '#c9e86a'), (1130, 1060, '#f5b84a')]
crop = (6, 1248, 6, 1248)   # inside the picture's own border
k = lambda v: round((v - 6) / 1242 * 100, 1)
save(os.path.join(here, 'bunny-garden.json'), trace(ink, crop), [[k(x), k(y), c] for x, y, c in S])
