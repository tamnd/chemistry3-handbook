---
title: An Eye for the Cliff
---

The equation of the curve is exact, and nobody in the laboratory sees it. What a person sees is a colour. So how do you know that the colour came at the right drop?

## A dye is an acid, too {#sec:abt-dye}

An indicator is an acid whose two forms have different colours (@eq:buf-indicator). @fig:abt-indicator shows the most famous one. In the acidic form of phenolphthalein, three rings hang on one carbon atom and do not work together, and the substance has no colour. When a base has taken two protons, a ring of five atoms opens, the electrons can move over a larger part of the molecule, and the solution is pink [@wikipediaphenolphthalein2026].

::: figure fig:abt-indicator {fig=a1-05-indicator-is-an-acid width=1}
The two forms of phenolphthalein. On the left the colourless one, on the right the pink ion that has lost two protons.
:::

A dye does not change at a point. It changes over a window. Around its own $\mathrm{p}K_\mathrm{a}$ both forms are there, and the eye sees a mixture. We take the same three windows as in P2: methyl red from 4.2 to 6.2, bromothymol blue from 6.0 to 7.6, and phenolphthalein from 8.2 to 9.8. Tables differ by a few tenths, because the tables were made with eyes. @fig:abt-window lays the three windows on two curves.

::: figure fig:abt-window {fig=a1-05-window-on-the-cliff width=1}
Three windows on two curves. Follow each band from the left to the right, until it meets the curve. Where the curve is steep, the band is crossed within one drop.
:::

In P2 you chose the dye whose window lies on the cliff. Now we want more. *How many millilitres does it cost if the window is in the wrong place?*

## From a window to millilitres {#sec:abt-window-ml}

Here the turned question pays. A window has two borders, each border is a pH, and @eq:abt-volume makes a volume from each pH. No new idea is needed.

| Dye | Window, in pH | Ethanoic acid, in mL | Hydrochloric acid, in mL |
| --- | --- | --- | --- |
| methyl orange | 3.4 to 4.4 | 0.95 to 7.62 | 24.80 to 24.98 |
| methyl red | 4.2 to 6.2 | 5.41 to 24.13 | 24.97 to 25.00 |
| bromothymol blue | 6.0 to 7.6 | 23.65 to 24.96 | 25.00 to 25.00 |
| phenolphthalein | 8.2 to 9.8 | 24.99 to 25.03 | 25.00 to 25.03 |

@fig:abt-window-ml turns the third column into bars.

::: figure fig:abt-window-ml {fig=a1-05-window-to-millilitre width=1}
The same windows as widths in millilitres, for ethanoic acid. The bar of phenolphthalein is so narrow that it is drawn as a line.
:::

With the strong acid it hardly matters. With the weak one, methyl red begins to change before a quarter of the base is in, and it goes on changing for 19 mL. In this flask there is no moment at which a person could say "now".

::: example ex:abt-wrong-eye (Four people stop at four colours)
The flask of @ex:abt-ethanoic is titrated by four people. Each stops at another pH. What concentration does each report, if the truth is 0.1000 mol/L?

| Stops at pH | Volume, in mL | Reports, in mol/L | Error |
| --- | --- | --- | --- |
| 5.0 | 15.90 | 0.0636 | −36 % |
| 6.0 | 23.65 | 0.0946 | −5.4 % |
| 8.2 | 24.99 | 0.1000 | −0.03 % |
| 10.0 | 25.05 | 0.1002 | +0.2 % |

Too early is worse than too late. Between pH 5 and pH 6 lie nearly 8 mL, and between pH 9 and pH 10 there is one drop.
:::

And if each of the four did the titration ten times? Their ten results would agree. The person who stops at pH 6 stops there every time, and the mean of ten runs is as wrong as the first one. This is a *bias* and not a scatter (@def:tru-trueness).

@fig:abt-choose has a window that you can move over the curve.

::: figure fig:abt-choose {fig=a1-05-choose-the-window interactive=choose-the-window width=1}
A window of two units on the curve of ethanoic acid, and what it costs. In print you see three places of the window. In the web edition you move it, and the error is written in mL.
:::

## What is left, and what is too much {#sec:abt-error-line}

You can get this error without a table, and the way there tells you what the error is made of.

::: derivation der:abt-error (The error of an end point) {lean="none: an estimate to first order, checked in the text against the exact curve"}
Near the equivalence point there are two faults, and each is a small part of the whole.

*Some acid is left.* The ratio of acid to ion is $h/K_\mathrm{a}$, so this part of the acid has not been counted.

*Some base is too much.* The free hydroxide has the concentration $K_\mathrm{w}/h$. Compared with the concentration $c'$ of the analyte in the full flask, this is the part $K_\mathrm{w}/(hc')$.

The first fault makes the volume too small, the second makes it too large:
$$ \frac{V - V_\mathrm{e}}{V_\mathrm{e}} = \frac{K_\mathrm{w}}{h\,c'} - \frac{h}{K_\mathrm{a}} . $$ {#eq:abt-error}

At the equivalence point they are equal. So there $h^2 = K_\mathrm{a}K_\mathrm{w}/c'$, which is the pH of the pure salt.
:::

Take pH 7 in our flask. The acid that is left is $10^{-7}/10^{-4.757} = 0.57$ percent. The base that is too much is $10^{-7}/0.05$, which is 0.0002 percent. So the error is −0.57 percent, and the exact curve gives the same.

Now you can turn it round once more. Which pH values are allowed, if you want to be within 0.1 percent? The first fault is 0.001 at pH 7.76, the second at pH 9.70. Everything between them will do. The equivalence point is at 8.73, in the middle. So a dye does not have to change *at* the equivalence point. It has to change somewhere on the cliff, and on a high cliff there is much room. For a strong acid with 0.1 mol/L the room goes from 4.3 to 9.7.

The dye itself costs something as well, because it takes protons to change it. Three drops of a solution with 0.1 percent of the dye need about 0.005 mL of our base. This is small. But with a spoonful of dye it would not be, and this is one reason why the liquid is never strongly coloured. If you want to be sure, titrate the same volume of water with the same dye. Chemists call this run a *blank*, and what it takes is subtracted.

## A ruler of cabbage {#sec:abt-cabbage}

Red cabbage has a set of dyes with more than one step, so its juice has more than one window (@fig:abt-cabbage). You met it in S13 and in P2. As a ruler for the pH it is better than a single dye. For an end point it is worse, because the colour goes on moving. Between pH 5 and 7 it goes from pink through violet to blue, and there is no first moment of anything.

::: figure fig:abt-cabbage {fig=a1-05-cabbage-as-a-ruler width=1}
The colours of cabbage juice against the pH. The colours are drawn after the real ones, and they depend on the cabbage. Below are the windows of three dyes.
:::

There is a way out, and the lab at the end of this chapter uses it. Do not look for a change. Look for *the same colour as in another glass*. An eye is bad at naming a colour and good at saying whether two colours are equal.

## Without an eye {#sec:abt-slope}

A pH electrode follows the curve itself, and then no window is needed. (How an electrode works is told in Chapter 12.) But you still need a rule for where the end is. The steepest place would be a good candidate. How do you find it from numbers that were written down every 0.1 mL?

::: example ex:abt-second-slope (The steepest place from six readings)
Six readings near the end, computed for the flask of @ex:abt-ethanoic:

| V, in mL | pH | Slope to the next, per mL | Change of the slope, per mL² |
| --- | --- | --- | --- |
| 24.75 | 6.75 | 2.3 | |
| 24.85 | 6.98 | 4.7 | 24 |
| 24.95 | 7.45 | 25.5 | 208 |
| 25.05 | 10.00 | 4.8 | −207 |
| 25.15 | 10.48 | 2.2 | −26 |
| 25.25 | 10.70 | | |

The slope is largest between 24.95 and 25.05 mL. That is two drops wide. The last column does better. It is positive at 24.95 mL and negative at 25.05 mL, so between them it is zero. Draw a straight line between the two numbers: it crosses zero at $24.95 + 0.10 \cdot 208/(208+207) = 25.00$ mL.
:::

@fig:abt-second-slope draws the three columns.

::: figure fig:abt-second-slope {fig=a1-05-slope-and-second-slope width=1}
The curve, its slope and the slope of the slope. The third one crosses zero at the steepest place.
:::

This method needs no dye and no constant, but it has a price. Each column is a difference of the one before. A reading that is wrong by 0.03 makes the slope wrong by 0.3 and the last column by 3 or more. Differences make the scatter grow. When the pH meter is restless, somebody who reads only the last column finds an end point in every wobble. So look at the whole curve first, and then at its slope.

And the steepest place is not exactly the equivalence point. For a weak acid it lies a trace before it. For our flask the difference is far below a drop. For an acid with $\mathrm{p}K_\mathrm{a} = 9$ it is 0.02 mL, if anybody could see it.

::: check chk:abt-which-indicator
@fig:abt-check-which shows the curve of ammonia with hydrochloric acid, both 0.100 mol/L, and four windows.

1. Which of the four dyes would you take?
2. Phenolphthalein is the dye of the vinegar. Read from the figure where it begins and ends here. What would the person at the burette see?
3. In the flask of @ex:abt-ethanoic, somebody stops at pH 7.5. Compute the error with @eq:abt-error, in percent and in mL.
:::

::: figure fig:abt-check-which {fig=a1-05-check-which-indicator width=1}
For the check. One falling curve and four windows.
:::
