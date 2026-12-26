---
title: One equation, three regions
---

One equation with two exponentials can look like three different laws. It depends on where you stand. Close to rest it is a straight line, far away it is a logarithm, and between them it is neither.

## The whole curve {#sec:btv-whole-curve}

::: figure fig:btv-whole-equation {fig=p7-07-whole-equation width=1}
The equation of Butler and Volmer from −150 to +150 mV, with $\alpha = 0.5$ at 25 °C. The thin lines are the two parts, and the thick one is what a meter shows. Computed.
:::

With $\alpha = 0.5$ the curve is the same in both directions (@fig:btv-whole-equation). A table says how it grows. All currents are given as multiples of $j_0$.

| $\eta$, mV | oxidation | reduction | sum $j/j_0$ | straight line |
| ------ | ------ | ------ | ------ | ------ |
| 5 | 1.10 | −0.91 | 0.195 | 0.195 |
| 10 | 1.21 | −0.82 | 0.392 | 0.389 |
| 20 | 1.48 | −0.68 | 0.798 | 0.778 |
| 50 | 2.65 | −0.38 | 2.27 | 1.95 |
| 100 | 7.00 | −0.14 | 6.86 | 3.89 |
| 200 | 49.0 | −0.02 | 49.0 | 7.78 |

Read the table in the direction of a doubling. From 5 to 10 mV the current doubles. From 10 to 20 mV it doubles, and a little more. From 100 to 200 mV it becomes seven times as large.

::: figure fig:btv-three-regions {fig=p7-07-three-regions width=1}
One curve and its three regions, on an axis with powers of ten. On the left the whole curve follows the straight-line form, on the right the form with one exponential. Between 29 and 78 mV both are wrong by more than 5 percent. Computed for $\alpha = 0.5$ at 25 °C.
:::

## Close to rest: a resistor {#sec:btv-close-to-rest}

Close to rest the two exponents are small numbers, and for a small $x$ the curve $\mathrm{e}^x$ is almost the line $1 + x$.

::: derivation der:btv-small (The straight part)
$$ j \approx j_0\left[1 + \frac{(1-\alpha)F\eta}{RT} - 1 + \frac{\alpha F\eta}{RT}\right] = \frac{j_0F}{RT}\,\eta. $$ {#eq:btv-small}
The two ones cancel, and so does $\alpha$.
:::

::: lean der:btv-small
**A computer checked this.** Lean checked that the curve of Butler and Volmer has the slope $j_0F/RT$ at $\eta = 0$, for each $\alpha$. So the straight line touches the curve at rest. How far from rest the line is good enough is not in this proof. The table shows it.
:::

Here is the resistance that you were looking for on the first page. The current goes with the voltage, as in a wire. But it is only there while $\eta$ is small.

::: definition def:btv-charge-transfer-resistance (Charge transfer resistance) {lean="none: a definition"}
The **charge transfer resistance** of an electrode is the ratio of a small overpotential to its current density. For one electron,
$$ R_\mathrm{ct} = \frac{\eta}{j} = \frac{RT}{Fj_0} \qquad (\eta \to 0). $$ {#eq:btv-resistance}
:::

It is counted for one square metre, so its unit is ohm m², or ohm cm² in tables; 1 ohm cm² is $10^{-4}$ ohm m². A larger electrode has a smaller resistance, so you *divide* by the area. Chapter 11 measures this number with small waves.

::: figure fig:btv-small-voltage-is-a-resistor {fig=p7-07-small-voltage-is-a-resistor width=1}
What an electrode looks like to an instrument that shakes it by a few millivolts: a resistor for the electrons that cross, beside a capacitor for the layer that fills, and the resistance of the liquid in front of both.
:::

::: example ex:btv-ten-millivolts (How good is the line at 10 mV?)
At 10 mV and 25 °C the whole equation with $\alpha = 0.5$ gives
$$ \mathrm{e}^{\qty{0.1946}{}} - \mathrm{e}^{-\qty{0.1946}{}} = \qty{1.2148}{} - \qty{0.8232}{} = \qty{0.392}{}. $$
The line gives $38.92 \times 0.010 = 0.389$. It is too small by less than 1 percent.

This luck has the same reason as in Chapter 3. In the difference of the two exponentials the squares cancel, if $\alpha$ is a half. With $\alpha = 0.3$ they do not cancel, and the line is wrong by 5 percent at 6 mV already. With $\alpha = 0.5$ it gets that bad only at 29 mV.
:::

::: example ex:btv-resistance-of-a-step (Two resistances, one formula)
What is the charge transfer resistance at 25 °C for $j_0 = \qty{1.0}{mA/cm^2}$, and for $j_0 = 10^{-12}$ A/cm²?

*The lively electrode.* $RT/F = \qty{25.7}{mV}$, so $R_\mathrm{ct} = 25.7\ \text{mV}/(1.0\ \text{mA/cm}^2) = 25.7$ ohm cm². An electrode of 2 cm² has 12.8 ohm.

*The dull one.* $0.0257/10^{-12} = 2.6\times10^{10}$ ohm cm². That is an insulator. Push it by 10 mV, and in one square centimetre you get 0.4 of a billionth of a milliampere.

The formula is the same, and between the two lie nine powers of ten.
:::

The second electrode is not dead. It needs a much larger push, and there the line does not hold.

## Far from rest: a logarithm {#sec:btv-far-out}

Go far to one side. Take a reduction, so $\eta$ is negative. The way back, the oxidation, is $\mathrm{e}^{F\eta/RT}$ times as large as the way out. At −59 mV it is a tenth, at −118 mV a hundredth. Leave it out, and one exponential remains:
$$ j \approx -j_0\,\mathrm{e}^{-\alpha F\eta/RT}. $$
Take the logarithm of the size of the current and solve for $\eta$.

::: law law:btv-tafel (The Tafel line) {lean="none: the law of Butler and Volmer without the way back"}
Far from rest the overpotential goes with the logarithm of the current. For a reduction
$$ |\eta| = b\,\lg\frac{|j|}{j_0}, \qquad b = \frac{RT\ln 10}{\alpha F}. $$ {#eq:btv-tafel}
This is the **Tafel equation**. For an oxidation, $1-\alpha$ stands in the place of $\alpha$. $b$ is the *Tafel slope*: so many volts for ten times the current.
:::

With $\alpha = 0.5$ at 25 °C the slope $b$ is 118 mV, two times the 59.16 mV that you know from the law of Nernst. The way back is below 1 percent as soon as $|\eta|$ is larger than 118 mV, whatever $\alpha$ is.

So your letter for the prediction should be C. From 100 to 200 mV the current goes from 6.86 to 49.0 times $j_0$, and that is a factor of 7.1. From 5 to 10 mV it goes from 0.195 to 0.392, and there "twice" was right. If you wrote A for the first and gave the reason "as in a resistor", you described the region close to rest, and you took it along to a place where it does not hold.

## Which form where? {#sec:btv-which-form}

::: figure fig:btv-error-of-the-short-forms {fig=p7-07-error-of-the-short-forms width=1}
By how many percent the two short forms are wrong, against the overpotential. The straight line passes 5 percent at 29 mV, and the form with one exponential comes below 5 percent at 78 mV. Computed for $\alpha = 0.5$ at 25 °C.
:::

@fig:btv-error-of-the-short-forms gives a rule for the hand. Below about 30 mV use the line. Above about 80 mV use the logarithm. Between them take the whole equation, or better: always take the whole equation, and use the short forms to *understand* it. The right-hand border does not depend on $\alpha$. The left-hand border does: it comes closer to rest when $\alpha$ is far from a half.

What do the two numbers of the electrode do to the curve? $j_0$ stretches it upward. $\alpha$ makes it lopsided.

::: figure fig:btv-turn-the-exchange {fig=p7-07-turn-the-exchange width=1 interactive=p7-turn-the-exchange}
Left: three exchange currents with the same $\alpha$. A smaller $j_0$ makes a flat place around rest, and the current seems to wait for a push. Right: three values of $\alpha$ with the same $j_0$. All curves on the right have the same slope at rest. Computed.
:::

Look at the lowest curve on the left of @fig:btv-turn-the-exchange. For 100 mV in both directions nothing seems to happen, and then the current rises. People speak of a voltage at which the reaction "begins". There is no such voltage in the equation. The current is there from the first millivolt. The place where you *see* it depends on the scale of your paper.

::: figure fig:btv-check-which-form {fig=p7-07-check-which-form width=1}
For question 1. Four electrodes, and three forms to choose from.
:::

::: check chk:one-equation-three-regions
1. Choose a form for each row of @fig:btv-check-which-form.
2. $\alpha$ drops out of the straight part. Can you find $\alpha$ from measurements with less than 5 mV?
3. Two electrodes have the same $j_0$ and stand side by side in one liquid, one of 1 cm² and one of 4 cm². Which has the larger $R_\mathrm{ct}$ in ohm cm²? Which has the larger resistance in ohm?
4. "This reaction starts at 0.4 V." Under which conditions would you accept this sentence?
:::
