---
title: Ten solvents and a spoon of salt
---

**A lab on paper.** You need a pencil and this page, or a spreadsheet. No person has tested this page yet. No bottle is opened: the ten solvents are ten rows of numbers.

::: lab lab:dis-solvents (Ten solvents and a spoon of salt) {kind=data level=upper data=solvent-table}

**The question.** "Salt always helps the layers to part." Is that true for all solvents? And is there one among them for which salt turns the order round?

| Solvent | g/mL | Mixes with water? | Solvent | g/mL | Mixes with water? |
| ------------ | ------ | ------- | ------------ | ------ | ------- |
| acetone | 0.785 | yes | ethyl acetate | 0.900 | no |
| anisole | 0.996 | no | hexane | 0.659 | no |
| chlorobenzene | 1.106 | no | methanol | 0.791 | yes |
| dichloromethane | 1.326 | no | toluene | 0.867 | no |
| diethyl ether | 0.713 | no | ethanol | 0.789 | yes |

All values are for a temperature between 18 and 20 °C [@pubchem2026]. The file `extract/layers.csv` in `data/F2/solvent-table/` has them. For salt water we take a table of measured volumes [@rogers1982, Table A-4], at 20 °C:

| Salt in 100 g of water, g | 0 | 5.8 | 11.7 | 17.5 | 23.4 | 29.2 |
| --- | --- | --- | --- | --- | --- | --- |
| Density, g/mL | 0.998 | 1.038 | 1.074 | 1.108 | 1.139 | 1.169 |

**Your work.**

1. For each solvent write down before you compute: no layer, above, or below.
2. Compute the difference between the density of water and that of the solvent. Order the seven that make a layer, from the largest difference to the smallest, without the sign. Which one will need the longest time to part?
3. Now the water holds 29.2 g of salt in 100 g. Compute the seven differences once more. For which solvents did the salt help, for which did it do harm, and for which did the layers change places?
4. At how much salt does the layer change places? What would you see in the funnel at that strength?
5. A chemist works with chlorobenzene and has two notes from a colleague. One says "the product is below", and the other says "wash with strong salt water, then keep the lower layer". What goes wrong?
6. Write a rule in one sentence that is true for all seven.

:::

## Compare

Do your own work first.

| Solvent | Water minus solvent | With 29.2 g of salt | The salt |
| --- | --- | --- | --- |
| hexane | +0.339 | +0.510 | helps |
| dichloromethane | −0.328 | −0.157 | does harm |
| diethyl ether | +0.285 | +0.456 | helps |
| toluene | +0.131 | +0.302 | helps |
| chlorobenzene | −0.108 | +0.063 | turns the order |
| ethyl acetate | +0.098 | +0.269 | helps |
| anisole | +0.002 | +0.173 | helps, and it is needed |

- **Three make no layer.** Acetone, ethanol and methanol mix with plain water in any amount. Their densities tell you nothing about a layer, because there is none.
- **The slow one** is anisole. The two liquids differ by less than 3 mg in a millilitre, and there is hardly anything that pushes a drop up or down. With salt the difference is about 70 times as large. @fig:dis-lab-solvents shows how the scale moves under the solvents.

::: figure fig:dis-lab-solvents {fig=f2-08-lab-solvents width=1}
The seven solvents that make a layer, and the density of the water with more and more salt. What stands left of the line of the water floats on it. The line passes chlorobenzene.
:::

- **The one that turns** is chlorobenzene. Its line crosses that of the water at about 17 g of salt in 100 g of water. At this strength nothing pushes the drops at all. The funnel stays cloudy, although both liquids are clean and nobody has shaken too hard.
- **The notes.** With plain water the chlorobenzene is below, with strong salt water it is above. The chemist who follows both notes keeps the salt water and gives away the product. Each note was right on its day. What was missing is what @sec:dis-keep-both asks for: both layers stay until the end, and one drop of water tells which is which.
- **The rule.** Salt makes the water denser, so it helps every layer that floats and harms every layer that sinks. "Always" was a rule about the solvents that most people use.

**What can you conclude?** Six of the seven keep their place, and that is the danger of the seventh. A rule that works in six cases is learned by heart, and nobody checks it on the day when it fails.

**Change one thing.** A liquid gets less dense when it is warmed. Suppose that anisole loses 0.0009 g/mL for each degree, as many such liquids do, and that water stays nearly the same. At about which temperature do the two change places? With the four digits of the file, 0.9956 for anisole at 18 °C and 0.9982 for water, we get about 15 °C, so on a cold morning the funnel is upside down.
