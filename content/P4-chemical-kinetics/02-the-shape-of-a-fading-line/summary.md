---
title: Summary
---

Four curves with one start and one half-life, and one law that holds them all. @fig:fad-summary-orders puts the orders side by side.

::: figure fig:fad-summary-orders {fig=p4-02-summary-orders width=1}
Five orders, each with its curve, the view that makes it straight, its half-lives and its end.
:::

- *Order zero* is a full ferry. It must break when the places get empty, and the order at each moment is the share of the empty places (@der:fad-empty-places).
- *One law.* The power $1 - n$ of the concentration runs on a line (@law:fad-any-order). Order one is where the power turns into the logarithm.
- *Ends.* An order below one comes to an end, and an order of one or more never does.
- *Two halves.* The second half-life over the first gives the order. Each percent of error in the times costs 0.02 in the order (@law:fad-half-lives).
- *Excess.* It makes one partner stand still. The constant that you read is too small by $1/(2m)$, and one run says nothing about the partner in excess (@def:fad-isolation).
- *Two partners.* Their difference stays, and the logarithm of their quotient runs on a line (@der:fad-two-partners). The rule of the two halves is not fair here.
- *How far.* With points that jump by 1 percent, a run to 30 percent cannot tell order one from order two. Two half-lives are a good habit.
- *The labs.* A bottle has an order near one half, and the skin of its jet moves it (@lab:fad-emptying-bottle). Three points cannot choose between a power and a line, and a weak solution would be the better next question (@lab:fad-three-points).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $(c_0 - c) + K_\mathrm{M}\ln\frac{c_0}{c} = r_\mathrm{max}t$ | @eq:fad-busy-time | places that are all alike, one guest |
| $c^{1-n} = c_0^{1-n} + (n-1)kt$ | @eq:fad-any-order | one substance fades, $n \ne 1$, one A in the equation |
| $t_\mathrm{end} = \frac{c_0^{1-n}}{(1-n)k}$ | @eq:fad-end | $n < 1$, and the law holds to the end |
| $n = 1 + \log_2\frac{t_\mathrm{second}}{t_\mathrm{first}}$ | @eq:fad-order-from-halves | one substance fades, the signal ends at zero |
| $k' = k[\ce{B}]_0^{\,m}$ | @eq:fad-k-prime | B in large excess |
| $\frac{k'_\mathrm{read}}{k[\ce{B}]_0} \approx 1 - \frac{1}{2m}$ | @eq:fad-excess-error | order one in each, one for one, most of A followed |
| $\ln\frac{[\ce{B}]}{[\ce{A}]} = \ln\frac{[\ce{B}]_0}{[\ce{A}]_0} + kDt$ | @eq:fad-two-partners | order one in each, one for one, $D \ne 0$ |

All of them are mathematics. They are true when the rate law in front of them is true. Whether it is, only the flask can say.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $n$, $m$ | order in the fading substance, and in the partner | @sec:one-law-for-every-order, @sec:one-partner-in-excess |
| $k$ | rate constant, $(\mathrm{mol/L})^{1-n}/\mathrm{s}$ | @sec:fad-unit-of-k |
| $k'$ | constant of a run in excess, 1/s | @sec:one-partner-in-excess |
| $r_\mathrm{max}$, $K_\mathrm{M}$ | highest rate, and the concentration of the half of it | @sec:when-less-does-not-matter |
| $t_\mathrm{end}$ | time at which nothing is left, s | @sec:fad-some-curves-end |
| $D$ | difference of two partners, mol/L | @sec:two-partners-that-both-matter |
| $h$, $a$, $A$, $f$ | height of the water, area of the hole, area of the bottle, part of the hole that counts | @sec:fad-bottle |

The letter $m$ has a second job in @eq:fad-excess-error. There it is the number of B for each A at the start.

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Why must a line of order zero bend before it reaches zero? (@sec:when-less-does-not-matter)
2. Which power of $c$ runs on a line for the order $n$, and what happens at $n = 1$? (@sec:one-law-for-every-order)
3. Two half-lives are 10 and 14 minutes. What is the order, and how sure are you? (@sec:fad-half-lives)
4. What does a straight line of the logarithm say in a large excess, and what does it not say? (@sec:one-partner-in-excess)
5. Two partners, neither in excess: what stays the same during the whole run? (@sec:two-partners-that-both-matter)
6. Three points fit two laws. How do you choose the fourth? (@sec:three-points)
