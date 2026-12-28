---
title: A Ladder of Prices
---

Here nobody melts a stone. You get printed energies, and out of them you build the ladder that geologists use for lavas. You need a pencil, a sheet of squared paper and a pocket calculator.

## The question {#sec:rbd-ladder-question}

*A lava at 1100 °C has log $f_{\ce{O2}} = -9.0$. Which pair of minerals is it close to?*

The energies are Gibbs energies of formation in kJ for one mole of the mineral, from [@robie1995]. The metals and the gas $\ce{O2}$ have zero at each temperature, by agreement.

| mineral | formula | 1200 K | 1300 K | 1400 K |
|:--|:--|--:|--:|--:|
| hematite | $\ce{Fe2O3}$ | −513.2 | −488.4 | −463.8 |
| magnetite | $\ce{Fe3O4}$ | −730.4 | −700.4 | −670.6 |
| nickel oxide | $\ce{NiO}$ | −132.4 | −124.0 | −115.7 |
| fayalite | $\ce{Fe2SiO4}$ | −1088.7 | −1056.8 | −1025.2 |
| quartz | $\ce{SiO2}$ | −695.4 | −678.1 | −660.9 |
| wüstite | $\ce{Fe_{0.947}O}$ | −185.9 | −179.3 | −172.8 |

Table: Six minerals at three temperatures. For quartz the table goes on with the same form above the temperature at which another form is more stable. That changes little here.

::: lab lab:rbd-price-ladder (Four pairs from six minerals) {kind=data data=mineral-energies}

1. *Foretell.* Which of the four pairs of @sec:rbd-four-pairs will hold its oxygen most firmly?
2. *Equations.* Write the four equations with one $\ce{O2}$ each.
3. *Energies.* For each pair compute $\Delta G^\circ$ at 1300 K and at 1400 K: the products minus the minerals on the left, each times its number.
4. *Logarithms.* Divide by $2.303\,RT$. This is 24.89 kJ/mol at 1300 K and 26.80 kJ/mol at 1400 K.
5. *Draw.* Put the temperature on the lower axis from 1300 to 1400 K, and the logarithm on the upright axis from −15 to −3. Join the two points of each pair by a straight line.
6. *Place the lava.* 1100 °C is 1373 K. Mark −9.0 there. Which line is nearest? How far is the lava from the line of quartz, fayalite and magnetite?
7. *Doubt.* At 25 °C the report gives errors between 0.4 and 2.1 kJ for a mole, and for hot minerals they are larger. Move $\Delta G^\circ$ of the nickel pair by 4 kJ. How far does its line move?

:::

## Compare {#sec:rbd-ladder-compare}

Do your own first.

| pair | $\Delta G^\circ$, 1300 K | log $f$ | $\Delta G^\circ$, 1400 K | log $f$ |
|:--|--:|--:|--:|--:|
| hematite, magnetite | −128.8 | −5.18 | −100.4 | −3.75 |
| nickel oxide, nickel | −248.0 | −9.96 | −231.4 | −8.63 |
| quartz, fayalite, magnetite | −264.7 | −10.64 | −248.3 | −9.26 |
| wüstite, iron | −358.6 | −14.41 | −345.6 | −12.89 |

Table: What we got, in kJ for one mole of $\ce{O2}$, and $f$ in bar.

At 1373 K the lines stand at −4.1, −9.0, −9.6 and −13.3. The lava lies on the line of nickel and its oxide, and 0.6 above quartz, fayalite and magnetite. A lava from a volcano above a sinking plate could have such a number (@sec:rbd-distance).

Does this mean that there is nickel metal in the lava? No. The pair is only a mark on the ruler. The lava has the same price, and it has its own way to hold it, with $\ce{Fe^2+}$ and $\ce{Fe^3+}$ in the melt.

The doubt of 4 kJ moves the line by 0.15. So the first digit after the point can be trusted to about one or two units, and the order of the pairs is safe.

## Change one thing {#sec:rbd-ladder-change}

Another melt has the same −9.0, but at 1000 °C. Is it more or less oxidized than the first? Use the distance and not the number.
