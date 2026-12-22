---
title: One mole and a litre of water
---

**A lab on paper.** You need a computer with a spreadsheet, or a pencil and a pocket calculator. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

"Take a mole of sugar and a litre of water." P2 worked out what you get: 0.83 mol/L and not 1. With a little sugar the mistake is small, and with a lot of it the mistake is large. How does it grow? And is there a rule short enough to remember, so that you can repair the recipe in your head?

::: lab lab:mak-syrup (One mole and a litre of water) {kind=data data=sugar-densities}

The Bureau of Standards of the United States printed the density of sugar solutions in 1914, for everybody who bought and sold sugar [@nbs1914, Table 19]. The numbers go back to measurements by F. Plato. Here are fourteen of them, for 20 °C. The share of sugar is in percent of the mass.

| Sugar, % | Density, g/mL | Sugar, % | Density, g/mL |
| --- | --- | --- | --- |
| 0 | 0.998234 | 35 | 1.151275 |
| 5 | 1.017854 | 40 | 1.176447 |
| 10 | 1.038143 | 45 | 1.202540 |
| 15 | 1.059165 | 50 | 1.229567 |
| 20 | 1.080959 | 55 | 1.257535 |
| 25 | 1.103557 | 60 | 1.286456 |
| 30 | 1.126984 | 65 | 1.316334 |

A litre of water weighs 998.2 g at this temperature, and one mole of sugar is 342.3 g. The folder `data/F2/sugar-densities/` of this book has the numbers as a file. We took them from the page in two ways, by eye and by a program, and we compared seven of them with another table of the same Bureau [@snyder1929].

**Your work.**

1. **How much sugar?** You have one litre of water and want a solution with $w$ percent of sugar. Show that you need the mass $m = \qty{998.2}{g} \times w/(100 - w)$. Compute it for all rows.
2. **How large is it?** Compute the mass of the solution, and with the density its volume $V$.
3. **Two concentrations.** Divide the amount of sugar by one litre, as the careless recipe does. Then divide it by $V$, as the definition says. Draw both against the mass of sugar.
4. **How wrong?** By how many percent is the solution weaker than the careless recipe believes? Draw this against the careless concentration.
5. **The room of a gram.** By how many millilitres has the litre grown in each row? Divide this by the mass of sugar. What do you notice?
6. **The rule.** Write $V$ with the number that you found in step 5. How much water do you have to take in place of a litre, so that one mole of sugar gives exactly 1.00 mol/L?

:::

## Compare

Do your own work first.

- **The sugar and the volume.** @fig:mak-lab-syrup has all the rows. The solution has the mass $m/w \times 100$, and the water in it is the share $100 - w$ of this. Solve for $m$ and you have the formula. Some of the rows:

| Sugar, % | Mass of sugar, g | Volume, mL | Careless, mol/L | True, mol/L |
| --- | --- | --- | --- | --- |
| 5 | 52.5 | 1032 | 0.153 | 0.149 |
| 15 | 176.2 | 1109 | 0.515 | 0.464 |
| 25 | 332.7 | 1206 | 0.972 | 0.806 |
| 35 | 537.5 | 1334 | 1.570 | 1.177 |
| 45 | 816.7 | 1509 | 2.386 | 1.581 |
| 55 | 1220 | 1764 | 3.564 | 2.021 |
| 65 | 1854 | 2167 | 5.416 | 2.500 |

::: figure fig:mak-lab-syrup {fig=f2-05-lab-syrup width=1}
One litre of water and more and more sugar. Left: what the careless recipe believes, and what is true. Right: by how much the solution is too weak. The curve is the rule of step 6, and the dots come from the table of 1914. The cross is one mole of salt.
:::

- **How wrong.** The mistake starts at 3 percent and goes up to 54 percent, on the right of the figure. The factor between the two concentrations is the volume in litres, and nothing else. In the last row the volume has more than doubled, so the solution has less than half of the strength.
- **The room of a gram.** A gram of sugar makes the water larger by 0.616 mL in the first row and by 0.629 mL in the last one. This is the surprise of the table. From weak tea to thick syrup, each gram takes nearly the same room. A mole takes about 0.21 L.
- **The rule.** So $V \approx \qty{1000}{mL} + \qty{0.62}{mL/g} \times m$. For a true litre you leave out as much water as the sugar takes, $0.62 \times 342 = 212$ mL. That gives 788 mL of water. The table gives the same number, if you look for the row in which one litre holds 342.3 g. It lies between 30 and 35 percent.

With salt the recipe is less wrong. A mole of sodium chloride makes a litre of water larger by 18 mL, so the solution is too weak by 1.8 percent [@rogers1982, Table A-4]. A mole of salt weighs only a sixth of a mole of sugar, and its ions pull the water close around them.

**What can you conclude?** You can repair the recipe if you know how much room the solute takes. But for each new solute you would need a table like this one. The flask with its ring needs none. It does not ask how much room the solute takes, and that is the whole reason for it.

## Change one thing

- Read the rule backwards. A syrup has 2.00 mol/L. How much sugar is in one litre of it, and how much water? The rule gives 685 g and 575 mL.
- Which density does pure sugar have, if one gram of it takes 0.62 mL in the water? Look up the density of a crystal of sugar. Does it take more room in the crystal or in the water? With the 1.59 g/mL of PubChem [@pubchem2026] we get 0.63 mL in the crystal, so there is almost no difference.
- Kitchens measure by the cup. Take a cup of sugar and a cup of water, and find out what you need to know to compute the concentration. How many of these things can you find with a kitchen scale?
