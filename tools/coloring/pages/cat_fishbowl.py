"""어항 보는 고양이: drawn by an image model (cat-fishbowl.png), tidied here."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from storylib import load_ink, stroke, trace, save

here = os.path.dirname(__file__)
ink = load_ink(os.path.join(here, 'cat-fishbowl.png'))

K = '#f6b26b'; N = '#4a5a9a'; Cu = '#ff9fb5'; Wl = '#fff0d6'; Gl = '#cfeefa'; Wd = '#c98a55'; Y = '#ffe14d'
S = [(380, 330, '#2f3f7a'), (650, 250, '#2f3f7a'), (650, 470, '#2f3f7a'), (300, 500, '#2f3f7a'),
     (40, 300, Wl), (990, 300, Wl), (40, 960, Wl), (990, 960, Wl), (500, 40, Wl),
     (150, 300, Cu), (870, 300, Cu), (120, 650, Cu), (950, 600, Cu), (900, 653, '#6cc24a'), (845, 700, '#4fb36a'), (110, 455, '#e86f8f'), (915, 455, '#e86f8f'),
     (320, 440, K), (300, 700, K), (200, 860, K), (440, 690, K), (455, 800, K),
     (330, 535, '#ffa3b8'), (505, 520, '#ffa3b8'),
     (640, 720, Gl), (640, 600, '#e9f7fd'), (590, 728, '#ff9f1c'),
     (680, 255, Y), (385, 185, Y), (440, 285, Y), (590, 205, Y), (590, 360, Y), (768, 515, Y),
     (310, 245, '#ffffff'), (730, 365, '#ffffff'),
     (870, 820, '#e8865a'), (860, 700, '#6cc24a'), (920, 700, '#6cc24a'), (500, 900, Wd), (500, 865, '#e0a96d'),
     (500, 70, Wd), (60, 80, Wd)]
crop = (14, 1011, 13, 1005)
s = 100 / (crop[1] - crop[0])
save(os.path.join(here, 'cat-fishbowl.json'), trace(ink, crop), [[round((x - crop[0]) * s, 1), round((y - crop[2]) * s, 1), c] for x, y, c in S])
