---
title: Does the sea add up?
---

**A lab on paper.** You need the tables below and a calculator or a spreadsheet. A program read the numbers of the sea from the file of the manual. For the rivers, a program typed them from a picture of the page, and each ion passed a test: the table has it in two units, and the two agree. No person has compared the numbers with the page yet.

## The question

Someone hands you a list: so much sodium, so much chloride, so much of six other ions in a litre of water. You did not see the work. Can you test the list without a laboratory?

You can. Water that stands in a bottle carries no charge that you could measure, so it holds as much plus as minus. Each ion that the analyst missed, and each number that is wrong, leaves a gap between the two sums. This is the [charge balance]{.idx} of the water.

::: lab lab:sol-charge-balance (Plus against minus) {kind=data data=sea-water-reference}

**One kilogram of sea water.** The numbers are the Reference Composition, the agreed recipe of sea water with 35.165 g of salt per kilogram [@ioc2010, Table D.3]. The table here leaves out seven solutes that have less than 0.02 g each.

| Ion | $M$, g/mol | Mass, g | Ion | $M$, g/mol | Mass, g |
| --- | --- | --- | --- | --- | --- |
| $\ce{Na+}$ | 22.990 | 10.781 | $\ce{Cl-}$ | 35.45 | 19.353 |
| $\ce{Mg^2+}$ | 24.305 | 1.284 | $\ce{SO4^2-}$ | 96.06 | 2.712 |
| $\ce{Ca^2+}$ | 40.078 | 0.412 | $\ce{HCO3-}$ | 61.017 | 0.105 |
| $\ce{K+}$ | 39.098 | 0.399 | $\ce{Br-}$ | 79.904 | 0.067 |

**One litre of two rivers, in mg.** The Mississippi at Luling Ferry is a mean over a year, from October 1964. The Amazon at Obidos is one sample, from 16 July 1963 [@hem1985, Table 3]. A dash means that the table has no number there. The conductivity of the Mississippi was 371 µS/cm, that of the Amazon 40 µS/cm.

| Ion | Mississippi | Amazon | Ion | Mississippi | Amazon |
| --- | --- | --- | --- | --- | --- |
| $\ce{Ca^2+}$ | 38 | 4.3 | $\ce{HCO3-}$ | 113 | 19 |
| $\ce{Mg^2+}$ | 10 | 1.1 | $\ce{SO4^2-}$ | 51 | 3.0 |
| $\ce{Na+}$ | 20 | 1.8 | $\ce{Cl-}$ | 24 | 1.9 |
| $\ce{K+}$ | 2.9 | - | $\ce{F-}$ | 0.3 | 0.2 |
| | | | $\ce{NO3-}$ | 2.4 | 0.1 |

**Your work.**

1. **From grams to charge.** Change each mass of the sea table to mmol. Multiply it by the number of charges on the ion.
2. **The two sums.** Add the plus side and the minus side. How large is the gap, as a percentage of all the charge?
3. **What the sea is made of.** Which part of the mass is sodium and chloride? For each magnesium ion, how many sodium ions are there?
4. **The rivers.** Do steps 1 and 2 for both. Fluoride has 18.998 g/mol and nitrate 62.004 g/mol.
5. **The gap of the Amazon.** Which side is too small? Suppose that the whole gap is the ion with the dash. How much of it would be in a litre?
6. **A second test.** For thin waters there is a rough rule: the conductivity in µS/cm is about 100 times the charge of one sign in mmol/L [@hem1985]. Does it hold for the two rivers? If it does, which side of the Amazon does it support?
7. **A river is not a thin sea.** Write the ions of the Mississippi and of the sea in order of their amounts. Would you get river water if you diluted sea water?

:::

## Compare

Do your own work first.

- **The sea.** The sums are 605.4 mmol of plus and 604.9 mmol of minus, and the gap is less than 0.1 percent. With all the 13 ions of the full table it is zero, 605.6 mmol against 605.6 mmol (@fig:sol-sea-water-balance).
- **Its salt.** Sodium and chloride have 86 percent of the mass. There are 9 sodium ions for each magnesium ion. Grams hide the magnesium (@fig:sol-grams-to-charge). Its ion is light and has two charges, so with half the mass of the sulfate it brings nearly twice the charge.
- **The Mississippi.** You get 3.66 and 3.65 mmol/L. The gap is 0.2 percent of the total.
- **The Amazon.** You get 0.383 and 0.440 mmol/L. The gap is 6.8 percent, and plus is the side that lacks it (@fig:sol-river-balance). If all of this is potassium, a litre held 2.2 mg of it. That is possible: two estimates of the mean river of the world have 1.3 mg and 2.3 mg [@hem1985].
- **The conductivity.** The rule gives about 365 µS/cm for the Mississippi, and the meter read 371. For the Amazon it gives 38 from the plus side and 44 from the minus side, and the meter read 40. So it does not decide.
- **The order.** In the sea it is chloride, sodium, magnesium, sulfate. In the Mississippi it is hydrogen carbonate, calcium, sodium, chloride. No dilution turns one into the other.

::: figure fig:sol-grams-to-charge {fig=p2-02-grams-to-charge width=1}
Six ions of 1 kg of sea water, (a) by mass and (b) by charge [@ioc2010]. The sulfate and the magnesium change places.
:::

::: figure fig:sol-sea-water-balance {fig=p2-02-sea-water-balance width=1}
The charge in 1 kg of sea water, from the Reference Composition [@ioc2010]. The dark end of the lower bar is seven small ions together, 3.2 mmol. Strontium is too small to see.
:::

::: figure fig:sol-river-balance {fig=p2-02-river-balance width=1}
The same bars for the two rivers [@hem1985]. The scale of the Amazon is nine times finer. The dark parts at the top are fluoride and nitrate; both bars of the Mississippi end within the width of a line.
:::

**What a gap tells.** For careful work on waters with 250 to 1000 mg of solids in a litre, Hem allows 1 or 2 percent of the total, and more for thin waters [@hem1985]. The Mississippi passes. The Amazon is a thin water with a hole in its table. Potassium is the first suspect, and an error in hydrogen carbonate, which has seven tenths of the minus side, would look the same.

**What a closed balance does not tell.** The sea closes to the last digit, and no measurement is that good. The authors made the recipe so, because a recipe with a charge makes no sense. Old river analyses have a trap of the same kind. Before about 1960 many laboratories did not measure sodium. They wrote down the amount that closed the gap [@hem1985]. Such an analysis passes your test always, and the test says nothing about it. Two errors can cancel, too. So a gap says that something is wrong, and no gap says only that this test found nothing.

## Change one thing

- Leave the magnesium out of the sea. How large is the gap now? Do the same with the bromide. Which missing ion could you detect with a limit of 2 percent?
- Exchange two digits in one number of the Mississippi, as a tired person would. Does the balance find it?
- Find the analysis on a bottle of mineral water and test it. The labels often leave out ions, and the numbers can be rounded.
- The file `data/P2/rivers-hem-1985/extract/rivers.csv` has two estimates of the mean river of the world. In one of them a number in mg/L and its partner in charge do not fit. Which one?
