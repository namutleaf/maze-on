"""치즈 안은 생쥐: drawn by an image model (mouse-cheese.png), tidied here."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from storylib import load_ink, stroke, trace, save

here = os.path.dirname(__file__)
ink = load_ink(os.path.join(here, 'mouse-cheese.png'))

# right ear: close the inner ear's opening and join the ear to the head on both sides of the tuft
stroke(ink, [(769, 246), (781, 268), (786, 298), (781, 330), (765, 354)], 7)
stroke(ink, [(628, 285), (645, 302), (661, 321)], 7)
stroke(ink, [(690, 372), (688, 392)], 7)
# left ear: close the inner ear's opening
stroke(ink, [(397, 195), (380, 211), (370, 236), (366, 263), (368, 291)], 7)

E = '#e8cfa6'; D = '#c9a27a'; M = '#d6cfe0'; P = '#ffc2d1'; C = '#ffd23f'; H = '#f0b429'; Wd = '#c98a55'; G = '#7cc45a'
S = [(300, 180, E), (700, 150, E), (880, 250, E), (100, 350, E), (900, 420, E), (560, 120, E),
     (40, 40, D), (990, 40, D), (500, 960, D), (100, 900, D), (900, 900, D),
     (470, 330, M), (350, 260, M), (790, 330, M), (660, 760, M), (590, 815, M), (470, 645, M),
     (420, 240, P), (720, 300, P), (760, 880, P), (397, 428, '#ffa3b8'), (617, 458, '#ffa3b8'), (493, 424, '#ff8fa3'), (505, 474, '#e0607a'),
     (300, 720, C), (380, 525, '#ffe680'), (170, 890, C), (310, 915, C),
     (265, 650, H), (385, 712, H), (300, 780, H), (310, 570, H), (410, 632, H), (425, 805, H), (215, 720, H),
     (610, 690, '#8fd3ff'), (520, 745, '#6fb8f0'),
     (155, 505, '#fff6d6'), (155, 432, '#ffb627'), (130, 578, Wd), (265, 343, Wd), (240, 305, '#8fd3ff'), (292, 315, '#8fd3ff'),
     (860, 595, '#ff9fc6'), (855, 500, '#fff0b3'), (782, 470, Wd), (950, 470, Wd)]
crop = (14, 1011, 13, 1005)
s = 100 / (crop[1] - crop[0])
save(os.path.join(here, 'mouse-cheese.json'), trace(ink, crop), [[round((x - crop[0]) * s, 1), round((y - crop[2]) * s, 1), c] for x, y, c in S])
