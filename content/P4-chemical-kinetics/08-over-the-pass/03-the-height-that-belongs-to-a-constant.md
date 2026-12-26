---
title: The height that belongs to a constant
---

A reaction has a rate constant of $10^{-4}$ per second at room temperature. How high is its hill? You need no graph and no second temperature for this. One constant is enough, because the number in front is the same for every reaction.

## From a constant to a height {#sec:pas-constant-to-height}

Solve @eq:pas-eyring for the Gibbs energy, with $\kappa = 1$.

::: definition def:pas-gibbs-energy-of-activation (Gibbs energy of activation) {lean="none: a definition"}
The **Gibbs energy of activation** of a constant $k$ of first order at the temperature $T$ is
$$ \Delta G^\ddagger = RT\ln\frac{k_\mathrm{B}T}{h\,k}. $$ {#eq:pas-height}
For a step with $m$ partners, $k\,(c^\circ)^{m-1}$ stands in the place of $k$. The value belongs to this temperature and to this standard concentration.
:::

So $\Delta G^\ddagger$ is a rate constant in other clothes. No information is added and none is lost. Why change the clothes at all? For three reasons. Heights add and rate constants multiply, and most of us add better than we multiply. Heights can be compared with the Gibbs energies of the valleys, on one drawing. And heights are what a program computes.

::: example ex:pas-heights-and-times (A ruler with two sides)
What are the heights for some times that you know? Let a molecule wait for 1 second on average, so $k = 1$ per second. At 25 °C, $RT = \qty{2.479}{kJ/mol}$, and
$$ \Delta G^\ddagger = \qty{2.479}{kJ/mol} \times \ln\left(\qty{6.21e12}{}\right) = \qty{2.479}{} \times \qty{29.46}{} = \qty{73.0}{kJ/mol}. $$
The others follow in the same way.

| Mean wait, $1/k$ | $\Delta G^\ddagger$ at 25 °C, kJ/mol |
| --- | --- |
| 1 nanosecond | 21.7 |
| 1 microsecond | 38.8 |
| 1 millisecond | 55.9 |
| 1 second | 73.0 |
| 1 hour | 93.3 |
| 1 day | 101.2 |
| 1 year | 115.8 |
| 1 century | 127.2 |
| the age of the Earth | 171.0 |

Each factor of a thousand in the time costs 17.1 kJ/mol, three stairs of 5.7 (@sec:hil-factor in O1). If you know the half-life and not the mean wait, then $k = \ln 2/t_{1/2}$, and the height is $RT\ln(1/\ln 2) = 0.9$ kJ/mol larger. For a half-life of one hour it is 94.2 kJ/mol.
:::

From one second to the age of the Earth it is less than 100 kJ/mol. This is the reason why a small mistake in a computed height is a large mistake in a rate. An error of 5.7 kJ/mol, small beside any bond, is a factor of ten.

::: figure fig:pas-height-to-time {fig=p4-08-height-to-time width=1}
A ruler at 25 °C. Above, the height. Below, the mean time that a molecule waits, $1/k$.
:::

::: figure fig:pas-height-time-slider {fig=p4-08-height-time-slider width=1 interactive=height-time-slider}
The half-life against the height at three temperatures. On the web page you move the height and read the constant and the half-life at each temperature. Computed.
:::

## The same constant, another height {#sec:pas-standard-state}

For one molecule that reacts by itself the height is safe. For two partners there is a trap.

A constant of second order has a unit, for example L/(mol s). The logarithm of a unit does not exist. So you must first choose a concentration $c^\circ$ and multiply. The height that you get is the height for partners *at this concentration*. With partners that are thinner the pass looks higher, because they must first find each other.

::: example ex:pas-two-standards (1 mol/L or 1 bar?)
In a gas at 25 °C a step of two partners has $k = \qty{1.0e6}{L/(mol.s)}$. What is its height?

*With $c^\circ = 1$ mol/L*, $kc^\circ = \qty{1.0e6}{1/s}$, and $\Delta G^\ddagger = 2.479 \times \ln(6.21 \times 10^{6}) = \qty{38.8}{kJ/mol}$.

*With a pressure of 1 bar* for each partner. At 25 °C a gas of 1 bar has $c^\circ = p/RT = \qty{0.0403}{mol/L}$. Now $kc^\circ = \qty{4.03e4}{1/s}$, and $\Delta G^\ddagger = \qty{46.7}{kJ/mol}$.

The two heights differ by $RT\ln(1/0.0403) = \qty{8.0}{kJ/mol}$, a factor of 25. The reaction is the same, and so is the constant. If you keep these two concentrations at every temperature, the whole difference goes into the entropy, $\qty{26.7}{J/(K.mol)}$.
:::

::: figure fig:pas-standard-state-matters {fig=p4-08-standard-state-matters width=1}
One constant and two heights. The start of the ruler has moved, not the pass.
:::

::: pitfall pit:pas-height-without-standard (A height without its standard)
"The barrier is 46.7 kJ/mol." If two partners meet, this sentence is not finished. Tables for gases often use 1 bar, and tables for solutions 1 mol/L. Before you compare a computed height with a measured one, look for the standard. If it is missing, you may have an error of a factor of 25 at 25 °C, and no number on the page looks wrong.
:::

## The line of Eyring {#sec:pas-line}

$\Delta G^\ddagger$ comes from one constant. For its two parts you need several temperatures. Divide @eq:pas-eyring by $T$ and take the logarithm, for one molecule and with $\kappa = 1$:
$$ \ln\frac{k}{T} = \underbrace{\ln\frac{k_\mathrm{B}}{h} + \frac{\Delta S^\ddagger}{R}}_{\text{height of the line at } 1/T = 0} \; - \; \frac{\Delta H^\ddagger}{R}\cdot\frac{1}{T}. $$ {#eq:pas-line}
If $\Delta H^\ddagger$ and $\Delta S^\ddagger$ do not change with the temperature, $\ln(k/T)$ against $1/T$ is a straight line. The slope gives the enthalpy. The place where the line meets the axis $1/T = 0$ gives the entropy. The constant $\ln(k_\mathrm{B}/h)$ is 23.760, when $k$ is in 1/s and $T$ in K.

::: example ex:pas-1921 (The gas of 1921 once more)
Daniels and Johnston measured the constant of $\ce{N2O5}$, the gas that falls apart by itself, at several temperatures [@daniels1921]. P2 drew the line of Arrhenius through five of them, and Chapter 5 asked how sure it is (@ex:war-n2o5). Now we draw the line of Eyring.

| $T$, K | 298.15 | 308.15 | 318.15 | 328.15 | 338.15 |
| --- | --- | --- | --- | --- | --- |
| $k$, 1/s | $3.383 \times 10^{-5}$ | $1.347 \times 10^{-4}$ | $4.983 \times 10^{-4}$ | $1.500 \times 10^{-3}$ | $4.867 \times 10^{-3}$ |
| $\ln(k/T)$ | −15.992 | −14.643 | −13.367 | −12.296 | −11.149 |

*Two points first.* Take the first and the last. The slope is $(-11.149 + 15.992)/(0.0029573 - 0.0033540) = -12{,}207$ K. So $\Delta H^\ddagger = 12{,}207 \times 8.3145 = \qty{101.5}{kJ/mol}$. At $1/T = 0$ the line has the height $-15.992 + 12{,}207/298.15 = 24.95$. So $\Delta S^\ddagger = 8.3145 \times (24.95 - 23.76) = \qty{+10}{J/(K.mol)}$. Together at 25 °C: $\Delta G^\ddagger = 101.5 - 298.15 \times 0.0099 = \qty{98.5}{kJ/mol}$.

*All five.* The best straight line through all points gives $101.0 \pm 1.0$ kJ/mol, $8 \pm 3$ J/(K mol) and $98.50 \pm 0.08$ kJ/mol. You draw it yourself in @sec:the-line-of-1921.

Look at the last error. The sum is known twelve times better than its first part. How can that be?
:::

::: figure fig:pas-line-of-eyring {fig=p4-08-line-of-eyring width=0.9}
The line of Eyring through five constants of 1921 [@daniels1921]. Dots: measured. Line: the best straight line. The slope is the enthalpy.
:::

## How the two lines belong together {#sec:pas-link}

The line of Arrhenius gave $E_\mathrm{a} = \qty{103.6}{kJ/mol}$ for the same five constants, and the line of Eyring gives $\Delta H^\ddagger = \qty{101.0}{kJ/mol}$. Which one is right? Both are, and they must differ. In Arrhenius' law the factor $A$ stands still. In Eyring's equation the factor in front grows with $T$. So some of the growth of $k$ is already in the factor, and less of it is left for the exponential.

::: law law:pas-link-to-arrhenius (The link between the two lines) {evidence=lab:pas-eyring-1921 lean="none: the derivative of a logarithm"}
For a step of one molecule, and for any step in solution,
$$ E_\mathrm{a} = \Delta H^\ddagger + RT, \qquad A = \mathrm{e}\,\frac{k_\mathrm{B}T}{h}\,(c^\circ)^{1-m}\,\mathrm{e}^{\Delta S^\ddagger/R}, $$ {#eq:pas-link}
where $T$ is the temperature in the middle of the measurements. For $m$ partners in a gas, with a standard *pressure*, it is $E_\mathrm{a} = \Delta H^\ddagger + mRT$.
:::

::: derivation der:pas-link (Why the difference is RT) {lean="none: the derivative of a logarithm"}
The activation energy is a measured slope, $E_\mathrm{a} = RT^2\,\mathrm{d}\ln k/\mathrm{d}T$ (@eq:war-measured-slope). Put in @eq:pas-eyring. The logarithm is
$$ \ln k = \text{constant} + \ln T - \frac{\Delta H^\ddagger}{RT}. $$
Its slope against $T$ is $1/T + \Delta H^\ddagger/RT^2$. Multiply by $RT^2$ and you have $E_\mathrm{a} = RT + \Delta H^\ddagger$.

*The factor.* Set $\Delta H^\ddagger = E_\mathrm{a} - RT$ in @eq:pas-eyring. Then $\mathrm{e}^{-\Delta H^\ddagger/RT} = \mathrm{e}\cdot\mathrm{e}^{-E_\mathrm{a}/RT}$, and all that stands in front of the last exponential is $A$.

*A gas.* If the standard is a pressure, $c^\circ = p^\circ/RT$ becomes smaller when it gets warm. This adds $(1 - m)\ln c^\circ$, which grows like $(m - 1)\ln T$. The slope gets $m - 1$ more pieces of $RT$, so in all there are $m$.
:::

Test it: the middle of the five temperatures is 318 K, and there $RT = \qty{2.6}{kJ/mol}$. And $103.6 - 2.6 = 101.0$. The two lines tell one story (@fig:pas-two-lines-one-table).

::: figure fig:pas-two-lines-one-table {fig=p4-08-two-lines-one-table width=1}
One table and two lines. Left, $\ln k$; right, $\ln(k/T)$. Both look straight. Their slopes differ by $RT$, 2.6 kJ/mol. Dots: measured in 1921 [@daniels1921].
:::

::: example ex:pas-factor (What is a normal factor A?)
A step has no entropy of activation: the pass has as much room as the valley. What is its $A$ at 25 °C?
$$ A = \mathrm{e}\,\frac{k_\mathrm{B}T}{h} = \qty{2.718}{} \times \qty{6.21e12}{1/s} = \qty{1.7e13}{1/s}. $$
This is why so many factors of steps with one molecule are near $10^{13}$ per second. The gas of 1921 has $4.8 \times 10^{13}$. That is 2.7 times as much, so its pass is a little wider than its valley: $R\ln 2.7 = 8$ J/(K mol), as before. (This gas falls apart in more than one step, so its height belongs to no single pass. @sec:the-line-of-1921 says more.)
:::

::: check chk:the-height-that-belongs-to-a-constant
1. A substance has a half-life of 10 minutes at 25 °C. How high is the pass? Read it first from @fig:pas-check-height.
2. A constant grows from $10^{-4}$ to $10^{-3}$ per second at the same temperature, because of a catalyst. By how much did $\Delta G^\ddagger$ fall?
3. Two papers give 60.0 and 68.0 kJ/mol for the same step of two gas molecules at 25 °C. Must one of them be wrong?
4. A step in water has $E_\mathrm{a} = \qty{52.5}{kJ/mol}$ near 25 °C. What is $\Delta H^\ddagger$?
:::

::: figure fig:pas-check-height {fig=p4-08-check-height width=0.85}
For the check question 1. The half-life against the height at 25 °C. Computed.
:::

The enthalpy is the part of the height that you pay with warmth. What is the other part, the entropy, and why does it have a sign?
