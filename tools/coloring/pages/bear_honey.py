"""꿀단지 안은 곰돌이: drawn by hand as SVG (bear-honey.js), colors taken from its color version."""
import sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from storylib import load_ink, trace, seeds_from_color, save

here = os.path.dirname(__file__)
tmp = os.environ.get('TMPDIR', '/tmp')
line, color = os.path.join(tmp, 'bear-line.png'), os.path.join(tmp, 'bear-color.png')
subprocess.run(['node', os.path.join(here, '..', 'render_page.js'), os.path.join(here, 'bear-honey.js'), line, color], check=True)
ink = load_ink(line, speck=0)
save(os.path.join(here, 'bear-honey.json'), trace(ink), seeds_from_color(ink, color))
