---
title: Sixty-One Laboratories
---

A rule helps only if people use it, and use it in the same way. *How would one find out?*

## One set of points {#sec:bet-one-set}

In 2022 a group did a simple and clever thing. They took the curves of 18 solids. They removed the names and changed the scale of each one. Then they sent the same files to 61 laboratories, with one request: compute the BET area [@osterrieth2022].

Think of what is *not* in this test. Nobody weighs, nobody cools, no gas leaks. The powder is the same, because there is no powder. The equation is the same, and it is more than eighty years old. All that is left is the choice of the window.

::: figure fig:bet-areas-of-61 {fig=p8-06-areas-of-61 width=1}
Eight of the 18 solids. The point is the mean of the laboratories, and the bar is as long as the distance from the lowest to the highest result. We know its length and not its place, so we put it around the mean. Data of the study [@osterrieth2022].
:::

For none of the 18 solids did all agree. The smallest distance between the highest and the lowest result was 356 m²/g, for a zeolite with about 800. Nearly half of the value itself, out of one and the same file.

## The worst case {#sec:bet-one-case}

::: figure fig:bet-one-case {fig=p8-06-one-case-far-apart width=1}
NU-1104, one file. The lowest result was 1757 and the highest 9341 m²/g.
:::

For the solid NU-1104 one laboratory found 1757 and another one 9341 m²/g. That is more than a factor of five [@osterrieth2022]. So the third answer of our question was right, and it was still too kind.

Were these people careless? Of the laboratories, 90 percent said that they used the rules of Rouquerol [@osterrieth2022]. So most knew the four rules. But there is often more than one window that keeps them. The curve of NU-1104 climbs in steps. One can put the window before a step or after it.

Look at a spread like this with the eyes of F3. The scatter of a repeated measurement gets smaller when you take a mean of many. *This one does not come from chance.* Each laboratory would get the same number again tomorrow. It comes from decisions, and a mean of decisions is no better number. It is only a mean.

## Let a program choose? {#sec:bet-let-a-program}

The authors wrote a program, BETSI. It tries all possible windows, throws out all that break a rule, and then takes one of the rest by a fixed recipe [@betsi2026]. Two people who use it get the same number.

Is this the *right* number? Be careful. For NU-1104 the program gives 5684 m²/g, and among the windows that it allows the results still differ by 235. What it takes away is the hand of the person. If a solid has no clear first layer, a program does not make one.

| Solid | Mean of 61 | Highest minus lowest | BETSI |
| :--- | ---: | ---: | ---: |
| HKUST-1 | 1520 | 583 | 1556 |
| Zeolite-13X | 813 | 356 | 833 |
| MCM-41 | 994 | 1186 | 1001 |
| ZIF-8 | 1672 | 2085 | 1709 |
| NU-1104 | 5553 | 7584 | 5684 |

: Five of the 18 solids, all in m²/g [@osterrieth2022].

Look at the MCM-41. Its mean and the value of the program differ by less than 1 percent. But one pair of laboratories is 1186 apart, more than the area itself. *A good mean can hide a wild crowd.*

## Write it down {#sec:bet-write-it-down}

So what can one person do? Not much about the others. But each one can say what they did. The study asks for the range of pressure and the number of points beside each area, always [@osterrieth2022]. We would write it so:

> BET area 217 m²/g (nitrogen, 77 K, 0.162 nm², window 0.05 to 0.30, 9 points, $C$ = 21).

::: figure fig:bet-write-down {fig=p8-06-what-to-write-down width=1}
A result and its six companions. With them anybody can repeat the sum. Without them nobody can.
:::

It is a line of text, and it costs nothing. And there is something better still. *Give the points away.* The area is an opinion about the curve. The curve is what was measured. The authors say it in one sentence: "The 'experiment' is the adsorption isotherm—not the BET area" [@osterrieth2022].

::: check chk:bet-sixty-one
1. Why was the scale of each curve changed before the files went out?
2. All 61 results come from one file. Can their scatter tell you how well the instrument measures?
3. Two papers give 1450 and 1520 m²/g for the same solid. No window is printed. Is the second solid better?
4. What would you add to "surface area: 900 m²/g"?
:::
