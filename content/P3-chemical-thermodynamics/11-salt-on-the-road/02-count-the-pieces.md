---
title: Count the Pieces
---

The law of the last section asks for a count of particles. In the *Predict* box you compared 30 g of salt with 30 g of sugar in 500 g of water. Count them.

## Salt against sugar {#sec:osm-pieces}

One mole of sugar, $\ce{C12H22O11}$, is 342 g. Its molecules leave the crystal one by one and stay whole. One mole of table salt, $\ce{NaCl}$, is 58.4 g. It falls into ions, and each mole gives two moles of particles.

| 30 g in 500 g of water | sugar | salt |
| --- | --- | --- |
| moles | 0.0876 | 0.513 |
| molality, mol/kg | 0.175 | 1.027 |
| particles, mol/kg | 0.175 | 2.05 |
| lowering by @eq:osm-freezing, K | 0.33 | 3.8 |

Salt wins by a factor of 11.7. A factor of 5.9 comes from the lighter unit, and a factor of 2 comes from the two ions. Was your guess smaller? Most people think of the mass, and the freezing point counts pieces.

@fig:osm-pieces shows the count for three solutes, and in the moving figure you change the solute and the number of units. For a salt we write a factor in front of the molality:

$$ \Delta T = i\,K_\mathrm{f}\,b. $$ {#eq:osm-i}

Here $b$ counts the units that you weighed, and $i$ is the number of particles for each of them. If all ions were free and did not notice each other, $i$ would be 1 for sugar, 2 for $\ce{NaCl}$ and 3 for $\ce{CaCl2}$.

::: figure fig:osm-pieces {fig=p3-11-count-the-pieces width=1 interactive=p3-count-the-pieces}
Six units of three solutes in the same amount of water. Sugar gives 6 particles, table salt 12 and calcium chloride 18. The water itself is not drawn.
:::

## A little less than two {#sec:osm-not-quite-two}

Now turn the law round. Measure $\Delta T$, and $i$ follows. It is what a thermometer counts.

| $b$, mol/kg | 0.01 | 0.1 | 0.5 | 1 |
| --- | --- | --- | --- | --- |
| sugar | 1.00 | 1.01 | 1.05 | 1.11 |
| $\ce{NaCl}$ | 1.94 | 1.87 | 1.81 | 1.81 |
| $\ce{CaCl2}$ | 2.75 | 2.60 | 2.68 | 3.15 |
| $\ce{MgSO4}$ | 1.53 | 1.21 | 1.07 | 1.09 |

All numbers come from freezing points that were collected in 1928 [@hall1928]. @fig:osm-lowering-of-four draws the lowerings.

::: figure fig:osm-lowering-of-four {fig=p3-11-lowering-of-four width=0.95}
How far four solutes lower the freezing point of water. The thin lines are the ideal rule for one, two and three particles. Data: [@hall1928].
:::

Table salt starts near 2 and loses a little. Why? Each ion has a charge, and round each sodium ion there are on average a few more chloride ions than elsewhere. Such an ion is not fully free. It does not act as a whole particle. The thinner the solution, the farther apart the ions are, and the closer $i$ comes to 2. Chapter 6 of A1 looks into this cloud of ions (@sec:act-cloud).

Look at the last row. Epsom salt is magnesium sulfate, $\ce{MgSO4.7H2O}$, and one unit gives two ions. But they carry two charges each, so the pull between them is four times as strong. Even at 0.01 mol/kg the count is only 1.5. At 1 mol/kg it is 1.1, as if the salt gave no more pieces than sugar does. Many of the ions stay together as pairs (@fig:osm-epsom-pairs). Do not take the picture for a photograph: a thermometer counts, and it does not see which ion is near which.

::: figure fig:osm-epsom-pairs {fig=p3-11-epsom-pairs width=0.95}
The same number of ions with one charge and with two charges. The pairs are a drawing of what the count tells: with two charges many ions do not act as free ones.
:::

And the first row? Sugar goes the other way, above 1. So does calcium chloride at 1 mol/kg, where it "gives" more than three pieces. Nothing falls apart further there. The particles hold water close to them, and this water is no longer free to be a solvent. In a strong solution less water is left than you weighed in. So $i$ holds more than a count. It holds everything that the ideal rule left out.

For salts there is a second way to write the same thing, and the tables of brines use it. Divide the true effect on $\mu$ by the ideal one with whole ions. The quotient is the *osmotic coefficient* $\varphi$:

$$ -\ln a_\mathrm{w} = \varphi\,\nu\,M_\mathrm{w}\,b, $$ {#eq:osm-phi}

with $\nu = 2$ for $\ce{NaCl}$. Without any error $\varphi$ would be 1. @fig:osm-phi shows it for salt at 25 °C, from thin water to the strongest brine. It falls to 0.92, where the ions hold each other. Then it rises, passes 1 at about 2.3 mol/kg and reaches 1.27 at 6 mol/kg, where the ions hold the water.

::: figure fig:osm-phi {fig=p3-11-osmotic-coefficient-of-salt width=0.9}
The osmotic coefficient of table salt at 25 °C. Below 1 the brine lowers $\mu$ of the water less than free ions would, above 1 it lowers it more. Data: [@pitzer1984].
:::

::: example ex:osm-five-brines (Four cups of brine)
You dissolve 10, 20, 30 and 50 g of salt in 500 g of water each. When do they begin to freeze?

The first one has $10/58.44 = 0.171$ mol in 0.5 kg, so $b = 0.342$ mol/kg. Two particles for each unit give $\Delta T = 2 \times 1.86 \times 0.342 = 1.27$ K.

| salt in 500 g of water | 10 g | 20 g | 30 g | 50 g |
| --- | --- | --- | --- | --- |
| $b$, mol/kg | 0.342 | 0.684 | 1.027 | 1.711 |
| ideal rule, °C | −1.27 | −2.55 | −3.82 | −6.37 |
| measured, °C | −1.16 | −2.30 | −3.46 | −5.86 |

The last row is read from the table of Hall and Sherrill [@hall1928]. The rule is 8 to 11 percent too large. *What does this tell you?* With $i = 1.82$ in place of 2 the rule fits all four within 2 percent. One number, taken from one cup, repairs the whole row. In @lab:osm-freezing you can look for this number yourself.
:::

## Weigh a molecule with a thermometer {#sec:osm-molar-mass}

Now use the count for something else. A chemist has a white powder and does not know the mass of its molecules. She dissolves 10 g in 100 g of water and looks when it freezes. The lowering gives the number of moles, and she knows the grams. So one mole has the mass

$$ M = \frac{K_\mathrm{f} \times \qty{100}{g/kg}}{\Delta T}. $$

::: figure fig:osm-molar-mass {fig=p3-11-molar-mass-from-ice width=0.95}
What 10 g of a substance in 100 g of water do to the freezing point. The curve is the ideal rule for whole molecules. The dots are measured. Sugar, glucose, glycerol and ethanol lie near the curve. Table salt and calcium chloride lie far above it. Data: [@hall1928].
:::

@fig:osm-molar-mass has six substances. Glucose lowers by 1.05 K, and this gives 177 g/mol. The formula says 180. Cane sugar gives 332 and not 342, because 10 percent is not a thin solution. For salt you get 32 g/mol. No unit $\ce{NaCl}$ is so light! It is a little more than half of 58.4. The thermometer has told you that the unit is in two pieces.

In the 1880s this was news. François-Marie Raoult dissolved one substance after the other in water and measured where the ice came. Organic substances gave nearly the same lowering for each mole. The salts of sodium and potassium gave twice as much [@raoult1884]. Svante Arrhenius drew the conclusion in 1887: in water such a salt is in pieces. He counted the pieces in a second way, from the electric current that the solution carries. For table salt the ice gave him $i = 1.90$ and the current gave 1.82 [@arrhenius1887]. @sec:osm-history tells how the two ways came together.

::: check chk:osm-pieces
@fig:osm-check-pieces shows four beakers with the same amount of water. Each unit that was put in is one of three kinds: a molecule that stays whole, a salt with two ions, or a salt with three ions.

1. How many free particles are in each beaker?
2. Order the beakers by their freezing points, the lowest first.
3. Which two beakers freeze at the same temperature in the ideal rule?
4. In beaker D the ions carry two charges each. Will the measured freezing point be higher or lower than the ideal rule says?
:::

::: figure fig:osm-check-pieces {fig=p3-11-check-pieces width=1}
For @chk:osm-pieces. Four beakers, water not drawn.
:::
