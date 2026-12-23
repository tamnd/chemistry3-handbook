---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture. Three stars can take an evening, and for these two problems there is a hint in the solutions. Do the reaction in millimoles first, and guess before you compute: on which side of the $\mathrm{p}K_\mathrm{a}$ must the pH lie? Use 25 °C and the numbers of @fig:buf-pick-a-partner unless a problem says something else. All of these are sums on paper.

## First steps

::: exercise exr:buf-ratio-by-heart {level=1 kind=computation}
No calculator here. You need only $\log_{10} 2 = 0.30$ and $\log_{10} 3 = 0.48$. Give the pH of an ethanoate buffer with these ratios of base to acid: 1 to 1, 3 to 1, 1 to 10, 1 to 2, and 6 to 1. Then go the other way. A buffer of the same pair has pH 5.46. What is its ratio?
:::

::: exercise exr:buf-five-mixtures {level=1 kind=computation}
Which of these five are buffers? The amounts are in millimoles, in 100 mL of water. Give the pH of those that are.

1. 10 of $\ce{NH3}$ and 10 of $\ce{HCl}$
2. 10 of $\ce{NaH2PO4}$ and 4 of $\ce{NaOH}$
3. 5 of $\ce{HCl}$ and 10 of $\ce{NaCl}$
4. 8 of $\ce{CH3COONa}$ and 8 of $\ce{CH3COOH}$
5. 4 of $\ce{CH3COONa}$ and 9 of $\ce{HCl}$
:::

::: exercise exr:buf-draw-base {level=1 kind=estimation views=true}
Draw a box with 8 molecules $\ce{HA}$ and 4 ions $\ce{A-}$. Leave out the water and the sodium ions. Now 3 hydroxide ions come in. Draw the box again. Then start from the first box once more, and let 10 hydroxide ions come. What do you draw now? For the first two boxes, say how far the pH is from the $\mathrm{p}K_\mathrm{a}$.
:::

::: exercise exr:buf-rank {level=1 kind=computation}
Three ethanoate buffers stand side by side. A has \qty{4}{mmol} of acid and \qty{6}{mmol} of base in 100 mL. B has \qty{10}{mmol} of each in 100 mL. C has \qty{10}{mmol} of each in 400 mL. Rank them three times: by pH, by the millimoles of strong acid that the whole beaker takes before it breaks, and by the capacity $\beta$. Do you get the same order?
:::

::: exercise exr:buf-mistake-volume {level=1 kind=computation}
A friend has 100 mL of a buffer with \qty{0.10}{mol/L} ethanoic acid and \qty{0.10}{mol/L} ethanoate. To it go 50 mL of hydrochloric acid with \qty{0.050}{mol/L}. He writes
$$ \mathrm{pH} = \qty{4.76}{} + \log_{10}\frac{\qty{0.10}{} - \qty{0.050}{}}{\qty{0.10}{} + \qty{0.050}{}} = \qty{4.28}{}. $$
Where is the slip? What is the right pH?
:::

::: exercise exr:buf-naoh-phosphate {level=1 kind=computation}
A litre of water holds \qty{0.100}{mol} of $\ce{NaH2PO4}$. How many grams of sodium hydroxide, with \qty{40.00}{g/mol}, bring it to pH 7.40 on paper? A pH meter in the real solution will not show 7.40. On which side will it be, and why?
:::

## Two ideas at once

::: exercise exr:buf-soda-vinegar {level=2 kind=context}
Vinegar has \qty{0.83}{mol/L} of ethanoic acid, and baking soda is $\ce{NaHCO3}$ with \qty{84.01}{g/mol}. How many grams of baking soda turn 100 mL of vinegar into a buffer with pH 5.00, if all the carbon dioxide leaves? How many litres of gas is that, with \qty{24.8}{L/mol} at 25 °C and 1 bar? The sum also tells you why such a mixture must never be made in a closed bottle. How?
:::

::: exercise exr:buf-match {level=2 kind=data views=true}
@fig:buf-problem-match has three titration curves, and three boxes that show what is left when half of the acid is gone. Which box belongs to which curve? One of the three acids cannot be titrated well with a dye. Which one, and how do you see it?
:::

::: figure fig:buf-problem-match {fig=p2-09-problem-match width=1}
For @exr:buf-match. (a) Three acids, each 25 mL with 0.10 mol/L, and sodium hydroxide of the same strength. Computed. (b) Six of twelve acid particles are left in each box. Water and sodium ions are left out, and chloride is drawn in Y only.
:::

::: exercise exr:buf-powder {level=2 kind=data}
A laboratory has a white powder without a label. It is an acid. Somebody dissolves \qty{0.122}{g} of it in 50.0 mL of water and titrates it with sodium hydroxide of \qty{0.100}{mol/L}. @fig:buf-problem-powder has the curve. Find the molar mass and the $\mathrm{p}K_\mathrm{a}$, and choose from the table. What did you have to assume?

| Acid | $M$ (g/mol) | $\mathrm{p}K_\mathrm{a}$ |
| ------------------ | ------ | ------ |
| methanoic acid | 46.03 | 3.74 |
| ethanoic acid | 60.05 | 4.76 |
| lactic acid | 90.08 | 3.83 |
| benzoic acid | 122.12 | 4.20 |
:::

::: figure fig:buf-problem-powder {fig=p2-09-problem-powder width=1}
For @exr:buf-powder. The curve of the unknown acid. It is computed, not measured.
:::

::: exercise exr:buf-dye {level=2 kind=computation}
A dye changes its colour around pH 5.2. Treat it as a weak acid with $\mathrm{p}K_\mathrm{a}$ 5.2. Which part of it has the colour of the base form at pH 4.2, and which part at pH 6.2? Now somebody titrates 25.0 mL of ethanoic acid with \qty{0.100}{mol/L}, uses this dye, and stops at pH 6.2. The base has \qty{0.100}{mol/L} too. How many percent of the acid are missed? How many would be missed by a dye that ends at pH 8.2?
:::

::: exercise exr:buf-warm {level=2 kind=data}
Two buffers hold equal parts of acid and base. One is made of ethanoic acid, with $\mathrm{p}K_\mathrm{a}$ 4.76 at 25 °C and 4.79 at 50 °C [@iupac2026]. The other is made of the ammonium ion, with 9.245 and 8.539 [@bates1949]. Both are warmed from 25 to 50 °C. What does each pH do? Does the ammonia buffer hold more $\ce{H3O+}$ when it is hot, or less, and by which factor? You may choose one of them for an experiment that gets warm. Which question must you still ask first?
:::

::: exercise exr:buf-blood-to-seven {level=2 kind=estimation}
How much strong acid would take a person from pH 7.4 to pH 7.0, if nothing but the hydrogencarbonate buffer took it in? Take 5 L of blood with \qty{24}{mmol/L} of $\ce{HCO3-}$ and \qty{1.23}{mmol/L} of dissolved $\ce{CO2}$, and $\mathrm{p}K_\mathrm{a}$ 6.10. First let the lungs hold the $\ce{CO2}$ steady. Then think of the same blood in a closed bottle. Compare the larger number with the 70 to \qty{100}{mmol} of acid that food leaves in the body each day (@sec:buf-open).
:::

::: exercise exr:buf-lakes {level=2 kind=data}
Rain with pH 4.3 falls on two lakes. One lies on limestone, and its water holds \qty{2.0}{mmol/L} of $\ce{HCO3-}$. The other lies on granite and holds \qty{0.040}{mmol/L}. In both the air keeps the dissolved $\ce{CO2}$ at \qty{0.0145}{mmol/L}, and $\mathrm{p}K_\mathrm{a}$ is 6.37.

1. What is the pH of each lake before the rain?
2. How many litres of this rain use up the $\ce{HCO3-}$ of one litre of lake?
3. @fig:buf-problem-lakes shows what strong acid does to the two. At which point does the granite lake give up, and why there?
4. Somebody measures pH 6.5 in one lake of this kind and says that it is healthy. Which second number would you ask for?
:::

::: figure fig:buf-problem-lakes {fig=p2-09-problem-lakes width=1}
For @exr:buf-lakes. The pH of the two lakes against the strong acid that came into each litre. Computed with a fixed concentration of dissolved $\ce{CO2}$ and with no other buffer in the water, so it is a model and not a measurement.
:::

## An evening each

::: exercise exr:buf-one-step {level=3 kind=derivation}
A buffer starts with equal parts of both partners, $\frac{1}{2}c$ of each. Strong acid comes in and turns the fraction $x$ of the base into acid.

1. Show that the pH changes by $\Delta\mathrm{pH} = \log_{10}\dfrac{1-x}{1+x}$. Neither the $\mathrm{p}K_\mathrm{a}$ nor $c$ is in it. Why not?
2. At which $x$ has the pH fallen by one step? By two?
3. For small $x$ the curve is a straight line. Find it, and get $\beta = \frac{\ln 10}{4}c$ from it without the derivation of @sec:how-much.
4. Up to which $x$ is the straight line right to 1 percent?
:::

::: exercise exr:buf-wide {level=3 kind=computation}
One acid holds the pH in a band of about two steps. A laboratory needs one bottle that resists everywhere from pH 3 to pH 9. The bottle holds \qty{0.010}{mol/L} each of citric acid (2.96, 4.38, 5.68), phosphoric acid (2.15, 7.21, 12.34) and the ammonium ion (9.25).

1. Mark the $\mathrm{p}K_\mathrm{a}$ values on a line from 2 to 13. Where is the widest gap between 3 and 9? Guess the weakest point of the bottle.
2. Compute $\beta$ at that point. The two neighbours give nearly all of it.
3. How much sodium hydroxide takes one litre from pH 3 to pH 9? What is the mean of $\beta$ on the way?
:::
