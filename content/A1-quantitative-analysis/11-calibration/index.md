---
title: Calibration
---

::: figure fig:cal-opening {fig=a1-11-opening-two-lines width=1}
Two calibrations with ten glasses each. Both have $r^2 = 0.99$. The readings are invented.
:::

Two people have each made ten glasses with a known amount of a dye, read them with an instrument and drawn a line through the points. Both show you the same number at the bottom of the page: $r^2 = 0.99$. It looks like a good mark for both.

One of the two lines has nothing wrong with it. Its points jump about, and that is bad luck that gets smaller with more readings. The other line is wrong by 5 percent in the middle, and you could repeat the readings for a year and it would still be wrong by 5 percent.

How do you find out which line is which? In @fig:cal-opening you may already have a suspicion. Hold on to it, because the instrument will not tell you, and neither will the number at the bottom of the page.

An instrument does not know what a milligram is. It gives a height, a voltage or a colour. Somebody has to make a ruler that turns this height into an amount, and a wrong ruler gives wrong amounts all day long, each with four digits. In this chapter you make the ruler yourself, you find out where it is bent, and you learn what to do when a soup bends it for you. In the end comes the smallest question of all: how little is still something?

::: figure fig:cal-look-here {fig=a1-11-look-here-first width=1}
Where to look. The line hides its mistakes. Below it stands what is left when the line is taken away.
:::

## Goals

After this chapter you can:

- plan the glasses of a calibration and the order in which they are read;
- judge a line from what is left over, and choose between a line, a curve and a shorter range;
- read a sample back and give its uncertainty;
- find out with one known addition whether the sample changes the ruler, and use standard additions or an internal standard when it does;
- give a detection limit, and report a result that lies below it.

## Are you ready?

You need the *best line* of Volume F3. It is the line that makes the sum of the squares of the vertical distances as small as possible. What is left of each point is its *residual*, the measured height minus the height of the line (F3, @sec:fit-votes). Two formulas from there come back here, the scatter $s$ of the points around the line (@eq:fit-scatter) and the uncertainty of a value read back (@eq:fit-read-back).

From Volume P2 you need the *absorbance* $A$ of a coloured solution. It is proportional to the concentration and to the length of the way through the liquid: $A = \varepsilon c l$ (@def:sol-absorbance, @eq:sol-beer-lambert). Chapter 10 of this volume has more about it, but this is enough here.

1. A line has the slope 0.050 L/mg and passes through 0.001 at zero. Which height does it have at 4 mg/L?
2. The reading at 4 mg/L is 0.199. What is the residual?
3. Four readings of one glass have the scatter 0.0012. What is the uncertainty of their mean?

The answers are: 0.201; $-0.002$; 0.0006, because the root of four is two.

## Predict

A soup holds 2.0 mg/L of a yellow dye. The soup has something in it that dims the signal of the dye by a fifth. You compare it with glasses of the same dye in water. Do you find 2.0 mg/L, less, or more? By how much? Write it down, with a reason. @sec:cal-tilt has the answer.
