---
title: Five Bodies on One Sheet
---

Here nobody looks through a telescope. You get the light, the albedo, the pressure and the gravity of five bodies, and you find out what an air does to a ground. You need a pencil, squared paper and a pocket calculator.

## The question {#sec:vns-sheet-question}

*Which bodies are warmer than their sunlight allows, and does the amount of carbon dioxide explain by how much?*

| | light $S$, W/m² | albedo $a$ | pressure, Pa | $g$, m/s² | carbon dioxide, % by mass | mean at the ground, K |
| :-- | --: | --: | --: | --: | --: | --: |
| Mercury | 9082.7 | 0.068 | next to 0 | 3.70 | | 440 |
| Venus | 2601.3 | 0.77 | 9,200,000 | 8.87 | 97.7 | 737 |
| Earth | 1361.0 | 0.294 | 101,400 | 9.82 | 0.064 | 288 |
| the Moon | 1361.0 | 0.11 | next to 0 | 1.62 | | not on the sheet |
| Mars | 586.2 | 0.250 | 636 | 3.73 | 96.2 | 214 |

Table: Five bodies from the sheets of NASA [@nasaplanets2026; @nasavenus2024; @nasaearth2024; @nasamars2025]. The shares by mass are computed from the shares by volume.

::: lab lab:vns-three-planets-one-sheet (Five bodies, two temperatures) {kind=data data=planet-sheets}

1. *Foretell.* Write the five names in a row, from the coldest to the warmest, as sunlight and albedo would have it. Do not compute yet.
2. *The light that is kept.* Compute $S(1-a)/4$ for each body.
3. *The bare ball.* Divide by $\sigma = 5.67 \times 10^{-8}$ and press the root key twice. This is @eq:vns-no-air. Compare the order with step 1.
4. *The gap.* Take the bare temperature away from the measured one. For the Moon there is no mean on the sheet. Write what you expect.
5. *The air.* Compute $P/g$ for the three bodies with an air. This is the mass over one square metre in kilograms.
6. *The gas.* Multiply by the share of carbon dioxide by mass.
7. *Draw.* Put the carbon dioxide on the lower axis, one square of 2 cm for each power of ten, from 1 to $10^7$ kg. Put the gap on the upright axis from 0 to 600 degrees. Mark the three points.
8. *Decide.* Does more carbon dioxide always go with a larger gap? Which body breaks the rule?

:::

## Compare {#sec:vns-sheet-compare}

Do your own first.

| | kept, W/m² | bare ball, K | gap | air, kg/m² | carbon dioxide, kg/m² |
| :-- | --: | --: | --: | --: | --: |
| Mercury | 2116 | 440 | 0 | next to 0 | |
| Venus | 150 | 227 | 510 | 1,040,000 | 1,010,000 |
| Earth | 240 | 255 | 33 | 10,300 | 6.6 |
| the Moon | 303 | 270 | we expect 0 or less | next to 0 | |
| Mars | 110 | 210 | 4 | 170 | 164 |

Table: What we got.

In order of the bare temperature it is Venus, Mars … no, look again: Mars 210, Venus 227, the Earth 255, the Moon 270 and Mercury 440. Few people put Venus in the second place.

Mars breaks the rule. It has 25 times the carbon dioxide of the Earth and an eighth of the gap. So the gas on its own does not decide. Pressure, water vapour and the warmth of the ground belong to it (@sec:vns-what-air-adds).

*The Moon* is a trap. A body without air has a hot day and a cold night. The mean of such temperatures lies *below* the bare ball, because the hot side sends out much more than its share. At the equator of the Moon the sheet has 95 K for the night and 390 K for the day [@nasaplanets2026].

*How sure is it?* The albedo of Venus is the weak number. With 0.75 in place of 0.77 the bare ball has 231 K. That moves the gap from 510 to 506, and nothing in the result hangs on it.

## Change one thing {#sec:vns-sheet-change}

Give the Earth the albedo of Venus and leave its greenhouse gap of 33 degrees as it is. How warm is the ground? Then ask what is wrong with this sum.

(The bare ball has 193 K, and with 33 degrees more it is 226 K, or −47 °C. But the gap would not stay. In such a cold the air would hold almost no water vapour, and most of the 33 degrees would go as well.)
