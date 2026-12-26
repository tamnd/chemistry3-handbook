---
title: Thirteen temperatures
---

**A lab on paper.** You need the table below and a spreadsheet, or a calculator and some patience. There is no home lab in this chapter. The voltage of a kitchen cell changes more from the dirt on its metal than from ten degrees, and so it would teach you nothing about entropy.

## The question {#sec:ent-the-question}

How much do you know about a reaction from thirteen voltages, and which end of the table holds which number?

::: lab lab:ent-one-cell-many-temperatures (One cell, many temperatures) {kind=data data=P2/bates-bower-1954 materials=none}

The table has the standard voltage of the cell with hydrogen and silver chloride [@bates1954]. The hydrogen has 1 atm.

| $t$, °C | $E^\circ$, mV | $t$, °C | $E^\circ$, mV |
| --- | --- | --- | --- |
| 0 | 236.55 | 35 | 215.65 |
| 5 | 234.13 | 40 | 212.08 |
| 10 | 231.42 | 45 | 208.35 |
| 15 | 228.57 | 50 | 204.49 |
| 20 | 225.57 | 55 | 200.56 |
| 25 | 222.34 | 60 | 196.49 |
| 30 | 219.04 | | |

**With a calculator.** Three rows are enough.

1. Take the rows of 10, 25 and 40 °C. The slope at 25 °C is the last voltage minus the first, over 30 K. Compute $\Delta S^\circ$.
2. The bend is $(E_{10} + E_{40} - 2E_{25})/(15\ \text{K})^2$. Compute $\Delta C_p^\circ$ with @eq:ent-heat-capacity.
3. Compute $\Delta G^\circ$ and $\Delta H^\circ$ at 25 °C.

**With a spreadsheet.** Take all rows.

4. Fit a straight line. Draw what is left. Do you see the bow?
5. Fit a curve of second degree in $x = t - 25$ °C. Compute the four quantities at 25 °C.
6. Before you go on, write down which quantity will move most when you leave out one end of the table.
7. Leave out 0, 5 and 10 °C and fit again. Then leave out 50, 55 and 60 °C instead.
8. Add 1 mV to one voltage of your choice. Which quantities notice it?
:::

Do your own work first. The rest of the page has our results.

## Compare {#sec:ent-compare}

**Three rows.** The slope is $(212.08 - 231.42)/30 = \qty{-0.6447}{mV/K}$, so $\Delta S^\circ = \qty{-62.2}{J/(K.mol)}$. The bend is $-1.18/225 = -0.00524$ mV/K², so $\Delta C_p^\circ = \qty{-151}{J/(K.mol)}$. With $\Delta G^\circ = -21.45$ you get $\Delta H^\circ = \qty{-40.0}{kJ/mol}$. Three rows and a calculator are within one percent of the tables, but for the bend.

**All rows.** At 25 °C the four quantities are −21.46 kJ/mol, −62.0 J/(K mol), −39.9 kJ/mol and −162 J/(K mol).

::: figure fig:ent-ends-left-out {fig=p7-06-ends-left-out width=1}
What happens to the entropy and to the heat capacity when some rows are left out. Each dot is one new fit of second degree. The lines are the values from all thirteen rows. Calculated from [@bates1954].
:::

**The ends.** Without the cold end the heat capacity is −151, and without the hot end −172 J/(K mol). The entropy moves by 0.6 and 0.1 J/(K mol). The two ends pull the bend, as your hands pull at the ends of a bow. In the middle of the table nobody can feel the bend.

**One bad reading.** With 1 mV too much at 0 °C the heat capacity loses 25 of its 162 J/(K mol), and the entropy moves by 1.1. With 1 mV too much at 30 °C the entropy moves by 0.3.

::: figure fig:ent-entropy-with-temperature {fig=p7-06-entropy-with-temperature width=1}
The entropy of the reaction from pairs of neighbours in the table, five degrees apart. The line comes from the curve of second degree. The bars show an error of 0.03 mV in each voltage. Calculated from [@bates1954].
:::

**Neighbours.** You can also skip the fit and take each pair of neighbours. This gives twelve entropies, from −47 at the cold end to −79 J/(K mol) at the hot one. They jump by some units, because 0.03 mV in 5 K is already 0.8 J/(K mol). The curve is worth its trouble: it lets all rows speak about one number.

Were the thirteen voltages smoothed along the temperature? The page of Chapter 5 was smoothed, so the question is fair. Here the authors worked out each temperature by itself. Beside their values they print a formula for all temperatures, and up to 60 °C the two differ by as much as 0.08 mV [@bates1954, Table 1]. So the small jumps in @fig:ent-entropy-with-temperature come from the work with real cells.

## Change one thing {#sec:ent-change-one-thing}

- Take only four rows: 0, 20, 40 and 60 °C. How far do you get?
- Compute the four quantities at 50 °C in the place of 25 °C. Which one changes most in percent?
- The table goes on: 187.82 mV at 70, 178.73 at 80, 169.52 at 90 and 165.11 at 95 °C. Does your curve hit them? What does this say about the use of a curve outside its data?
