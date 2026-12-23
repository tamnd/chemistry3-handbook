---
title: From a signal to an amount
---

Nobody has ever read a concentration from a dial. A gauge shows a pressure, a scale shows a mass, a lamp and a cell show how much light comes through, two wires show a voltage. So each run in this volume starts with a translation. When does it work?

@fig:rat-signal-to-amount puts the three layers under each other. On top is the signal, in the middle the amounts, and below them the extent. You read at the top, and you want what is at the bottom.

::: figure fig:rat-signal-to-amount {fig=p4-01-signal-to-amount width=1}
Three layers of one run. The signal is what you read, the amounts are what the equation speaks about, the extent is what the rate counts. The question between two layers must be answered before you go down.
:::

## The good case: a sum {#sec:rat-good-case}

Think of a coloured solution in which the colour fades. The light that is taken away is a sum: so much for each mole of the coloured substance, so much for each mole of the product if it has a colour too. A pressure is a sum as well, with the same weight for each molecule. The mass of an open cup is a sum. The conductance of a thin salt solution is nearly one.

We write $S$ for the [signal]{.idx} and $s_\mathrm{J}$ for what one mole of the substance J adds to it.

::: law law:rat-linear-signal (A signal that is a sum follows the counter) {evidence=lab:rat-pressure-with-a-pair lean="none: the derivation is two steps of algebra"}
A signal is a sum over the substances, $S = \sum_\mathrm{J} s_\mathrm{J}\,n_\mathrm{J}$ plus a constant, and one equation describes the mixture. Then $S$ runs from $S_0$ at the start to $S_\infty$ at the end in step with the extent, and the part of the reaction that is still to come is
$$ \frac{S_\infty - S}{S_\infty - S_0} = \frac{\xi_\infty - \xi}{\xi_\infty}. $$ {#eq:rat-linear-signal}
:::

::: derivation der:rat-linear-signal (Why the weights drop out) {lean="none: two steps of algebra"}
The amount of J is $n_\mathrm{J} = n_{\mathrm{J},0} + \nu_\mathrm{J}\,\xi$. Put this into the sum:
$$ S = S_0 + \Big(\sum_\mathrm{J} s_\mathrm{J}\,\nu_\mathrm{J}\Big)\,\xi = S_0 + b\,\xi. $$
All that we do not know about the instrument sits in one number $b$. At the end $S_\infty = S_0 + b\,\xi_\infty$. Subtract: $S_\infty - S = b\,(\xi_\infty - \xi)$ and $S_\infty - S_0 = b\,\xi_\infty$. In the quotient $b$ is gone.
:::

This is a strong result, and people use it every day. You need not know how strongly the substance colours the water. You need not know the size of the bulb. You need the signal at the start, the signal at the end, and the signal now. If one partner is used up at the end, the quotient is the part of it that is left, $c/c_0$.

The minus sign takes care of itself too. When the signal falls, both differences are negative.

What must be true? Three things, and we test each of them in turn. The signal must be a sum. The equation must be the only one. And you must know the end.

## A sum that is not of the parts you think {#sec:rat-pair}

What did you predict for the bulb? For each $\ce{N2O5}$ that goes, two and a half molecules come. Half of it is gone: $0.5 + 1.25 = 1.75$. So the pressure should be up by three quarters, from 331 to 580 mmHg.

The gauge of 1921 says about 522 mmHg, which is up by 58 percent [@daniels1921]. It was a good gauge. The trouble is among the molecules. Two $\ce{NO2}$ can join to one $\ce{N2O4}$, and for the pressure this pair counts as *one*. A second reaction runs beside the first, so fast that it is always at its balance.

::: figure fig:rat-pairs-count-as-one {fig=p4-01-pairs-count-as-one width=1}
Two boxes with the same 24 nitrogen atoms. Left, each $\ce{NO2}$ is single, and the walls feel 24 molecules. Right, some are in pairs, and the walls feel 18. A drawing.
:::

::: figure fig:rat-pressure-with-a-pair {fig=p4-01-pressure-with-a-pair width=1}
The pressure in run 26. The upper curve is what the equation promises if all $\ce{NO2}$ is single. The dots are the pressures of the paper [@daniels1921]. The gap is what the pairs take away, and it grows from the start to the end. The start, 331 mmHg, is not a reading: the authors computed it from the end, with the pairs in the sum. The curves are computed with $k$ = 0.0900 per minute, from all 16 readings of what is left in the paper.
:::

Is this a small matter? Pretend that you do not know about the pairs. The gauge ends at 673.7 mmHg. You take @eq:rat-linear-signal, you plot the logarithm of what is still to come, and you read the constant from the slope. The twelve pressures from 3 to 18 minutes give 0.0973 per minute. The same twelve give 0.0917 when the pairs are taken out. You are 6 percent too high, and your line looks good. In @lab:rat-pressure-with-a-pair you take the pairs out yourself, and you find out how anybody can know the start.

::: pitfall pit:rat-straight-is-not-proof (A straight line does not prove the translation)
The wrong line through the raw pressures is nearly straight. It only has the wrong slope. A plot tells you when something is badly wrong. It does not tell you that all is right. Ask what the instrument counts before you ask what the points do.
:::

## A signal that is not a sum {#sec:rat-voltage}

Some instruments do not add at all. An electrode that sees an ion shows a voltage that goes with the *logarithm* of its concentration (P2, Chapter 11). At 25 °C and for one charge it changes by 59.2 mV when the concentration changes by a factor of ten. A pH meter is such an electrode, and pH itself is a logarithm.

What happens when somebody puts such a voltage into @eq:rat-linear-signal? Take a substance that loses the same part in each second. Its concentration falls on a curve that gets flatter. Its voltage falls on a straight line, for ever. There is no $S_\infty$ at all. And someone who draws the slope of the voltage and says "the rate is constant" has the law exactly wrong.

::: figure fig:rat-voltage-is-a-logarithm {fig=p4-01-voltage-is-a-logarithm width=1}
One decay, seen as a concentration (left) and by an electrode (right). Each time the concentration halves, the voltage changes by 17.8 mV. A computed example at 25 °C.
:::

The cure is easy: undo the logarithm first. A voltage change $\Delta E$ belongs to a factor of $10^{\Delta E/59.2\ \mathrm{mV}}$. After that you have a concentration, and you can go on.

::: figure fig:rat-four-signals {fig=p4-01-four-signals width=1}
Four instruments and what they count. Mass, pressure and absorbance are sums, each with its own trap. The voltage is a logarithm.
:::

::: figure fig:rat-signal-reader {fig=p4-01-signal-reader width=1 interactive=signal-reader}
One reaction and three instruments. Turn the dial from colour to pressure to voltage, and move along the time. The amount below does not change when you change the instrument.
:::

And the colour? What a photometer shows as absorbance is a sum, by the law of Beer and Lambert (P2, Chapter 2, and A1, Chapter 10). The light that comes *through* is not. A phone gives neither of them directly. Its brightness has been bent by the maker, and you must straighten it first.

## The end that nobody waited for {#sec:rat-end}

The third condition looks harmless: know the end. Many runs stop early, because the people went home. Then someone writes the last reading into the place of $S_\infty$, or guesses it.

How much does this cost? Take the true curve of run 26 and spoil only the end. Say that the last pressure of the $\ce{N2O5}$ is not zero but 5 mmHg off, in 331. That is an error of 1.5 percent in one number. The constant from the straight line through all 16 points moves from 0.0900 to 0.1025 or to 0.0816, depending on the side, by 14 and 9 percent.

::: figure fig:rat-the-end-that-nobody-waited-for {fig=p4-01-the-end-that-nobody-waited-for width=1}
The logarithm of what is still to come, for run 26, with the right end and with an end that is 5 mmHg too low or too high. Near the start the three lines lie together. At the end they fly apart. Each constant comes from the line through all 16 points.
:::

The figure shows why. Near the start much is left, and 5 mmHg do not matter. Near the end only 11 mmHg are left, and 5 of them are half. The logarithm makes this large. So the late points carry the least information and shout the loudest. Chapter 3 gives each point the weight that it has earned, and there you can also let the end free and find it from the curve.

If you do not know the end, there is another way out. A slope needs no end. $\mathrm{d}S/\mathrm{d}t$ is $b\,\mathrm{d}\xi/\mathrm{d}t$, and for a scale or a gauge $b$ can be computed. That is one good reason to learn how to take a slope.

::: check chk:from-a-signal-to-an-amount
1. A solution has the absorbance 0.80 at the start, 0.10 at the end and 0.45 now. How much of the reaction is still to come?
2. The product and the reactant of a reaction have the same colour, equally strong. One gives one. What does a photometer show?
3. An electrode for one kind of ion with one charge shows a change of 35.6 mV at 25 °C since the start. By what factor has the concentration changed?
4. @fig:rat-check-which-signal shows three reactions and three instruments. Which instrument can follow which reaction?
:::

::: figure fig:rat-check-which-signal {fig=p4-01-check-which-signal width=1}
For the check question 4. Three reactions and three instruments.
:::

Now we have a column of times and a column of amounts. The rate is a slope, and a slope belongs to a curve. But you have no curve. You have points.
