"""썰매 타는 펭귄: drawn by an image model (penguin-sled.png), tidied here."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from storylib import load_ink, stroke, trace, save

here = os.path.dirname(__file__)
ink = load_ink(os.path.join(here, 'penguin-sled.png'))

Sk = '#cdeeff'; Sn = '#f4fbff'; Sh = '#dcecfa'; P = '#3f4f7a'; R = '#ff5a6e'; Wd = '#c98a55'; Ic = '#bfe6f7'
S = [(500, 80, Sk), (40, 40, Sk), (980, 40, Sk), (60, 400, Sk), (980, 380, Sk),
     (120, 900, Sh), (900, 900, Sn), (600, 950, Sn), (40, 640, Sn), (980, 520, Sn),
     (170, 140, '#ffffff'), (850, 105, '#ffffff'), (870, 840, '#ffffff'),
     (150, 450, '#4fb36a'), (130, 590, '#a8693c'),
     (380, 330, P), (640, 330, P), (720, 580, P), (390, 700, P), (307, 497, P), (366, 585, P),
     (420, 420, '#ffffff'), (595, 420, '#ffffff'), (480, 440, '#ffb627'),
     (370, 440, '#ffa3b8'), (600, 455, '#ffa3b8'),
     (520, 210, R), (600, 110, '#ffffff'), (400, 260, '#ffffff'), (450, 250, R), (500, 245, '#ffffff'), (560, 245, R), (620, 255, '#ffffff'), (670, 285, R),
     (440, 555, '#ffd23f'), (600, 560, '#ffd23f'), (590, 620, '#ffd23f'),
     (330, 700, '#ffb627'), (520, 740, '#ffb627'),
     (450, 760, Wd), (520, 800, Wd), (300, 790, Wd), (230, 860, '#ff5a6e'), (440, 900, '#ff5a6e'),
     (870, 380, Ic), (820, 430, Ic), (920, 420, Ic)]
crop = (14, 1011, 13, 1005)
s = 100 / (crop[1] - crop[0])
save(os.path.join(here, 'penguin-sled.json'), trace(ink, crop), [[round((x - crop[0]) * s, 1), round((y - crop[2]) * s, 1), c] for x, y, c in S])
