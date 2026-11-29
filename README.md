# 미로온 (maze-on)

A maze game that grows with your child from age 3 to 10. It is a single `index.html` file, so you only need to open it in a browser.

| World | Age | Friend → Goal | Maze size | Extra rules |
|---|---|---|---|---|
| 꽃밭 | 3 | Bunny → Carrot | 2×3 ~ 4×5 | Drag with a finger; a hint appears if the child stays still |
| 숲속 | 4–5 | Bear → Honey pot | 4×5 ~ 7×7 | Some dead ends |
| 바닷가 | 6–7 | Cat → Fish | 7×8 ~ 10×11 | Collect 3 stars, arrow buttons |
| 눈나라 | 8–9 | Penguin → Igloo | 11×12 ~ 15×16 | Find the key to open the door |
| 우주 | 10 | Space puppy → Rocket | 14×16 ~ 19×22 | Darkness: only nearby cells are visible |

- Each stage uses a fixed seed, so the same stage always gives the same maze.
- Controls: finger drag or tap, arrow buttons (hold to repeat), keyboard arrow keys or WASD.
- Progress (stars) is saved only in the browser's localStorage.
