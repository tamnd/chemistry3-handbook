---
title: The step in reverse
---

We put 222.34 mV into the prediction. Where does it come from? "From the voltage at an activity of one", you may say. Then think of a cell with acid of 1 mol/kg. By the tables it shows 233 mV [@hamer1972]. Is the table wrong?

## Take away what you know {#sec:nst-line-to-zero}

At 1 mol/kg the *molality* is one, and the activity is not. The ions there have $\gamma_\pm = 0.811$ [@hamer1972], and this moves the meter by 10.8 mV. You could look for an acid with the activity one. But to know that it has the activity one, you must know $\gamma_\pm$ of a strong acid, and no law of a cloud holds there.

There is only one place where we know $\gamma_\pm$ without a table: in acid so thin that it has no cloud. There $\gamma_\pm = 1$. But in such an acid the voltage goes up without an end, and each trace of dirt counts. So we do what a surveyor does with a mountain. We do not climb it. We take the part that we know from the part that we measure, and look at what is left.

In Volume P2 you did a part of this (@lab:ele-bates-bower). You took out the amount, and then you tried axes until the points looked straight. At that time the root was a recipe. Now you know the cloud, so you can take it out before you draw anything.

::: definition def:nst-extrapolation-function (What is left of the voltage) {lean="none: a definition"}
For the cell with one acid the *rest* $E'$ is the voltage without the parts that a theory can compute:
$$ E' = E + \frac{2RT}{F}\left[\ln\frac{m}{m^\circ} + \ln\gamma_\text{theory}\right]. $$
:::

If the theory were perfect, $E'$ would be $E^\circ$ in each row. No theory is perfect. But every theory of this chapter gets better in thinner acid, and at $m = 0$ all of them are right. So all the rests must run to the *same* point at the left edge, each on its own way. That point is $E^\circ$.

::: figure fig:nst-line-to-zero {fig=p7-05-line-to-zero width=1}
What is left of the voltage at 25 °C, against the molality, with three theories. Without a cloud the rest is steep and bent at the left edge. With the limiting law it is nearly a line there. With a size of 0.50 nm it is nearly level. All three run to one point. The lines only lead the eye. They are computed for ions of 0.60 nm. Data from [@bates1954].
:::

Look at the upper row of dots. It is the voltage with only the amount taken out. It climbs with the root of $m$, and a root is steepest at the left edge, where we want to go. Nobody can draw a line through that. The limiting law takes the root out, and what remains is a gentle slope.

::: derivation der:nst-why-a-line (Why the rest is a line) {lean="none: the first terms of a series"}
*The question.* Take the limiting law as theory. Which shape has the rest at small $m$?

*The rest.* The true $\ln\gamma_\pm$ is not known, but a cloud with a size is a good guess: $-A\sqrt m/(1 + Ba\sqrt m)$, with $m$ as a number in mol/kg. The theory took out $-A\sqrt m$. So
$$ E' - E^\circ = \frac{2RT}{F}\left[\frac{A\sqrt m}{1 + Ba\sqrt m} - A\sqrt m\right] = -\frac{2RT}{F}\,\frac{A\,Ba\,m}{1 + Ba\sqrt m}. $$

*Thin acid.* There the last bracket is nearly one:
$$ E' \approx E^\circ - \frac{2RT}{F}\,ABa\; m. $$
The root is gone. A line in $m$ is left, and its slope is a size.

*Check.* With $a = \qty{0.50}{nm}$ the slope is $-51.39\times1.175\times3.28\times0.50 = \qty{-99}{mV}$ for each mol/kg. The first three rows of the table have −87. The bracket that we left out makes the slope smaller, so this fits.
:::

::: example ex:nst-e-zero (A zero from three rows)
The rests with the limiting law are 222.23, 222.14 and 221.88 mV at 0.001, 0.002 and 0.005 mol/kg.

*Slope.* From the first to the third row: $(221.88 - 222.23)/0.004 = -87$ mV for each mol/kg.

*To the edge.* $222.23 + 0.001\times87 = \qty{222.32}{mV}$.

*Compare.* With a size of 0.50 nm the first row gives 222.32 mV without any line. The authors have 222.34 mV.
:::

## How sure is the 0.222? {#sec:nst-how-sure}

Three ways gave 222.31 to 222.34 mV. So is the last digit safe? No. These ways share the same cells, the same acid and the same coats of silver chloride. If the acid was wrong, all three are wrong together.

A better question is what *other people* find. The paper has a list of four other values: 222.46, 222.30, 222.54 and 222.39 mV [@bates1954]. The first three come from *one* set of readings, as you saw in Volume P2. Three groups drew their own ways to zero through the same voltages and ended 0.24 mV apart. The meter was not the trouble. The way to the edge was.

::: figure fig:nst-five-values {fig=p7-05-five-values width=1}
Five values for the same standard potential at 25 °C. The three open squares come from the same readings, calculated by three groups. The bar has the length of the mean difference between two measurements of one cell, 0.18 mV. Data from [@bates1954].
:::

There is a quiet choice in it, too. These authors counted hydrogen in atmospheres. Today the standard is 1 bar, and this lowers $E^\circ$ by 0.17 mV (@exr:nst-pressure-of-hydrogen). So an honest sentence is: $E^\circ = 0.2223 \pm \qty{0.0002}{V}$. The fifth digit in a table is a number to calculate with. You must not trust it before you know the unit of the pressure.

Which row of the table is best for a measurement of $E^\circ$? The thinnest, you may think, for there the theory is best. But thin acid has a trouble of its own. Suppose the water holds $2\times10^{-6}$ mol/kg of a foreign acid. In a row of 0.1 mol/kg nobody notices it. At 0.0005 mol/kg it is 0.4 percent of all acid, and it costs 0.21 mV.

::: figure fig:nst-where-to-measure {fig=p7-05-where-to-measure width=1}
Two errors of $E^\circ$ against the molality. Falling line: an unknown trace of acid, $2\times10^{-6}$ mol/kg (an invented case). Rising line: a size that we know only to ±0.1 nm. Where they cross you get the best single cell. Computed for 25 °C.
:::

So the best place is in the middle, at some thousandths of a mole. Each good experiment has such a place. At one side a thing disturbs you that you cannot see, and at the other side a theory that you cannot trust.

## The same cell, asked for something else {#sec:nst-gamma-back}

Now $E^\circ$ is known. Turn @eq:nst-common-cell round once more, and the same page answers another question.

::: derivation der:nst-gamma-back (An activity coefficient from a voltage) {lean="none: one line of algebra"}
Solve @eq:nst-common-cell for the last term:
$$ \ln\gamma_\pm = \frac{F\,(E^\circ - E)}{2RT} - \ln\frac{m}{m^\circ}. $$ {#eq:nst-gamma-back}
No theory of a cloud stands here. We needed one only for $E^\circ$, and only in thin acid.
:::

::: example ex:nst-gamma-back (What a voltmeter knows about clouds)
At 0.1 mol/kg and 25 °C the cell shows 352.33 mV.

*Voltage part.* $(222.34 - 352.33)/51.386 = -2.5297$.

*Amount.* $\ln 0.1 = -2.3026$.

*Result.* $\ln\gamma_\pm = -2.5297 + 2.3026 = -0.2271$, so $\gamma_\pm = 0.797$. One fifth of the acid does not count.
:::

The whole column at 25 °C is 0.966, 0.952, 0.929, 0.905, 0.876, 0.831, 0.814 and 0.797. The tables have 0.965, 0.952, 0.929, 0.905, 0.876, 0.832 and 0.797, and nothing for 0.07 mol/kg [@hamer1972]. Do not call this a second witness. The makers of the tables used cells of this kind for their numbers.

And the other temperatures? The cell answers for them too, and here the answer is new.

::: figure fig:nst-gamma-with-warmth {fig=p7-05-gamma-with-warmth width=1}
The activity coefficient of hydrochloric acid at 0.1 mol/kg, from the voltages at eleven temperatures. Dots: from the cell. Line: the law with a size of 0.50 nm. Data from [@bates1954].
:::

From 0 to 90 °C the coefficient falls from 0.807 to 0.765. Hot acid has a *stronger* cloud. That looks upside down, because heat should stir the cloud away. It does. But hot water also shields worse: its permittivity falls from 87.9 to 58.3. The product of permittivity and temperature, $\varepsilon_\mathrm{r}T$, falls by 12 percent, and this product decides. Here the water is stronger than the heat.

::: check chk:the-step-in-reverse
1. In @fig:nst-line-to-zero the dots of the size 0.50 nm go down a little at the right side. Is the true size larger or smaller than 0.50 nm?
2. A student takes $E^\circ$ from one cell with 0.1 mol/kg and the limiting law. What does the student get, and why is it too small?
3. In each cell there is 1 percent less acid than the notebook says. By how much is $E^\circ$ wrong? Does a line through more rows help?
4. Which one of the three quantities $E$, $E^\circ$ and $\gamma_\pm$ needs no theory of the cloud?
:::
