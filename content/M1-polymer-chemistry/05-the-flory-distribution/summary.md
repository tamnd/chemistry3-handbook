---
title: Summary
---

One question at each unit, *go on or stop*, and the whole crowd follows from it. @fig:flr-summary-one-probability has the crowd in one picture.

::: figure fig:flr-summary-one-probability {fig=m1-05-summary-one-probability width=1}
From one chance to a crowd: the question at each unit, the two curves and the two averages. Computed for 95 percent.
:::

1. A row of digits with a cut after each 9 is a sample of chains with $p = 0.9$ (@sec:flr-chain-from-digits).
2. A chain of $x$ units needs $x - 1$ links and one end. Multiply their chances, and you have its share (@der:flr-chance-of-x).
3. The share of the chains falls from the first unit on. The most frequent length is one unit, at each conversion.
4. On a logarithmic scale the shares lie on a straight line, and its slope gives $p$, @eq:flr-log-line.
5. The share of the mass is the share of the chains times the length, divided by the mean (@der:flr-mass-share).
6. The most mass is in chains near the number average (@law:flr-top-of-the-mass).
7. One third of the chains is longer than the mean, and it owns three quarters of the mass.
8. The mass average is the mean length of the chain in which a marked unit sits (@der:flr-dispersity).
9. The dispersity is $1 + p$, and for each long sample this is nearly 2.
10. A Đ above 2 says that there was not one chance for all chains. It does not say why.
11. A Đ below 2 says that something took a part of the chance away.
12. Exchange of pieces leads back to the law. The number average stays, and the mass average goes to about twice the number average.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $N_x = p^{x-1}(1-p)$ | @eq:flr-number | one chance $p$ for all ends, no rings, two ends on each unit |
| $N_{>x} = p^x$ | @eq:flr-longer | as above |
| $w_x = x\,p^{x-1}(1-p)^2$ | @eq:flr-mass | all units have the same mass |
| $X_\mathrm{n} = 1/(1-p)$ | @eq:flr-side | as above |
| $X_\mathrm{w} = (1+p)/(1-p)$ | @eq:flr-mass-average | as above |
| $\text{Đ} = 1 + p$ | @eq:flr-dispersity | as above |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $p$ | chance that a unit has a link to the next one; the conversion | @sec:flr-chain-from-digits |
| $x$ | number of units in one chain | @sec:flr-links-and-one-end |
| $N_x$ | share of the chains with $x$ units | @der:flr-chance-of-x |
| $N_{>x}$ | share of the chains with more than $x$ units | @sec:flr-links-and-one-end |
| $w_x$ | share of the mass in chains of $x$ units | @der:flr-mass-share |
| $X_\mathrm{n}$, $X_\mathrm{w}$ | number average and mass average of the units in a chain | @sec:flr-stand-on-a-unit |
| $\text{Đ}$ | dispersity, $X_\mathrm{w}/X_\mathrm{n}$ | @der:flr-dispersity |
| $S$ | side of the square of sums | @der:flr-sum-as-a-square |

## Numbers worth keeping

| What | Number |
| -------------------------------------------- | ------------ |
| 98 percent: chains longer than the mean of 50 units | 36 percent |
| 98 percent: their share of the mass | 73 percent |
| 98 percent: monomer that is left | 2 of 100 molecules, 0.04 percent of the mass |
| Đ of a long Flory crowd | 2 |
| Đ of the polyethylene SRM 1475 | 2.90 |
| a page of 1000 digits | about 100 chains, means 10 and 19 units |

## Close the book

1. Explain to a friend with coins how a chain gets its length.
2. Draw the share of the chains and the share of the mass one above the other. Where do they start, and where are their tops?
3. Why do you land in a long chain when you mark a unit?
4. A sample has Đ = 1.2. Name two ways in which it could have been made, and one in which it could not.
5. Which assumption stands behind the whole chapter, and how would a measurement show that it is wrong?
