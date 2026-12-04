# 미로온 (maze-on)

A maze game that grows with your child from age 3 to 10. It is a single `index.html` file, so you only need to open it in a browser.

## How stages are made
- There are 1,000 stages per world, 5,000 in total. Nothing is stored ahead of time: each stage is generated on the spot.
- `world + stage number → hash → seed`, so **the same stage always gives the same maze and the same look**, while every stage is different.
- Difficulty: maze size grows steadily over the first 50 stages, then varies inside the world's range. Every 10th stage is a big one.
- Maze algorithms are mixed: backtracker (long winding paths) or Prim (many short branches). Snow and space worlds add some loops.
- The start point is a random corner, and the goal is the cell farthest from the start.
- To raise the count, change `STAGES_PER_WORLD`.

## How the art varies
- 2 heroes and 2 goals per world. Each has 3–4 color palettes, and sometimes an accessory (ribbon, flower, crown, party hat).
- Wall color (3 options), wall shape (line or pebbles), floor pattern (3 kinds), and floor and background decorations (flowers, leaves, shells, snowflakes, stars) also change from stage to stage.

| World | Age | Friends → Goals | Maze size | Extra rules |
|---|---|---|---|---|
| 꽃밭 | 3 | Bunny, chick → Carrot, strawberry | 2×3 ~ 5×6 | Drag with a finger, hint when idle |
| 숲속 | 4–5 | Bear, hedgehog → Honey pot, acorn | 4×5 ~ 8×9 | Some dead ends |
| 바닷가 | 6–7 | Cat, crab → Fish, shell | 7×8 ~ 11×12 | Collect 3 stars |
| 눈나라 | 8–9 | Penguin, polar bear → Igloo, snowman | 10×11 ~ 15×16 | Key needed |
| 우주 | 10 | Space puppy, alien → Rocket, planet | 13×15 ~ 19×22 | Darkness (only nearby cells visible) |

## How to play: drawing like an activity book
- Draw the way with a finger or an Apple Pencil, like coloring a maze book with a colored pencil. Every line stays on the paper, wrong turns included.
- The pencil tip cannot cross a wall. It stops at the wall or slides along it, and the walls are drawn above the ink layer.
- You can lift the pencil and keep going, but only from a place you have already colored (at first, the start). This stops kids from jumping past walls.
- Going over a line again makes it darker, like a real colored pencil. There are 5 pencil colors.
- When the line reaches the goal, the friend runs along the way. With the keyboard, the arrow keys draw one cell at a time.
- While an Apple Pencil is on the screen, a resting palm is ignored.

## Calm mode (순한 모드)
A checkbox on the home screen and the stage screen (both stay in sync). When it is on, success has no confetti, sparkle bursts, hopping or popping animations, and no screen shaking. The fanfare becomes one soft sound. Good for kids who are sensitive to stimulation. The setting is saved in the browser.

Stages open in order as you clear them. The "모든 단계 열기" checkbox opens every stage (for parents and testing). Progress is saved only in the browser's localStorage.
