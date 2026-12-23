---
title: Summary
---

@fig:thr-summary has the chapter on one page. Cover the right half with your hand, and say for each count on the left what its logarithm gives you.

::: figure fig:thr-summary {fig=p6-01-summary-count-and-logarithm width=1}
From a count to its logarithm. Left: things that multiply. Right: what becomes of them in the logarithm.
:::

- *Way and distribution.* A way says for each thing where it is. A distribution says only how many are where (@def:thr-way, @def:thr-distribution).
- *One name, many ways.* Single ways are equally likely. A result is likely when many ways carry its name (@sec:thr-no-way-is-special).
- *Narrow.* The number strays more in a larger crowd, and the share strays less (@law:thr-width). The size of the crowd stands in the exponent of the price (@law:thr-price).
- *Logarithm.* Ways multiply and logarithms add. What stays for each thing depends only on the shares (@der:thr-shares).
- *One move.* From a full state to an emptier one there are more ways (@eq:thr-one-move). Chapter 2 begins here.
- *The largest is enough.* Not for the ways, but for their logarithm (@sec:thr-largest-term).
- *Room.* A gas with more room has more ways, and its pressure is the gain (@der:thr-equal-pressure).
- *One assumption.* In a closed sample at rest each way has the same chance. Nobody has proved it, and this volume tests it (@law:thr-equal-ways).

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------------- | ------------ | ------------------------------ |
| $W = \frac{N!}{n_1!\,n_2!\cdots}$ | @eq:thr-ways | the things are marked |
| $\sigma = \tfrac12\sqrt N$ | @eq:thr-width | two sides with equal chances, no thing knows another |
| $\frac{W(\delta)}{W(0)} \approx \mathrm{e}^{-2N\delta^2}$ | @eq:thr-price | small gap, large $N$ |
| $\ln N! \approx N\ln N - N$ | @eq:thr-stirling | large $N$ |
| $\ln W \approx -N\sum_i p_i\ln p_i$ | @eq:thr-shares | every occupied state has many things |
| $\frac{W_\text{after}}{W_\text{before}} = \frac{n_1}{n_2+1}$ | @eq:thr-one-move | always, for marked things |
| $\Delta S = nR\ln\frac{V_2}{V_1}$ | @eq:thr-expansion | ideal gas, equal temperature before and after |

Three numbers are worth knowing by heart. A thousand coins stray by 16. For $10^{22}$ molecules the relative width is about $10^{-11}$. Twice the room gives a mole 5.76 J/K.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $W$ | number of ways, a pure number | @def:thr-distribution |
| $N$, $n_i$ | number of all things; of the things in state $i$ | @eq:thr-ways |
| $p_i$ | share of state $i$, $n_i/N$ | @eq:thr-shares |
| $\sigma$ | standard deviation of a number of marks | @law:thr-width |
| $\delta$ | gap between a share and one half | @law:thr-price |
| $k$, $R$ | constant of Boltzmann, J/K; gas constant, J/(K mol) | @eq:thr-expansion |
| $S$ | entropy, J/K | @eq:thr-expansion |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Why does a 10 come more often than a 9 with three dice? (@sec:thr-nine-or-ten)
2. You throw four times as many squares. What happens to the width of the number, and to the width of the share? (@sec:thr-how-wide)
3. Why is $\ln W$ the entropy, and not $W$? (@sec:thr-only-shares)
4. The even split of 1000 squares has 2.5 % of the ways. Why may we still work with nothing but this one? (@sec:thr-largest-term)
5. A wall slides between two gases. Where does it stop, and why there? (@sec:thr-wall-that-slides)
6. What does the one assumption not say? (@sec:thr-not-visited)
