---
title: The Curve of 1955
---

## Nineteen points {#sec:abt-1955-points}

Bower and Bates did not want to titrate anything. They wanted recipes for solutions with a known pH, from 4.1 to 5.9 in steps of 0.1. For each pH they give a volume $x$ of sodium hydroxide with 0.1 mol/L. It goes to 50 mL of potassium hydrogen phthalate with 0.1 mol/L, and water fills the flask up to 100 mL [@bower1955]. The authors estimate that the pH is right to 0.02. Their question was "how much base for this pH?", and this is our turned question. So their table is a test of @eq:abt-volume by people who had never seen this chapter. You need a pencil, graph paper and a calculator, and you touch no substance.

::: lab lab:abt-the-curve-of-1955 (The curve of 1955) {kind=data data=clark-lubs-1955}

| pH | $x$, in mL | pH | $x$, in mL | pH | $x$, in mL |
| --- | --- | --- | --- | --- | --- |
| 4.1 | 1.3 | 4.8 | 16.5 | 5.5 | 36.6 |
| 4.2 | 3.0 | 4.9 | 19.4 | 5.6 | 38.8 |
| 4.3 | 4.7 | 5.0 | 22.6 | 5.7 | 40.6 |
| 4.4 | 6.6 | 5.1 | 25.5 | 5.8 | 42.3 |
| 4.5 | 8.7 | 5.2 | 28.8 | 5.9 | 43.7 |
| 4.6 | 11.1 | 5.3 | 31.6 | | |
| 4.7 | 13.6 | 5.4 | 34.1 | | |

1. *Draw.* Plot the pH against $x$. How many millilitres should the end need? Is the end in the table?
2. *Read.* The salt has one proton left to give. At which $x$ is half of it gone, and what is the pH there?
3. *Compute.* The flask always has 100 mL, so the balance of charge is simpler than before. Potassium and phthalate have 0.050 mol/L, and $x$ mL of the base bring $x \cdot 0.001$ mol/L of sodium:
$$ x = 1000\,\bigl[(\bar{z} - 1)\cdot \qty{0.050}{} - \Delta\bigr] . $$
The constants of phthalic acid are 2.950 and 5.408 [@harveyacpka2026]. Compute $x$ for pH 4.5, 5.0 and 5.5. Compare with the table. Do the points lie above or below your curve?
4. *Find the end without seeing it.* Multiply each of the last eight $x$ by $10^{-\mathrm{pH}}$. Plot the products against $x$. Draw a straight line through them. Where does it meet the axis?
5. *What is wrong with the curve?* Try one change: another number for the second constant. Which number brings your three points onto the table?

:::

## Compare {#sec:abt-1955-compare}

**The end.** 50 mL with 0.1 mol/L of the salt need 50 mL of the base with 0.1 mol/L. The table stops at 43.7 mL, because beyond this point the flask is a bad buffer, and nobody needs a recipe for it.

**The middle.** Half way is at 25 mL. Between 22.6 and 25.5 mL the pH goes from 5.0 to 5.1, so at 25 mL it is 5.08. The table of constants says 5.41.

**The computed curve.**

| pH | $\bar{z} - 1$ | $x$ computed, in mL | $x$ of 1955, in mL |
| --- | --- | --- | --- |
| 4.5 | 0.083 | 4.1 | 8.7 |
| 5.0 | 0.273 | 13.6 | 22.6 |
| 5.5 | 0.551 | 27.5 | 36.6 |

This is not a small difference. At the same pH the table needs up to 10 mL more. Said the other way, at the same $x$ the measured pH is lower by 0.2 to 0.35.

**The straight line.** Why should $x \cdot 10^{-\mathrm{pH}}$ give one? Near the end, the ratio of what is left to what is done is $(V_\mathrm{e} - x)/x$, and it is equal to $h/K_2$. So
$$ x\,h = K_2\,(V_\mathrm{e} - x) . $$ {#eq:abt-gran}
On the left is something that you can compute from a reading. On the right is a straight line that comes down to zero at $V_\mathrm{e}$, with the slope $-K_2$. Gunnar Gran, a Swedish chemist, made this trick well known [@wikipediagran2026]. @fig:abt-gran has the line for the points of 1955.

::: figure fig:abt-gran {fig=a1-05-lab-1955-gran width=1}
The last eight points of the table as a straight line. It meets the axis at 50.2 mL, although the last reading is at 43.7 mL. Data: [@bower1955].
:::

The line through the last eight points meets the axis at 50.2 mL. That is right to 0.4 percent, with no reading near the end. The curve with its cliff says "look here", and it needs readings where the pH is restless. The line uses the quiet part and points to the end like a finger.

**The slope.** It is $-8.5 \times 10^{-6}$ mol/L, so $\mathrm{p}K_2 = 5.07$. This is no more the 5.41 of the table, and it is the same as the pH half way. So the points tell one story among themselves. If you put 5.08 into the equation in place of 5.41, the computed pH and the table differ by 0.014 on average over all nineteen points. This is less than the 0.02 that the authors promise.

So think about what this test has shown. The *form* of the equation is right, all along the way. One number in it is not right for this flask. The constant of the table belongs to water with hardly any ions in it, and in this flask there are many: potassium, sodium, phthalate. Why should an acid give its proton more easily in a crowd of ions that have nothing to do with it? Keep the question. Chapter 6 begins with it.

**What the points cannot say.** They come from one laboratory and from smoothed tables. And nobody measured 5.41 in this flask, so you cannot tell from these numbers which of the two is the "true" constant. Both are true, for different waters.

## Change one thing {#sec:abt-1955-change}

Do step 4 again with the *first* eight points in place of the last eight. Do they lie on a straight line? They do not, and the reason is in @eq:abt-gran. It assumes that each proton that left the salt was taken by the base. At pH 4.1 the acid gives a part of its protons to the water without being asked, and there is some $\ce{H2A}$ about, too. Which places of a titration are safe for a straight line, and which are not?
