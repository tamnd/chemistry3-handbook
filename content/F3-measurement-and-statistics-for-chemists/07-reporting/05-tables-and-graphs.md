---
title: Tables and graphs
---

@fig:rep-bad-table is a table from a report. We made it up, but you will meet it.

::: figure fig:rep-bad-table {fig=f3-07-bad-table width=0.85}
Four vinegars in a table that was finished too early. Find six things that you would have to ask its author. The table is invented.
:::

Before you read on, write down your questions. Imagine that the author has moved to another country and does not answer letters.

## A table that needs no letter {#sec:rep-table}

These are ours. What was measured at all, and by which method? In which unit are the volumes, and in which one is the "acid"? How many of the digits of 62.662175 should one believe? Is 20.9 read less finely than 18.32, or did a zero get lost? Is the "error" the scatter of the titrations, or something larger, and how many titrations were there? And does vinegar D have no acid?

The last one can do real harm. The author wrote 0 because there was no result. The flask had broken. But a machine that reads the table will take the 0 as a number like any other, and the mean of the four vinegars will be too low by a quarter.

::: figure fig:rep-good-table {fig=f3-07-good-table width=1}
The same four vinegars. Every question from above has its answer in the table or in the lines around it, and one of them here: the standard uncertainty contains the pipette, the sodium hydroxide solution and the scatter of the titrations.
:::

Compare it with @fig:rep-good-table, line by line. The caption tells the method. The number of titrations has a column of its own. For the broken flask it says "n. m.", and a note tells what that means. Each column has one number of decimals, so the points stand below each other and the eye finds the larger number by its length. The rule of Chapter 1 would give the vinegars A and C one digit of uncertainty and vinegar B two. In a column you use two for all of them.

The units are in the head, behind a slash: "$V$ / mL". Read it as a division (@sec:uni-head-equation). The volume is 20.87 mL. Divide it by one millilitre, and the pure number 20.87 is left. That number stands in the column. So the head says exactly what was done, and the same writing works at the axis of a graph.

What about the title "acid"? It could mean the acetic acid or all the acids, for each litre or for each 100 g. The good table has a symbol, a unit, and a caption where the symbol is explained.

## A list that others built {#sec:rep-list-of-constants}

The most careful table of numbers in science is the list of the fundamental constants. A group called CODATA compares all good measurements every few years and publishes one best value for each constant, with its standard uncertainty [@codata2022]. It uses the bracket of Chapter 1, and with it you can compare constants that have nothing in common.

::: example ex:rep-codata (Two brackets)
In the list of 2022, the constant of gravitation is $6.67430(15) \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$. The atomic mass constant is $1.66053906892(52) \times 10^{-27}$ kg. How well is each one known?

1. The bracket counts in the last digits. For gravitation that is $0.00015$ in $6.67430$, so $0.00015/6.67430 = 2.2 \times 10^{-5}$, or 22 parts in a million.
2. For the mass constant it is $0.00000000052/1.66053906892 = 3.1 \times 10^{-10}$, or 3 parts in ten billion.

The second is known better by a factor of 70,000. The power of ten and the unit have dropped out both times, so a relative uncertainty lets you compare gravity with the mass of an atom.
:::

::: figure fig:rep-constants-by-digits {fig=f3-07-constants-by-digits width=1}
Seven constants of nature by their relative uncertainty, on a logarithmic axis. Each step to the right is a factor of ten better. Data: [@codata2022].
:::

Gravitation is far behind the others in @fig:rep-constants-by-digits. The Rydberg constant, which you can find from the light of hydrogen, is known to one part in a million million. Some constants of the list are missing in the picture, because they have no uncertainty at all. The Avogadro constant is one of them, and Chapter 2 tells why: its number was fixed by a decision.

## Bars that say nothing {#sec:rep-bars}

A graph has a sign of its own for ±, the [error bar]{.idx}. It has the same illness, as you can see in @fig:rep-bars-that-say-nothing.

::: figure fig:rep-bars-that-say-nothing {fig=f3-07-bars-that-say-nothing width=1}
Two means with a bar of ± 1 on each. On the left you see what was printed. On the right is the difference of the two, 1.5, with the range of two standard uncertainties that follows from each meaning of the bar, if there were 9 readings for each mean.
:::

Do the two samples differ? If the bars are standard deviations from 9 readings, each mean has $u = 1/\sqrt{9} = 0.33$. The difference of 1.5 then has $u = 0.33\,\sqrt{2} = 0.47$, and it is more than three times as large as its doubt. If the bars are the standard uncertainties themselves, the difference has $u = 1.41$, and it could easily be nothing. The picture is the same in both cases. It holds no information until somebody says what the bars are.

Three authors wrote a list of rules for such bars, for readers of a journal of cell biology. The first one asks you to say in the legend what they show, since without it they are "meaningless, or misleading" [@cumming2007]. Another one is about small numbers. If you have only three readings, do not draw a bar at all. Draw the three points. This is what we did with Rayleigh's four weighings at the beginning of the chapter, and nobody could misread the dots.

Some other habits help the reader of a graph. The axis carries the name and the unit, as the head of a column does. Measured values are points, and a line through them is a statement that needs a reason, for example a law that was fitted. When you use columns instead of points, their axis has to start at zero, because the eye takes the length of a column as the number (@fig:rep-columns-from-zero).

::: figure fig:rep-columns-from-zero {fig=f3-07-columns-from-zero width=1}
The same two yields, 71 and 74 percent, drawn three times. (a) The axis begins at 70, and the second column is four times as high. (b) The axis begins at zero. (c) Points with bars may use a short axis, because nobody reads them by their length. The bars are one standard uncertainty, 1 percent.
:::

## When the bars overlap {#sec:rep-overlap}

Suppose that the caption is as it should be. Then there is a rule that many people use: if the bars overlap, there is no difference, and if they do not, there is one. Can that be right for any kind of bar?

::: derivation der:rep-overlap (Where bars part and where a difference is clear) {lean="none: the rule for the sum of squares is derived in Chapter 3, and the rest is a comparison of three numbers"}
Two means lie a distance $D$ apart. Each has the same standard uncertainty $u$, well known, and their errors do not know of each other.

1. Draw thin bars of $\pm u$. They touch when $D = 2u$. Beyond that there is a gap between them.
2. Draw wide bars of $\pm 2u$. They touch when $D = 4u$.
3. The difference has its own doubt. The squares add (@eq:sca-squares-add), so
$$ u(D) = \sqrt{u^2 + u^2} = \qty{1.41}{}\,u. $$
4. Call the difference clear when the range $D \pm 2\,u(D)$ does not hold zero. That is so when
$$ D > 2\,\sqrt{2}\,u = \qty{2.83}{}\,u. $$ {#eq:rep-clear}
:::

Neither bar parts at the right place. Between $2u$ and $2.83u$ the thin bars are apart, and still the difference is not clear. Between $2.83u$ and $4u$ the wide bars overlap, and the difference is clear all the same. Only outside these two zones do both rules give the right answer. @fig:rep-bars-overlap has a pair of means in each of the three.

::: figure fig:rep-bars-overlap {fig=f3-07-bars-overlap interactive=bars-overlap width=1}
Three pairs of means, at distances of 2.4, 3.4 and 4.4 standard uncertainties. The thick part of a bar is ± $u$ and the thin part is ± $2u$. The words below say whether the difference is clear.
:::

The mistake is common, and a guide to the misuse of statistics has a case with numbers [@greenland2016, misinterpretation 21]. One range is from 1.04 to 4.96 and the other from 4.16 to 19.84. They overlap. But the means are 3 and 12, their standard uncertainties are 1 and 4, and so the difference is 9 with $u = \sqrt{1^2 + 4^2} = 4.1$. That is more than two of its uncertainties.

So do not judge a difference by the bars. Compute it, and give it a bar of its own. Chapter 8 does this properly, also for few readings.

::: check chk:tables-and-graphs
1. A column has the head "$m$ / mg" and the entry 48.2. Another one has the head "$10^3\,c$ / (mol/L)" and the entry 1.75. Which quantities are meant?
2. The mass of the proton is $1.67262192595(52) \times 10^{-27}$ kg. To how many parts in $10^{10}$ is it known?
3. Two means are 14.1 and 15.0, each with $u = 0.3$. Do the bars of ± $u$ overlap? Do the bars of ± $2u$? Is the difference clear?
4. A newspaper has a graph with two columns, 96 and 98 percent. The second one is three times as high as the first. How was it drawn?
:::

All the numbers so far were far from zero. The next one is not, and that is where good chemists begin to write strange things.
