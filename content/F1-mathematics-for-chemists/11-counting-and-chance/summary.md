---
title: Summary
---

A cell at pH 7.5 has 29 free hydrogen ions, give or take 5, and nobody can say how many it has *now*. A millilitre of water has sixty million million, and everybody trusts its pH. The same chance rules both. @fig:cha-chapter-map has the four tools that take you from the one to the other.

::: figure fig:cha-chapter-map {fig=f1-11-chapter-map width=1}
Four tools for a count that is left to chance, and what to ask with each of them.
:::

- *Count the ways.* A result is likely when many arrangements make it. Two marks on four places have six ways, and so the middle line of $\ce{CBr4}$ is the highest.
- *Chances multiply* when the places do not know of each other. The chance of one arrangement times the number of ways gives the height of the bar.
- *Mean and spread.* $N$ places with the chance $p$ give $Np$ on average. For rare things the spread is the root of the mean, and you need to know nothing else.
- *Take the root of what you counted*, and never of a rate or a percentage.
- *Number and share.* With more coins the number strays further from half and the share comes closer. The share goes as one over the root of the count.
- *Big numbers.* This is why a pressure and a pH are sharp. Below about a micrometre a gas has only a mean pressure.
- *No memory.* Chance pays nothing back. An early excess stays, and it drowns.
- *Sharing energy.* Equal shares are one way among a great many. In a large crowd each packet more costs the same factor, and this makes the exponential.
- *The bell.* A sum of many small and independent steps has a bell curve, whatever the single step looks like. Its width grows as the root of the number of steps, and so a long way separates two dyes.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $\binom{N}{k} = \frac{N!}{k!\,(N-k)!}$ | @eq:cha-ways | the marks are all alike |
| $P(k) = \binom{N}{k}\,p^k(1-p)^{N-k}$ | @eq:cha-binomial | the places are independent and have the same $p$ |
| M+1 to M: $0.0107\,N$ | @eq:cha-carbon | only carbon counts, with the usual share of ¹³C |
| $\bar k = Np$ | @eq:cha-mean | always |
| $\sigma = \sqrt{Np(1-p)}$ | @eq:cha-spread | the places are independent |
| $\sigma = \sqrt{\bar k}$, share $1/\sqrt{\bar k}$ | @eq:cha-root, @eq:cha-relative | $p$ is small |
| $P(k) = \bar k^{\,k}\,\mathrm{e}^{-\bar k}/k!$ | @eq:cha-poisson | $p$ is small and the places are many |
| $\ln N! \approx N\ln N - N$ | @eq:cha-stirling | $N$ is large: 0.9 % off at 100 |
| $P \propto \mathrm{e}^{-E/(k_\mathrm{B}T)}$ | @eq:cha-boltzmann | the store is large; one arrangement of energy $E$ |
| the bell | @eq:cha-bell | many steps, and not far out |

Nearly all lines are mathematics. Only the line for carbon needs a measured share, and only the law of Boltzmann speaks of energy. Chemistry comes in again with the question whether the places are independent. Bromine atoms in a molecule are, to a good approximation. Molecules on a crowded strip of paper are not.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $N$ | number of places, coins or steps | @sec:count-the-ways |
| $k$ | how many of the places have the property | @sec:count-the-ways |
| $p$ | the chance that one place has it; elsewhere the pressure | @sec:count-the-ways |
| $W$ | number of ways | @sec:count-the-ways |
| $P$ | chance of a result | @sec:count-the-ways |
| $\bar k$ | mean of the count | @sec:mean-and-spread |
| $\sigma$ | spread of the count, when all chances are known | @sec:mean-and-spread |
| $x$ | in a crowd the factor for one packet more | @sec:sharing-energy |
| $j$ | packets on a place; for the bell the distance from the mean | @sec:sharing-energy |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Why is the middle line of $\ce{CBr4}$ the highest? What does each of the four places contribute? (@sec:count-the-ways)
2. You count 400 cells under a microscope. How well do you know the number? How many must you count for half the uncertainty? (@sec:mean-and-spread)
3. More coins: what gets larger, and what gets smaller? (@sec:big-numbers)
4. A row of ten heads has come. How does the share go back to one half, if the coin owes you nothing? (@sec:big-numbers)
5. Why is a place without any packet the most common one, although all places are equal? (@sec:sharing-energy)
6. A strip of paper is made four times as long. How much further apart are the spots, and how much wider? (@sec:many-small-steps)
