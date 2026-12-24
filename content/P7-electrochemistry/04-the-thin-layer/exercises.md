---
title: Problems
---

You need $f = \qty{38.9}{V^{-1}}$, $\lambda_\mathrm{D} = \qty{0.304}{nm}/\sqrt{I_m}$ and $\varepsilon_\mathrm{r}\varepsilon_0 = \qty{6.94e-10}{F/m}$ for water at 25 °C. In numbers, the cloud at zero charge has $69.4/\lambda_\mathrm{D}$ µF/cm² with $\lambda_\mathrm{D}$ in nm. In thin solutions you may read mol/kg as mol/L. If nothing else is said, a hard layer has 20 µF/cm². All cells here are cells on paper.

## Short ones {#sec:lay-short-ones}

::: exercise exr:lay-three-square-centimetres {level=1 kind=computation}
A sheet of 3.0 cm² has 20 µF/cm². Its voltage goes up by 0.10 V, and nothing reacts. How much charge runs through the wire? How many electrons are that?
:::

::: exercise exr:lay-share-the-volts {level=1 kind=computation views=true}
A hard layer with 20 µF/cm² and a cloud with 5.0 µF/cm² stand in a row. How large is $C_\mathrm{d}$? A small step of 10 mV is put across both. How many millivolts lie in the cloud? Draw the two as capacitors in a circuit, and under it the potential against the distance from the metal.
:::

::: exercise exr:lay-field-in-the-layer {level=1 kind=computation}
80 mV lie across a hard layer of 0.30 nm. How strong is the field? What voltage would give the same field between two plates that are 1.0 mm apart?
:::

::: exercise exr:lay-time-to-fill {level=1 kind=computation}
An electrode of 0.50 cm² with 20 µF/cm² stands in water with a resistance of 50 ohm. The voltage makes a step of 0.10 V. How large is the first current? After what time are 95 percent of the charge on the plate?
:::

## Two ideas in each {#sec:lay-two-ideas}

::: exercise exr:lay-half-of-the-acid {level=2 kind=computation}
The Leiden group could try even thinner acid, 0.05 mmol/L with no salt. How thick is the cloud? What does the model give for the bottom of the dip, for the cloud and for both in a row? By what factor does each of them fall against 0.1 mmol/L? Name two troubles that they would meet in the cell.
:::

::: exercise exr:lay-pore-for-a-cloud {level=2 kind=estimation}
A pore in carbon is a slit with a width of 2.0 nm. A cloud needs about three Debye lengths from the wall to fade. From which concentration on is there room for the clouds of both walls in this slit? How many ions of each kind does the solution have in a piece of the slit of 5 nm by 5 nm? Is "cloud" still a good word?
:::

::: exercise exr:lay-carbon-for-a-watt-hour {level=2 kind=computation}
You want to store 1.0 Wh, which is 3600 J. One gram of carbon in all gives 25 F to the device. How much carbon do you need with an organic liquid at 2.7 V? How much with water at 1.0 V? Why does the voltage matter so much more than the carbon?
:::

::: exercise exr:lay-two-speeds {level=2 kind=data}
**Which part is slow?** Three electrodes are swept upwards, first at 10 mV/s and then at 40 mV/s. The currents at the same voltage are, in µA: (A) 2.0 and 8.0, (B) 2.0 and 2.1, (C) 3.0 and 9.0. The numbers are invented. Which electrode fills only a layer? In which one does a slow reaction set the current? Split the current of C at 10 mV/s into its two parts. What do you assume?
:::

::: exercise exr:lay-from-charge-to-dip {level=2 kind=data views=true}
@fig:lay-problem-charge-curve shows the charge on a wall against its potential, for the cloud in 0.001 mol/L. Read the slope at 0, 50 and 100 mV, and draw the capacitance against the potential from −100 to 100 mV. Which part of the charge curve makes the dip? Write the law of each of the two curves under your drawing.
:::

::: figure fig:lay-problem-charge-curve {fig=p7-04-problem-charge-curve width=0.8}
Charge against the potential of a wall in 0.001 mol/L, for the problem above. Computed.
:::

::: exercise exr:lay-unequal-carbons {level=2 kind=computation}
**Where are the volts?** A device has carbon of 100 F/g on both sides, 3.0 g at the left and 1.0 g at the right. It is charged to 2.0 V. How many volts lie at each side? How large is the capacitance of the device? The liquid bears 1.2 V at each side. Is the device safe at 2.0 V? How much carbon would you move from one side to the other?
:::

::: exercise exr:lay-two-films {level=2 kind=computation}
Polypropylene has a relative permittivity of 2.2, and the thinnest film in use has 1.9 µm [@wikipediafilmcapacitor2026]. How large is a film for 1 F, and how many litres does it fill? Compare with the polyester of the opening (3.3 and 0.7 µm). Which of the two numbers of a film counts twice in the volume, and why?
:::

## Longer ones {#sec:lay-longer-ones}

::: exercise exr:lay-ball-from-sheet {level=3 kind=derivation}
A ball with the radius $a$ and the small potential $\varphi_0$ at its skin stands in salt water. Use the cloud of Chapter 3 to find the field at the skin. Show that the capacitance for each unit of surface is
$$ C = \frac{\varepsilon_\mathrm{r}\varepsilon_0}{\lambda_\mathrm{D}}\left(1 + \frac{\lambda_\mathrm{D}}{a}\right). $$
By how many percent is the flat wall wrong for a ball of 100 nm in 0.01 mol/L? What is left of the formula when the ball is much smaller than $\lambda_\mathrm{D}$?
:::

::: exercise exr:lay-dip-beside-the-zero {level=3 kind=derivation}
A wall stands in 0.010 mol/L of $\ce{CaCl2}$. Do the balance of @der:lay-balance again with $\ce{Ca^2+}$ and two $\ce{Cl-}$. Compute the charge at +50 mV and at −50 mV. Why are they so different? Then use your formula near zero and decide: is the bottom of the dip still at the potential of zero charge?
:::

::: exercise exr:lay-wrong-area {level=3 kind=data}
Somebody measures the layer at a new metal in five concentrations. She does not know the area well. It may be wrong by a factor of two. She plots $1/C_\mathrm{d}$ against $1/C_\text{cloud}$ and gets the slope 0.60. Which area would make the slope one, if she took 1.0 cm² at first? Can she find the area of a rough electrode in this way? What must be true for it, and what does the platinum of this chapter say about that?
:::

::: exercise exr:lay-crowded-wall {level=3 kind=estimation}
Say that no more ions than 3.2 mol/L can stand at a wall, and that a higher charge makes a *thicker* sheet with this concentration. How thick is the sheet when the metal has 30 µC/cm²? What happens to the capacitance of such a sheet when the charge grows? Compare with the cloud of points. What does the curve of the capacitance look like now, from zero to a large voltage?
:::
