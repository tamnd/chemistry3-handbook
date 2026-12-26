---
title: Why fifty-nine?
---

"Fifty-nine millivolts for each unit of pH", says the paper in the box of a pH meter. "Sixty millivolts for each factor of ten, and never less", says the engineer who tests a transistor [@wikipediasubthreshold2026]. The two have never met, and one of them has no water anywhere. Who gave them the same number?

## Heat, counted in volts {#sec:nst-heat-in-volts}

Look at the factor in the law. There is no silver in it, no water and no concentration:
$$ \frac{RT}{F} = \frac{\qty{8.314}{J/(K mol)} \times \qty{298.15}{K}}{\qty{96485}{C/mol}} = \qty{25.69}{mV}. $$
Divide $R$ and $F$ by the number of Avogadro, and it is $k_\mathrm{B}T/e$: the usual size of the energy of heat for one particle, divided by the charge of an electron. It is the voltage that can push a single charge as strongly as heat does. We met it in the ion cloud, in @eq:com-chance, and in the double layer (@law:lay-flat-cloud).

::: figure fig:nst-heat-against-volts {fig=p7-05-heat-against-volts width=1}
How many single charges climb a step in the potential by their heat. At 25.7 mV it is one of 2.7. At 59.2 mV it is one of ten. Computed for 25 °C.
:::

People count in tens and not in powers of e. So multiply with $\ln10 = 2.303$, and there it is: $25.69 \times 2.303 = \qty{59.16}{mV}$. A step of 59 mV is the one that a tenth of the crowd can climb. In the water this is a tenth of the ions, and in a transistor a tenth of the electrons. The number does not come from chemistry. It comes from heat and from the size of one charge.

So it has to grow with the temperature, in a straight line through absolute zero. Is that so?

## The factor out of a table {#sec:nst-factor-measured}

The table of 1954 can tell us. It has the cell at 0.001 and at 0.01 mol/kg, a factor of ten apart. The acid stands at both electrodes. As @sec:nst-two-borders shows, each of them adds one time the factor. So half of the difference of the two rows should be the factor of ten. At 25 °C this gives
$$ \tfrac12\,(\qty{579.09}{} - \qty{464.12}{}) = \qty{57.49}{mV}. $$
It is too small by 1.7 mV. You know why: the ions in the thicker acid have a denser cloud, so they do not count for ten. The law with a size (@law:com-with-size) says that they count for 9.37. The logarithm of this is smaller than one by the factor 0.9715, and $57.49/0.9715 = \qty{59.17}{mV}$.

| $t$, °C | half of the difference, mV | with the cloud, mV | $\frac{RT}{F}\ln10$, mV |
| --- | --- | --- | --- |
| 0 | 52.72 | 54.20 | 54.20 |
| 10 | 54.64 | 56.20 | 56.18 |
| 25 | 57.49 | 59.17 | 59.16 |
| 40 | 60.35 | 62.17 | 62.14 |
| 60 | 64.16 | 66.16 | 66.10 |
| 90 | 69.75 | 72.08 | 72.06 |

::: figure fig:nst-factor-with-temperature {fig=p7-05-factor-with-temperature width=1}
The factor of ten against the temperature. Open circles: half of the difference between two rows of the table. Full dots: the same after the cloud is taken out. The line is $\frac{RT}{F}\ln10$, with nothing fitted. Data from [@bates1954].
:::

The dots do not leave the line by more than 0.06 mV, over 90 degrees. Do not be too impressed. The authors smoothed their table, and they did it with this same law and a cloud of the same kind. So the dots show that table and law fit together. They are not eleven free witnesses. The authors measured 34 cells a second time, and the mean difference from the first time was 0.18 mV [@bates1954].

The size of 0.50 nm matters little here. With 0.40 or 0.60 nm the values at 25 °C are 59.24 and 59.11 mV.

## One charge or two {#sec:nst-one-or-two}

For copper ions the factor is only half as large, 29.6 mV. Why less for the ion that has *more* charge? Because the volts have to make up for the same 5.7 kJ/mol. An ion with two charges feels each volt twice, so half the volts are enough.

::: figure fig:nst-one-or-two {fig=p7-05-one-or-two width=1}
Two metals in their ions, against the logarithm of the activity. For silver a factor of ten is worth 59.2 mV, and for copper 29.6 mV. Computed from the law, with 0.799 V and 0.340 V.
:::

This has a use. If you do not know how many electrons a reaction moves, dilute one partner by ten and look at the meter. A step near 59 mV says one, and a step near 30 says two. No balance is needed, and nobody has to know the substance. It works only with a pair that is quick both ways.

And it has a price. By @sec:elc-one-millivolt an error of 1 mV is 4 percent of the activity for one electron, and 8 percent for two. A voltmeter is a coarse balance with a huge range. It cannot tell 1.00 from 1.01, but it can tell $10^{-3}$ from $10^{-16}$ without changing its scale.

## Where it comes back {#sec:nst-where-it-comes-back}

::: figure fig:nst-where-it-comes-back {fig=p7-05-where-it-comes-back width=1}
One number and six places. The boxes say what the factor of ten is about in each case. The numbers are for 25 °C, but the nerve is at 37 °C.
:::

Take @fig:nst-where-it-comes-back as a list of old friends and of some to come. When you see 59, 30 or 118 mV in this volume, ask two questions: a factor of ten *of what*, and for *how many charges*? In Chapter 7 a current grows by ten for about 118 mV, twice 59. That is not one charge cut in half. Only a part of the volts helps there, and the number says how large the part is.

::: check chk:why-fifty-nine
1. At which temperature is the factor for one electron exactly 60 mV?
2. A cell with an unknown couple rises by 19.7 mV when one partner gets ten times more. How many electrons does the couple move?
3. In @fig:nst-factor-with-temperature the open circles are farther below the line in hot water than in cold water. What gets stronger there?
4. A friend writes: "The factor is $\qty{0.0592}{V}/z$." What is missing?
:::
