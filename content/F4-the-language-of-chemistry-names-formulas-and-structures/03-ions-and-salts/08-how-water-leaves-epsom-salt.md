---
title: How Water Leaves Epsom Salt
---

**A lab on paper.** You need the table below, a calculator and graph paper, or a spreadsheet. The numbers come from a curve that was printed in 2007 [@ruizagudo2007]. They were read two times, by a program that follows the line and by eye with the scale of the axis. No person has read the curve again yet, and no person has done the lab.

## The question

In @sec:sal-count-water we said that six of the seven water molecules leave Epsom salt first, and that the last one needs more heat. That was one sentence about a long curve. Now you get the curve. In how many steps does the water go? And can one curve tell you?

Write a guess first. You could think of seven steps, one for each molecule, or of one step for all of them.

::: lab lab:sal-epsom (Seven waters on a balance) {kind=data data=epsomite-2007}

Do not repeat this with a packet and a kitchen oven. The salt melts in its own water, and the hot melt can spit into your face. All the work here is with numbers.

**The experiment.** Crystals of $\ce{MgSO4*7H2O}$, about 40 mg, lie on a balance in a small oven, in a stream of air. The oven gets warmer by 5 °C in each minute. The table has the mass that is left, in percent of the mass at the start.

| Temperature, °C | Mass left, % | Temperature, °C | Mass left, % | Temperature, °C | Mass left, % |
| --- | --- | --- | --- | --- | --- |
| 40 | 99.9 | 160 | 71.6 | 280 | 52.3 |
| 60 | 99.2 | 180 | 64.7 | 300 | 50.7 |
| 80 | 98.0 | 200 | 60.1 | 320 | 50.0 |
| 100 | 96.3 | 220 | 56.6 | 340 | 49.4 |
| 120 | 91.6 | 240 | 55.6 | 360 | 49.2 |
| 140 | 82.0 | 260 | 54.2 | 490 | 49.2 |

The two readings of the curve differ by at most 0.3 where it is steep, and by 0.15 or less elsewhere.

**Your work.**

1. **The picture.** Draw the mass against the temperature. Mark where the curve falls fast, where it is nearly level, and where it falls again.
2. **From mass to count.** Take 100 g of the crystals as the start. How many moles are they, and what is the mass of the salt without water in them? Turn each mass that is left into the number $n$ of water molecules for each magnesium ion.
3. **The steps.** Compute how much $n$ falls from each row to the next. Where is the loss largest? Is there a second place with a large loss, and what is $n$ between the two?
4. **A crystal that hides.** A solid with six waters is known, $\ce{MgSO4*6H2O}$. Which mass in percent would be left at $n = 6$? Does the curve halt there?
5. **The honest error.** By how much does $n$ change when the mass is wrong by 0.3 percent?
6. **The end.** Your last $n$ is not exactly 0. Give two reasons that are not a mistake of yours.
7. **A slow oven.** Another group took 10 mg of powder and heated it ten times as slowly, by 0.5 °C in a minute, in damp air [@ferchaud2012]. Their powder began with $n = 6.74$. Near 39 °C it lost 0.74 of a molecule. Near 72 °C it lost 38.32 percent of the mass at the start. How many waters were left after each of the two losses? How many steps do you count now, with the last bit of water that is still there?

:::

## Compare

Finish your own work first. A small program computed the numbers below from the same table.

- **The count.** 100 g are $100 / 246.466 = 0.4057$ mol, with 48.83 g of dry salt. So $n = (m - 48.83) / 7.309$, where $m$ is the mass left in grams and 7.309 g is one water molecule for each magnesium ion. You get 6.7 at 80 °C, 5.9 at 120 °C, 3.1 at 160 °C and 1.5 at 200 °C.
- **The steps.** The largest loss is 1.4 molecules, from 140 to 160 °C. Then the losses become small. From 220 to 240 °C it is 0.14, and $n$ is 0.9 there. After that they grow again to 0.26, from 260 to 280 °C. So this curve has two steps: about six molecules, and then the last one. @fig:sal-epsom-curve shows both.

::: figure fig:sal-epsom-curve {fig=f4-03-epsom-curve width=1}
(a) The curve as a count of water, read from the published figure [@ruizagudo2007]. The dashed lines are the hydrates with 6 and with 1 water. (b) The water that leaves in each 20 °C. Two hills, and so two steps.
:::

- **The crystal that hides.** With six waters 92.7 percent would be left. The curve goes through this value near 115 °C, and it does not halt. It gets steeper there.
- **The error.** 0.3 percent of the mass is 0.04 of a molecule. So the reading cannot move a step from one count to the next.
- **The end.** The last $n$ is 0.05. The crystals may have lost a trace of water before the start, so that they began with a little less than 7. And the reading has its error, which is about as large. If the salt is dry at the end, the start was $n = 6.9$.
- **The slow oven.** After the first loss 6.00 waters are left. The powder with $n = 6.74$ has 241.78 g/mol, and 38.32 percent of that are 92.65 g, or 5.14 waters. So 0.86 are left. That makes three steps: down to six, down to about one, and the rest.

Two steps or three? Both groups measured well, and they used the same salt. The first water goes so early, from 30 to 45 °C, that the fast oven passes this stretch in three minutes. The slow oven takes half an hour, and the crystal has time to change. The group of 2007 saw the same with X-rays: in air that was a little damp, the crystal with six waters appeared between 25 and 38 °C. Their balance did not show it in the fast run.

So the number of steps is no property of the formula. It belongs to the salt *and* to the way you heat it. What does not depend on the oven is the sum: seven waters, or 51.2 percent of the mass.

There is a trap in this comparison. The two groups did not only heat at different speeds. One had crystals and the other a powder, and the air was not the same. When three things change at once, you may say that the speed is a good reason. You may not say that it is the only one.

## Change one thing

- Heat the crystals in your mind at 5 °C in an hour. What do you expect to see near 40 °C, and how long would the whole curve take, up to 360 °C?
- Suppose somebody reads the curve only at 40, 200 and 360 °C. What would they conclude, and which of your steps would they miss?
- The blue salt $\ce{CuSO4*5H2O}$ loses its first four waters in two steps of two molecules each when it is heated slowly in damp air [@ferchaud2012]. Draw its curve up to 150 °C, with masses in percent.
