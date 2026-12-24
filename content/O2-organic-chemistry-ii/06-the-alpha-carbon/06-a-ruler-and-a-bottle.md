---
title: A Ruler and a Bottle
---

Two labs for this chapter. The first one needs paper and scissors, and it gives you a ruler that computes for you. The second one is a desk lab with a measured spectrum: you find the share of enol in three ways, and one of them is bad.

## A ruler of shares {#sec:alp-ruler}

**Not yet tested by a person.** We have computed the marks and the eight answers with a program. No person has cut out this ruler yet.

These are the eight pairs that you will ask the ruler about. They stay on paper.

| No. | Base | C−H acid |
| --- | -------------------- | -------------------- |
| 1 | ethoxide | ethanal |
| 2 | ethoxide | acetone |
| 3 | ethoxide | ethyl acetate |
| 4 | ethoxide | ethyl 3-oxobutanoate |
| 5 | ethoxide | pentane-2,4-dione |
| 6 | phenoxide | pentane-2,4-dione |
| 7 | phenoxide | ethyl 3-oxobutanoate |
| 8 | the amide base | ethyl acetate |

::: lab lab:alp-ruler-of-shares (Two strips instead of a calculator) {kind=home kit=kitchen materials=none}

Take half an hour. You need one sheet of stiff paper, a ruler, a pencil, and a pair of scissors.

::: safety

- **Eyes:** paper and scissors need no safety glasses. They are for every lab in which something can splash or break.
- **Scissors:** sit down while you cut, and keep the points away from you and from others. A child under six does not take part, and an adult helps younger children with the cutting.
- **If something goes wrong:** press a clean cloth on a cut. If it does not stop bleeding, call the emergency number of your country.
- **Throw away:** the snippets go into the waste paper.

:::

**The strips.** @fig:alp-ruler has both. Cut two strips from the long side of the sheet, each 3 cm wide.

1. *The strip of acids.* Draw a line of 28 cm and make a mark at each centimetre. Write the numbers from 8 to 36 at the marks, one for each centimetre. Now enter the C−H acids of the table in @sec:alp-push above the line, each at its place. Pentane-2,4-dione is at 8.95 and ethyl acetate at 25.6.
2. *The strip of shares.* Draw a line of 16 cm with a mark in the middle. Write "50 %" there and draw a long arrow. To the *left* of the arrow write 76 %, 91 %, 97 % and 99 % at 1, 2, 3 and 4 cm, and 99.9 % at 6 cm. To the *right* write 24 %, 9 %, 3 % and 1 % at 1, 2, 3 and 4 cm, and 0.1 % at 6 cm.

**Your work.** To ask for a base, lay the long arrow at the number of *its* acid: 15.9 for ethoxide, 9.99 for the phenoxide ion, 36 for the amide base. Then look for the C−H acid on the first strip, and read the share of enolate beside it. Do it for the eight pairs of the table above, and write down each share.

:::

::: figure fig:alp-ruler {fig=o2-06-ruler-of-shares width=1}
The two strips. The arrow stands at 15.9, the number of ethanol, so the ruler is set for ethoxide. Acetone is 3.4 cm to the right of the arrow. There the lower strip has about 2 %.
:::

**Compare.** From @eq:alp-share come 28 %, 2.0 %, 0.0014 %, 99.8 %, 99.97 %, 77 %, 31 % and 99.999 %. The ruler gives you the first two and the four from 4 to 7 to about one percent. In pairs 3 and 8 the acid lies outside the lower strip. This is an answer too: "less than 0.01 %" and "more than 99.99 %".

**Why does it work?** A difference of two numbers is a distance on the strip, and the share depends on the difference and on nothing else. So one strip serves each pair. The old slide rules of engineers worked by the same idea.

**What it does not tell.** The ruler is for equal amounts of base and acid. And it trusts numbers that were measured in different liquids. For an acid near 9 and one near 36 no single liquid is right for both.

**Change one thing.** Where is the arrow when exactly one tenth of the acetone is an enolate? Read from the strip which number the acid of the base has. Then check with @eq:alp-share. (It is near 17.4.)

## Two forms in one bottle {#sec:alp-bottle}

**Not yet tested by a person.** The areas are ours, from an open file. No reader has worked through this page yet.

::: lab lab:alp-two-forms-one-bottle (How much enol is in the tube?) {kind=data data=acac-proton-spectrum}

You need the two tables, a pencil and a calculator. Nothing is mixed or opened.

**The first tube.** It holds ethyl 3-oxobutanoate in $\ce{CDCl3}$ at 25 °C. The spectrum was measured at 500 MHz and is an open record [@bmrb2026]. We added up the areas from the file and set that of the keto $\ce{CH2}$ to 2.00. (The record names the sodium salt as the product in the bottle. The lines are those of the free ester.)

| Shift in ppm | Which H | Form | H atoms | Area |
| ------------ | ---------------------------- | -------- | ------- | ------ |
| 12.12 | OH | enol | 1 | 0.066 |
| 4.98 | CH at C=C | enol | 1 | 0.064 |
| 4.21 | $\ce{OCH2}$ | both | 2 | 2.08 |
| 3.46 | $\ce{CH2}$ between two C=O | keto | 2 | 2.00 |
| 2.28 | $\ce{CH3}$ beside C=O | keto | 3 | 2.79 |
| 1.96 | $\ce{CH3}$ at C=C | enol | 3 | 0.269 |

1. Divide each area by its number of H atoms. Which lines tell of the enol, and which of the keto form?
2. Compute the share of enol from the CH at 4.98 and the $\ce{CH2}$ at 3.46.
3. Compute it again from the OH and the same $\ce{CH2}$, and then from the two $\ce{CH3}$ lines.
4. A friend has another way. The $\ce{OCH2}$ counts *all* molecules, and the $\ce{CH2}$ at 3.46 counts the keto form. So the enol is the difference. Compute the share in this way.
5. Which of the four results do you trust least? Look at the areas that should be equal and are not.

**The second tube.** For pentane-2,4-dione there is an open picture of a spectrum at 300 MHz [@commonsacac2020]. We could read only the *heights* of the lines from it, in units of its own. The page of the picture does not name the solvent.

| Shift in ppm | Which H | Form | H atoms | Height |
| ------------ | ---------------------------- | -------- | ------- | ------ |
| 5.32 | CH at C=C | enol | 1 | 35.2 |
| 3.40 | $\ce{CH2}$ between two C=O | keto | 2 | 11.0 |
| 2.01 | two $\ce{CH3}$ beside C=O | keto | 6 | 36.3 |
| 1.82 | two $\ce{CH3}$ | enol | 6 | 95.7 |

6. Use the heights as if they were areas. Compute the share of enol from the CH and the $\ce{CH2}$, and then from the $\ce{CH3}$ lines.
7. The table of @sec:alp-ring-of-hydrogen has 85 % in $\ce{CDCl3}$. Which pair of lines comes nearer? Why can a height mislead where an area does not?

:::

**Compare.** For the first tube, question 2 gives $0.064/(0.064 + 1.00) = 6.0\ \%$. The OH gives 6.2 %. The $\ce{CH3}$ lines give $0.090/(0.090 + 0.93) = 8.8\ \%$. The difference of question 4 gives $(2.08 - 2.00)/2.08 = 3.8\ \%$. So the answer is "about 6 %, and between 4 and 9".

The way of the friend is the bad one, although his idea is right. He subtracts two large areas that are almost equal. The $\ce{CH3}$ at 2.28 should have the area 3.00 and has 2.79, so an area in this table can be wrong by 7 %. With an error of 7 % in 2.08 the difference could be zero, or it could be almost three times as large. A small share needs a line of its *own*. Never look for it as the difference of two large numbers.

For the second tube the CH and the $\ce{CH2}$ give $35.2/(35.2 + 5.5) = 86\ \%$, and the $\ce{CH3}$ lines give $95.7/(95.7 + 36.3) = 72\ \%$. The two do not agree. A line can be tall and thin or low and wide with the same area, and the height sees only the first. That the first pair gives nearly 85 % is good luck as much as good data.

**What it shows.** Both substances have a C−H between two C=O groups. The dione is an enol to about 85 %, and the ester to about 6 %, in the same solvent. Why? In the ester the second C=O already takes the pair of an oxygen atom. So the cloud of the enol gains less from it, and it is a weaker partner for the hydrogen bond. It is the push of @sec:alp-push once more.

**Change one thing.** What would you expect for the ester in water? Decide the direction from the table in @sec:alp-ring-of-hydrogen first. A measured value is in the literature, and we have not read it, so we print none.
