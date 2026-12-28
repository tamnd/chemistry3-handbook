---
title: One tracer test
---

This is the milestone of the volume. You get one record of one pulse. In two hours you will know what this vessel can do, and how sure you may be of it. Nobody has tried this page yet, so we do not know whether two hours are enough.

At the University of Sheffield three people built a stirred vessel for the lessons of their students. They poured salt water into it and wrote down what a probe at the outlet read [@bangert2026]. All of their readings are free [@bangertdata2026]. This is their test 3.1. In Chapter 7 it was not shown.

*Your guess.* A first-order reaction that gives 66.7 percent in an ideal tank and 86.5 percent in an ideal tube gives ______ percent in this vessel.

## The record {#sec:mdl-milestone-record}

::: lab lab:mdl-one-tracer-test (What will this vessel do?) {kind=data data=T6/sheffield-tracer}

You need a pencil, a ruler, squared paper and a pocket calculator, or a table program. The program makes the sums shorter. It does not make part 4 shorter.

*What is known.* The vessel held 973 mL of water. The meter showed a flow of 0.20 L/min. At the time zero 6.5 g of salt, dissolved in 20 mL of water, went in. The record has 654 readings in 1306 seconds, and we chose forty of them. $\kappa$ is what the probe showed, in mS/cm. $c$ is the salt in grams per litre by the straight line of the authors, $c = 0.584\,(\kappa - 0.767)$. Where this is less than zero we wrote 0.

<!-- chb:allow H003 one measured record, for the pencil -->
| $t$ in s | $\kappa$ | $c$ | $t$ in s | $\kappa$ | $c$ |
| --: | --: | --: | --: | --: | --: |
| 0 | 0.586 | 0 | 120 | 7.81 | 4.11 |
| 2 | 0.597 | 0 | 140 | 7.18 | 3.75 |
| 4 | 0.616 | 0 | 160 | 6.62 | 3.42 |
| 6 | 1.19 | 0.25 | 180 | 6.12 | 3.13 |
| 8 | 2.77 | 1.17 | 200 | 5.61 | 2.83 |
| 10 | 5.13 | 2.55 | 230 | 4.98 | 2.46 |
| 12 | 7.39 | 3.87 | 260 | 4.38 | 2.11 |
| 14 | 8.86 | 4.73 | 290 | 3.88 | 1.82 |
| 18 | 10.2 | 5.51 | 330 | 3.29 | 1.47 |
| 20 | 10.6 | 5.74 | 370 | 2.74 | 1.15 |
| 24 | 10.8 | 5.86 | 420 | 2.24 | 0.86 |
| 30 | 10.9 | 5.92 | 470 | 1.84 | 0.63 |
| 34 | 10.9 | 5.92 | 520 | 1.52 | 0.44 |
| 40 | 10.6 | 5.74 | 580 | 1.26 | 0.29 |
| 50 | 10.3 | 5.57 | 640 | 1.05 | 0.17 |
| 60 | 9.86 | 5.31 | 700 | 0.91 | 0.09 |
| 70 | 9.48 | 5.09 | 760 | 0.79 | 0.02 |
| 80 | 9.14 | 4.89 | 820 | 0.73 | 0 |
| 90 | 8.82 | 4.70 | 1000 | 0.63 | 0 |
| 100 | 8.48 | 4.50 | 1306 | 0.57 | 0 |

**Part 1. What does the curve look like?** (4 points)

1. Draw $c$ against $t$. Mark the highest point.
2. Cut the area into strips, one between each two readings, and add them up (@sec:rtd-columns).
3. Divide by the area and write down $E$ at 30, 100 and 330 seconds, with its unit.
4. Add the strips from the left. After how many seconds have half of the molecules that were found gone out?

**Part 2. Is the test complete?** (4 points)

5. How many grams of salt passed the probe? How many percent is that?
6. Compute $\tau$ from the volume and the flow, and $\bar t$ from the curve. Compare them.

**Part 3. What would react in it?** (5 points)

The reaction is of first order with $k\tau = 2$. So $k$ is 2 divided by the $\tau$ of question 6.

7. Compute the sum over the ages, with $\mathrm{e}^{-kt}$ in the middle of each strip (@sec:mdl-ten-rows).
8. Compute $\sigma^2$ and $N$. What does the row of $N$ tanks give for $k\bar t = 2$ (@eq:mdl-row)?

**Part 4. How sure is this?** (5 points)

9. In part 2 something did not agree. Write down each reason that you can think of.
10. For at least two of them compute what the reason would do to the conversion. For the zero, take $\kappa = 0.586$ as clear water in place of 0.767. For the flow, ask which flow would make the salt complete.
11. Give the conversion as a range.

**The sentence.** (2 points) Write three sentences for a person who wants to use this vessel. One has the range, one the largest doubt, and one says what you would measure next time.
:::

Stop here. Turn the page only when you have your three sentences.

## Compare {#sec:mdl-milestone-compare}

::: figure fig:mdl-milestone-curve {fig=t6-08-milestone-curve width=1}
The whole record of test 3.1 in g/L, with its mean and with the space time by the meter. The thin line is an ideal tank that got all the salt.
:::

**Part 1.** The highest value is 5.92 g/L at 30 seconds. After that comes a long fall. The area is 1324 g s/L. $E$ is 0.0045, 0.0034 and 0.0011 per second. Half of the salt that was found is out after about 150 seconds. The curve does not start at its highest value, as that of an ideal tank does, but it is broad.

*Points:* one each for the drawing, the area (within 3 percent), $E$ with its unit, and the half.

**Part 2.** The flow is 3.33 mL/s. Multiplied by the area this makes 4.4 g, or **68 percent** of the salt. The space time is **292 s**. The mean of the curve is **185 s**, less than two thirds of it. In a steady closed vessel that keeps nothing back, all the salt comes out and the two times are equal. Here neither is true. So something in the account is wrong.

*Points:* two for the salt, two for the two times.

**Part 3.** $k = 2/292 = \qty{0.00685}{s^{-1}}$. The sum over the ages gives **0.60**. The square of the spread is about 21 400 s², so $\sigma = \qty{146}{s}$ and $N = 1.6$. A row of 1.6 tanks with two chances gives **0.73**.

The two do not agree, and it is not the fault of the row. The sum used the times of the record, with their mean of 185 seconds. That is $k\bar t = 1.27$. In the row we have put the mean equal to $\tau$. Take the sum with $k\bar t = 2$ too, and it gives 0.716. You see where the doubt sits: not between two models, but between two clocks.

*Points:* three for the sum, two for the row.

**Part 4.** Four reasons, one by one:

| Reason | What it does to the account | Conversion |
| :-- | :-- | --: |
| (a) The zero is too high. The line takes 0.767 for clear water, and the probe showed 0.586 before the pulse. | 73 percent found, $\bar t = \qty{206}{s}$. Better, and not yet good. | 0.62 |
| (b) The meter shows too little. With 0.295 L/min all the salt is there. | $\tau$ is then 198 s, and the mean of 185 s nearly fits. For the flow of 0.20 L/min that we want, all times are 1.47 times as long. | 0.70 |
| (c) Salt went another way than the water. Brine is heavy and sinks, and the outlet of this vessel lies at its base. Some of the salt may have run out early along the floor, and some may have stayed below the opening. | The curve is that of the salt and not of the water. | 0.72 to 0.74 when we give its shape the mean of 292 s; in truth unknown |
| (d) The missing salt came later. | To repair the mean, it would have to leave after 518 s as a mean. | out |

*Why is (d) out?* The record runs for 1306 seconds, which is 4.5 space times. A third of the salt with a mean of 518 s would have passed the probe while it was looking. It would have been seen. A stream that runs past the vessel is out too, because it still runs past the probe.

*And (b)?* It is the only one that repairs both faults with a single number. The authors write themselves that their meter is probably wrong by a factor [@bangert2026]. That makes it likely. It does not prove it.

So the honest answer is **between 0.60 and 0.74**. The ideal tank, 0.667, lies in the middle of it.

*Points:* two for the reasons, two for two calculations, one for the range. A single number with four digits gets no point for the range.

::: figure fig:mdl-range-not-point {fig=t6-08-range-not-point width=1}
All predictions for the vessel of test 3.1 on one axis, and the ideal vessels. The test tells it apart from a tube. It does not tell it apart from a stirred tank.
:::

**The sentence.** Here is ours. "At 0.20 L/min and with $k\tau = 2$, between 60 and 74 percent will react, about as much as in an ideal stirred tank and less than in a tube. The largest doubt is the clock: a third of the salt is missing, and the mean is a third too short. Before the next pulse, measure the flow with a jug and a watch, read the probe in clear water before and after, and use a tracer that is not heavier than water."

*Points:* one for the range together with the doubt, one for a measurement that could really decide between the reasons.

## What do your points say? {#sec:mdl-milestone-points}

Nobody gets a grade here. Lost points show which pages to read once more.

| Points lost in | Read again |
| :-- | :-- |
| Part 1 | @sec:rtd-colour-to-e and @sec:rtd-columns, with the ten rows |
| Part 2 | @sec:rtd-mean-is-tau and @sec:rtd-tail |
| Part 3, the sum | @sec:mdl-ten-rows |
| Part 3, the row | @sec:mdl-from-spread-to-n |
| Part 4 | @sec:mdl-first-the-account and @sec:mdl-a-range |

With 16 points and more you have the whole way in your hands, from a record to a promise that you can keep. With fewer, wait a week and take the second record.

**A second round.** Test 3.4 had 584 mL of water and 0.60 L/min by the meter. Its record is in @exr:mdl-test-3-4. Can the meter explain everything there as well? And in @ex:mdl-three-in-a-row you have a row of three vessels. How much would react in all three together, with your doubt?

*What we did not check.* We have not seen the vessel. Each test was done once. The probe was checked by the authors at seventeen strengths, and these do not lie on one line. With pieces of straight line between them the numbers move a little: the sum over the ages gives 0.62. No reading was left out by us that would change a result: with all 654 of them we find 68 percent, 184 seconds, 1.60 tanks and 0.60.
