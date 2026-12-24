---
title: Summary
---

@fig:ups-summary has the chapter in four pictures. Tell the story from left to right, with one number for each picture.

::: figure fig:ups-summary {fig=p6-12-summary-wobble-and-work width=1}
What a wobble tells: the number of grains, a heat capacity, the pull of a chain, and a free energy.
:::

- *A count.* Things that come and go by chance wobble by the root of their mean (@law:ups-count). Less means order, more means groups. With $m$ looks the variance itself strays by $\sqrt{2/m}$.
- *An energy.* The wobble of the energy is the heat capacity (@law:ups-energy). A cube of water of 10 nm goes up and down by half a degree. A mole does so by one part in $10^{12}$.
- *A chain.* $N$ links reach only $\sqrt N$ links far (@law:ups-chain-size). A chain pulls back because a stretched one has fewer ways. The pull grows with $T$.
- *A work.* When a small thing is changed fast, each try costs another work. The mean of the factors $\mathrm{e}^{-w/(kT)}$ still gives $\Delta A$ (@law:ups-jarzynski).
- *The second law.* It holds for the mean. A single try may be cheaper by $z\,kT$, but at most once in $\mathrm{e}^z$ tries (@eq:ups-price-of-luck).
- *A test.* Six rows of pulls at one thread of RNA have means from 104 to 116 $kT$, and all belong to one free energy near 110 (@lab:ups-six-rows).

## The formulas and their limits

| Formula | Number | It holds when |
| ---------------------------------- | ------------ | ------------------------------ |
| $\sigma^2 = \langle n\rangle$ | @eq:ups-count | each thing has a small chance and does not know of the others |
| $\sigma_E^2 = kT^2C_V$ | @eq:ups-energy | the sample is at rest with a store; $C_V$ of the whole sample |
| $\langle R^2\rangle = Nb^2$ | @eq:ups-chain-size | links without a price and without a memory |
| $\langle x\rangle/(Nb) = \tanh(fb/(kT))$ | @eq:ups-chain-force | the same chain on a line; in space @eq:ups-chain-space |
| $\langle\mathrm{e}^{-w/(kT)}\rangle = \mathrm{e}^{-\Delta A/(kT)}$ | @eq:ups-jarzynski | each try begins at rest; a great number of tries |
| $\langle w\rangle \ge \Delta A$ | @eq:ups-second-law-mean | always, for the mean |
| $\Delta A = \langle w\rangle - \sigma^2/(2kT)$ | @eq:ups-bell | the work has the shape of a bell |

Numbers worth knowing by heart. At room temperature $kT$ is 4.1 pN nm: a force of some piconewtons over one nanometre. A count of 100 is sure within 10 %, and one of 10,000 within 1 %.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\langle n\rangle$ | mean of a count, no unit | @law:ups-count |
| $\sigma_E$ | standard deviation of the energy, J | @law:ups-energy |
| $\sigma_T$ | wobble of the temperature of a small sample, K | @eq:ups-sigma-t |
| $N$, $b$ | number of links; length of a link, m | @law:ups-chain-size |
| $R$ | distance between the ends of a chain, m | @law:ups-chain-size |
| $f$ | force that pulls at a chain, N | @law:ups-chain-force |
| $\langle x\rangle$ | mean place of the end along the pull, m | @law:ups-chain-force |
| $w$ | work of one try, J; it is positive when it goes in | @law:ups-jarzynski |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. By how much does a count of 100 wobble? (@sec:ups-same-place)
2. What does it mean when a count wobbles less than its root? (@sec:ups-too-calm)
3. Why does nobody see the energy of a mole wobble? (@sec:ups-never-saw)
4. What pulls back when you pull at a chain? (@sec:ups-no-spring)
5. Which mean of the work gives the free energy? (@sec:ups-why-right)
6. May one single pull cost less than $\Delta A$? (@sec:ups-second-law)
