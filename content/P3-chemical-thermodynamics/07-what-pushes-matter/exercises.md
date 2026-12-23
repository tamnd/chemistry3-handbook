---
title: Problems
---

You need $RT = \qty{2.479}{kJ/mol}$ at 25 °C and $\qty{2.579}{kJ/mol}$ at 37 °C, the Faraday constant 96485 C/mol, and a ruler. Before you compute, say in words which way the matter goes. All mixtures here are mixtures on paper.

## Short ones {#sec:pot-short-ones}

::: exercise exr:pot-three-rooms {level=1 kind=context}
Three rooms stand in a row, with a door between 1 and 2 and a door between 2 and 3. @fig:pot-problem-three-rooms shows the chemical potential of one substance in each room at the start. In which direction does it go through each door at first? Between which two values must the common level at the end lie? And can you say whether $\mu$ in room 1 ends higher or lower than it began?
:::

::: figure fig:pot-problem-three-rooms {fig=p3-07-problem-three-rooms width=0.85}
For @exr:pot-three-rooms. Three rooms and one substance, with the chemical potential at the start.
:::

::: exercise exr:pot-washing-day {level=1 kind=computation}
Wet clothes hang on a line at 25 °C. The humidity is 80 percent. How far does $\mu$ of the water fall when it goes from the cloth into the air? At which humidity would the fall be twice as large?
:::

::: exercise exr:pot-curve-from-two-curves {level=1 kind=data views=true}
@fig:pot-two-partial-volumes has the two partial volumes. Read both at a mole fraction of 0.5. Now go back to the other picture: draw axes for $V_\mathrm{m}$ against $x_\mathrm{B}$, mark your two readings on the two edges, and draw the ruler. At which height does it touch the curve? Then say in one sentence what the ruler does when you move the point to the right.
:::

::: exercise exr:pot-exactly-a-litre {level=1 kind=computation}
A colleague needs a sum on paper: which equal volumes of water and alcohol would give exactly one litre of mixture at 20 °C? Use the opening page. Why can you use a simple proportion here, although the volumes do not add?
:::

::: exercise exr:pot-potassium-ninety {level=1 kind=computation}
A cell has 100 mmol/L of potassium inside and 4 mmol/L outside, at 37 °C, and its inside is 90 mV lower than the outside. Compute the two parts of $\Delta\tilde\mu$ for one mole on the way out. Which way does potassium go by itself, and how strong is the push compared with that on sodium in @ex:pot-sodium?
:::

## Two ideas in each {#sec:pot-two-ideas}

::: exercise exr:pot-natural-gas {level=2 kind=computation}
A natural gas has the mole fractions 0.85 methane, 0.10 ethane and 0.05 nitrogen. How much Gibbs energy did one mole of it lose when it formed from its parts, at 25 °C and 1 bar? How much work must a plant pay at least to separate one cubic metre? Treat the gases as ideal.
:::

::: exercise exr:pot-wrong-row {level=2 kind=data}
While we planned this chapter, a program read the page of 1913 for us. @fig:pot-problem-table-with-error shows the partial volume of alcohol that came out of its numbers between 88 and 98 percent, always from two rows that stand side by side. It read these densities:

| Percent | 90 | 91 | 92 | 93 | 94 | 95 | 96 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Density, g/mL | 0.81797 | 0.81529 | 0.81257 | 0.80549 | 0.80705 | 0.80424 | 0.80138 |

Which row is wrong, and what should stand there, to about 0.0001? How can one wrong row spoil two points of the figure, one upwards and one downwards? What would you do before you correct the file?
:::

::: figure fig:pot-problem-table-with-error {fig=p3-07-problem-table-with-error width=1}
For @exr:pot-wrong-row. The partial molar volume of alcohol from pairs of rows, as the program read them.
:::

::: exercise exr:pot-soil-to-leaf {level=2 kind=context}
A gardener's book counts the state of water as a pressure: the *water potential* is $\psi = (\mu - \mu_\mathrm{pure\ water})/V_\mathrm{m}$, with $V_\mathrm{m} = \qty{18.07}{cm^3/mol}$. Moist soil has −0.05 MPa, and −1.5 MPa is the usual wilting point, where some plants wilt and do not recover [@brito2019]. Turn both into J/mol. Then compute $\psi$ for air of 25 °C with a humidity of 50 percent. Put soil, leaf and air on one scale, as in @fig:pot-problem-tree. How low must $\psi$ in a leaf be so that water rises 20 m from the moist soil, without any loss on the way? Where on the whole way is the largest step?
:::

::: figure fig:pot-problem-tree {fig=p3-07-problem-tree width=1}
For @exr:pot-soil-to-leaf. From the soil to the air through a tree of 20 m, with the numbers left out. The heights of the steps are not to scale.
:::

::: exercise exr:pot-one-kilometre {level=2 kind=estimation}
Air at 15 °C stands still and is in balance. By how much does $\mu$ of nitrogen fall over 1 km of height, and by how much for oxygen? Use this to estimate the share of oxygen at 1 km if it is 21 percent at the bottom. Real air has the same share at both heights. What did we forget?
:::

::: exercise exr:pot-test-that-cannot-fail {level=2 kind=derivation}
Start from the two readings of the ruler, @eq:pot-tangent. Take the derivative of each with $x_\mathrm{B}$, and show that $x_\mathrm{A}\,\mathrm{d}V_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}V_\mathrm{B} = 0$ for *each* smooth curve $V_\mathrm{m}(x_\mathrm{B})$, also for one that somebody invented. What does this say about the test in @lab:pot-ethanol-water?
:::

::: exercise exr:pot-helmholtz-price {level=2 kind=derivation}
The Helmholtz energy is $A = G - pV$. Show from @eq:pot-dg that $\mathrm{d}A = -S\,\mathrm{d}T - p\,\mathrm{d}V + \sum\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}$. Which quantities have to be fixed, so that $\mu_\mathrm{B}$ is a slope of $A$? Where did we use this?
:::

## Longer ones {#sec:pot-longer-ones}

::: exercise exr:pot-tangent-rule {level=3 kind=derivation}
Prove the tangent rule. Write the total volume as $V = n\,V_\mathrm{m}(x_\mathrm{B})$ with $n = n_\mathrm{A} + n_\mathrm{B}$ and $x_\mathrm{B} = n_\mathrm{B}/n$. Find $(\partial x_\mathrm{B}/\partial n_\mathrm{B})$ and $(\partial x_\mathrm{B}/\partial n_\mathrm{A})$, use the product rule and the chain rule, and arrive at @eq:pot-tangent. Then show that the two results give back the plain sum.
:::

::: exercise exr:pot-two-paths {level=3 kind=data}
Find the partial molar volume of alcohol at 44 percent in two ways. The rows of 1913 for 42 and 46 percent have 0.93107 and 0.92257 g/mL.

*Path 1.* Keep 1000 g of water fixed. Compute how many moles of alcohol belong to it in the two rows, and the two total volumes. Then use @def:pot-partial-molar.

*Path 2.* Compute $V_\mathrm{m}$ and $x_\mathrm{B}$ for both rows and use the ruler, @eq:pot-tangent.

Compare as many digits as you have. Which path would you give to a friend, and why?
:::

::: exercise exr:pot-carbon-from-air {level=3 kind=computation}
Air holds 420 molecules of carbon dioxide in each million. What is the least work to take one mole of it out of a large amount of air and have it pure at 1 bar, at 25 °C? Give it in kJ for each kilogram too. Burning carbon sets 393.5 kJ free for each mole of carbon dioxide. Which share of this would the least work eat? And why does the price rise if a machine takes half of the gas out of its air, and not only a trace?
:::

::: exercise exr:pot-heat-of-mixing {level=3 kind=data views=true}
Two liquids A and B get warm when they mix. @fig:pot-problem-heat-of-mixing shows the enthalpy of mixing for one mole of mixture against $x_\mathrm{B}$, for a model pair. The ruler rule holds for the enthalpy as it does for the volume. Read the partial molar enthalpies of mixing $H_\mathrm{A}$ and $H_\mathrm{B}$ at $x_\mathrm{B} = 0.25$. Then tell the same thing in words, for somebody who pours: how much heat comes from the first drops of B in much A, for each mole of B? Finish with a sketch of $H_\mathrm{B}$ against $x_\mathrm{B}$.
:::

::: figure fig:pot-problem-heat-of-mixing {fig=p3-07-problem-heat-of-mixing width=1}
For @exr:pot-heat-of-mixing. The enthalpy of mixing of a model pair of liquids for one mole of mixture, with a ruler at 0.25.
:::

::: exercise exr:pot-curved-drop {level=3 kind=derivation}
In a drop the pressure is higher than in the air around it, because its skin pulls together. Show with @eq:pot-dmu-dp that $\mu$ of the water in a drop is higher than in a flat lake, and that a small drop lies higher than a large one. Two drops of different size float side by side in air that is full for the lake. What happens to each? For a number, take the excess pressure $\Delta p = 2\gamma/r$ with the surface tension $\gamma = \qty{0.072}{N/m}$ and a radius of 0.1 µm.
:::
