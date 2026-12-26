---
title: How warm water thins
---

Many things in chemistry go with $\mathrm e^{-E/RT}$. If the ease of flowing, $1/\eta$, did it too, the logarithm of the viscosity would be a straight line against $1/T$ that goes up to the right. The idea behind it is the cage of @sec:vsc-warm. A molecule needs an energy $E$ to slip out between its neighbours, and warmth helps it. Is it true for water?

::: lab lab:vsc-oil-and-water (A line that is nearly straight) {kind=data data=T2/water-viscosity}

**The numbers.** This is the viscosity of liquid water from an equation that was fitted to many measurements. It is good to 1 % [@iapws2011]. The file of the lab has a row for every 5 °C.

| $t$ in °C | 0 | 20 | 40 | 60 | 80 | 100 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $1000/T$ in 1/K | 3.661 | 3.411 | 3.193 | 3.002 | 2.832 | 2.680 |
| $\eta$ in mPa s | 1.792 | 1.002 | 0.653 | 0.466 | 0.354 | 0.282 |
| $\ln(\eta/\text{mPa s})$ | 0.583 | 0.002 | −0.427 | −0.764 | −1.038 | −1.267 |

1. Plot $\ln\eta$ against $1000/T$. Does it look straight? Say so before you go on.
2. Lay a line through the first and the last point. Compute its slope, and from this the energy $E = R\times\text{slope}$ in kJ/mol, with $R = 8.314$ J/(mol K).
3. Now draw what is *left over*: the point minus the line, for each column. Take a scale on which a step of 0.05 is 1 cm.
4. Do the left-over points jump up and down, as errors of a measurement do? Or do they have a form?
5. Compute $E$ from only the first two columns, and then from only the last two.
6. Suppose somebody had measured only at 0 and 20 °C. What would the straight line foretell for 100 °C? How wrong is it?
7. The syrup with 60 % sugar has 237, 58.9 and 21.2 mPa s at 0, 20 and 40 °C [@nbs440]. Compute its $E$ between 0 and 20 °C and between 20 and 40 °C.

:::

## What the numbers say {#sec:vsc-warm-answer}

Cover this part until you have your own drawing.

By eye the plot is nearly straight. The slope of the line through its ends is 1886 K, and this gives 15.7 kJ/mol. But the rest is not zero. It is 0, −0.11, −0.13, −0.10, −0.06 and 0. This is a smooth sag and no jumping. In the middle the line misses by 13 %, thirteen times the error of the numbers. So the line is *wrong* for water, and the plot of the logarithm had hidden it. A curve can look straight, because the eye does not see one part in ten. *Draw what is left over.* This is the most useful habit that you can take from this page.

The energy is 19.4 kJ/mol between 0 and 20 °C and 12.5 kJ/mol between 80 and 100 °C. In cold water a molecule is held by more bonds, and they break up as it gets warm. So "the energy of the cage" changes with the temperature. From 0 and 20 °C the line foretells 0.18 mPa s for 100 °C. The truth is 0.28. A line through two near points should not be trusted far away.

For the syrup you get 46 and 39 kJ/mol. It is more than twice as much as for water, and it falls in the same way. This is why the line of the syrup in @fig:vsc-cold-and-warm-syrup was so much steeper.
