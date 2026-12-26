---
title: Summary
---

A pair on paper promises charge and volts. The box adds weight, the current takes volts, and the years take lithium. @fig:pwr-summary-map has the way through the chapter.

::: figure fig:pwr-summary-map {fig=p7-13-summary-map width=1}
Three losses between the paper and your lamp. Under each one stand its question and the number that answers it.
:::

1. The charge of a pair follows from its equation: electrons times $F$, over the mass of all that reacts (@der:pwr-charge-of-a-pair).
2. A real box holds between a fifth and nearly three quarters of the paper value. Metal, liquid, wall and case weigh, too.
3. A pair with air looks light because nobody weighs the oxygen. Ask what is in the kilogram.
4. Under a current three losses stand in a row: the step, the resistance and the way (@law:pwr-three-losses).
5. In the fuel cell of this chapter the step takes the most volts at every load. The other two grow faster at the end.
6. A good fit is consistent with its formula and proves nothing. Different fits agree on the dots and disagree on the parts, and most of all after the last dot.
7. A fuel cell gets its partners from outside (@def:pwr-fuel-cell). From one point of its curve you know the gas, the water, the work and the heat.
8. The efficiency falls with each ampere. For a source with one resistance the largest power comes at half the voltage, and then half is lost.
9. In a lithium-ion cell one guest commutes between two hosts. Two solids side by side in a host give a flat voltage. One solid that fills gives a sloping one (@der:pwr-host-voltage).
10. The voltage of the cell is the distance between two curves. Full graphite lies only 0.1 V above lithium metal, so a quick or cold charge can leave metal on it.
11. A thousand small losses are a large one: $0.999^{1000} = 0.37$. A skin that stops itself grows with the root of time, and not every loss does.
12. Energy says how long, power says how fast. Ask first which of the two runs out in your job.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------ | ------------ | ------------------------------ |
| $q = zF/\sum M$ | @eq:pwr-charge | everything on the left side is weighed, and nothing else |
| $w = zFE/\sum M$ | @eq:pwr-energy | the cell works so slowly that nothing is lost |
| $U = E - \eta_\text{step} - IR - \eta_\text{way}$ | @eq:pwr-three-losses | the cell gives current; all losses positive |
| $\eta_\text{way} = b\,\lg\frac{1}{1 - j/j_\mathrm{lim}}$ | @eq:pwr-way | the step is slow, still layer in front of it |
| $U/E_\mathrm{tn}$ | @eq:pwr-efficiency | no hydrogen is lost; say if the water is liquid |
| $P = U(U_0 - U)/R$ | @eq:pwr-power | one constant resistance |
| $E = E^* - \frac{RT}{F}\ln\frac{x}{1-x} - \frac{\Omega}{F}(1 - 2x)$ | @eq:pwr-host-voltage | one kind of rooms, no parting |
| $r = Q_\text{out}/Q_\text{in}$ | @eq:pwr-return | charge only, one cycle |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $q$, $w$ | charge and energy for one gram of a pair, Ah/g and Wh/g | @sec:pwr-one-turn |
| $U$, $U_0$ | voltage of a cell under current, and at rest, V | @sec:pwr-one-curve |
| $\eta_\text{step}$, $\eta_\text{way}$ | volts that the step and the way take, V | @sec:pwr-one-curve |
| $U_1$, $b$ | voltage at 1 A/cm² without the other losses; volts for a factor of ten, V | @sec:pwr-take-apart |
| $j_\mathrm{lim}$ | the ceiling, A/m² or A/cm² | @sec:pwr-take-apart |
| $E_\mathrm{tn}$ | voltage without heat, V | @sec:pwr-most-or-best |
| $P$ | power, W | @sec:pwr-most-or-best |
| $x$, $\Omega$ | share of taken rooms; taste of the guests, J/mol | @sec:pwr-host-voltage |
| $r$ | return of charge | @sec:pwr-comes-back |
| $R_\text{in}$ | resistance inside a battery, ohm | @lab:pwr-inside-a-battery |

## Numbers worth keeping

| What | Number |
| -------------------------------------------- | ------------ |
| charge of one mole of electrons | 26.8 Ah |
| on paper: lead, zinc, lithium-ion, $\ce{H2}$ with $\ce{O2}$ | 171, 336, 370, 3657 Wh/kg |
| graphite, half of $\ce{LiCoO2}$, lithium metal | 0.372, 0.137, 3.86 Ah/g |
| a good fuel cell at 1.4 A/cm² | 0.66 V, 44 percent |
| largest power of a simple source | $U_0^2/4R$ at $U_0/2$ |
| full graphite above lithium metal | 0.1 V |
| 80 percent after 1000 cycles | 99.978 percent back each time |

## Close the book

1. Where do the three losses of a battery show in a curve, and where in a spectrum?
2. Why does a car with a battery need the same mass at the end of the road as at the start?
3. Draw power against current for a simple source. Where is the efficiency one half?
4. Why does iron phosphate keep its voltage? What does the owner lose by that?
5. An old cell works well in a clock and fails in a camera. What has grown?
