---
title: Six Lines from Five Labels
---

**A lab on paper.** You need the table below and a calculator. The masses come from the labels of five bottles of iron tablets, as they stand in a public library of labels. A program took them out of the files, and they were typed a second time. The two typings are the same. No person has compared them with the labels yet, and no person has done the lab.

## The question

A label says how much salt is in a tablet and how much iron. It gives a name for the salt and no formula. Can you find the formula from two masses? And does each label use its words as a chemist would?

::: lab lab:sal-tablets (Which salt is in the tablet?) {kind=data data=iron-labels}

You need no tablet for this lab. If there is a bottle at home, leave it closed and out of the reach of children, because too much iron is a poison. The words are all here.

**The table.** Each row is one line of a label. Rows A and B come from the same one [@dailymed2021], and the other rows from four more [@dailymed2026; @dailymed2026a; @dailymed2015; @dailymed2010].

| Row | Salt, as the label calls it | Salt, mg | Iron, mg |
| --- | --- | --- | --- |
| A | dried ferrous sulfate | 202 | 65 |
| B | ferrous sulfate | 325 | 65 |
| C | ferrous sulfate | 324 | 65 |
| D | ferrous gluconate | 324 | 38 |
| E | ferrous fumarate | 325 | 106 |
| F | dried ferrous sulfate | 325 | 65 |

**The suspects.** Ferrous is the old word for iron(II). Gluconate, $\ce{C6H11O7-}$, and fumarate, $\ce{C4H2O4^2-}$, are ions of acids from living things. Carbon has 12.011 g/mol.

1. $\ce{FeSO4}$
2. $\ce{FeSO4*H2O}$
3. $\ce{FeSO4*7H2O}$
4. $\ce{Fe(C6H11O7)2}$
5. $\ce{Fe(C6H11O7)2*2H2O}$
6. $\ce{FeC4H2O4}$

**Your work.**

1. **The share.** Compute the share of iron in each row, in percent.
2. **The room of the rounding.** The labels give whole milligrams. So 65 mg can be anything from 64.5 to 65.5 mg, and 202 mg anything from 201.5 to 202.5 mg. Compute the smallest and the largest share for each row.
3. **The suspects.** Compute the molar mass and the share of iron for the six formulas.
4. **The match.** Which formula lies inside the room of each row? Two rows have no match, but in each a formula is near. Which rows are they?
5. **Two that look alike.** Two of the six formulas have nearly the same share. Which two? What tells them apart on the label?
6. **The word "dried".** Suppose that the powder of row A is $\ce{FeSO4}\cdot n\,\ce{H2O}$. Find $n$ from the share, with its smallest and its largest value.
7. **The odd row.** Take row F at its word. How much iron would be in 325 mg of a dried salt with one water? Which word or which number of the label do you believe?

:::

## Compare

Finish your own work first. @fig:sal-label-shares has all rows and all suspects.

::: figure fig:sal-label-shares {fig=f4-03-label-shares width=1}
The share of iron on six lines of labels, with the room that the rounding leaves. The vertical lines are the shares of the six formulas.
:::

| Row | Share, % | Smallest | Largest | Formula | Its share, % |
| --- | ------- | ------- | ------- | --------------- | -------- |
| A | 32.2 | 31.9 | 32.5 | near $\ce{FeSO4*H2O}$ | 32.87 |
| B | 20.0 | 19.8 | 20.2 | $\ce{FeSO4*7H2O}$ | 20.09 |
| C | 20.1 | 19.9 | 20.3 | $\ce{FeSO4*7H2O}$ | 20.09 |
| D | 11.7 | 11.6 | 11.9 | $\ce{Fe(C6H11O7)2*2H2O}$ | 11.58 |
| E | 32.6 | 32.4 | 32.8 | near $\ce{FeC4H2O4}$ | 32.87 |
| F | 20.0 | 19.8 | 20.2 | $\ce{FeSO4*7H2O}$ | 20.09 |

- **The water that no label names.** Rows B, C and D fit a hydrate and not the salt without water. No word on the labels says so. The rules for food in the United States do: there, ferrous gluconate is the name of the dihydrate [@cfr2023, section 184.1308].
- **Two that look alike.** $\ce{FeSO4*H2O}$ has 169.916 g/mol and $\ce{FeC4H2O4}$ has 169.901 g/mol. Each has one iron, so their shares agree to four digits. No balance can tell them apart in this way. Only the name on the label does.
- **Row E.** The largest share of this row is 32.82 percent, a hair below 32.87. In 325 mg of a pure salt you would have 106.8 mg of iron, which rounds to 107 and not to 106. A label may leave out the last digit instead of rounding it, or the powder may not be all salt. The numbers cannot decide.
- **The word "dried".** From the share you get $n = 1.2$, and the rounding lets it run from 1.1 to 1.3. No crystal has 1.2 waters for each iron ion. A *mixture* can have it. The same rules say that dried ferrous sulfate is mostly the salt with one water, with varying amounts of a salt with four [@cfr2023, section 184.1315]. Seven parts with four waters among 93 parts with one give 1.2.
- **Row F.** At its word, 325 mg of a dried salt with one water would hold 107 mg of iron, and the label says 65. With seven waters it fits. So the number is right for the crystals, and the word "dried" is in the wrong place, or the tablet holds about 200 mg of dried salt that *stands for* 325 mg of crystals. The label does not say which.

What have you done here? You had two masses and a name, and you found a formula. In three rows you found water that the label keeps to itself, and in one a word that does not fit its number. The mass of iron is the number on which the labels A, B, C and F agree. This is why @sec:sal-tablet told you to look at the iron, and to leave the question of who needs it to a doctor or a pharmacist.

## Change one thing

- Suppose that a label gave 65.0 mg and 202.0 mg, each good to a tenth of a milligram. How narrow would the room for $n$ be?
- A tablet must hold 65 mg of iron, from iron(II) fumarate. How many milligrams of the salt go into it?
- Which of the six formulas would give the smallest tablet for the same iron, if nothing but the salt were in it? How many milligrams would it save against row B?
