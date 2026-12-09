"""비 오는 날 오리: drawn by an image model (duck-rain.png), tidied here."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from storylib import load_ink, stroke, trace, save

here = os.path.dirname(__file__)
ink = load_ink(os.path.join(here, 'duck-rain.png'))

Sk = '#d6ecfb'; Gr = '#9fd87a'; Bu = '#6cc24a'; Y = '#ffe14d'; Um = '#ff6f91'; Um2 = '#ffd23f'; Pd = '#8fc9f0'
S = [(500, 80, Sk), (40, 40, Sk), (980, 40, Sk), (60, 400, Sk), (980, 400, Sk), (700, 450, Sk),
     (180, 190, '#ffffff'), (840, 140, '#ffffff'), (355, 135, '#ffd23f'),
     (100, 560, Bu), (800, 580, Bu), (950, 545, '#c98a55'), (990, 545, '#c98a55'),
     (100, 700, Gr), (950, 900, Gr), (750, 650, Gr),
     (480, 880, Pd), (300, 870, Pd),
     (480, 420, Y), (520, 680, Y), (330, 530, Y), (660, 560, Y), (380, 455, '#ffa3b8'), (578, 483, '#ffa3b8'),
     (470, 470, '#ff9f1c'), (470, 500, '#e0607a'),
     (370, 790, '#ff5a6e'), (590, 790, '#ff5a6e'),
     (520, 250, Um), (600, 200, Um2), (720, 195, Um), (870, 300, Um2), (650, 300, '#ffb3c7'), (760, 320, '#fff0b3'), (840, 380, '#ffb3c7'), (600, 850, '#ff5a6e'),
     (870, 700, '#8fd16a'), (830, 885, '#c9a8ff'), (880, 910, '#6cc24a')]
crop = (14, 1011, 13, 1005)
s = 100 / (crop[1] - crop[0])
save(os.path.join(here, 'duck-rain.json'), trace(ink, crop), [[round((x - crop[0]) * s, 1), round((y - crop[2]) * s, 1), c] for x, y, c in S])
