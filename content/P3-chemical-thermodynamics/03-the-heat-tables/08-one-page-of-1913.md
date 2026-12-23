---
title: One Page of 1913
---

**A lab on paper.** You need a pencil, a ruler and a pocket calculator. The readings are from page 247 of the paper of 1915 [@dickinson1915]. A program typed them two times from the scan. No person has compared them with the page or done the lab yet.

## The question

A pressed piece of benzoic acid burned in the steel vessel. The thermometer has 18 readings. What is the heat of one gram?

Before you start, write down a guess. The correction for the room is about ______ percent of the rise.

::: lab lab:tab-dickinson (The heat of benzoic acid, from the readings) {kind=data data=P3/dickinson-1915 materials=none}

**What you know.** The sample had 1.4711 g. It was lit at 1:52:47. One ohm is 10.069 K in this range. The vessel with its water needs 3412.1 calories for each kelvin. The fuse wire and the nitric acid gave 10.8 calories. A calorie is 4.181 J here.

::: figure fig:tab-page {fig=p3-03-lab-dickinson-page width=1}
The readings: the time of the clock and the resistance of the platinum wire. Three blocks: before, during and after the burning.
:::

**Your work.**

1. Find the slope of the first block in ohm per second. Take the first and the last reading of the block.
2. Find the slope of the last block. Take the readings from 1:56:15 on. Watch the sign.
3. The burning is fast, so $t_\mathrm{m}$ is 1:53:31. Carry the first line forward from 1:52:28 to $t_\mathrm{m}$.
4. Carry the last line back from 1:58:34 to $t_\mathrm{m}$.
5. The difference is the corrected change in ohm. Turn it into kelvin.
6. Multiply by 3412.1, take off 10.8, and divide by the mass. You have calories for one gram. Turn them into kilojoules.

:::

## Compare

- **Step 1.** From 27.3308 to 27.3345 in 466 s: $\qty{7.94e-6}{ohm/s}$. The page has $\qty{7.88e-6}{ohm/s}$.
- **Step 2.** From 27.6059 to 27.6054 in 565 s: $\qty{-8.8e-7}{ohm/s}$. The page has $\qty{-9.5e-7}{ohm/s}$. You have only one digit there, so do not worry.
- **Steps 3 to 5.** The start is 27.3350 and the end 27.6061, so the change is 0.2711 ohm or 2.730 K. The page has 0.27109 ohm and 2.7296 K.
- **Step 6.** $3412.1 \times 2.730 = 9315$, and $9315 - 10.8 = 9304$. Divided by 1.4711 g this is 6325 calories, or 26.44 kJ for one gram. The page has 6323.8.

How large was the correction for the room? Without the lines you have $27.6058 - 27.3345 = 0.2713$ ohm. This is only 0.0002 ohm more. The slow climb before and the slow fall after nearly undo each other here. In @ex:tab-electric-1913 they did not, for there the first line was twice as steep and three times as long.

Now look at the size of the errors. A change of 0.0001 ohm in the rise is 0.04 percent of the heat, or 1.2 kJ for a mole. In this run he read to 0.0001 ohm. The mean of all his runs has an error of 2 calories in 6329, and it took him three years and hundreds of burnings to get there.

## Change one thing

- Take off the heat of the fuse and forget the nitric acid, 5.8 of the 10.8 calories. By how much does the heat of one gram change?
- Dickinson weighed in air. Air lifts everything a little, and it lifts light things more than heavy ones. Benzoic acid has 1.34 g/mL, brass weights have about 8.4 g/mL, and air has 0.0012 g/mL. By how much is the true mass larger than the one on the balance? Correct his 26.44 kJ and compare it with the 26.433 kJ of @ex:tab-benzoic-acid.

The answers: 3.9 calories, or 0.06 percent; and $0.0012 \times (1/1.34 - 1/8.4) = 0.00075$, so the heat of a true gram is 26.42 kJ. This is 0.05 percent below the value of 1942.
