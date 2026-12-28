---
title: Twelve cards, and a column of rock
---

**Not yet tested by a person.** The answers of both labs were computed. If you do one of them, tell us how far you were from the numbers.

In the first lab you buy grains for a tower that exists on paper only. In the second one you find out what kind of vessel a heap of rock is.

::: lab lab:bds-twelve-cards (Twelve cards, three tasks) {kind=activity materials=none}

You need a pencil and a calculator. Each line below is one card. The gas, the speed and the reaction are the ones of @ex:bds-three-sizes, and 80 percent of A shall react.

<!-- chb:allow H003 one table: the twelve cards of the lab -->
| form | width | share that works | grains fill | loss for a metre |
| :---- | ---: | ---: | ---: | ---: |
| ball | 1 mm | 0.178 | 0.60 | 12.52 kPa |
| ball | 2 mm | 0.092 | 0.60 | 4.36 kPa |
| ball | 4 mm | 0.047 | 0.60 | 1.71 kPa |
| ball | 6 mm | 0.031 | 0.60 | 1.03 kPa |
| ring | 1 mm | 0.283 | 0.45 | 6.93 kPa |
| ring | 2 mm | 0.150 | 0.45 | 2.32 kPa |
| ring | 4 mm | 0.077 | 0.45 | 0.88 kPa |
| ring | 6 mm | 0.052 | 0.45 | 0.52 kPa |
| wheel | 1 mm | 0.408 | 0.40 | 9.07 kPa |
| wheel | 2 mm | 0.224 | 0.40 | 2.89 kPa |
| wheel | 4 mm | 0.117 | 0.40 | 1.03 kPa |
| wheel | 6 mm | 0.079 | 0.40 | 0.60 kPa |

**Guess first.** The best card for a weak fan is ______. The best card for a low roof is ______.

**The height.** Compute it for each card: 0.805 m, divided by the share that works, divided by the part that the grains fill.

**The loss.** Multiply the height by the loss for a metre.

**Task 1, a weak fan.** It gives at most 20 kPa. Find the lowest tower.

**Task 2, a roof and a fan.** The tower may be 12 m high and the fan gives 30 kPa. Which cards fit?

**Task 3, a low roof.** The tower may be 5 m high. Which card fits, and what does it ask of the fan?

**The price.** A cubic metre of balls costs 1, of rings 2 and of wheels 3, in a money that we invent. Which card of task 2 is the cheaper one? Take a tower with an area of 1 m².

**Your own task.** Write one that only balls can win. Give it to a neighbour.
:::

::: figure fig:bds-lab-three-beds {fig=t6-11-lab-three-beds width=1}
Three of the cards after the first two steps, with the slip of the second task. The ball is too high and loses too much.
:::

## What the cards say {#sec:bds-cards-say}

Cover this part until you have your answers.

Where does 0.805 m come from? It is $u\ln(1/0.20)/k$ of @eq:bds-bed-length, and it is the bed that you would need if there were no gaps and no hindrance.

*Task 1.* Three cards pass: the ring of 6 mm and the wheels of 4 and 6 mm. The ring of 4 mm just misses, with 20.4. The lowest tower has the wheel of 4 mm, with 17 m and 18 kPa. The ring of 6 mm needs twice the tower.

*Task 2.* Two cards fit. The ring of 2 mm has 11.9 m and 28 kPa. The wheel of 2 mm has 9.0 m and 26 kPa. *No ball fits at all.* The ball of 1 mm passes the roof and asks for 94 kPa.

*Task 3.* Only the wheel of 1 mm, with 4.9 m. The fan has to give 45 kPa.

*The price.* In the tower with rings lie $11.9\times0.45 = \qty{5.4}{m^3}$ of grains, and they cost 10.7. In the one with wheels lie 3.6 m³, and they cost 10.8. That is a draw. So the price of the *tower* decides, and the wheels win.

*Your own task* needs something that is not on the cards. Balls can carry the weight of a tall bed, and thin rings break. Or somebody pays for grains only, and the pressure costs nothing: then the ball of 1 mm wins with a price of 4.5. Did your neighbour find a hole in your task? Then mend it. Real orders are written in this way, too.

We put the form of the grain in with volume over surface (@sec:pel-volume-over-surface), and we chose the empty shares. A maker would measure both.

::: lab lab:bds-a-column-of-rock (What kind of vessel is a heap of rock?) {kind=activity materials=none}

You need squared paper and a calculator. The numbers come from the study in Cape Town [@cherkaevdata2019]. We read them from the curves and rounded them. "Left" is the share of the tracer that is still to come.

*The slow run*, 0.0950 litres in an hour, with 0.89 litres of liquid in the rock:

<!-- chb:allow H003 one table: the washing out of the slow run -->
| hours | 0 | 1 | 2 | 3 | 5 | 7 | 10 | 14 | 19 | 25 | 32 | 40 | 48 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| left | 1.00 | 0.98 | 0.92 | 0.84 | 0.67 | 0.47 | 0.29 | 0.17 | 0.07 | 0.03 | 0.02 | 0.01 | 0 |

*The fast run*, 0.276 litres in an hour, with 0.95 litres of liquid in the rock:

<!-- chb:allow H003 one table: the washing out of the fast run -->
| hours | 0 | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 5.5 | 7 | 8.5 | 10 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| left | 1.00 | 0.90 | 0.72 | 0.57 | 0.46 | 0.29 | 0.21 | 0.12 | 0.06 | 0.02 | 0 |

**Guess first.** The column is a tube / a stirred tank / something between them. The fast run is more like a tube / less like a tube.

**Draw.** Plot both runs on one sheet.

**The mean.** Cut the area below the slow curve into strips between the points. Each strip is its width times the mean of its two heights. Add them up.

**The square.** Multiply each hour by its share, and make strips from the new row. Add them up and take twice the sum. Subtract the square of the mean.

**The number.** Divide by the square of the mean. Find the $\mathrm{Pe}$ in @eq:bds-spread-and-peclet that gives this value. Try values between 1 and 3.

**The other run.** Do the same with the fast run.

**The liquid.** Divide the liquid in the rock by the flow, for both runs. Compare with the two means.
:::

::: figure fig:bds-lab-column-curve {fig=t6-11-lab-column-curve width=1}
The paper for the slow run, with the first points in place.
:::

## What the rock says {#sec:bds-rock-says}

*The slow run.* The twelve strips add up to 8.77 h. The strips of the second row add up to 62.6 h². So
$$ \sigma^2 = 2\times62.6 - 8.77^2 = \qty{48}{h^2} , $$
and divided by 76.8 this is 0.63. The $\mathrm{Pe}$ that belongs to it is 1.6.

*The fast run.* The mean is 2.54 h, the spread 0.70, and $\mathrm{Pe}$ is 1.2.

*Both are nearer to a tank than to a tube.* In a plant with grains of one size you would call it a bad bed. In a mine nobody can choose, for the rock comes as it breaks. Is the difference between 1.6 and 1.2 real? We would not bet on it. In @sec:bds-real-column the slow run had 1.3, with all readings in place of 13, and a cut at three mean times moved it up to 2.2. With another zero no $\mathrm{Pe}$ fitted at all.

*The liquid.* The tracer was salt, and the liquid was water. Water divided by flow gives 9.4 h and 3.4 h. The means are 0.94 and 0.74 of that. In the fast run a quarter of the water seems not to take part. It may stand in corners, and its salt may come so slowly that we lost it in the last points of the curve. But look at the zero first. With the level before the salt as zero, the means are 10.0 h and 3.0 h, and most of the missing water is back. From this curve nobody can tell the two stories apart.

*It did not work?* If your spread came out above 1, look at the second row again. Its first value is 0, because the hour is 0. If your mean is near 9.4, you computed the space time and not the area.
