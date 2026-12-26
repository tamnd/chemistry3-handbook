---
title: Summary
---

Read @fig:nei-summary from left to right. At each picture say what a turned piece costs, and in how many ways it can come.

::: figure fig:nei-summary {fig=p6-13-summary-neighbours width=1}
A row breaks at each temperature. A sheet holds below one temperature. The average neighbour puts this temperature too high. A thread with a dear start changes fast, but without a corner.
:::

- *One price.* Equal neighbours have $-\varepsilon_\mathrm{n}$, unequal ones $+\varepsilon_\mathrm{n}$ (@def:nei-grid-energy). Everything else is counting.
- *A row always breaks.* A break costs the same wherever it is, and a long row has endless places for it (@sec:nei-long-row).
- *A small grid.* Sixteen squares have 65,536 ways. A program counts them, and a die plays them at $kT = 2.232\,\varepsilon_\mathrm{n}$ (@ex:nei-one-die).
- *A sheet changes.* With more squares the loss of agreement gets sharper. Without end it is at $2.269\,\varepsilon_\mathrm{n}/k$ (@law:nei-critical), because a larger island has a longer edge (@sec:nei-island).
- *Nobody gives an order.* A single square follows the same rule on both sides of the change. The crowd changes (@sec:nei-nobody).
- *Two legends.* Dark and light can be full and empty. Then the agreement of the sheet is the difference between liquid and vapour, and it ends at the critical point (@sec:nei-liquid-vapour).
- *The average neighbour* is easy and often good. For a row it is wrong about the main thing, and near the change it has the wrong power: 1/2, where carbon dioxide has about 0.35 (@ex:nei-carbon-dioxide).
- *A thread.* A dear start and a cheap step make a helix melt over a small range, and more sharply when it is long (@ex:nei-helix).

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------------- | ------------ | ------------------------------ |
| $Q = (2\cosh K)^N + (2\sinh K)^N$ | @eq:nei-ring | a ring of $N$ squares; exact |
| $\tanh K$ | @eq:nei-tanh | neighbours in a long row; exact |
| $kT_\mathrm{c} = 2\varepsilon_\mathrm{n}/\ln(1+\sqrt2)$ | @eq:nei-critical | a flat square sheet without end; exact, cited |
| $m = \tanh(4\varepsilon_\mathrm{n}m/(kT))$ | @eq:nei-mean-field | an estimate; the change comes too high |
| $q = 1 + a\sum(n-j+1)\,s^{\,j}$ | @eq:nei-zipper | at most one wound piece, so short threads or a small $a$ |

Numbers worth knowing by heart. The sheet changes at 2.27, the average neighbour at 4. The line of carbon dioxide ends at 31 °C.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\varepsilon_\mathrm{n}$ | price of a pair of neighbours, J | @def:nei-grid-energy |
| $K$ | the same price in $kT$, no unit | @def:nei-grid-energy |
| $m$ | mean mark, no unit | @ex:nei-sixteen |
| $T_\mathrm{c}$ | temperature of the change, K | @law:nei-critical |
| $\theta$ | share of full places, no unit | @ex:nei-surface-of-four |
| $x$, $b$ | factor of a full place, bonus of a full neighbour, no unit | @ex:nei-surface-of-four |
| $a$, $s$ | factor for the start of a wound piece and for one more link, no unit | @law:nei-zipper |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Why does a long row break at each temperature above zero? (@sec:nei-long-row)
2. Which temperature does an ordinary die have, and why? (@sec:nei-die)
3. What does a larger island cost in a row, and what in a sheet? (@sec:nei-island)
4. What changes in a molecule of carbon dioxide at 31 °C? (@sec:nei-nobody)
5. What did we leave out when we took the mean of all neighbours? (@sec:nei-average-wrong)
6. Why does a long thread melt more sharply than a short one? (@sec:nei-zipper)
