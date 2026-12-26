---
title: Summary
---

@fig:vir-summary has the road of this chapter in one drawing. It goes from two atoms to a bottle on a balance, and back again. Tell somebody what happens at each arrow.

::: figure fig:vir-summary {fig=p6-10-summary-hole-and-hill width=1}
From the pair to the gas in four steps: energy, factor less one, areas, $B(T)$. The way back is a fit.
:::

- *Taken places.* One hard ball closes a room of eight balls to the centre of the next. Shared by two, this is four times its own volume, at every temperature (@law:vir-hard-balls).
- *Near places.* A place in the valley counts more than one. The colder the gas, the more it counts (@sec:vir-ring).
- *One sum.* All that is new in a real gas sits in $Z/V^N$ (@def:vir-configurational-integral). In a thin gas only pairs change it (@der:vir-pairs).
- *Hole and hill.* $B(T)$ is the hole less the hill (@law:vir-b-of-t). In the cold the hill wins, and in the heat the hole does.
- *With a pencil.* A valley with straight walls needs three numbers (@law:vir-square-well). For argon they give back nine values within about 1 cm³/mol (@ex:vir-argon-well).
- *A warning.* Different valleys give nearly the same $B(T)$. The size you may believe, the depth only together with the width (@sec:vir-fit-hides).
- *Van der Waals.* His $b$ is the hole, and his $a$ is the hill of a hot gas (@law:vir-van-der-waals).
- *The limit.* When more than one neighbour sits in the valley, pairs are not enough (@sec:vir-not-enough).

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------------- | ------------ | ------------------------------ |
| $B = \tfrac23\pi N_\mathrm{A}d^3$ | @eq:vir-hard-balls | hard balls, no pull |
| $f(r) = \mathrm{e}^{-u(r)/(kT)} - 1$ | @eq:vir-f | always, as a definition |
| $Q = Z/(N!\,\Lambda^{3N})$ | @eq:vir-q-from-z | $\Lambda$ is much shorter than an atom |
| $\ln(Z/V^N) = N^2v_\mathrm{x}/(2V)$ | @eq:vir-ln-z | a thin gas |
| $B(T) = -2\pi N_\mathrm{A}\int f(r)\,r^2\,\mathrm{d}r$ | @eq:vir-b-of-t | round molecules, $\Lambda$ short |
| $B(T) = b\,[1 - (\lambda^3-1)(\mathrm{e}^{\varepsilon/(kT)}-1)]$ | @eq:vir-square-well | a valley with straight walls |
| $B(T) = b - a/(RT)$ | @eq:vir-van-der-waals | $\varepsilon/(kT)$ is small |

Numbers worth knowing by heart. For argon $b$ is about 36 cm³/mol, the valley is about 0.31 to 0.52 nm wide and 93 K deep, and the sign changes at 409 K.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $r$ | distance of two centres, nm | @def:vir-pair-potential |
| $u(r)$ | energy of a pair, J | @def:vir-pair-potential |
| $f(r)$ | factor of a place less one, no unit | @eq:vir-f |
| $Z$ | sum over all places, m³ to the power $N$ | @def:vir-configurational-integral |
| $v_\mathrm{x}$ | extra room of a pair, nm³ | @der:vir-pairs |
| $d$ | diameter of a hard ball, nm | @law:vir-hard-balls |
| $\lambda$ | reach of the valley over $d$, no unit | @law:vir-square-well |
| $\varepsilon$ | depth of the valley, J | @law:vir-square-well |
| $\sigma_\mathrm{p}$, $\varepsilon_\mathrm{p}$ | zero and depth of the smooth curve | @eq:vir-smooth |
| $a$, $b$ | the two numbers of van der Waals | @law:vir-van-der-waals |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Why is the closed room of a ball eight times its volume, and why does the gas feel only four? (@sec:vir-keep-out)
2. A place counts 1.86. What sits near it, and what happens to the 1.86 when the gas gets warmer? (@sec:vir-ring)
3. Why can a weak pull far out win against a hard wall close by? (@sec:vir-shells)
4. What is special at the Boyle temperature, and what is not? (@ex:vir-boyle)
5. Which of the three numbers of argon do you believe least by itself? (@sec:vir-fit-hides)
6. What are $a$ and $b$? (@sec:vir-old-equation)
