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

Places: 꽃밭 (flower garden), 숲속 (forest), 바다 (sea), 눈나라 (snow land), 우주 (space), 도시 (city), 개미굴 (ant tunnel), 하수도 (sewer), 피라미드 (pyramid), 목장 (ranch), 도로 (road), 아파트 (apartment), 사막 (desert). Each place has its own colors, wall and floor colors, decorations and default friends.

The goal belongs to the friend, not the place: each friend heads for something it likes, in any place and with a chosen friend too.

| Friend | Goal |
|---|---|
| 토끼 bunny | 당근, 딸기 |
| 병아리 chick | 옥수수 |
| 곰돌이 bear | 꿀단지, 물고기 |
| 북극곰 polar bear | 물고기 |
| 고슴도치 hedgehog | 도토리, 딸기, 수박 |
| 고양이 cat | 물고기, 우유 |
| 꽃게 crab | 조개 |
| 펭귄 penguin | 물고기 |
| 우주 강아지 puppy | 뼈다귀 |
| 외계인 alien | 로켓, 행성 |
| 개미 ant | 과자, 수박 |
| 생쥐 mouse | 치즈, 과자 |
| 아기 양 sheep | 클로버 |

## Choosing a friend
With "친구 고르기" on the home or stage screen, the child picks one friend (13 kinds × color) and an accessory (ribbon, flower, crown, party hat). That friend appears in every difficulty and every place. Choosing "매번 바뀌어요" goes back to the friend changing each stage.

## How to play: drawing like an activity book
- Draw the way with a finger or an Apple Pencil, like coloring a maze book with a colored pencil. Every line stays on the paper, wrong turns included.
- The pencil tip cannot cross a wall. It stops at the wall or slides along it, and the walls are drawn above the ink layer.
- You can lift the pencil and keep going, but only from a place you have already colored (at first, the start). This stops kids from jumping past walls.
- Going over a line again makes it darker, like a real colored pencil. There are 5 pencil colors.
- When the line reaches the goal, the friend runs along the way. With the keyboard, the arrow keys draw one cell at a time.
- While an Apple Pencil is on the screen, a resting palm is ignored.

## Bonus: connect the dots (점잇기)
A separate card at the bottom of the home screen. Join numbered dots in order with a finger or Apple Pencil; going back to dot 1 closes the shape, and the real picture fades in with its name ("도토리예요!").
- Age tabs: 3살 (4–6 big dots), 4–5살 (6–10), 6–7살 (10–16), 8–9살 (16–26), 10살 (26–40).
- 60 pictures: 16 from the maze art (house, gift, carrot, fish, rocket, star, ...) and 44 drawn straight from their own outline (heart, apple, balloon, moon, cloud, sun, tree, mushroom, ice cream, cupcake, tulip, leaf, pear, banana, kite, bell, crown, gem, sailboat, car, whale, duck, butterfly, cat, bunny, bear, ghost, pencil, lemon, egg, hat, sock, T-shirt, cup, lightning, drop, flower, tent, pizza, candy, letter, cactus, cookie, sparkle star). Drawn pictures get a fill color from a few choices, details and often a smiling face.
- Each picture is an outline path; its corners are kept as dots and the rest are spread evenly along the outline, so one picture works for any dot count. Pictures that need many corners only appear in older tabs (33 pictures in 3살, 56 in 4–5살, all 60 from 6–7살).
- When the shape closes, the word (for example "연필") shows big in the middle and is read aloud with the browser's Korean voice (Web Speech API, pitch raised and rate slowed for little ears; a voice like iOS "Yuna" is preferred when present). Once it has been read and at least 2 seconds have passed, a pulsing "눌러서 그림 보기" button appears; the picture only shows after the child taps the board. Then the voice says "연필이에요!".
- With the sound button off, nothing is read aloud (the tap still unlocks after 2 seconds). The voice depends on the device: iPad/iPhone and Chrome have Korean voices; a device without one stays silent.
- Draw freely like a colored pencil on paper: lines are not straightened or snapped, wobbles stay, and you can lift and continue anywhere. Touching the next dot with the line counts it. For 3살 and 4–5살 the next dot always glows; for older kids it glows after 5 seconds without progress.
- Calm mode applies here too. Progress per age tab is saved in the browser.
- The grid button (top right) opens a picker for any picture in any age tab. There are no locks in bonus play. Finished pictures show what they were and get a star; the rest stay a "?" surprise.
- 한글 tab (for kids who skip Hangul study but love dots): the dots draw a letter instead of a shape. 37 pages: the 14 consonants (ㄱ…ㅎ), then their syllable with ㅏ (가 나 다 … 하; 참 for ㅊ), then words (가방, 나비, 사자, 하마, 타조, 라면, 참새, 바나나, 마이크). Dots come from the same stroke definitions as 따라쓰기, in stroke order: on every end, corner and place where strokes meet (shared by both strokes), then evenly between. Each new stroke starts at a glowing dot; the pen lifts between strokes and no line is drawn across the jump ("손을 떼고 반짝이는 점에서 다시 시작해요"). Finishing shows the letter big and reads its name ("기역"); the tap shows the picture of a word that starts with it, with that word underneath and the first syllable in pink ("기역, 가방!", "가방의 가!", "가방이에요!"). Every picture word starts with ㅏ (가방, 나비, 다람쥐, 라면, 마이크, 바나나, 사자, 아이스크림, 자동차, 카메라, 타조, 파인애플, 하마) except 참새 for ㅊ. Ten of these pictures were drawn new for this tab. In the picker, the letters are shown (they are no secret).

## Bonus: tracing Korean words (따라쓰기)
Another card on the home screen. A word appears in notebook boxes (with a dashed cross), with its picture, a 🔊 button that reads it aloud and a "👀 순서 보기" button that animates the stroke order of the current letter.
- Tabs: ㄱㄴㄷ (phonics first: the 14 consonants then 10 vowels, one big letter at a time, in order; read as letter name plus a word, e.g. "기역, 곰", with that word's picture), 한 글자 (곰, 별, 달, 해, 집, ...), 두 글자 (사과, 토끼, 우유, 나비, ...), 세 글자 (고양이, 병아리, 바나나, 옥수수, ...). Every word has a picture.
- Letters are not drawn from a font: each syllable is split into its jamo (initial, vowel, final; double consonants and mixed vowels like ㅘ ㅟ are built from two parts), and each jamo is defined as strokes in the order children learn (top to bottom, left to right). The syllable layout depends on the vowel (standing, lying or mixed) and on whether there is a final consonant; letters with a final consonant get thinner strokes.
- Writing is limited to stroke order: the stroke to write now shows a pulsing green start dot, a dashed middle line, an arrow at the end and its number (the remaining strokes show their numbers in gray). A stroke counts only if it starts near the green dot (or a little way into the stroke, at most max(12 units, 20%) — the skipped start is filled in), stays near the line (going forward, no skipping ahead) and reaches the end. Starting elsewhere draws nothing; leaving the line erases that try with a short hint ("초록 점에서 시작해요", "선을 따라 천천히 그려요"). Lifting the pencil mid-stroke keeps the line drawn so far: the green dot moves to where it stopped ("초록 점에서 이어서 그려요") and the child carries on from there, so a lifted ㅌ never ends up looking like 三. The child's own wobbly pencil line is kept for every accepted stroke.
- If the child waits 3.5 seconds, a pencil dot shows how the current stroke goes.
- When every stroke of every letter is written, the word is read aloud and the next-word button appears.
- The grid button (top right) lists every letter or word of each tab, so a child can go straight to, say, ㄹ or 고양이. Nothing is locked; written ones get a star.

## Bonus: coloring book (색칠공부)
Another card on the home screen.
- Picture tabs:
  - 이야기 그림 (first tab): story pages drawn by image models, then tidied: 당근 뽑는 토끼 (GPT), 치즈 안은 생쥐, 어항 보는 고양이, 썰매 타는 펭귄, 비 오는 날 오리, 꿀단지 든 곰돌이, 땅 파는 강아지, 도토리 안은 다람쥐, 연잎 쓴 개구리 (Gemini). The temporary hand-drawn 꿀단지 안은 곰돌이 page was taken out (a save that had it colored drops that mark). Each is a drawing traced into one ink path (`STORY_PICS`), with gaps closed so every area is its own: the overalls pocket, the hole in the watering can handle, the grass under the fence. Its example picture is made at load time by painting a list of seed points (`seeds`, one per area) into their areas.
  - 쉬운 그림: 43 simple shapes with one or a few areas.
  - 친구들: the 12 friends.
  - 먹을 것·물건: 21 rewards and things.
  - 그림 장면: 144 scenes for older children: each of the 12 friends in each of 12 places (들판, 바닷가, 밤하늘, 눈 오는 날, 숲속, 꽃밭, 바닷속, 우주, 비 오는 날, 무지개 언덕, 캠핑장, 산골짜기), with something it likes. Each has its own seeded layout (side, trees, stars, flowers…) and 20–96 areas, about 39 on average.
- Every other picture is made from the game's own drawings by taking the colors out. Lines stay dark, every other shape turns white (even a navy penguin), and filled shapes that had no outline get one.
- The page is split into areas at the lines (a flood fill at 1024×1024). A stroke colors only the area it started in, so color never runs over a line. A stroke that starts on a line goes to the nearest area.
- Tools:
  - ✏️ 색연필: grainy colored pencil, drawn as one continuous line per stroke.
  - 🪣 채우기: one tap fills a whole area, for the youngest.
  - 🧽 지우개: rubs color out.
  - ↩︎ 되돌리기: undoes the last 6 steps. The restart button clears the page, and that can be undone too.
- 13 pencils. A small example picture (the original colors) sits next to the tools.
- "다 칠했어요" celebrates, reads the name aloud and marks the picture as done. In the grid picker, a done picture shows the child's own coloring as its thumbnail.
- Work is kept:
  - Each page is saved in the browser's IndexedDB, so it is still there after closing the app.
  - Thumbnails are kept in localStorage.
- Apple Pencil wins over a resting palm, as in the other games.

## Reading aloud
점잇기 and 따라쓰기 read words with the device's Korean voice (Web Speech API). iPad/iPhone Safari only allows speech inside a real tap, so speech is queued and spoken on the next touchend/click (or after 1.5 s on desktops). If the device has no Korean voice, nothing is read (an English voice reading Hangul sounds wrong and scary). The parents' box on the home screen has a "🔊 목소리 확인" button that speaks a test line and shows which Korean voice was found and whether it started, finished or failed.

## Calm mode (순한 모드)
A checkbox on the home screen and the stage screen (both stay in sync). When it is on, success has no confetti, sparkle bursts, hopping or popping animations, and no screen shaking. The fanfare becomes one soft sound. Good for kids who are sensitive to stimulation. The setting is saved in the browser.

Stages open in order as you clear them. The "모든 단계 열기" checkbox opens every stage (for parents and testing). Progress is saved only in the browser's localStorage.
