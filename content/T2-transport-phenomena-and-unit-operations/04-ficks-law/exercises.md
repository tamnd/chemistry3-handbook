---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. If nothing else is said, the air has 20 °C, vapour in air has $D = 2.4\times10^{-5}$ m²/s, full air holds 0.96 mol/m³ of vapour, and the room has half of it. The text says which numbers are invented.

## First steps

::: exercise exr:mfx-sheet {level=1 kind=computation}
A bag is made of the plastic of @sec:mfx-plastic-wrap, but its sheet has 0.02 mm. The inside is wet, the outside is dry.

- *(a)* Compute the flux of the water.
- *(b)* The bag has a surface of 0.05 m². How many milligrams of water go through in a day?
- *(c)* By which factor does the flux change if the sheet is twice as thick, and the room is not dry but has a humidity of 50 percent?
:::

::: exercise exr:mfx-prediction-in-numbers {level=1 kind=data}
Read @fig:mfx-loss-against-depth. The opening of the glass has 35 cm².

- *(a)* What does a glass lose in a day at a depth of 2 cm, for each of the three moistures?
- *(b)* At which depth does it lose 1 g in a day, if the room has 50 percent?
- *(c)* A jar has an opening of 70 cm², and the water stands 4 cm below the rim. Get its loss at 50 percent from the figure, without the formula.
:::

::: exercise exr:mfx-life-of-three-drops {level=1 kind=computation}
At 20 °C and 50 percent the rate of the square is $b = 1.66\times10^{-9}$ m²/s for a drop that stays at 20 °C.

- *(a)* How long does a drop of 3 mm live?
- *(b)* How long does a drop of 1 mm live in air with no moisture, and how long at 90 percent?
- *(c)* How wide is the drop of (a) after half of its life?
- *(d)* Real drops get cold. What happens to the three lives?
:::

::: exercise exr:mfx-draw-the-jump {level=1 kind=context views=true}
A gas goes from air into water, as in @fig:mfx-two-films. In the air it has 2.00 mol/m³, and in the mixed water it has none. The film of air has the resistance 100 s/m, and for the film of water $\delta_\mathrm{w}/D_\mathrm{w}$ = 10,000 s/m. The solubility ratio is $s$ = 0.5. The numbers are invented.

- *Symbols:* compute the flux, and then both concentrations at the boundary.
- *Curve:* draw the profile from the mixed air to the mixed water.
- *Particles:* draw a small box on each side of the boundary, both of the same size. Put 10 molecules of the gas into the box in the air. How many belong into the other box? What crosses the boundary in each direction?
:::

::: exercise exr:mfx-units-of-a-flux {level=1 kind=derivation}
- *(a)* Show that $cu$ and $D\,\mathrm{d}c/\mathrm{d}x$ have the same unit.
- *(b)* Which unit has $\delta/D$, and which has $b$ in the square law?
- *(c)* Somebody writes $J = D\,(c_1-c_2)\,\delta$. Show with the units that this is wrong. Then say what it would mean for a thick film.
:::

## Two ideas at once

::: exercise exr:mfx-puddle {level=2 kind=estimation}
A puddle in the shade is 2 mm deep. Does it dry in a day or in an hour?

- *(a)* Take a still film of 5 mm over it and let water and air have 20 °C. How long does it take?
- *(b)* How thin must the film be, so that the puddle is gone in an hour?
- *(c)* The sun comes out and the stone has 40 °C. Full air at 40 °C holds 2.84 mol/m³. What happens to the time of (a)?
- *(d)* Name two things that this estimate leaves out, and say in which direction each one works.
:::

::: exercise exr:mfx-lid-with-a-hole {level=2 kind=estimation}
A glass has an opening of 35 cm², and the water stands 5 cm below the rim. A lid of 1 mm lies on it. In the lid is one round hole with a width of 4 mm. For a tube with the area $A$ and the length $L$, call $L/(DA)$ its resistance *for the whole stream*. Round the two ends of a small hole the vapour spreads in shells, as around a drop. They act as if the hole were longer by 0.8 of its width. We give this rule without a derivation.

- *(a)* Compute the resistance of the air in the glass, and the one of the hole with its ends.
- *(b)* By which factor does the lid lower the loss? The open glass loses 1.26 g in a day.
- *(c)* Now the hole is 8 mm wide. Its area is four times as large. By which factor does the loss grow?
- *(d)* Look at @fig:mfx-leaf-pores. Why is it clever to have many small pores and not a few large ones with the same area?
:::

::: exercise exr:mfx-another-liquid {level=2 kind=data}
A liquid boils at 78 °C at normal pressure. The share of its vapour at the surface is 0.06 at 20 °C, 0.29 at 50 °C and 0.71 at 70 °C. These are our round numbers. The room has none of the vapour.

- *(a)* Compute the drift factor for the three temperatures.
- *(b)* Compare with the rule $1 + \tfrac12 y_1$. From which temperature on is it bad?
- *(c)* Somebody uses a tube like the one in @fig:mfx-history-stefan at 50 °C and forgets the drift. Is the value for $D$ too large or too small, and by how many percent?
:::

::: exercise exr:mfx-oxygen-into-a-pond {level=2 kind=computation}
Water of 25 °C under air holds 0.27 mol/m³ of oxygen when it is full. A pond has half of this. Its still film of water has 0.1 mm, and oxygen in water has $D = 2.1\times10^{-9}$ m²/s.

- *(a)* The film of air does not count here. Show this. Take 1 mm of air, $D_\mathrm{g} = 2\times10^{-5}$ m²/s and $s$ = 0.032.
- *(b)* How much oxygen goes into a square metre in a second, and in a day?
- *(c)* The pond is 1 m deep. How long would it take to fill it, if the flux stayed the same? Does it stay the same?
- *(d)* A small waterfall runs into the pond. Which number of the theorem does it change? What else does it change, that is not in the theorem?
:::

::: exercise exr:mfx-wet-skin {level=2 kind=estimation}
*Which resistance?* Wet skin has 34 °C. The air at the water holds 2.08 mol/m³ of vapour, and the room of 25 °C has 0.64 mol/m³. Take a still film of 3 mm and $D = 2.5\times10^{-5}$ m²/s. One mole of water takes 43.7 kJ along.

- *(a)* Compute the resistance of the film of air, the flux, and the heat that leaves a square metre in a second.
- *(b)* Dry skin gives off much less water. Take 6 g for a square metre in an hour as our round number. How large is the whole resistance now, and how large is the part of the skin itself?
- *(c)* A fan makes the film of air half as thick. What does this change for wet skin, and what for the water that comes through dry skin?
:::

::: exercise exr:mfx-two-layers {level=2 kind=context views=true}
A gas goes through two layers of the same thickness, 1 mm each. @fig:mfx-problem-two-layers has the profile. There is no jump between the layers.

- *Symbols:* which layer has the larger $D$, and by which factor? In the first layer $D$ is $1\times10^{-9}$ m²/s. Compute the flux.
- *Curve:* draw the profile for the same two layers in the other order, with the same concentrations outside. What happens to the flux?
- *Particles:* in which of the two orders do the layers hold more molecules of the gas, and by which factor?
:::

::: figure fig:mfx-problem-two-layers {fig=t2-04-problem-two-layers width=1}
The steady profile through two layers of the same thickness. Which one has the larger $D$?
:::

::: exercise exr:mfx-can-it-be-true {level=2 kind=context}
*Can it be true?* We wrote this sentence for the book: "A drop of water of 0.01 mm lives an hour in dry air, and so it can cross a whole house."

- *(a)* How long does such a drop live in still air with no moisture? In dry air a cold drop has $b = 1.28\times10^{-9}$ m²/s.
- *(b)* Which size does live an hour in dry air? Does it cross a house?
- *(c)* In which air could the small drop live an hour? Say it with the difference $c_\mathrm{s}-c_\infty$.
- *(d)* What of a drop of saliva can be in the air after an hour? Write one true sentence.
:::

## A long way

::: exercise exr:mfx-another-square-law {level=3 kind=derivation}
In a strong wind the film around a drop has nearly the same thickness $\delta$ for all sizes. Let the drop stay at one temperature.

- *(a)* Set up the balance for a thin layer, as in @der:mfx-square-law. Show that now the *diameter* falls evenly.
- *(b)* Show that the life is $4d_0\delta/b$, with the $b$ of the square law.
- *(c)* A drop of 1 mm begins with a film of 0.5 mm, as in still air. Compare its life with the one in still air. Why is it longer, although the two began with the same loss?
- *(d)* You have a film of a drop that dries, and you do not know which case it is. What do you plot? Use @fig:mfx-square-law.
:::

::: exercise exr:mfx-equal-and-opposite {level=3 kind=derivation}
Oxygen walks through a still film of the thickness $L$ to a hot piece of coal and is used up at its surface. For each molecule of oxygen that arrives, $m$ molecules of another gas come back.

- *(a)* Let $J$ be the flux of oxygen towards the coal. Show that the whole gas moves towards the coal with $u = (1-m)\,J/c_\mathrm{t}$.
- *(b)* What is $u$ if carbon dioxide is made? Show that the profile is then a straight line.
- *(c)* At a higher temperature carbon monoxide is made, two molecules for each molecule of oxygen. Show that $J = \dfrac{Dc_\mathrm{t}}{L}\ln(1+y)$, with the share $y$ of oxygen outside and none at the coal.
- *(d)* Compute $JL/Dc_\mathrm{t}$ for $y$ = 0.21 in both cases, and for a third case in which nothing comes back. Put the three in order and explain it with the moving stair.
:::

::: exercise exr:mfx-narrow-half {level=3 kind=derivation}
A tube with the length $L$ stands over water. Its lower half has the area $A$. Its upper half is narrower and has the area $A/4$.

- *(a)* Which quantity is the same at each height, the flux or the flux times the area?
- *(b)* Which part of the fall of the concentration lies in the narrow half?
- *(c)* By which factor is the loss smaller than for a tube that is wide all the way?
- *(d)* Now turn the tube round, so that the narrow half is below. What changes in the loss, and what in the amount of vapour in the tube?
- *(e)* Which part of the way have you left out, if you think of @exr:mfx-lid-with-a-hole?
:::

::: exercise exr:mfx-a-deep-well {level=3 kind=estimation}
A well stands open. Only still air is above its water.

- *(a)* How far below the rim must the water be, so that it loses only 1 mm in a year? Take 20 °C and 50 percent.
- *(b)* How long does it take until such a profile is steady?
- *(c)* At night the air at the top gets colder than the air in the well. Cold air is heavier. What happens, and what does it do to your answer?
- *(d)* Now the water has 10 °C and full air there holds 0.52 mol/m³. On a summer day the air outside has 0.77 mol/m³. In which direction does the vapour go? What do you see on the water and on the wall?
:::

::: exercise exr:mfx-break-the-film {level=3 kind=data}
Somebody weighed four equal glasses in two rooms, each with 35 cm² and at 20 °C and 50 percent. The numbers are invented. They are the loss in a day in grams.

| Depth in cm | 1 | 2 | 5 | 8 |
| --- | ---: | ---: | ---: | ---: |
| quiet room | 3.94 | 2.42 | 1.13 | 0.73 |
| room with a fan | 15.8 | 4.50 | 1.43 | 0.85 |

- *(a)* Compute what the model of the still film foretells for the four depths. Where does it fail?
- *(b)* Plot one over the loss against the depth, for both rooms. What do you get?
- *(c)* Read the depth at which each line meets zero. What does this length tell you in each room?
- *(d)* You want to measure $D$ with a glass, and both effects may give an error of at most 5 percent. How deep must the water stand?
- *(e)* What did the fan do to the *slope* of the line, and why?
:::
