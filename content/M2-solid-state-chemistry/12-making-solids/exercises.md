---
title: Problems
---

Where nothing else is said, use the model value $D_\mathrm{eff} = \qty{1e-15}{m^2/s}$. A year has $3.16 \times 10^7$ s. The Gibbs energies of formation are in kJ/mol at 25 °C [@robie1995].

## First steps

::: exercise exr:mks-three-micrometres {level=1 kind=computation}
Two powders react, and the layer follows @eq:mks-root.

1. How long does a layer of 3 µm need?
2. How thick is the layer after one day?
3. At a lower temperature $D_\mathrm{eff}$ is a hundred times smaller. How long do the 3 µm need now?
4. Estimate without a formula: how long does a layer of 6 µm need, and how long one of 1.5 µm?
:::

::: exercise exr:mks-allowed-table {level=1 kind=data}
| Solid or gas | $\Delta_\mathrm{f}G$ | Solid | $\Delta_\mathrm{f}G$ |
| --- | ---: | --- | ---: |
| MgO | −569.3 | $\ce{MgTiO3}$ | −1484.4 |
| $\ce{TiO2}$, rutile | −888.8 | $\ce{MgCO3}$ | −1029.5 |
| $\ce{SiO2}$, quartz | −856.3 | $\ce{CaCO3}$ | −1128.5 |
| $\ce{CO2}$ | −394.4 | $\ce{CaMg(CO3)2}$ | −2161.3 |
| $\ce{MgSiO3}$ | −1458.3 | | |

1. Is the reaction $\ce{MgO + TiO2 -> MgTiO3}$ allowed at 25 °C?
2. Is $\ce{MgCO3 + SiO2 -> MgSiO3 + CO2}$ allowed at 25 °C?
3. Is $\ce{CaCO3 + MgCO3 -> CaMg(CO3)2}$ allowed at 25 °C? The uncertainty of this result is about 2.6 kJ/mol.
4. In one of the three the answer changes when it gets hot. Which one is it, and how do you see it without a computation?
:::

::: exercise exr:mks-order-three-ways {level=1 kind=context views=true}
Look at the drawings in @fig:mks-touch, @fig:mks-gel and @fig:mks-frame.

1. In which of the three does a metal ion walk farthest, and in which one the shortest way?
2. Give each of them a length in metres and a time from @fig:mks-ladder.
3. In which of the three does nobody have to build a new frame?
4. In a paper the same solid is made in two of these ways. Which way will need more heat, and why?
:::

::: exercise exr:mks-faces-of-spinel {level=1 kind=computation}
The cell of spinel has 8 units of $\ce{MgAl2O4}$, and its edge is 808 pm, from the volume of a mole [@robie1995]. The molar mass is 142.27 g/mol.

1. Compute the density.
2. How large are the faces of 1 g, when it consists of cubes with an edge of 0.50 µm?
3. How many cubes are these?
4. Somebody measures 12 m² for 1 g of a powder of spinel. How wide would cubes be with this face?
:::

## Two ideas at once

::: exercise exr:mks-four-times-the-time {level=2 kind=derivation}
1. Show with @eq:mks-root that a layer after four times the time is twice as thick, whatever $D_\mathrm{eff}$ is.
2. Show that the speed $\mathrm d\ell/\mathrm dt$ is then half as large.
3. The layer grows at one moment by 0.40 µm in an hour. How much will it grow in an hour when it is five times as thick?
4. Draw the thickness against the time, and mark the four points of question 1 and 2 with their slopes.
:::

::: exercise exr:mks-two-layers {level=2 kind=computation}
Between two solids there are two layers of product, one after the other (@fig:mks-problem-layers). For the ions that cross them, a layer with the thickness $\ell$ and the coefficient $D$ holds back with $\ell/D$, as a resistor does.

1. Compute $\ell/D$ for both layers. Which layer rules the speed?
2. By which factor would the stream grow if the *thick* layer were not there?
3. By which factor would it grow if the *thin* layer were half as thick?
4. A friend says: "The thick layer is the wall." What is wrong with this look at the picture?
:::

::: figure fig:mks-problem-layers {fig=m2-12-problem-two-layers width=0.75}
Two layers between two solids, for a problem. The numbers are invented.
:::

::: exercise exr:mks-who-walks {level=2 kind=derivation views=true}
Magnesium oxide and titanium dioxide give $\ce{MgTiO3}$. Suppose that the oxide ions stay and that $\ce{Mg^2+}$ and $\ce{Ti^4+}$ walk in opposite directions.

1. How many $\ce{Mg^2+}$ go for each $\ce{Ti^4+}$? Draw the layer with the ions, as in @fig:mks-pass.
2. Write the equation at the side of the magnesium oxide and the one at the side of the titanium dioxide.
3. Add them. What is left?
4. In which ratio does the old border divide the new layer?
5. Suppose instead that only $\ce{Mg^2+}$ and $\ce{O^2-}$ walk, together. On which side of the old border does all of the new solid lie?
:::

::: exercise exr:mks-growth-curve {level=2 kind=data}
@fig:mks-problem-growth shows the thickness of a layer at five times. The numbers are invented.

1. Read the points and make a table with $\ell$ and $\ell/\sqrt t$. Is the root law fulfilled?
2. Compute $D_\mathrm{eff}$ in m²/s.
3. When will the layer be 10 µm thick?
4. The first point is a little high and the last one a little low. Does this speak against the law?
:::

::: figure fig:mks-problem-growth {fig=m2-12-problem-growth width=0.75}
Thickness against time, for a problem.
:::

::: exercise exr:mks-only-by-exchange {level=2 kind=context}
An invented story. The solid $\ce{NaMO2}$ has layers of M and oxygen with sodium between them. The lithium solid $\ce{LiMO2}$ was made in two ways. From powders, in the heat, it came with another arrangement, in which lithium and M share all layers. From $\ce{NaMO2}$ by exchange it came with layers.

1. Which of the two solids $\ce{LiMO2}$ is lower in Gibbs energy at the temperature of the heat, as far as you can tell?
2. Why does the layered one not turn into the other one when it is made?
3. What do you expect when the layered one is made hot?
4. For a battery, lithium has to go in and out. Which of the two would you choose, and what would you have to forbid in its use?
:::

::: exercise exr:mks-grinding-sentence {level=2 kind=context}
A web page says: "Before the reaction the powders are ground. This is only to mix them."

1. Name three things that grinding changes.
2. Which of them changes the time most, by @eq:mks-time?
3. Is the sentence ever right?
4. Write a better sentence with at most 20 words.
:::

## Long roads

::: exercise exr:mks-line-then-root {level=3 kind=derivation}
In a thin layer the reaction at the faces is slow, in a thick one the walk is. Put both into one formula: the two times for a small new piece $\mathrm d\ell$ add up,
$$ \mathrm dt = \frac{\mathrm d\ell}{k} + \frac{\ell\,\mathrm d\ell}{D_\mathrm{eff}} , $$
with a constant $k$ in m/s.

1. Integrate from 0 to $\ell$.
2. Which law is left for a thin layer at the start, and which one for a layer that is already thick?
3. At which thickness are the two parts equally large?
4. Take $k = \qty{1.0e-9}{m/s}$ and the model value of $D_\mathrm{eff}$. Compute both parts for 100 nm, for the thickness of question 3 and for 100 µm.
5. A team watches the first 100 nm and finds a straight line against the time. Another team watches a layer of 100 µm and finds the square root. They quarrel. What do you tell them?
:::

::: exercise exr:mks-one-second {level=3 kind=estimation}
How small must a grain be for a reaction that is done in one second?

1. Compute it with the model value. Compare with @fig:mks-time.
2. How many cells of MgO, with an edge of 421 pm, is this?
3. How many such grains are in one gram, with a density of 3.58 g/cm³?
4. Do the same with $D_\mathrm{eff} = \qty{1e-18}{m^2/s}$. What does the answer say about grinding?
:::

::: exercise exr:mks-gel-water {level=3 kind=computation}
A gel of silica looks dry, and it still holds water. 1.000 g of it is heated by a chemist until its mass stays constant. What is left is 0.800 g of $\ce{SiO2}$.

1. How many moles of water were there for each mole of $\ce{SiO2}$? The molar masses are 60.08 and 18.02 g/mol.
2. Write the formula of the gel as $\ce{SiO2}\cdot x\ce{H2O}$.
3. A *wet* gel of 100 cm³ contains 5.0 g of silica. Take 2.2 g/cm³ for solid silica. Which share of the room is solid?
4. By which factor do the edges of the wet gel shrink, if it loses all liquid and all pores and keeps its shape?
5. The bet of 1931 was about not shrinking. Which share of pores would the gel of question 3 have as an aerogel?
:::

::: exercise exr:mks-four-answers {level=3 kind=context}
This abstract is invented.

> "Plates of a layered oxide with potassium were kept in a liquid that contained sodium ions. The plates kept their outline under the microscope. In the X-ray pattern the distance between the layers had fallen from 0.84 to 0.72 nm, while the distances within the layers changed by less than one percent. Three percent of the potassium was still there. When powders with the same composition were heated together, another structure was obtained."

1. Answer the four questions of @sec:mks-four-questions.
2. Which three signs of a kept frame do you find?
3. Why did the layers come closer?
4. What does the last sentence of the abstract prove, and what does it not prove?
5. Name one more measurement that you would like to see.
:::

::: exercise exr:mks-diamond {level=3 kind=context}
"Silicon is pulled from its melt. Carbon stands above it in the periodic table. So why not pull diamonds from molten carbon?" Think of an open pot at the pressure of the air.

1. Graphite is lower than diamond by 2.9 kJ/mol at 25 °C and 1 bar (@sec:ice-diamond). Which form do you expect from a liquid that has time to choose?
2. At the pressure of the air solid carbon becomes a gas close to 3900 K, before it melts [@wikipediacarbon2026]. What does this do to the plan?
3. What does pressure change in question 1?
4. Diamonds are also made at low pressure from a gas, atom by atom. How can this be, although graphite is lower? Use the idea of @fig:mks-heat.
5. State the rule: when can a crystal be pulled from its melt?
:::
