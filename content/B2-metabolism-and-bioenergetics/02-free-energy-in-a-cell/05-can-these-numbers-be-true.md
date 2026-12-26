---
title: Can These Numbers Be True?
---

## Ten steps, two bars {#sec:fre-true-numbers}

A red blood cell takes glucose down in ten steps to pyruvate, and this path runs all the time. For each of the steps there is a standard value, and for the substances in it there are measured concentrations [@wikipediaglycolysis2026]. So one can compute ten real values with @eq:fre-real-gibbs, and @fig:fre-ten-bars has them all. You do not have to know the steps. They come in Chapter 5, one after the other. Here we only look at the bars.

::: figure fig:fre-ten-bars {fig=b2-02-ten-bars width=1}
The ten steps of glycolysis. Open bars: the standard values at pH 7. Full bars: the values in a red blood cell at 37 °C, computed by us from measured concentrations. Data: Wikipedia, "Glycolysis" [@wikipediaglycolysis2026], CC BY-SA 4.0. We took the two tables and computed the full bars.
:::

*First look: the hills are gone.* Six open bars point up, and the tallest has 23.9 kJ/mol. Almost none of this is left in the cell. Seven of the ten full bars lie close to zero. These steps run near their place of rest, and only a small distance keeps them going. Three bars go far down.

*Second look: something is wrong.* Four full bars point *up*. They are small, between 0.1 and 2.4 kJ/mol. But a step with a positive real value runs backward, and these four belong to a path that runs forward. The law has no small print which allows this. If the path runs, then all of its steps go down. So the law is wrong, or the numbers are.

The numbers are. This is a good thing to learn early: a table can be judged by somebody who has never been in the laboratory.

## How wrong is wrong enough? {#sec:fre-how-wrong}

::: example ex:fre-a-number-that-lies (A number that cannot be true)
Step 5 turns dihydroxyacetone phosphate into glyceraldehyde 3-phosphate. It has $\Delta G^{\circ\prime} = +7.56$ kJ/mol. The table of the cell gives 0.14 mmol/L of the first and 0.019 mmol/L of the second. By how much must the ratio be wrong?

*Where it would rest:* the constant is $e^{-7.56/2.579} = 0.053$.

*Where it is said to be:* $Q = 0.019/0.14 = 0.136$. This is above $K'$, and $\Delta G = 2.579 \times \ln(0.136/0.053) = +2.4$ kJ/mol. With these numbers the step runs backward.

*What would mend it:* a ratio that is smaller by a factor of $0.136/0.053 = 2.6$. For example, 0.007 mmol/L of glyceraldehyde 3-phosphate in place of 0.019 would do.
:::

A factor of 2.6 sounds like a bad mistake. For a substance of which a cell has a few micromoles in a litre, it is not. Someone has to open the cells, stop all the enzymes at the same moment, and find the thin substance among a hundred others. If the enzymes run on for a second, the numbers move. Also, a part of the molecules sits on enzymes and does not swim, and the measurement counts them all. And the standard value has a doubt as well: 1 kJ/mol is a factor of 1.5 in $K'$.

So how sure is a ratio? Suppose that each concentration may be wrong by 20 percent. In the worst case one is too high and the other one too low, and the ratio is wrong by $1.2/0.8 = 1.5$. That is $2.579 \times \ln 1.5 = 1.0$ kJ/mol. @fig:fre-how-sure shows what this does to step 5, and what larger doubts do.

::: figure fig:fre-how-sure {fig=b2-02-how-sure-is-a-ratio width=1}
$\Delta G$ of step 5 in the red blood cell with four different doubts on each of its two concentrations, in the worst case. Only when each number may be wrong by a factor of 1.6 does the bar reach below zero. Computed.
:::

A logarithm is kind to people who measure. An error of 50 percent in a ratio is only one kilojoule. This is why the *large* bars in @fig:fre-ten-bars are safe, whatever the laboratory did. And it is why nobody should fight about the sign of a small one.

::::: lab lab:fre-ten-steps-first-look (Which signs are sure?) {kind=data data=red-cell-steps}

**The data.** Concentrations in a red blood cell in mmol/L, and the standard values at pH 7. The page took its tables from a textbook, and it says itself that some of the concentrations are not known well. It prints no doubt for any number. So we take 20 percent for each of them. This is our guess.

| Substance | mmol/L | Substance | mmol/L |
| ------------------------ | -----: | ------------------------ | -----: |
| glucose 6-phosphate | 0.083 | phosphoenolpyruvate | 0.023 |
| fructose 6-phosphate | 0.014 | pyruvate | 0.051 |
| 3-phosphoglycerate | 0.12 | ATP | 1.85 |
| 2-phosphoglycerate | 0.030 | ADP | 0.14 |

| Step | What it does | $\Delta G^{\circ\prime}$ (kJ/mol) |
| ---: | -------------------------------------------- | -----: |
| 2 | glucose 6-phosphate → fructose 6-phosphate | +1.67 |
| 8 | 3-phosphoglycerate → 2-phosphoglycerate | +4.4 |
| 10 | phosphoenolpyruvate + ADP → pyruvate + ATP | −31.7 |

**What to do.**

1. Guess for each step, before you compute, if its real value is above or below zero.
2. Compute $Q$, and from it $\Delta G$ at 37 °C, with $RT = 2.579$ kJ/mol.
3. How far can $\Delta G$ be off, if each concentration may be wrong by 20 percent, all in the bad direction? For steps 2 and 8 there are two concentrations, and for step 10 there are four.
4. Write a list: which signs are sure?
5. The path runs forward. What does this tell you about the step whose sign is not sure?

:::::

### What we found

| Step | $Q$ | $\Delta G$ (kJ/mol) | Doubt | Is the sign sure? |
| ---: | -----: | -----: | -----: | ---------------- |
| 2 | 0.17 | −2.9 | ±1.0 | yes, below zero |
| 8 | 0.25 | +0.8 | ±1.0 | no |
| 10 | 29 | −23.0 | ±2.1 | yes, far below zero |

The mixture turns the hill of step 2 over, and with a doubt of 20 percent the sign is safe. In step 8 it just fails to do so. For this step the path itself gives the better answer. It runs forward, so the true value is a little below zero, and the ratio is smaller than 0.18. In step 10 even a bad laboratory could not change the sign.

### What your result rules out

- The standard value decides the direction. For step 2 it has the wrong sign.
- A sign near zero is as good as a sign far from zero.

### What it does not say

- It does not say which of the concentrations is wrong, and also not if it is a concentration at all. A standard value can be off as well.
- It does not say how fast a step is. Step 10 has the longest way down, and its speed is another question. Chapter 13 has the whole story.
- We took a table for 25 °C and used it at 37 °C.

No person has worked through this lab with the text yet. If you do, tell us where you got stuck.

::: check chk:fre-liar
@fig:fre-check-liar has a path in an invented cell, A to B to C to D. The path runs forward. One of the four concentrations has been written down wrong by a factor of ten.

1. Compute $Q$ for the three steps, and compare each with $K'$. Which step cannot be?
2. Which two concentrations could be the liar?
3. Try both. With which one do *all* the steps go down?
:::

::: figure fig:fre-check-liar {fig=b2-02-check-liar width=1}
For @chk:fre-liar. A path of three steps with its constants and its concentrations in mmol/L. One concentration is false. Invented.
:::

## Where we are on the map {#sec:fre-map}

We have not opened the door of the map yet, but we have looked through the keyhole. Four of its streets have been named in this chapter (@fig:fre-map). In the next chapter we meet the molecule that has been our partner here, and we ask why ATP lies so high.

::: figure fig:fre-map {fig=b2-02-map-four-steps width=1}
The map of this volume with the steps of this chapter: steps 2, 5, 8 and 10 of glycolysis.
:::
