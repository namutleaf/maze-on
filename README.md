# 미로온 (maze-on)

A maze game that grows with your child from age 3 to 10. It is a single `index.html` file, so you only need to open it in a browser.

## How stages are made
- There are 1,000 stages per world, 5,000 in total. Nothing is stored ahead of time: each stage is generated on the spot.
- `world + stage number → hash → seed`, so **the same stage always gives the same maze and the same look**, while every stage is different.
- Difficulty: maze size grows steadily over the first 50 stages, then varies inside the world's range. Every 10th stage is a big one.
- Maze algorithms are mixed: backtracker (long winding paths) or Prim (many short branches). Snow and space worlds add some loops.
- The start point is a random corner, and the goal is the cell farthest from the start.
- To raise the count, change `STAGES_PER_WORLD`.

## Difficulty and places
Difficulty (by age) and place (theme) are separate. Each difficulty level goes through 13 places, one per stage in its own shuffled order, so every place appears once in any 13 stages in a row.

| Difficulty | Age | Maze size | Rule |
|---|---|---|---|
| 아기 걸음 | 3 | 2×3 ~ 5×6 | Hint shows if the child stays still |
| 꼬마 탐험가 | 4–5 | 4×5 ~ 8×9 | Some dead ends |
| 별 모으기 | 6–7 | 7×8 ~ 11×12 | Collect 3 stars |
| 열쇠 찾기 | 8–9 | 10×11 ~ 15×16 | Key needed |
| 어둠 탐험 | 10 | 13×15 ~ 19×22 | Darkness (only nearby cells visible) |

Places: 꽃밭 (flower garden), 숲속 (forest), 바다 (sea), 눈나라 (snow land), 우주 (space), 도시 (city), 개미굴 (ant tunnel), 하수도 (sewer), 피라미드 (pyramid), 목장 (ranch), 도로 (road), 아파트 (apartment), 사막 (desert). Each place has its own colors, wall and floor colors, decorations, default friends and goals (for example 하수도: mouse → cheese, 피라미드: treasure chest, 도로: finish flag, 사막: watermelon).

## Choosing a friend
With "친구 고르기" on the home or stage screen, the child picks one friend (13 kinds × color) and an accessory (ribbon, flower, crown, party hat). That friend appears in every difficulty and every place. Choosing "매번 바뀌어요" goes back to the friend changing each stage.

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
