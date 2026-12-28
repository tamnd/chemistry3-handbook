---
title: "Two labs with a pencil"
---

**Not yet tested by a person.** The answers of both labs were computed. If you do one of them, tell us how far your pencil was from the numbers.

In the first lab you design two beds, and a line is all you need for it. In the second one you look for the bottom of a valley.

::: lab lab:wrm-two-beds-on-paper (Leave less than one percent) {kind=activity materials=none}

You need squared paper, a ruler and a pencil. The gas is the one of the chapter, with a rise of 120 K.

**The map.** Draw the temperature to the right, from 180 to 480 °C, and the conversion upwards, from 0.86 to 1.00. Make it as large as the sheet. Put in the points of the equilibrium and join them with a smooth curve.

<!-- chb:allow H003 one series: the points of one curve, for the pencil -->
| °C | 180 | 220 | 260 | 300 | 340 | 380 | 420 | 460 | 480 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| conversion | 0.999 | 0.997 | 0.994 | 0.988 | 0.980 | 0.969 | 0.955 | 0.939 | 0.930 |

**Guess first.** How warm may the gas be at the inlet of the second bed, if less than 1 percent of the CO is to be left? I say ______ °C.

**The first bed.** Choose an inlet $T_0$ between 250 and 350 °C. The line does not start on your sheet, because $X = 0$ is far below it. Find two points that lie on the sheet: at $X = 0.86$ the gas has $T_0 + 103$ °C, and at $X = 1$ it has $T_0 + 120$ °C. Make two crosses, lay the ruler along them, and draw up to the curve (@fig:wrm-lab-line-on-film). Read the end.

**The cooler.** Go from the end straight to the left, to the inlet of the second bed. Choose where to stop.

**The second bed.** Each 0.01 of conversion is a step of 1.2 K to the right. Draw this line up to the curve, and read how much CO is left.

**Look for pairs.** Find two different pairs of inlets that leave less than 1 percent. Then find the *warmest* second inlet that still does it.
:::

::: figure fig:wrm-lab-line-on-film {fig=t6-04-lab-line-on-film width=1}
The map of the first lab, with the first line for an inlet of 300 °C. The ruler lies along the two crosses.
:::

## What your lines should say {#sec:wrm-lines-find}

Cover this part until you have your pairs.

<!-- chb:allow H003 one table: CO left in percent for twelve pairs, to compare with -->
| first inlet | second 200 °C | second 250 °C | second 275 °C | second 300 °C |
| :-- | --: | --: | --: | --: |
| 250 °C | 0.22 | 0.57 | 0.85 | 1.22 |
| 300 °C | 0.23 | 0.59 | 0.88 | 1.25 |
| 350 °C | 0.24 | 0.62 | 0.91 | 1.29 |

The numbers are the percent of the CO that is left. Your pencil will be off by 0.1 or 0.2, and that is good work.

*Look down a column.* A hundred degrees at the first inlet change nearly nothing. The first bed only sets the point where the second one starts. *Look along a row.* Here each step counts. With the first inlet at 300 °C, the second one may have about 280 °C and no more.

*It did not work?* If more than 4 percent is left behind the second bed, you forgot to go to the left. If your second line is as long as the first one, you started it at 0.86. It starts at the height where the first one ended.

**Now the clock.** The table likes the pair with 200 °C best. The map does not show why somebody would refuse it. A catalyst can be slow, and at 200 °C it is slowest. With the speed of our model, a second bed from 200 °C needs about 82 parts of grains to come to 0.99, and one from 275 °C needs 10 (@ex:wrm-last-percent). So a slow catalyst forbids the coldest inlet. You choose the warmest one that keeps the promise, and then you go some degrees colder, for safety.

::: lab lab:wrm-where-is-the-valley (Where do you cut?) {kind=activity materials=none}

You need squared paper, a ruler and a pencil. An invented liquid comes in at 330 K, and it would get 60 K warmer if all of A reacted. Its rate was computed along the adiabatic line. The rate at the inlet counts as 1.

<!-- chb:allow H003 one series, for the pencil -->
| conversion | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| rate | 1.00 | 1.42 | 1.96 | 2.62 | 3.38 | 4.19 | 4.92 | 5.35 | 5.11 | 3.61 |

**Warm up.** What is the temperature at $X = 0.5$?

**Turn it round.** Compute one over the rate for each column, with two digits behind the point. Draw it against the conversion. Let one square be 0.1 wide and 0.1 high.

**Guess.** A tank goes to 0.9, and a tube goes to 0.9. Which one has the smaller area?

**Count.** Count the squares of the tank. Then count the squares under the curve.

**Cut.** Put your pencil on the lowest point of the valley. A tank goes from 0 to this place, and a tube goes on to 0.9. Count again. How much do you save against the better one of the two?
:::

## What the valley says {#sec:wrm-valley-find}

At $X = 0.5$ the liquid has $330 + 30 = 360$ K.

One over the rate is 1.00, 0.70, 0.51, 0.38, 0.30, 0.24, 0.20, 0.19, 0.20, 0.28. The lowest point lies at about 0.7.

| vessel to 0.9 | squares |
| --- | --- |
| one tube | 33 |
| one tank | 25 |
| a tank to 0.7, then a tube | $13 + 4 = 17$ |

One tank beats one tube, although the reaction is of first order. The two together save a third of the tank. The exact bottom is at 0.72, and a cut at 0.6 costs only one square more. *A valley with a flat floor forgives you.* That is good news for the builder, because the real rate is never known to the last digit.

If your tube has much fewer than 33 squares, look at the strips from 0 to 0.3. The tower on the left holds more than half of the area, and it is easy to cut it off.

## Change one thing {#sec:wrm-labs-change}

Take the second lab, and suppose that somebody cools the liquid at 330 K all the way. Then the rate is $1 - X$, and the curve is that of Chapter 1. Draw it into the same sheet. How many squares has the tube now? The rule of first order gives $\ln 10 = 2.3$, or 230 squares. The heat saved you six squares of seven.
