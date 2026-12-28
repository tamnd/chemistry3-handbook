---
title: The hump
---

The heat capacity says how much energy one more kelvin takes. At a fixed volume it is the slope of $U$ (@eq:acc-capacities). Look at @fig:prt-climbs-to-half once more, and follow the slope with a ruler. It is flat in the cold, steep near 50 K and flat again in the heat. A slope that is small, large and small makes a hump.

## Too cold, too hot {#sec:prt-why-a-hump}

Why is it so? Ask what one more kelvin can do.

*Too cold.* Nobody can go up. The store would have to give a whole packet, and in the cold a packet costs it nearly all of its ways. One more kelvin does not change this. The sample takes nothing.

*Too hot.* Both states are nearly full alike. One more kelvin would like to make them more alike, but there is nothing left to do. Again the sample takes nothing.

*Between the two* each kelvin sends many molecules up. @fig:prt-why-a-hump has the three cases with twenty molecules each.

::: figure fig:prt-why-a-hump {fig=p6-03-why-a-hump width=1}
Twenty molecules on two states at three temperatures, and what 10 % more temperature does to them. The numbers are means, so a part of a molecule is possible.
:::

The formula comes from @eq:prt-energy-two.

::: derivation der:prt-hump (The heat capacity of two states) {lean="none: calculus, the derivative of a quotient"}
1. The energy of one molecule is $\varepsilon/(\mathrm{e}^{x}+1)$, with $x = \varepsilon/(kT)$. When $T$ grows, $x$ gets smaller:
$$ \frac{\mathrm{d}x}{\mathrm{d}T} = -\frac{x}{T}. $$
2. The derivative of $1/(\mathrm{e}^{x}+1)$ is $-\mathrm{e}^{x}/(\mathrm{e}^{x}+1)^2$. Multiply the two and $\varepsilon$, and write $\varepsilon/T$ as $kx$:
$$ C_V = Nk\,\frac{x^2\,\mathrm{e}^{x}}{(\mathrm{e}^{x}+1)^2}, \qquad x = \frac{\varepsilon}{kT}. $$ {#eq:prt-hump}
3. For a ladder the same steps give a minus in place of the plus:
$$ C_V = Nk\,\frac{x^2\,\mathrm{e}^{x}}{(\mathrm{e}^{x}-1)^2}. $$ {#eq:prt-ladder-heat}
:::

::: figure fig:prt-hump {fig=p6-03-hump-of-two-states width=1}
The heat capacity of two states against $kT$ divided by the gap. The curve is the same for each gap. The top is 0.439 $R$ high, at $kT = 0.417\,\varepsilon$.
:::

::: example ex:prt-top-of-the-hump (The top)
Try some values of $x$ in @eq:prt-hump. For $x = 2$ the heat capacity is 0.420 $R$, for 2.4 it is 0.439, for 3 it is 0.407. So the top is near $x = 2.4$, where
$$ \frac{kT}{\varepsilon} = \frac{1}{\qty{2.4}{}} = \qty{0.417}{}. $$
For a gap of 1 kJ/mol the quotient $\varepsilon/k$ is 120.3 K, so the top is at $0.417\times\qty{120.3}{K} = \qty{50}{K}$. Its height is $0.439\times\qty{8.314}{J/(mol.K)} = \qty{3.65}{J/(mol.K)}$.

Use it backwards. A sample has a hump with its top at 12 K. Then the gap is $\varepsilon/k = \qty{12}{K}/0.417 = \qty{28.8}{K}$.

*Look back.* At the top only 8 % of the molecules are up. The hump comes long before the two states are equally full.
:::

So a hump is a ruler for small gaps. The place of the top gives the gap. The height tells how many molecules take part, and how many states there are above. One state above gives 0.44 $R$. Two give 0.76 $R$, three give 1.02 $R$ and five give 1.44 $R$. @fig:prt-where-humps shows where to look: a gap of 100 cm⁻¹ has its top at 60 K, and one of 1 cm⁻¹ at 0.6 K.

::: figure fig:prt-where-humps {fig=p6-03-where-humps-are-measured width=1}
Four gaps and their humps, on a scale of temperature where each mark is ten times the one before. Computed from the formula. From the place of the top you can read the gap.
:::

Salts with magnetic atoms have such small gaps, and the hump is seen in them at low temperatures. Books call it a Schottky anomaly, after Walter Schottky [@wikipediaschottky2026]. We would like to show you a measured one here. We did not find one with a table that everybody may open and that we could read, so there is none. The curve in this section is a calculation. The next part has a measurement, but only of the *foot* of a hump.

## The foot of the hump {#sec:prt-foot}

@fig:prt-hump-and-ladder compares two states with a ladder. Far on the left the curves are the same. Then the ladder goes on up, because each molecule finds one more step above it. It ends at one full $R$. The two states turn round and come down.

::: figure fig:prt-hump-and-ladder {fig=p6-03-hump-and-ladder width=1}
The heat capacity of two states and of an endless ladder with the same step. On the left both have the same foot. On the right the ladder goes to $R$ and the two states go to zero.
:::

A measurement at the foot cannot tell which of the two it sees. But it can test the *foot*, and the foot is made by the Boltzmann factor. Chemists did it with oxygen, a gas that everybody has.

The bond of $\ce{O2}$ has a first step of 2239 K. This number is from light: a table of Huber and Herzberg, read in the same way as for iodine [@huberherzberg2026]. At room temperature nearly all molecules are on the lowest step. So the shaking adds nearly nothing to the heat capacity, and a gas of such pairs should have $\tfrac72R$ at a fixed pressure: $\tfrac52R$ for flying and turning, and one $R$ for pushing the air away (@eq:acc-cp-cv). The $\tfrac52R$ is a measured fact for us here, and Chapter 5 finds the reason.

In 1947 Wacker, Cheney and Scott let oxygen flow over a heater and measured the heat for each kelvin at three temperatures [@wacker1947]. They did it to test their apparatus, because the heat of oxygen was known from spectra. We turn this round and test the count with their heater. What they found is *more* than $\tfrac72R$, by 2.3 percent at most, and more so in the heat.

::: example ex:prt-oxygen (Two molecules in a thousand)
At $T = \qty{363.15}{K}$ the factor of the first step is
$$ \mathrm{e}^{-2239/\qty{363.15}{}} = \qty{0.0021}{}. $$
Two molecules of a thousand are up. Now @eq:prt-hump with $x = 6.17$:
$$ \qty{6.17}{}^2\times\qty{0.0021}{} = \qty{0.080}{}. $$
So the shaking adds 0.080 $R$. (The part $(1+\mathrm{e}^{-x})^2$ below the line is 1.004 and moves only the last digit, to 0.0795.) They measured $3.5798\,R$. Take away $\tfrac72R$, and 0.0798 $R$ is left.

| Temperature in K | 243.15 | 313.19 | 363.15 |
| ------------------------------------ | ------: | ------: | ------: |
| Molecules up, of a thousand | 0.10 | 0.79 | 2.1 |
| Two states, in $R$ | 0.0085 | 0.0401 | 0.0795 |
| Ladder, in $R$ | 0.0085 | 0.0402 | 0.0802 |
| Measured, less $\tfrac72R$, in $R$ | 0.0088 | 0.0423 | 0.0798 |

*Look back.* The authors estimate a probable error of about 0.07 %, which is 0.0025 $R$ here. All three points agree within it. One number came from light and the other from a heater.
:::

::: figure fig:prt-oxygen {fig=p6-03-oxygen-starts-to-shake width=1}
The part of the heat capacity of oxygen above $\tfrac72R$. Points: measured [@wacker1947], with their probable error. Line: two states with the gap of 2239 K from the spectrum. Nothing was fitted.
:::

How can so few molecules make a heat capacity of 0.08 $R$? @fig:prt-few-are-enough gives the reason. Each of them carries a packet of 18.6 kJ/mol, which is six times $RT$. And their number grows fast. From 313 to 363 K it becomes nearly three times as large.

::: figure fig:prt-few-are-enough {fig=p6-03-how-few-are-enough width=1}
A thousand molecules of oxygen at 363 K, each drawn as a dot. Two of them shake. These two carry all the energy of shaking that the sample has.
:::

In @lab:prt-oxygen-starts-to-shake you do this calculation yourself, and you find the gap from the heats.

::: check chk:prt-which-gap
@fig:prt-check-gap has the heat capacities of two samples. Which one has the larger gap? How large are the two gaps, as a temperature?
:::

::: figure fig:prt-check-gap {fig=p6-03-check-which-gap width=1}
The heat capacity of two samples with two states each, against the temperature. The curves are computed.
:::
