# Coloring book story pages (이야기 그림)

Tools for turning a drawing into a page in the 색칠공부 → 이야기 그림 tab
(`STORY_PICS` in `index.html`). Each page is stored as one ink path (0..100 viewBox)
plus seed points that color the small example picture.

The best pages come from an image model (for example GPT): it draws, these tools
clean it up. Hand-drawn SVG pages work too, but look plainer (see `pages/bear-honey.js`).

## Setup
```
pip install numpy pillow scipy potracer
```
Node with Playwright is needed for `render_page.js` and `check.js`.

## Adding a picture from an image model
1. Ask for the picture with `style-guide.md` and `ref/bunny-garden-line.png` as the reference.
   Square, line art only, white background.
2. Save it as `pages/<name>.png` and copy `pages/bunny_garden.py` to `pages/<name>.py`.
   Keep `load_ink`, drop the bunny fixes, and list example colors by hand (x, y in picture pixels).
3. Run it, render it the way the game does, and look:
   ```
   python3 pages/<name>.py
   node check.js pages/<name>.json /tmp/check.png
   python3 check.py /tmp/check.png /tmp/map.png
   ```
   `map.png` paints each area its own random color. Things that should be separate but
   share a color have a gap in their outline. Test a suspected leak directly with game
   pixel pairs: `python3 check.py /tmp/check.png 810,560=700,990` prints `separate` or `SAME AREA`.
4. Fix gaps and rough lines in `pages/<name>.py` (see the bunny script: `stroke`, `arc`,
   erasing a box, local smoothing), and repeat step 3 until every part is its own area.
   Zoom in on the render, too: the user notices bumps and stray marks, not only leaks.
   For example colors, place each seed inside its own area: a seed that lands in the sky or
   the head paints the whole thing (a cheek seed once turned a duck pink). Render the example
   and look at it before adding the page.
5. Put it in the game: `python3 add_story.py pages/<name>.json p:<name> '<이름>'`
   (running it again replaces the same key).

## Checks that matter
- Check at game resolution with no widening (`check.py`). A check that thickens lines first
  misses narrow gaps; that happened with the snail and a fence post.
- The tiny blank corners outside the rounded border are fine.
- After adding a page, open it in the game and fill a few areas (sky, ground, the character).

## Files
- `storylib.py`: load ink, draw strokes and arcs, trace, seeds from a color render, save.
- `pages/bunny_garden.py` + `bunny-garden.png`: 당근 뽑는 토끼 (GPT drawing, with fixes).
- `pages/mouse_cheese.py`, `cat_fishbowl.py`, `penguin_sled.py`, `duck_rain.py` + their PNGs: four Gemini pages. They needed almost no line fixes (only the mouse's ears were open); most work was placing example colors.
- `pages/gemini_pages2.py` + `bear-honeypot.png`, `puppy-dig.png`, `squirrel-acorn.png`, `frog-lily.png`: a second Gemini batch (2048px, no line fixes needed). Its example colors are written in coordinates of a 700px grid over the game render, which is the easiest way to read positions off a picture.
- `pages/bear_honey.py` + `bear-honey.js`: 꿀단지 안은 곰돌이, hand-drawn; no longer in the game, kept as an example of a hand-drawn page.
- `render_page.js`: render a hand-drawn page's line and color versions.
- `check.js`, `check.py`: game-resolution area check.
- `add_story.py`: write a page into `index.html`.
