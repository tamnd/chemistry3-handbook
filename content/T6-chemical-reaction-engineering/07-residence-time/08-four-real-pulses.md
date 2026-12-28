---
title: Four real pulses
---

Four times somebody in Sheffield poured salt water into a stirred vessel and let a probe write down what came out [@bangert2026; @bangertdata2026]. The four records lie before you. Which of them would you believe? And which would you send back?

*Your guess.* Of the salt that was poured in, the probe found ______ percent in the worst test and ______ percent in the best.

## The question {#sec:rtd-data-lab}

::: lab lab:rtd-four-tests (Which test do you believe?) {kind=data data=T6/sheffield-tracer}

You need a pencil, a ruler, squared paper and a pocket calculator, and an hour. With a table program on a computer it takes half of that.

*The vessels.* In each test 6.5 g of salt went in at the time zero, dissolved in 20 mL of water.

| Test | Water in the vessel | Flow, by the meter | Stirrer | Turns in a minute |
| :-- | --: | --: | :-- | --: |
| 1.1 | 973 mL | 0.22 L/min | small, 26 mm | 100 |
| 1.3 | 486 mL | 0.60 L/min | small, 26 mm | 100 |
| 1.4 | 973 mL | 0.60 L/min | small, 26 mm | 100 |
| 2.1 | 973 mL | 0.60 L/min | large, 50 mm | 100 |

*The records.* The time is in seconds, and the salt in grams per litre. We chose thirteen or fourteen of the readings of each test, turned the conductivity into salt with the slope of the authors, and took the first reading in clear water as zero.

<!-- chb:allow H003 four measured records, for the pencil -->
| $t$, 1.1 | $c$ | $t$, 1.3 | $c$ | $t$, 1.4 | $c$ | $t$, 2.1 | $c$ |
| --: | --: | --: | --: | --: | --: | --: | --: |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 8.12 | 16 | 0.07 | 22 | 0.02 | 5 | 0.34 |
| 10 | 9.52 | 18 | 3.45 | 26 | 3.73 | 10 | 3.15 |
| 20 | 9.93 | 20 | 11.86 | 30 | 6.96 | 20 | 4.18 |
| 30 | 7.65 | 24 | 9.70 | 34 | 4.39 | 30 | 4.01 |
| 40 | 4.25 | 30 | 7.83 | 40 | 3.22 | 45 | 3.48 |
| 60 | 2.42 | 40 | 5.36 | 60 | 2.49 | 60 | 2.93 |
| 90 | 1.81 | 50 | 3.24 | 80 | 1.89 | 80 | 2.27 |
| 120 | 1.49 | 60 | 2.29 | 100 | 1.50 | 100 | 1.77 |
| 180 | 1.12 | 80 | 0.99 | 130 | 0.93 | 130 | 1.18 |
| 240 | 0.79 | 100 | 0.60 | 160 | 0.60 | 160 | 0.78 |
| 300 | 0.51 | 130 | 0.20 | 200 | 0.31 | 200 | 0.44 |
| 420 | 0.29 | 200 | 0 | 260 | 0.15 | 260 | 0.16 |
| 600 | 0 | | | 380 | 0.02 | 360 | 0.04 |

1. *Draw.* Put all four into one picture. Say in one sentence for each what you see, before you compute anything.
2. *The clock of the pump.* Compute $\tau$ for each test.
3. *Strips.* Choose one test. Two readings next to each other make a strip. Its area is the width multiplied by the mean of the two heights, and its time is the middle of the two times. Write the area, the area multiplied by the time, and the area multiplied by the squared time in three columns. Add each column.
4. *The salt that was found.* Multiply the area by the flow in litres per second. How many of the 6.5 g is this?
5. *The mean and the spread.* Divide the second sum and the third sum by the first. Take the square of the mean from the last one. Compute $\bar t/\tau$ and $N = \bar t^{\,2}/\sigma^2$.
6. *Compare* with the table below, and share the other three tests with friends or with a program.
7. *The verdict.* Put the four tests in an order, from the one you believe most to the one you believe least. Write down your reason *before* you read on.
:::

## Compare {#sec:rtd-data-compare}

| Test | $\tau$ | Salt found | $\bar t$ | $\bar t/\tau$ | $\sigma$ | $N$ |
| :-- | --: | --: | --: | --: | --: | --: |
| 1.1 | 265 s | 42 % | 114 s | 0.43 | 126 s | 0.8 |
| 1.3 | 48.6 s | 49 % | 46 s | 0.95 | 29 s | 2.5 |
| 1.4 | 97.3 s | 48 % | 92 s | 0.94 | 67 s | 1.8 |
| 2.1 | 97.3 s | 63 % | 84 s | 0.87 | 67 s | 1.6 |

*How exact are you?* With fourteen readings you come close to the whole record. We computed it with all readings too, and no mean moved by more than two percent. If your numbers differ by more than that, look at the units of the flow first: 0.60 L/min is 0.010 L/s.

**What holds.** Compare 1.3 with 1.4. The flow is the same, and the vessel holds twice as much. The mean doubles, from 46 to 92 seconds. This is the rule $\bar t = V/\dot V$ in two real numbers.

**What does not hold.** In no test was all the salt found. In the best one more than a third is missing.

**Can the meter be the reason?** Suppose the true flow was larger by one factor, the same for all. The factor that repairs the salt of test 1.1 is 2.4, and it repairs the mean as well. In tests 1.3 and 1.4 a factor of two repairs the salt and spoils the mean, because it makes the mean twice as long as the space time. So one wrong meter cannot explain all four.

**The stirrer.** Tests 1.4 and 2.1 differ in nothing but the stirrer. With the large one the first peak is lower, and more of the salt is found. This fits the idea that heavy salt water sank and that the small stirrer did not lift it. The outlet lies at the base of the vessel [@bangert2026], so sunken salt runs out early and makes the high first peak. It does not tell us where the missing salt went. *Fits* is not *proves*. To prove it one would look at the floor, or pour in a tracer that is not heavier than water.

**Our verdict.** We believe 2.1 most and 1.1 least. Others can have another order, if they give a reason. But nobody should take $N$ from test 1.4 and write "our vessel is like two tanks", as long as half of the salt is missing.

## Change one thing {#sec:rtd-data-change}

*Move the zero.* The straight line of the authors calls a reading zero that lies a little higher than our clear water. For test 1.4 this takes 0.22 g/L off each value. What is left below zero counts as zero. Do the sums again.

You find 39 percent of the salt in place of 48, a mean of 73 seconds in place of 92, and $N = 2.9$ in place of 1.8. In your drawing the whole curve moves down by a millimetre or two, and "two tanks" became "three tanks". This is why a report must say what it called zero.

*Bend the line.* The authors tested the probe at seventeen known strengths, and those points do not lie on one straight line. In weak salt water the reading climbs faster. We put the readings between the two nearest points in place of the line. Then the salt found falls to 36, 45, 41 and 55 percent, and the means get shorter by 4 to 8 percent. So still less salt is found, and the order of the four tests stays.

*What we did not check.* We do not have the vessel. We do not know how far the flow meter was wrong on these days. Each test was done once, so nobody can say how much a second pulse would differ from the first. And our explanation with the floor is a guess.
