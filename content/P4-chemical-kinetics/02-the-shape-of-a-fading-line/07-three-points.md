---
title: Three points
---

**A lab on paper.** You need five numbers and a calculator, or a spreadsheet. A program read the numbers from the page of the article, and nobody typed them.

## The question

How much can three points tell? The dye of @sec:fad-dye fades faster with more hydroxide. Does the constant follow a power, or a straight line with a foot? And if you could have *one* more run, which one would you ask for?

::: lab lab:fad-three-points (Three points and two laws) {kind=data data=crystal-violet-2020}

All the work here is with numbers. Do not get the dye or the hydroxide for it: the dye is harmful, and the hydroxide burns skin and eyes.

**The constants** [@salahudeen2020, Table 1]. The dye had $\qty{2.6e-5}{mol/L}$ at the start in each run.

| $[\ce{OH-}]_0$, mol/L | $k'$ at 21 °C, 1/min | $k'$ at 6 °C, 1/min |
| --- | --- | --- |
| 0.008 | 0.146 | not determined |
| 0.016 | 0.230 | 0.147 |
| 0.024 | 0.313 | 0.189 |

**Your work.**

1. **The order from pairs.** Take the three points at 21 °C two by two, and compute the order in hydroxide from each pair. Do you get the same number three times?
2. **The power.** Draw $\ln k'$ against $\ln[\ce{OH-}]_0$, lay the best line through the three points, and write down $k' = K\,[\ce{OH-}]_0^{\,m}$.
3. **The line.** Draw $k'$ against $[\ce{OH-}]_0$, and write down $k' = a + b\,[\ce{OH-}]_0$. What would $a$ mean, if it is real?
4. **Who misses by how much?** Compute what each law says at the three points, and take off the measured constants. The paper gives 1.4 percent as the error of four repeats of one experiment. Can you throw one of the two laws out?
5. **One more run.** Compute what both laws say at 0.002, 0.004, 0.04 and 0.08 mol/L. Where are they furthest apart, in percent? Now think of the clock too: the authors read the colour every 30 seconds. Which run would you ask for?
6. **The cold runs.** Do step 3 with the two points at 6 °C. Look at your two feet, and at your two slopes. Is there anything strange?

:::

## Compare

Do your own work first. These are our numbers.

- **Pairs.** The two lower points give 0.66, the two upper ones 0.76, and the two outer ones 0.69. The paper used the upper pair, so it has 0.76. A true power would give the same number each time, within the errors. With 1.4 percent on each constant, one pair of neighbours is good to 0.03 or 0.05. So 0.66 and 0.76 are nearly two errors apart. This is a hint and no proof.
- **The power:** $k' = 4.06\,[\ce{OH-}]_0^{\,0.69}$.
- **The line:** $k' = 0.0627 + 10.4\,[\ce{OH-}]_0$. The foot would say that the dye also fades without any hydroxide from the bottle, with 0.063 per minute, and that the order in hydroxide is one.
- **The misses.** The line misses by 0.0002 at the most, and that is better than anybody can measure. The power misses by up to 0.004, or 1.9 percent. That is a little more than one error. The line looks better. But three points and two free numbers leave only *one* number to test with. You cannot throw the power out.

::: figure fig:fad-data-lab-three-points {fig=p4-02-data-lab-three-points width=1}
The three constants at 21 °C on two kinds of axes, with both laws. On the left the line is straight, on the right the power is. Data: [@salahudeen2020].
:::

- **One more run.**

| $[\ce{OH-}]_0$, mol/L | Line, 1/min | Power, 1/min | Line over power | Half-life by the line, min |
| --- | --- | --- | --- | --- |
| 0.002 | 0.084 | 0.056 | 1.50 | 8.3 |
| 0.004 | 0.104 | 0.090 | 1.16 | 6.6 |
| 0.04 | 0.480 | 0.440 | 1.09 | 1.4 |
| 0.08 | 0.898 | 0.711 | 1.26 | 0.8 |

Most people reach for the strongest solution first. But look at the last column. At 0.08 mol/L half of the colour is gone in less than a minute, and the authors had two readings in a minute. The *weak* solution is the better question. At 0.002 mol/L the two laws differ by a half, and the run is slow enough to follow. The hydroxide is still 76 times the dye, so the excess costs less than one percent. The paper names an earlier study on this side, with 0.0007 to 0.0034 mol/L at 25 and 40 °C. We have not read it.

::: figure fig:fad-the-point-that-decides {fig=p4-02-the-point-that-decides width=1}
How far the two laws are apart, in percent, against the hydroxide. Between the measured points they agree within 2 percent. On both sides they part. The grey region has half-lives under a minute, too fast for a reading each 30 seconds.
:::

And there is one question that costs little. What do the two laws say for *no* hydroxide? The power says that the dye keeps its colour. The line says that half of it is gone in 11 minutes. Somebody with a laboratory could put the dye in water, and wait. The paper does not say that anybody did.

- **The cold runs.** The two points give $k' = 0.063 + 5.25\,[\ce{OH-}]_0$. The slope is half of the slope at 21 °C, as you expect of a reaction in the cold. And the foot? It is 0.063, the same as in the warm water! If the foot were a reaction of its own, the cold should slow it down as well. So perhaps the foot is no reaction. It may belong to the instrument or to the mixing, or the true law is a curve that only looks like a line here. Two points at 6 °C cannot say which.

**What the data rule out.** An order of zero in hydroxide, because $k'$ more than doubles. And an order of one *without* a foot, because three times the hydroxide gives only 2.1 times the constant.

**What they cannot tell.** Whether the order is a broken number at all. "0.76" looks like a measurement with two digits. It is the answer of two points to a question that has two answers.

::: pitfall pit:fad-as-many-numbers-as-points (Two points always obey)
Two points obey each law with two free numbers. The third point is the first one that can say no. If you want to know whether a law is right, and not only what its numbers are, take many more points than the law has free numbers, and put them where the laws part.
:::
