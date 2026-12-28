---
title: Enough or Too Much
---

## One number for a water and a stone {#sec:gwt-one-number}

Is a water full? That is no complete question. It can be full of calcite and still hungry for gypsum. You always need a pair, a water *and* a mineral.

For such a pair you know what to do from Volume P2. Multiply the activities of the ions that the mineral gives, each as often as it stands in the equation. That is $Q$, the ion product. Compare it with the constant $K_\mathrm{sp}$. In a hill the two can differ by a factor of a thousand, in either direction. So people who work with springs write the ratio as a logarithm.

::: definition def:gwt-saturation-index (Saturation index) {concept=saturation-index lean="none: a definition, with nothing to prove"}
The **saturation index** of a water for a mineral is the logarithm of its ion product divided by the solubility product: $\mathrm{SI} = \log\,(Q/K_\mathrm{sp})$. It is zero when the water is full, below zero when the water can still dissolve the mineral, and above zero when the water holds more than it can keep.
:::

For calcite, $\ce{CaCO3 <=> Ca^2+ + CO3^2-}$, this is
$$ \mathrm{SI} = \log \frac{a_{\ce{Ca^2+}}\, a_{\ce{CO3^2-}}}{K_\mathrm{sp}} . $$ {#eq:gwt-si}

One step on this scale is a factor of ten in the product. An index of −0.3 means half of what a full water has, and +0.3 means twice as much.

There is a small trap. No laboratory writes the carbonate ion on the sheet. At the pH of a spring there is too little of it. You get it from the hydrogencarbonate and the pH, with $K_2 = 10^{-10.33}$. For a thin water at 25 °C, with concentrations in mol/L in the place of activities, @eq:gwt-si then becomes
$$ \mathrm{SI} = \log\,([\ce{Ca^2+}][\ce{HCO3-}]) + \mathrm{pH} - \qty{10.33}{} + \qty{8.48}{} . $$ {#eq:gwt-si-short}
Look at the pH in it. It stands there by itself, with the factor 1. One unit of pH moves the index by one whole step. Remember that for @sec:gwt-weak-inputs.

## Three signs {#sec:gwt-three-signs}

::: example ex:gwt-three-signs (One sheet, three values of the pH)
A water has 80 mg of calcium and 244 mg of hydrogencarbonate in each litre. What is its index for calcite at pH 6.5, at 6.95 and at 7.5?

*Moles.* $80/40.08 = \qty{2.00}{mmol/L}$ of $\ce{Ca^2+}$ and $244/61.02 = \qty{4.00}{mmol/L}$ of $\ce{HCO3-}$.

*Their product.* $2.00 \times 10^{-3} \times 4.00 \times 10^{-3} = 8.0 \times 10^{-6}$, with the logarithm −5.10.

*The index.* @eq:gwt-si-short gives $-5.10 + \mathrm{pH} - 1.85$, which is $\mathrm{pH} - 6.95$.

| pH | carbonate, mol/L | $Q$ | index | the water |
|:--|--:|--:|--:|:--|
| 6.50 | $5.9 \times 10^{-7}$ | $1.2 \times 10^{-9}$ | −0.45 | can dissolve calcite |
| 6.95 | $1.7 \times 10^{-6}$ | $3.3 \times 10^{-9}$ | 0.00 | is full |
| 7.50 | $5.9 \times 10^{-6}$ | $1.2 \times 10^{-8}$ | +0.55 | holds too much |

Table: The same calcium and the same hydrogencarbonate, three times.

*What it means.* Nothing was added and nothing was taken away between the lines but hydrogen ions. The calcium is the same three times. "How much calcium?" does not tell you whether stone will fall.
:::

::: figure fig:gwt-three-signs {fig=e4-11-three-signs width=1}
The index as a scale. On the left the water of the example can dissolve calcite, in the middle it is full, and on the right it holds too much.
:::

::: figure fig:gwt-index-ph {fig=e4-11-index-against-ph width=1 interactive=index-against-ph}
The index of the same water from pH 6.5 to 8.5. The line has the slope 1. It crosses zero at pH 6.95. At pH 8.18 it stands at +1.23.
:::

What does +1.23 look like? You would see clear water. It holds 17 times the ion product of a full one, and the glass does not show it.

## What zero does not promise {#sec:gwt-zero}

The index tells which way a reaction *can* go. It does not tell that the reaction goes.

Take a pool in Carlsbad Caverns in New Mexico, where calcite falls out of the water. The same water has an index of +1.58 for dolomite, $\ce{CaMg(CO3)2}$. It is about forty times too full of it. Still dolomite does not fall easily in such a place [@hem1985]. Its crystal must sort calcium and magnesium into separate layers, and at the temperature of a cave it hardly ever manages this. Quartz is as slow, and a water can stay too full of silica for ages.

Calcite is one of the quick ones. But it too likes a start. A surface that already has calcite on it helps much [@hem1985].

::: figure fig:gwt-zero {fig=e4-11-zero-is-no-promise width=1}
Four ways in which a water with a good index can fool you.
:::

And on the other side of zero? A grain of calcite that has a coat of rust or clay does not feel that the water outside is hungry. So the index has two safe uses. When it lies well *below* zero, this mineral cannot be growing here now. When it lies well *above* zero, the mineral cannot be dissolving. Between about −0.3 and +0.3 we say "near full" and nothing more. The next section shows why.

::: check chk:gwt-will-it-fall
@fig:gwt-check-fall gives the logarithm of the ion product of gypsum, $\ce{CaSO4 * 2H2O}$, for three waters. The logarithm of the solubility product is −4.58 [@ball1991].

1. Compute the three indices.
2. Which of the waters can dissolve a piece of gypsum?
3. In which one can gypsum fall out? Must it?
:::

::: figure fig:gwt-check-fall {fig=e4-11-check-will-it-fall width=1}
For the check above. The sea water is the example of the program manual [@parkhurst2013]. The spring is computed in the next section. The bay is invented.
:::
