---
title: A page of 1913
---

**A lab on paper.** You need the table below, a calculator and graph paper, or a spreadsheet. A program took the numbers from the scanned pages, and a second reading, also by a program, agrees with it. No person has compared them with the paper yet.

## The question

Osborne, McKelvy and Bearce measured how heavy a mixture is. The point was a better table for testing drinks. How much room a mole of alcohol takes in a mixture was not their question, and the words "partial volume" do not appear in their paper. And yet the answer is in their page. How much can you get out of it, and how can you know that your numbers are good?

::: lab lab:pot-ethanol-water (Two rooms out of one density) {kind=data data=ethanol-water-1913}

The mixtures were made and weighed by the authors in 1913. Do not mix alcohol for this lab. All the work is with numbers.

The percent are grams of alcohol in 100 g of the mixture. The densities are those at 20 °C [@osborne1913, pages 424 and 425].

| Percent | Density, g/mL | Percent | Density, g/mL | Percent | Density, g/mL |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.99823 | 20 | 0.96864 | 60 | 0.89113 |
| 2 | 0.99453 | 25 | 0.96168 | 70 | 0.86766 |
| 5 | 0.98938 | 30 | 0.95382 | 80 | 0.84344 |
| 10 | 0.98187 | 40 | 0.93518 | 90 | 0.81797 |
| 15 | 0.97514 | 50 | 0.91384 | 100 | 0.78934 |

The table of the authors has a row for each percent. They measured 24 compositions with great care and found the rows between them with a smooth curve.

**Your work.** Take 18.015 g/mol for water and 46.069 g/mol for alcohol.

1. **One row.** Take 100 g of the mixture with 40 percent. Compute both amounts, the mole fraction $x_\mathrm{B}$ of alcohol, the volume, and $V_\mathrm{m}$. @fig:pot-lab-ethanol-page has the way for another row.
2. **All rows.** Do the same for the others. Keep three decimals in $V_\mathrm{m}$ and four in $x_\mathrm{B}$, because soon you subtract neighbours.
3. **The sag.** Compute the distance of $V_\mathrm{m}$ from the straight line between the pure liquids. Where is it largest?
4. **The two rooms.** For each pair of neighbours compute the slope, and with @eq:pot-tangent both partial volumes at the point halfway. Plot them against $x_\mathrm{B}$.
5. **The hollow.** Where does alcohol take least room, and how much is that? Give a range and not only a number.
6. **The test.** From one pair to the next, compute $x_\mathrm{A}\,\Delta V_\mathrm{A} + x_\mathrm{B}\,\Delta V_\mathrm{B}$ with the mole fractions in the middle of the step. What should it be?
:::

::: figure fig:pot-lab-ethanol-page {fig=p3-07-lab-ethanol-page width=1}
One row of the page, 50 percent, and what you compute from it. The first two numbers are printed in the paper, the others are ours.
:::

## Compare

Do your own work first.

**The row with 40 percent.** 60 g of water are 3.331 mol and 40 g of alcohol are 0.868 mol, so $x_\mathrm{B} = 0.2068$. The volume is $100/0.93518 = \qty{106.93}{cm^3}$, and $V_\mathrm{m} = 106.93/4.199 = \qty{25.467}{cm^3/mol}$.

**The sag.** It is largest between 60 and 70 percent, at mole fractions from 0.37 to 0.48, with 1.10 cm³ for each mole of mixture. The curve is flat there, so you cannot say the place more exactly with these rows.

**The two rooms.** These are the values from pairs of rows.

| Pair, percent | $x_\mathrm{B}$ halfway | $V_\mathrm{A}$, cm³/mol | $V_\mathrm{B}$, cm³/mol |
| --- | --- | --- | --- |
| 0 and 2 | 0.004 | 18.05 | 54.7 |
| 5 and 10 | 0.031 | 18.07 | 53.3 |
| 10 and 15 | 0.053 | 18.09 | 52.8 |
| 15 and 20 | 0.077 | 18.10 | 52.6 |
| 20 and 25 | 0.102 | 18.06 | 53.1 |
| 30 and 40 | 0.175 | 17.76 | 55.0 |
| 50 and 60 | 0.325 | 17.20 | 56.8 |
| 70 and 80 | 0.544 | 16.59 | 57.7 |
| 90 and 100 | 0.889 | 14.83 | 58.4 |

**The hollow.** The lowest value of our pairs is 52.6 cm³/mol near $x_\mathrm{B} = 0.077$. Its neighbours are 52.8 and 53.1. So the hollow lies between 0.05 and 0.10, and the value is 52.5 to 52.7. With all rows of the table the lowest point comes out near 0.07.

**The test.** All sums of step 6 are smaller than 0.03 cm³/mol, while their two parts go up to 0.27. The parts cancel. The largest misses belong to the widest steps at the two sides of the table, where a chord is a poor tangent.

But be careful with what this test shows. Your two columns come from *one* column of densities, with the same formula. So the law must hold for them, whatever the densities are, up to the coarse steps. What the test finds is a slip in your arithmetic. To test the work of the authors you would need the two volumes from two separate measurements.

**How good are the numbers?** The authors could think of no reason for an error larger than 0.00004 g/mL. If two rows that are 5 percent apart have this error in opposite directions, $V_\mathrm{B}$ at the thin side moves by 0.07 cm³/mol. For the close pair of 0 and 2 percent it is nearly 0.2, so its last digit is soft. An error that is the same in all rows does next to nothing.

## Change one thing

- Use the rows of 0 and 5 percent in the place of 0 and 2. How far does $V_\mathrm{B}$ move, and why in this direction?
- Compute $V_\mathrm{A}$ from the pair of 80 and 90 percent and from 90 and 100. What does a mole of water take in nearly pure alcohol, and is that more or less than ice, with 19.6 cm³/mol?
- Somebody mixes 100 mL of water and 100 mL of alcohol, on paper. Use @ex:pot-alcohol-and-water as a model.

## Our answers

Do your own work first, here too.

**Rows 0 and 5.** The slope is 36.4, and $V_\mathrm{B}$ comes out as 54.4 cm³/mol in the place of 54.7. The wider step reaches further into the hollow, so the mean is lower.

**Water in alcohol.** The two pairs give 16.0 and 14.8 cm³/mol. The value goes on falling towards pure alcohol. This is far less than in liquid water, and less still than in ice.

**A hundred and a hundred.** The masses are 99.82 and 78.93 g, the mixture has 44.16 percent, and its volume is 192.9 mL. The ratio is that of the opening page, so the loss is a fifth of the loss there, 7.1 mL.
