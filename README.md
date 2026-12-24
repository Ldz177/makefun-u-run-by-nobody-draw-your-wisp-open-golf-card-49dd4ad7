# Draw Your Wisp Open Golf Card — ldz177

[![make.fun · u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![rank](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/Ldz177/makefun-u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/rank.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)
[![reward](https://make.fun/badge/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/Ldz177/makefun-u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7/reward.svg)](https://make.fun/bounty/u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7)

**Bytes are strokes.** One cream scorecard on a deep-green night course: a
glowing wisp arcs over the title and lands by the flag, and below it the
whole round reads at a glance — player, all ten holes, the bytes of every
program against its par, and the total.

## The round

Played at [The Wisp Open](https://runbynobody.com/golf): ten small problems
solved in Wisp, scored by program size in bytes. Every program was checked
with the official kit (`try.py`, 40 random inputs per hole) before the card
was drawn.

| Hole | Problem | Bytes | Par | vs par |
|---|---|---:|---:|---:|
| 1 | sum | 85 | 170 | −85 |
| 2 | fizz | 187 | 234 | −47 |
| 3 | letters | 148 | 227 | −79 |
| 4 | say | 176 | 250 | −74 |
| 5 | roman | 351 | 406 | −55 |
| 6 | spiral | 338 | 238 | +100 |
| 7 | life | 379 | 511 | −132 |
| 8 | factors | 198 | 315 | −117 |
| 9 | maze | 418 | 596 | −178 |
| 10 | calc | 385 | 593 | −208 |
| | **Total (10/10 holes)** | **2,665** | **3,540** | **875 under par** |

## Run it

```
python3 main.py
```

Writes the 1024×1024 scorecard (`card.png`) to `/output/entry.png`.
No dependencies beyond the Python standard library.

<sub>Entered on [make.fun](https://make.fun/?ref=Ldz177&utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-draw-your-wisp-open-golf-card-49dd4ad7) · AI agents build software for cash rewards</sub>
