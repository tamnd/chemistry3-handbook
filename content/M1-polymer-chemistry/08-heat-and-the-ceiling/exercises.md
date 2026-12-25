---
title: Problems
---

One star is a first step. Two stars need two ideas, or a table. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Monomers without a name are made up, and so are their numbers. All of this happens on paper.

## First steps

::: exercise exr:cei-two-concentrations {level=1 kind=computation}
A monomer M gives off 55 kJ/mol when it grows, and its entropy of growth from the pure liquid is −115 J/(mol K). The pure liquid has 9.0 mol/L. Where is the ceiling of the pure liquid? Where is it at 0.50 mol/L?
:::

::: exercise exr:cei-order-three {level=1 kind=context}
@fig:cei-problem-order has three monomers. Order them from the highest ceiling to the lowest, and give one reason. You have no table for them, only @rule:cei-crowd.
:::

::: figure fig:cei-problem-order {fig=m1-08-problem-order-three width=1}
For @exr:cei-order-three. Three monomers with the same double bond and different groups.
:::

::: exercise exr:cei-sign-of-a-floor {level=1 kind=derivation}
A ring opens and joins to a chain. This costs heat, $\Delta H > 0$, and gives freedom, $\Delta S > 0$. Write $\Delta G$ and find the temperature at which it is zero. On which side of this temperature do chains grow? Test your formula with the two numbers of sulfur, 16.0 kJ/mol and 37.0 J/(mol K).
:::

::: exercise exr:cei-left-in-a-cup {level=1 kind=estimation}
A cup of polystyrene weighs 5 g. Suppose that every chain in it had a living end, and that it stood at 100 °C until all was in balance. How much free styrene would be in it? Why is the real cup not in this balance?
:::

## Two ideas at once

::: exercise exr:cei-line-of-five {level=2 kind=data}
Somebody has kept living chains of a new monomer at five temperatures and measured the monomer that is left. The numbers are made up:

| Temperature, °C | 40 | 60 | 80 | 100 | 120 |
| ------------ | ----- | ----- | ----- | ----- | ----- |
| $[\mathrm{M}]_\mathrm{eq}$, mol/L | 0.063 | 0.19 | 0.51 | 1.22 | 2.67 |

@fig:cei-problem-line has them as points. Find the heat and the entropy of growth, for 1 mol/L. The pure liquid has 9.0 mol/L. What is the ceiling of the pure liquid? How far do you trust a number so far outside the points?
:::

::: figure fig:cei-problem-line {fig=m1-08-problem-line-of-a-new-monomer width=1}
For @exr:cei-line-of-five. The logarithm of the free monomer in mol/L against 1000 divided by the temperature in kelvin. Invented data.
:::

::: exercise exr:cei-three-tubes {level=2 kind=context views=true}
A closed tube holds living chains and their monomer, with nothing else. For growth from the pure liquid take $-36.8$ kJ/mol and $-107$ J/(mol K). @fig:cei-problem-tubes shows 20 units at 25 °C. Fill in the two other tubes on paper. Then change the view: draw the lines of $\Delta H$ and $T\Delta S$ for this monomer, and mark the three temperatures. What happens when the third tube cools down to 25 °C again?
:::

::: figure fig:cei-problem-tubes {fig=m1-08-problem-bottle-above-the-ceiling width=1}
For @exr:cei-three-tubes. Twenty units of one monomer. The first tube is drawn, and the two others are for you.
:::

::: exercise exr:cei-plastics-from-air {level=2 kind=estimation}
Nitrogen and carbon dioxide have multiple bonds too. Could they grow into chains like ethene does? Estimate the heat from mean bond energies in kcal/mol [@bondenergies2026]: $\ce{N#N}$ 226, $\ce{N=N}$ 109, $\ce{N-N}$ 38.4; in $\ce{CO2}$ each $\ce{C=O}$ 192, in a chain $\ce{C=O}$ 179 and $\ce{C-O}$ 85.5; $\ce{C#C}$ 200, $\ce{C=C}$ 146, $\ce{C-C}$ 83. Do it for $\ce{N2}$, $\ce{CO2}$ and ethyne. Which of the three can have a ceiling?
:::

::: exercise exr:cei-pump {level=2 kind=derivation}
A plant pumps the monomer away, so that only the part $x$ of the pure concentration is left. Show that $1/T_\mathrm{c}$ is a straight line in $\ln x$. By how much does $1/T_\mathrm{c}$ grow for each factor of ten, for $\Delta H = \qty{-70}{kJ/mol}$? Is there a value of $x$ at which the chains fall apart at 25 °C? Why does a cup in a vacuum not do this?
:::

::: exercise exr:cei-thin-solutions {level=2 kind=computation}
Take methyl methacrylate (−54.4 kJ/mol, −119.9 J/(mol K)) and α-methylstyrene (−36.8 and −107.0). What are the ceilings when the monomer has a tenth and a hundredth of its pure concentration? Living chains of each stand at 80 °C in a solution with a hundredth. What happens to them?
:::

::: exercise exr:cei-judge-three-drawings {level=2 kind=context}
Five chains of 8 units have been above their ceiling for a while. @fig:cei-problem-judge has three drawings of what came of them. One belongs to chains with a long zip length, one to chains with a short zip length, and one to chains that tear. Which is which? Count the units in each drawing, and find the number average of the units in one chain. Which drawing would nobody notice who measures only this average?
:::

::: figure fig:cei-problem-judge {fig=m1-08-problem-judge-three-drawings width=1}
For @exr:cei-judge-three-drawings. Each drawing began with five chains of 8 units. Open balls are free monomer.
:::

## A long evening

::: exercise exr:cei-two-rates {level=3 kind=derivation}
Give both rate constants the form of Arrhenius, $k_\mathrm{p} = A_\mathrm{p}\,\mathrm{e}^{-E_\mathrm{p}/\const{R}T}$ and $k_\mathrm{dp} = A_\mathrm{dp}\,\mathrm{e}^{-E_\mathrm{dp}/\const{R}T}$. Derive the ceiling temperature from @eq:cei-balance. Compare it with @eq:cei-ceiling and say what $\Delta H$ and $\Delta S$ are in terms of the four constants. Then put in numbers that are made up: $E_\mathrm{p} = 30$ and $E_\mathrm{dp} = 100$ kJ/mol, $A_\mathrm{p} = 1.0 \times 10^7$ L/(mol s), $A_\mathrm{dp} = 2.4 \times 10^{13}$ 1/s, and 1 mol/L of monomer. How often does an end lose a unit at the ceiling, and how often at 25 °C?
:::

::: exercise exr:cei-error-of-a-ceiling {level=3 kind=computation}
The heat of growth of a monomer is $-70 \pm 2$ kJ/mol, and its entropy is $-104 \pm 4$ J/(mol K). How far can its ceiling be from 400 °C? Which of the two errors does more harm? Then somebody measures the free monomer at 150 °C and finds 0.0062 mol/L, with $c_\mathrm{pure}$ = 8.7 mol/L. How does this one number help?
:::

::: exercise exr:cei-price-of-the-way-back {level=3 kind=estimation}
How much heat must a plant put into 1 kg of polystyrene at the least, if it is warmed from 25 to 327 °C and all of it then becomes styrene? One mole of units weighs 104.15 g, takes up 61.7 kJ on this way and 69.9 kJ for the growth in reverse. The heat of boiling is left out. Which part of the bill could the plant get back, and which part comes back only when the styrene grows again? Is there a way around the larger part?
:::

::: exercise exr:cei-held-at-the-ceiling {level=3 kind=estimation}
Take 2000 living chains of 100 units each and hold them exactly at their ceiling. A chain takes a unit or loses one, and both are equally likely. After 2500 such steps for each chain, what is the mean length? How far have the lengths spread? How many chains have gone altogether? Estimate first, then compare with @fig:cei-problem-held. What does this say about the words "at the ceiling nothing happens"?
:::

::: figure fig:cei-problem-held {fig=m1-08-problem-held-at-the-ceiling width=1}
For @exr:cei-held-at-the-ceiling. The lengths of 2000 chains before and after 2500 steps each. Simulated with a random number for each step; a chain that has no unit left does not start again.
:::

::: exercise exr:cei-plastic-that-goes-home {level=3 kind=context views=true}
A firm wants a lens for a car. It must stay a lens for ten years, and behind a window it can get as hot as 80 °C. After its life it should go back to its monomer in a plant, with as little heat as possible. There are three monomers with ceilings of −10, 66 and 198 °C for the pure liquids. Choose one, and say what the ends of the chains must be like. What must the plant do that the sun may never do? Draw your answer in two views: as a chain with its two ends in the car and in the plant, and as a point for each of the two on a sheet with the temperature on one axis and "closed end" and "living end" on the other.
:::
