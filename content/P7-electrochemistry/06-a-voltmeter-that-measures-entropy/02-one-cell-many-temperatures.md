---
title: One cell, many temperatures
---

Two dots give one slope. The table of 1954 has the standard voltage at thirteen temperatures from 0 to 60 °C, a step of five degrees each time [@bates1954]. What can thirteen dots tell that two cannot?

## The line that bends {#sec:ent-line-that-bends}

::: figure fig:ent-table-of-one-cell {fig=p7-06-table-of-one-cell width=1}
The standard voltage of the cell with hydrogen and silver chloride from 0 to 60 °C. The straight line has the least sum of squares. Data from [@bates1954].
:::

The dots in @fig:ent-table-of-one-cell look like a line, and the slope of the line gives −64.7 J/(K mol). Is it good? Subtract the line and look at what is left.

::: figure fig:ent-what-is-left-over {fig=p7-06-what-is-left-over width=1}
What is left when you subtract a fit from the thirteen voltages. Dashed: a straight line leaves a bow, from −1.7 to +0.9 mV. Full line: a curve of second degree leaves less than 0.12 mV. Calculated from [@bates1954].
:::

A bow is not an error of reading. Errors jump up and down, and a bow has an order. The voltage *bends*. So the slope changes with the temperature, and with it the entropy of the reaction: at 0 °C it is −48 J/(K mol), at 25 °C −62 and at 60 °C −81.

You know this from Volume P3. The entropy of a reaction changes when the two sides have different heat capacities. So the bend is a heat capacity. The dots have three stories to tell: how high (a Gibbs energy), how steep (an entropy) and how bent (a heat capacity).

## Four quantities from one curve {#sec:ent-four-quantities}

::: derivation der:ent-enthalpy (The heat of a reaction from voltages) {lean="none: two definitions and one derivative"}
*Height.* $\Delta G = -zFE$.

*Slope.* $\Delta S = zF\,\dfrac{\mathrm{d}E}{\mathrm{d}T}$.

*Sum.* At one temperature $\Delta H = \Delta G + T\Delta S$. So
$$ \Delta H = -zF\left(E - T\frac{\mathrm{d}E}{\mathrm{d}T}\right). $$ {#eq:ent-enthalpy}

*Bend.* The heat capacity is the slope of $\Delta H$ by @eq:tab-kirchhoff. Take the derivative of the last line. The first derivatives cancel, and one term is left:
$$ \Delta C_p = zFT\,\frac{\mathrm{d}^2E}{\mathrm{d}T^2}. $$ {#eq:ent-heat-capacity}
:::

The third line is the rule of Gibbs and Helmholtz in volts, and you know it as @eq:gib-gibbs-helmholtz. It gives the heat of a reaction that never ran.

::: example ex:ent-whole-table (Four numbers out of thirteen)
*The curve.* Let $x$ be the temperature minus 25 °C, in kelvins. The curve of second degree with the least sum of squares is
$$ E^\circ = \qty{222.37}{} - \qty{0.6424}{}\,x - \qty{0.002822}{}\,x^2 \quad\text{in mV}. $$
The index "fit" says that a value comes from this curve, and not from a table of heats.

*Height at 25 °C.* $\Delta G^\circ_\text{fit} = -96{,}485\times0.22237 = \qty{-21.46}{kJ/mol}$.

*Slope at 25 °C.* −0.6424 mV/K, so $\Delta S^\circ_\text{fit} = \qty{-62.0}{J/(K.mol)}$.

*Sum.* $\Delta H^\circ_\text{fit} = -21.46 - 298.15\times0.0620 = \qty{-39.9}{kJ/mol}$.

*Bend.* The second derivative is $2\times(-0.002822)$ mV/K². So $\Delta C_{p,\text{fit}}^\circ = 96{,}485\times298.15\times(-5.644\times10^{-6}) = \qty{-162}{J/(K.mol)}$.
:::

(The table has 222.34 mV at 25 °C, and the curve has 222.37. The curve listens to all thirteen dots and not only to one.)

A heat capacity from a voltmeter. The sign is negative, so the ions in water make the solution *easier* to warm than its parts were. The usual reason is the held water again: the ions change how much heat the water around them can take up.

## How sure is each of them? {#sec:ent-how-sure}

A computer prints ten digits for each number. Which of them can you trust? Do not ask the fit. Ask what happens to your result when you do something else that is just as reasonable.

::: figure fig:ent-points-far-apart {fig=p7-06-points-far-apart width=1}
The error of an entropy from two readings with 0.05 mV each. Falling line: the errors of reading. Rising line: the bend, if both readings lie to one side of 25 °C. If 25 °C is in the middle, the bend does no harm. Computed.
:::

**Two readings.** Take them ten degrees apart, and the error of reading gives 0.7 J/(K mol). Take them farther apart, and this error falls. But now the bend is in your way: the slope belongs to the *middle* of your two temperatures. From 20 and 30 °C you get −63.0, from 10 and 40 °C −62.2 and from 0 and 50 °C −61.9. These pairs have 25 °C in their middle. From 0 and 60 °C you get −64.4, and that is the entropy at 30 °C.

So put your two baths on both sides of the temperature that you want, and as far apart as the cell allows.

**All thirteen.** Change something and look:

| What we changed | $\Delta G^\circ$, kJ/mol | $\Delta S^\circ$, J/(K mol) | $\Delta H^\circ$, kJ/mol | $\Delta C_p^\circ$, J/(K mol) |
| --- | --- | --- | --- | --- |
| nothing | −21.46 | −62.0 | −39.9 | −162 |
| a curve of third degree | −21.46 | −62.5 | −40.1 | −170 |
| without 0, 5 and 10 °C | −21.45 | −62.5 | −40.1 | −151 |
| without 50, 55 and 60 °C | −21.46 | −62.1 | −40.0 | −172 |

The height hardly moves. The slope moves by half a unit, and the sum by 0.2 kJ/mol. The bend moves by ten units and more. Each derivative costs you digits.

::: figure fig:ent-how-sure {fig=p7-06-how-sure width=1}
The four quantities at 25 °C with an honest uncertainty, and the same uncertainty in percent. One table of voltages gives the Gibbs energy to a tenth of a percent and the heat capacity to a tenth.
:::

**What the test cannot see.** All readings can be wrong together. Say that the acid was a little too thin, and each voltage is 0.2 mV too high. Then $\Delta G$ and $\Delta H$ move by 0.02 kJ/mol, and the slope and the bend do not move at all. An error that is the same at each temperature does not hurt an entropy.

## Against the tables {#sec:ent-against-the-tables}

The tables of the National Bureau of Standards have the same four quantities [@wagman1968; @wagman1969]. Look at both rows, and at our uncertainty.

| At 25 °C | $\Delta G^\circ$, kJ/mol | $\Delta S^\circ$, J/(K mol) | $\Delta H^\circ$, kJ/mol | $\Delta C_p^\circ$, J/(K mol) |
| --- | --- | --- | --- | --- |
| from the voltages | −21.46 ± 0.02 | −62.0 ± 0.5 | −39.9 ± 0.2 | −162 ± 15 |
| from the tables | −21.46 | −62.5 | −40.1 | −176 |

::: figure fig:ent-against-the-tables {fig=p7-06-against-the-tables width=1}
The distance between our values and the tables, measured in our own uncertainty. All four lie inside the band of one uncertainty, and the entropy lies at its edge. Calculated from [@bates1954; @wagman1968; @wagman1969].
:::

All four agree within our uncertainty. That is good, but do not say "proved". Such tables weigh many kinds of measurements, and voltages of cells can be among them. We did not trace which ones went in. And the uncertainty is ours, from the small game above.

Still, think of what stands in the second column. One row comes from volts. The other one comes from tables of entropies, and there heat capacities near absolute zero play a large part (@def:low-standard-entropy). A wire and a refrigerator say the same.

::: figure fig:ent-check-how-sure {fig=p7-06-check-how-sure width=1}
For question 2. One of the thirteen voltages is read wrong by 1 mV, and all is fitted again. The bars show how much the size of each quantity grows or shrinks, in percent.
:::

::: check chk:one-cell-many-temperatures
1. The straight line gives −64.7 J/(K mol). At which temperature is this the right entropy? Why this one?
2. Which of the three cases in @fig:ent-check-how-sure is the wrong reading at 0 °C, which one at 30 °C and which one at 60 °C? How do you see it?
3. The error of $\Delta S^\circ$ is 0.5 J/(K mol). What does this error do to $\Delta H^\circ$?
4. The thermometer shows 1 K too much at each temperature. By how much do $\Delta S^\circ$ and $\Delta C_p^\circ$ move?
:::
