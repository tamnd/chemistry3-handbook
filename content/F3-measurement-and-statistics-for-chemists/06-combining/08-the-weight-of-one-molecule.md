---
title: The weight of one molecule
---

**A lab on paper.** You need a computer with a spreadsheet. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

To find the molar mass of carbon dioxide you add one carbon and two oxygens. You have done it many times, and you got 44.01. But the atoms of carbon do not all have the same mass, and a sample from the air has another mixture than one from oil. So the table of the commission does not give one weight for carbon. It gives an interval. How uncertain is the weight of the molecule? And do the two oxygens count as two causes or as one?

Write down your answer to the last question, and one reason, before you open the spreadsheet.

::: lab lab:prp-one-molecule (The weight of one molecule) {kind=data data=atomic-weight-intervals}

**Get the numbers.** Type the four intervals into a sheet. They are the standard atomic weights of the commission of IUPAC [@ciaaw2026], and the file `extract/intervals.csv` of the data set `atomic-weight-intervals` has them too.

| Element | from | to |
| ----------- | --------- | --------- |
| hydrogen | 1.00784 | 1.00811 |
| carbon | 12.0096 | 12.0116 |
| oxygen | 15.99903 | 15.99977 |
| lead | 206.14 | 207.94 |

Each interval holds the samples that one meets in nature and in shops. We take each value inside it as equally likely. That is a guess about samples, and not a measurement.

**Part one, the sum.**

1. **Middle and $u$.** For each element compute the middle of the interval, and its uncertainty with @eq:bud-flat. The half width is $a$.
2. **Carbon dioxide.** Compute the weight of $\ce{CO2}$. Then compute its uncertainty in two ways. First with three separate atoms: the squares of one carbon and of two oxygens. Then with two causes: the square of the carbon, and the square of *two times* the oxygen.
3. **Decide.** Which of the two fits a bottle of carbon dioxide? Think of where its oxygen comes from.

**Part two, two more molecules.**

4. **Water.** Do the same for $\ce{H2O}$. Which element rules now?
5. **Lead oxide.** Do the same for $\ce{PbO}$, a yellow and poisonous powder. Do not compute the line for oxygen before you have looked at the size of both.
6. **In percent.** Give all three uncertainties in percent of the weight. Put the molecules in order.

**Part three, a crowd.**

7. **Ten thousand bottles.** In one column let the sheet draw a carbon: `=12.0096+0.0020*RAND()`. In the next column draw *one* oxygen, `=15.99903+0.00074*RAND()`. In the third column add the carbon and two times this oxygen. Copy the line 10,000 times. Find the mean and the standard deviation of the third column.
8. **The other way.** Now draw two oxygens, each with its own `RAND()`. What happens to the standard deviation?
9. **The form.** Draw a histogram of both columns with 30 boxes. Is one of them a bell?

:::

## Compare

Do your own work first.

- **Middle and $u$.** Hydrogen 1.007975 with 0.000078, carbon 12.0106 with 0.00058, oxygen 15.9994 with 0.00021, lead 207.04 with 0.52.
- **Carbon dioxide.** The weight is 44.0094. With three separate atoms $u$ is 0.00065, and with two causes it is 0.00072.
- **Decide.** The gas in one bottle was made from one lot of oxygen. If this lot is a little heavy, both places in the molecule get the heavier mixture. So there is one cause for both, and the number is 44.0094 ± 0.0007. The example in the guide of NIST counts the same way and has 0.0007 [@possolo2015, example E8]. @fig:prp-two-oxygens shows the two ways.

::: figure fig:prp-two-oxygens {fig=f3-06-two-oxygens width=0.95}
One interval for both oxygens of a molecule. (a) If each place drew its own oxygen, a heavy one could meet a light one. (b) In one bottle both places draw from the same lot. The lots are drawn as levels between the ends of the interval.
:::

- **Water.** 18.01535, with 0.00026 for two causes and 0.00024 for three atoms. The oxygen gives 0.00021 and the two hydrogens $2 \times 0.000078 = 0.00016$.
- **Lead oxide.** 223.04 ± 0.52. The oxygen does nothing, because its square is six million times smaller.
- **In percent.** Carbon dioxide has 0.0016 percent, water 0.0015 and lead oxide 0.23 (@fig:prp-data-three-molecules).

::: figure fig:prp-data-three-molecules {fig=f3-06-data-three-molecules width=0.9}
The uncertainty of three molecular weights, in percent. Each mark on the axis is ten times the one before. Computed from the intervals of [@ciaaw2026].
:::

- **The crowd.** In our run the mean was 44.0094 and the standard deviation 0.00072. With two oxygens of their own it was 0.00065.
- **The form.** The first histogram has a flat top and straight sides (@fig:prp-data-crowd). It is the sum of two flat boxes of different widths, 0.0020 and 0.0015, and no bell. The rule of the squares does not ask for bells. It holds for each form.

::: figure fig:prp-data-crowd {fig=f3-06-data-crowd width=0.9}
Ten thousand simulated bottles of carbon dioxide, with one oxygen for each bottle. The dashed lines are the mean and one standard uncertainty on each side.
:::

What does it mean for your work? For carbon dioxide nothing at all. No balance in this book sees 0.0016 percent. For lead it is another matter, because its atomic weight depends on the mine (@sec:awt-lead). A lab that weighs lead oxide to 0.01 percent knows the grams well, and the moles 23 times worse. The largest line of its budget stands in the periodic table. It can only be made smaller by measuring the isotopes of the lead in the bottle.

## Change one thing

- Take glucose, $\ce{C6H12O6}$. Is the difference between "24 atoms" and "three causes" larger or smaller than for carbon dioxide? Say it before you compute.
- Your sugar comes from cane, and you know it. Would the interval for carbon still be the right one? What would you look for in a paper?
- Take the difference of two molecules, such as $\ce{CO2}$ and $\ce{CO}$ from the same bottle. What happens to the carbon?
