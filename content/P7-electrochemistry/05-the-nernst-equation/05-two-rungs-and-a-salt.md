---
title: Two rungs and a salt
---

How do you count silver ions when a litre of water has one millionth of a gram of them? You do not. You let two electrodes stand still, and you read the distance between them.

## One metal, five rungs {#sec:nst-one-metal-five-rungs}

Silver stands in a table of potentials more than once. The bare metal in its ions has 0.799 V, and with a coat of silver chloride it has 0.222 V. Is that another metal? No. It is the same silver, and the same step of the same ion. The coat only decides *how many* silver ions the water holds.

::: derivation der:nst-coated-metal (The rung of a coated metal) {lean="none: the law of Nernst with the solubility product put in"}
*The question.* A silver strip has a coat of the salt $\ce{AgX}$ and stands in water with $\ce{X-}$ of the activity one. What is its potential?

*The ion that crosses* is $\ce{Ag+}$, with or without a coat. So @eq:nst-metal holds: $E = E^\circ(\ce{Ag+}/\ce{Ag}) + \frac{RT}{F}\ln a(\ce{Ag+})$.

*Who sets the ion?* The salt does. At rest $a(\ce{Ag+})\,a(\ce{X-}) = K_\mathrm{sp}$. With $a(\ce{X-}) = 1$ the silver ion has the activity $K_\mathrm{sp}$.

*Result.*
$$ E^\circ(\ce{AgX}/\ce{Ag}) = E^\circ(\ce{Ag+}/\ce{Ag}) + \frac{RT}{F}\ln K_\mathrm{sp}. $$ {#eq:nst-coated-metal}
:::

Volume P2 used one such pair to get the $K_\mathrm{sp}$ of silver chloride (@ex:ele-silver-chloride). Now you see why it works for every salt and every partner that takes silver ions away. It works for a dissolved partner too. Ammonia holds a silver ion between two molecules, and with ammonia and the product at the activity one, only $10^{-7.24}$ of free silver is left. (On paper only. Such a mixture has dangers of its own, and a laboratory never keeps it: @sec:hold-the-metal.)

::: figure fig:nst-silver-hub {fig=p7-05-silver-hub width=1}
One metal with five partners. Each partner leaves another activity of free silver ions, and this sets the rung. A rung is 59 mV lower for each power of ten. The constants are those of Volume P2 [@wagman1968; @wagman1969].
:::

| Partner at the activity one | free $\ce{Ag+}$ | $E^\circ$, V |
| --- | --- | --- |
| none, silver ions at the activity one | $1$ | 0.799 |
| ammonia | $10^{-7.24}$ | 0.371 |
| chloride | $10^{-9.75}$ | 0.222 |
| bromide | $10^{-12.27}$ | 0.073 |
| iodide | $10^{-16.07}$ | −0.152 |

A bromide or an iodide coat pulls silver below 0.1 V, near hydrogen. For iodide it is even below. Silver, the noble metal, would then give electrons to an acid. It is no less noble than before. It only meets an anion that wants its ion badly.

::: example ex:nst-silver-iodide (The least of the silver salts)
How much silver iodide dissolves in clean water?

*Two rungs.* $0.799$ V for the ion and $-0.152$ V for the coat. The distance is 951 mV.

*Powers of ten.* $951/59.16 = 16.07$, so $K_\mathrm{sp} = 10^{-16.07} = 8.5\times10^{-17}$.

*Clean water.* Both ions come from the salt, so each has $\sqrt{K_\mathrm{sp}} = \qty{9.2e-9}{mol/L}$.

*In grams.* Of silver iodide, with 235 g/mol, this is 2.2 µg in one litre.

*With iodide.* At 1 mol/L of iodide only $8.5\times10^{-17}$ mol/L of *free* silver ions are left. One microlitre then holds about 51 of them.
:::

Fifty-one ions in a microlitre, and the electrode still has a sharp potential? Here you must be careful. No traffic of 51 ions could hold a metal at rest against dirt and a meter. The coat does the work. An atom of silver at the surface meets an iodide ion, and a unit of the salt grows or goes. The iodide ions are plenty. For the law it makes no difference which way the traffic takes, because at rest only the sums count.

::: figure fig:nst-check-which-product {fig=p7-05-check-which-product width=1}
For question 1. A silver strip in 1 mL of a solution of chloride or iodide, 0.01 mol/L each, while silver nitrate drips in. The potential of the strip against the silver nitrate that was added. Computed without clouds.
:::

## A ladder that moves {#sec:nst-ladder-that-moves}

The pair of irons has 0.770 V, and silver has 0.799 V. So silver ions take electrons from $\ce{Fe^2+}$, and silver metal grows. That is what the table says. The distance is only 29.6 mV, and this is worth a factor of 3.2.

::: example ex:nst-silver-and-iron (Who gives to whom?)
$\ce{Ag+ + Fe^2+ <=> Ag + Fe^3+}$, with 0.7993 V for silver and 0.7697 V for iron at 25 °C.

*Constant.* $\ln K = 29.6/25.693 = 1.152$, so $K = 3.2$.

*Take equal irons.* Then the irons stay at 0.770 V. The silver electrode has $0.7993 + 0.0592\lg a(\ce{Ag+})$. The two are level at $a(\ce{Ag+}) = 1/3.2 = 0.32$.

*Below that* the reaction runs the other way. With 0.01 mol/L of silver ions the strip is at 0.681 V. Now $\ce{Fe^3+}$ takes electrons from the metal, and silver dissolves.
:::

::: figure fig:nst-ladder-that-moves {fig=p7-05-ladder-that-moves width=1}
The rung of silver sinks when its ions get rare, and the rung of the irons stays where their ratio holds it. At a silver activity of 0.32 the order changes. Computed from the law.
:::

So the ladder of standard potentials is a photo of one moment, with all activities at one. Two rungs that are 1 V apart keep their order in nearly every water. Two rungs that are 30 mV apart do not. Ask how many powers of ten lie between them before you say who wins.

## Standard or formal? {#sec:nst-standard-or-formal}

Volume A1 has a second number for a pair, the formal potential (@def:rdx-formal-potential). It belongs to equal *concentrations* in a real solution. A part of the difference we can now compute, because we know what the cloud does:
$$ E^{\circ\prime} = E^\circ + \frac{RT}{zF}\ln\frac{\gamma_\text{ox}}{\gamma_\text{red}}. $$ {#eq:nst-formal}

::: example ex:nst-formal-iron (Two irons in one cloud)
$\ce{Fe^3+}$ and $\ce{Fe^2+}$ stand in a solution with $I_m = 0.010$ mol/kg. How far is the formal potential from the standard one?

*Charges.* The logarithm of $\gamma$ goes with the square of the charge, 9 against 4. The difference is five times that of a single charge.

*Limiting law.* $\ln\gamma$ of a single charge is $-0.1175$. So the shift is $25.693\times5\times(-0.1175) = \qty{-15.1}{mV}$.

*With a size of 0.50 nm.* $25.693\times5\times(-0.1009) = \qty{-13.0}{mV}$.
:::

::: figure fig:nst-formal-shift {fig=p7-05-formal-shift width=1}
How far the cloud moves the formal potential of the irons and of silver ions. Dashed: the limiting law. Full: a size of 0.50 nm. Computed for 25 °C.
:::

For silver ions the same water gives only −2.6 mV. The ion with three charges loses most, so the cloud makes $\ce{Fe^3+}$ less eager for an electron. Two things are not in this sum. At 0.1 mol/kg the two formulas already differ by 16 mV, so do not trust either of them there. And anions that *bind* to iron shift the potential far more than any cloud. This is why Volume A1 says that a formal potential without the name of its acid is worth nothing.

When do you use which one? If you know the activities, take the standard potential. If you know only what you weighed in, and the solution holds a lot of another salt, take the formal potential for *this* solution. The clouds are then the same for each drop, and the law of Nernst works with concentrations.

::: check chk:two-rungs-and-a-salt
1. Which curve of @fig:nst-check-which-product is iodide, and which is chloride? How do you see it before the jump, and how at the jump?
2. A table has $-0.152$ V for silver with silver iodide and 0.073 V for silver with silver bromide. By which factor is the $K_\mathrm{sp}$ of the iodide smaller?
3. On paper, ammonia comes into the water of a bare silver strip in its ions. Does the potential rise or fall?
4. Why does the cloud shift the potential of $\ce{Fe^3+}/\ce{Fe^2+}$ five times as much as that of $\ce{Ag+}/\ce{Ag}$?
:::
