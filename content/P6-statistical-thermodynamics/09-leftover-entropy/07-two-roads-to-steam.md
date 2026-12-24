---
title: Two roads to steam
---

In @sec:lef-which-line one line was under suspicion: the heat that turns water into steam. And the whole gap stood on one temperature, 25 °C. Now do both accounts again, at six temperatures, and take this heat from a pressure gauge. No heater measures it for you.

::: lab lab:lef-two-roads-to-steam (The same gap six times) {kind=data data=P2/iapws-ice-water}

All the work is with numbers. You need a calculator, or a table on a computer. The pressures below are those of steam above liquid water. A formula gives them, and it was fitted to the measurements of many laboratories [@iapws1992].

| $T$ in K | $p$ in Pa | $T$ in K | $p$ in Pa | $T$ in K | $p$ in Pa |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 273.15 | 611.2 | 293.15 | 2339 | 313.15 | 7385 |
| 278.15 | 872.5 | 298.15 | 3170 | 318.15 | 9595 |
| 283.15 | 1228 | 303.15 | 4247 | 323.15 | 12350 |
| 288.15 | 1706 | 308.15 | 5629 | 328.15 | 15760 |
| | | | | 333.15 | 19950 |

Work at 278.15, 288.15, 298.15, 308.15, 318.15 and 328.15 K. Here the steam stays at the pressure that it has above the water. So no line for pressing is needed in the first account.

1. *Guess.* The heat of evaporation gets smaller when the water is warmer. Will the gap get smaller, get larger, or stay?
2. *The heat from the gauge.* For each temperature take the pressures 5 K below and 5 K above it. Find $\Delta_\mathrm{vap}H$ with @eq:ice-cc.
3. *First account.* Add four lines: 37.95 for the ice, 21.99 for the melting, $75.3\,\ln(T/\qty{273.15}{K})$ for the warm water, and $\Delta_\mathrm{vap}H/T$ for the steam, all in J/(K mol).
4. *Second account.* Begin with 188.71 at 25 °C and 1 bar. Add $4R\ln(T/\qty{298.15}{K})$, because the molecules fly and turn faster or slower. Then take away $R\ln(p/\qty{100}{kPa})$ for the room that they have.
5. *The gap.* Subtract the first account from the second one. Find the mean of your six gaps.
6. *Judge.* Which lines changed most from row to row? Can one of these be at fault, if the gap stays nearly the same?

:::

Finish your own work before you read on.

| $T$ in K | $\Delta_\mathrm{vap}H$ in kJ/mol | steam line | warm water | first account | second account | gap |
| -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| 278.15 | 44.87 | 161.31 | 1.37 | 222.61 | 225.82 | 3.21 |
| 288.15 | 44.47 | 154.32 | 4.03 | 218.29 | 221.42 | 3.13 |
| 298.15 | 44.07 | 147.83 | 6.59 | 214.36 | 217.41 | 3.05 |
| 308.15 | 43.67 | 141.71 | 9.08 | 210.73 | 213.73 | 3.00 |
| 318.15 | 43.26 | 135.99 | 11.48 | 207.41 | 210.36 | 2.95 |
| 328.15 | 42.93 | 130.82 | 13.81 | 204.57 | 207.26 | 2.69 |

Table: The two accounts at six temperatures, all entropies in J/(K mol). A program did it, and no person has tried this lab.

**The gap stays near 3.** Its mean is 3.0. From the first row to the last one the steam line falls by 30, the warm water grows by 12, and the pressure becomes 18 times as large. The gap changes by 0.5. A mistake in the heat capacity of water would grow from row to row. A mistake that is the same in each row must sit in what is the same in each row: the ice, the melting, and the zero at the start.

**What the gauge says.** At 25 °C you get 44.07 kJ/mol. The heaters gave 44.01. These two roads have no instrument in common, and they agree to 0.1 %. The gap needed 2.2 %.

**What does not fit.** The gap shrinks a little, always in the same direction. That is no scatter. @eq:ice-cc takes steam for an ideal gas, and in warm, denser steam the molecules pull at each other. So the formula gives a heat that is slightly too large, and the fault grows with the pressure. At 55 °C it is about 0.2 kJ/mol. Chapter 10 has the reason.

**Be honest with it.** With these six rows alone you could not shut out a fault of 2 % in all six heats. It would move all gaps by nearly the same amount. The heaters shut it out. One set of data seldom closes a case. Two that were made in different ways can.
