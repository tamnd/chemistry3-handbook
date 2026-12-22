---
title: Thirty-Six Molecules under One Line
---

**A lab on paper.** You need the table below, a sheet of squared paper and a ruler. The formulas come from the records of PubChem [@pubchem2026]. A program compared them, and no person has checked the table or done the lab yet.

## The question

A carbon chain without a ring and without a double line holds $2C + 2$ hydrogens, and @sec:ske-ledger says that oxygen cannot add one. That was an argument on paper. Do 36 real substances keep to it? And can you see from a cloud of points which molecules have rings in them, before you have drawn one?

::: lab lab:ske-hidden (Who lies far below the line?) {kind=data data=f4-names}

**The table.** These are the organic substances among the sixty of the last chapter of this volume. They keep their numbers from that list.

| No. | Substance | Formula | No. | Substance | Formula |
| --- | ----------------- | ----------- | --- | ----------------- | ----------- |
| 25 | butane | $\ce{C4H10}$ | 43 | (+)-carvone | $\ce{C10H14O}$ |
| 26 | 2-methylpropane | $\ce{C4H10}$ | 44 | toluene | $\ce{C7H8}$ |
| 27 | 2,2,4-trimethylpentane | $\ce{C8H18}$ | 45 | naphthalene | $\ce{C10H8}$ |
| 28 | ethene | $\ce{C2H4}$ | 46 | sodium benzoate | $\ce{NaC7H5O2}$ |
| 29 | ethanol | $\ce{C2H6O}$ | 47 | salicylic acid | $\ce{C7H6O3}$ |
| 30 | propan-2-ol | $\ce{C3H8O}$ | 48 | aspirin | $\ce{C9H8O4}$ |
| 31 | glycerol | $\ce{C3H8O3}$ | 49 | paracetamol | $\ce{C8H9NO2}$ |
| 32 | menthol | $\ce{C10H20O}$ | 50 | ibuprofen | $\ce{C13H18O2}$ |
| 33 | acetic acid | $\ce{C2H4O2}$ | 51 | caffeine | $\ce{C8H10N4O2}$ |
| 34 | citric acid | $\ce{C6H8O7}$ | 52 | theobromine | $\ce{C7H8N4O2}$ |
| 35 | lactic acid | $\ce{C3H6O3}$ | 53 | nicotinic acid | $\ce{C6H5NO2}$ |
| 36 | stearic acid | $\ce{C18H36O2}$ | 54 | glucose | $\ce{C6H12O6}$ |
| 37 | ethyl acetate | $\ce{C4H8O2}$ | 55 | sugar | $\ce{C12H22O11}$ |
| 38 | acetone | $\ce{C3H6O}$ | 56 | vitamin C | $\ce{C6H8O6}$ |
| 39 | vanillin | $\ce{C8H8O3}$ | 57 | alanine | $\ce{C3H7NO2}$ |
| 40 | cinnamaldehyde | $\ce{C9H8O}$ | 58 | sodium glutamate | $\ce{NaC5H8NO4}$ |
| 41 | limonene | $\ce{C10H16}$ | 59 | vitamin A | $\ce{C20H30O}$ |
| 42 | (−)-carvone | $\ce{C10H14O}$ | 60 | urea | $\ce{CH4N2O}$ |

**Your work.**

1. **Guess.** Will the points lie along a line, or fill a field? Which substance will lie farthest below $2C + 2$?
2. **The points.** Draw one axis for the carbons, from 0 to 20, and one for the hydrogens, from 0 to 42. Put in a point for each substance and write its number beside it.
3. **The line.** Draw the line $H = 2C + 2$. Which substances lie on it? Is there one above?
4. **The gap.** Read for each point how many hydrogens it lies below the line. Write down all substances with a gap of ten or more. What do most of them have in common?
5. **Half the gap.** Divide the gaps by two. For which substances is the result not a whole number? Look at their formulas.
6. **The impostor.** One substance on the line has a double bond all the same. Find it with @eq:ske-unsaturation.
7. **Two on one point.** Where do two substances share a point? Which of these pairs have the same formula?

:::

## Compare

Draw your own graph first, and then look at @fig:ske-under-the-line.

::: figure fig:ske-under-the-line {fig=f4-05-hydrogens-under-the-line width=1}
The 36 substances on 28 points. Eight of the points hold two substances each.
:::

- **On the line.** There are seven: butane, 2-methylpropane, 2,2,4-trimethylpentane, ethanol, propan-2-ol, glycerol and urea. No substance of the table lies above it. One with nitrogen could: methylamine, $\ce{CH5N}$, has one carbon and five hydrogens.
- **Far below.** Eight substances have a gap of ten or more.

| Substance | Gap | Rings and extra bonds | Benzene rings |
| -------------------- | ------ | ------- | ------- |
| naphthalene | 14 | 7 | two, joined |
| cinnamaldehyde | 12 | 6 | one |
| aspirin | 12 | 6 | one |
| vitamin A | 12 | 6 | none |
| sodium benzoate | 11 | 5 | one |
| vanillin | 10 | 5 | one |
| salicylic acid | 10 | 5 | one |
| ibuprofen | 10 | 5 | one |

- **What they share.** A benzene ring costs eight hydrogens at one stroke, and seven of the eight have at least one. Vitamin A gets there on another road, with five double bonds along its path and one ring (@fig:ske-retinol). So a large gap says "many rings or double bonds". It does not say "benzene".
- **Halves.** You get no whole number for sodium benzoate, paracetamol, nicotinic acid and alanine. Each has one N or one Na. A nitrogen brings a place for one more hydrogen, and a sodium ion stands where a hydrogen could be. The graph knows neither, and @eq:ske-unsaturation has a place for the nitrogen. Count the sodium as a hydrogen.
- **Two errors that cancel.** Sodium glutamate has one N and one Na. Its gap of 4 gives the right number, 2, by luck.
- **The impostor** is urea. With two nitrogens its number is $(2 + 2 + 2 - 4)/2 = 1$, and that is the C=O in its middle. Caffeine and theobromine hide more: half the gap is 4, and the number is 6.
- **Two on one point.** Butane and 2-methylpropane have one formula, and so have the two carvones. The other six pairs differ in their O or N: ethene and acetic acid, propan-2-ol and glycerol, acetone and lactic acid, citric acid and vitamin C, toluene and theobromine, cinnamaldehyde and aspirin.

What did the graph give you that the equation did not? With one look you see that no point crosses the line. That is a test on 36 substances and not a proof. You also see whom to ask first when you look for rings. And it warned you: a graph of two numbers is blind for the third, and here the third is nitrogen.

## Change one thing

- Put $C$ on one axis and $(2C + 2 + N - H - X)/2$ on the other, with the sodium counted as a hydrogen. Who leaves the bottom of the graph now?
- Draw the line on which cyclohexane, menthol and stearic acid lie. How far is it from the first one, and why can a chain and a ring lie on the same line?
- Read ten names of substances on labels in your kitchen or your bathroom, and look up their formulas on the pages of PubChem. Do they stay below the line? You need only the labels, so every packet and bottle stays closed. If you are a child, leave cleaning products and medicines to an adult.
