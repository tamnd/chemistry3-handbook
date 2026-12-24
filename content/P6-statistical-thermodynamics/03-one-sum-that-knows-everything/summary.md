---
title: Summary
---

@fig:prt-summary has the chapter in one drawing. In the middle is the sum. Around it are five questions, and each one has its own way out of the sum. Tell somebody what you do to $\ln q$ for each of them.

::: figure fig:prt-summary {fig=p6-03-summary-one-sum width=1}
One sum and five questions: how many are up, how much energy, how much heat for a kelvin, how many ways, how large a push.
:::

- *Open doors.* $q$ counts the states that are open at a temperature. A state that costs energy counts by its factor (@def:prt-q).
- *Shares.* The factor of a level divided by $q$ (@law:prt-share). A level with many states can beat a lower one (@sec:prt-many-doors).
- *Energy.* The speed at which the doors open tells what they cost (@der:prt-energy).
- *The hump.* Two states take heat only between too cold and too hot. The top is at 0.417 of the gap (@ex:prt-top-of-the-hump).
- *A test.* The heat of oxygen climbs above $\tfrac72R$ as the step from its spectrum says (@fig:prt-oxygen).
- *Ways.* The entropy is what the store lost for the energy, $U/T$, plus the logarithm of the open doors (@law:prt-entropy).
- *The whole sample.* $Q$ is the factor by which the ways of the world grow, and $-kT\ln Q$ is $A$ (@der:prt-big-helmholtz).
- *Heat and work.* Heat changes the shares, and work moves the levels (@sec:prt-move-the-levels).

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------------- | ------------ | ------------------------------ |
| $q = \sum_i g_i\,\mathrm{e}^{-\varepsilon_i/(kT)}$ | @eq:prt-q | the energy belongs to one molecule |
| $p_i = g_i\,\mathrm{e}^{-\varepsilon_i/(kT)}/q$ | @eq:prt-share | the same, at rest |
| $q = 1/(1-\mathrm{e}^{-\varepsilon/(kT)})$ | @eq:prt-ladder | equal steps without an end |
| $U = NkT^2\,(\partial\ln q/\partial T)_V$ | @eq:prt-energy | energy counted from the lowest level |
| $S = U/T + Nk\ln q$ | @eq:prt-entropy | molecules at fixed places |
| $A = -NkT\ln q$ | @eq:prt-helmholtz | molecules at fixed places |
| $A = -kT\ln Q$ | @eq:prt-big-helmholtz | every sample at rest in a store |
| $Q = q^N$ | @law:prt-product | fixed places, no push between the molecules |
| $p = NkT\,(\partial\ln q/\partial V)_T$ | @eq:prt-pressure | no push between the molecules |

Numbers worth knowing by heart. Two states end at 2 open doors, at half the gap and at $R\ln2 = 5.76$ J/(K mol). Their hump is 0.44 $R$ high.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $q$ | sum over the states of one molecule, no unit; never a heat | @def:prt-q |
| $Q$ | sum over the states of a whole sample, no unit | @def:prt-ensemble |
| $g_i$ | number of states on the level $i$ | @def:prt-q |
| $x$ | gap divided by $kT$ | @ex:prt-energies |
| $E_j$ | energy of the state $j$ of a whole sample, J | @def:prt-ensemble |
| $U$, $S$, $A$ | internal energy, J; entropy, J/K; Helmholtz energy, J | @law:prt-energy |
| $C_V$ | heat capacity at a fixed volume, J/K | @eq:prt-hump |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. What does $q = 1.67$ say in words? (@sec:prt-two-doors)
2. Why does an upper level sometimes have more molecules than the lowest one? (@sec:prt-many-doors)
3. Which door tells you more about the energy, one that grows fast for its size, or one that is open already? (@sec:prt-from-slope)
4. Why does the heat capacity of two states come down again? (@sec:prt-why-a-hump)
5. What is the area under the whole hump of $C/T$? (@sec:prt-area)
6. What changes in a ladder when heat comes in, and what when work is done? (@sec:prt-move-the-levels)
