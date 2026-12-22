---
title: What "none" means
---

**A lab on paper.** You need a computer with a spreadsheet, and no substance at all. No person has tested this page yet. A program computed the numbers under "Compare".

## The question

Section 1 of this chapter says that the pictures are kinds and not grades. It gives two substances as examples. Two are not many. What do you find when you count more than two hundred?

And there is a second question, which is the harder one. For more than half of the substances the common list of the European Union has no entry. What does this silence mean?

::: lab lab:lbl-registry-count (Two hundred and sixty-two labels) {kind=data data=ghs-registry}

**Get the table.** It is the file `data/F2/ghs-registry/extract/registry.csv` in the folder of this series. It has one row for each of the 262 substances that the series used on 23 December 2026. The columns are the name, the kind of substance, the number of its entry in the common list, the signal word, the pictures and the statements [@clp2026, Annex VI]. Where the list has no entry, the column `entry` says "none".

Write down two guesses before you open it. The share of substances with an entry: ______ percent. The picture that comes up most often: ______

**Your work.**

1. **With and without.** Count the rows with an entry and the rows with "none".
2. **The words.** How many of the entries have Danger, and how many have Warning?
3. **The pictures.** Count for each of the nine pictures how many entries have it.
4. **The families.** For each entry, look at the first digit of its H codes. How many entries have at least one code of family 2, of family 3, of family 4? Why is the sum larger than the number of entries?
5. **Grades after all?** Sort the entries by the number of their pictures. What share has Danger among those with one picture, with two, with three, with four or five? Then find a reason.
6. **The silence.** Take the rows with "none" and sort them by the column `kind`. Then pick ten of them with your eyes closed and ask for each: is this harmless, or has nobody written an entry?

:::

## Compare

Finish your own count first.

**With and without.** There are 108 entries and 154 rows with "none". So the common list covers 41 percent of these substances.

**The words.** Danger stands on 86 entries and Warning on 22. If you concluded that four of five chemicals are dangerous, look at who made the table. The authors of a chemistry course took what they needed, and an acid or a gas that burns has more to show than sand. The table tells you about this choice, and not about all chemicals.

**The pictures.** @fig:lbl-lab-pictures has the counts. The exclamation mark leads with 44, and corrosion follows with 40. The exploding bomb is missing.

::: figure fig:lbl-lab-pictures {fig=f2-02-lab-pictures width=1}
How often each picture stands on the 108 entries. One entry can have up to five.
:::

**The families.** Family 2 is in 46 entries, family 3 in 95 and family 4 in 38. The sum is 179, because one substance can burn, hurt the skin and harm a fish.

**Grades after all?** Here the count has a surprise, and @fig:lbl-lab-words shows it. With one picture, 13 of 30 entries have Danger. With two it is 26 of 30, with three 31 of 32, and with four or five it is all 16. So a bottle with more pictures *does* have the word Danger more often.

::: figure fig:lbl-lab-words {fig=f2-02-lab-words width=1}
The signal word against the number of pictures on the label.
:::

Was Section 1 wrong, then? No, and the reason is in Section 2. When a bottle has several hazards, the stronger word wins. Each picture is one more chance that some hazard asks for Danger. Throw four coins, and you get at least one head more often than with one coin. No coin has become better by that.

What you may say is this: over many bottles the two go together. For the *one* bottle in front of you the count tells you nothing. Sodium hydroxide and concentrated sulfuric acid are both among the 13 with one picture. Naphthalene, the old smell of moth balls, has three pictures and the word Warning.

**The silence.** Of the 154 rows with "none", 23 are ions, for example nitrate and chloride. Nobody can sell a bottle of an ion by itself, so an entry could not exist. Others are as mild as you expect: water, argon, table salt, sugar. And then there is ozone. The common list has no entry for it, and nearly all suppliers who reported it write "Fatal if inhaled" [@pubchem2026, compound 24823]. Aspirin has no entry either, and 96 percent of the suppliers who gave a statement for it chose "Harmful if swallowed" [@pubchem2026, compound 2244].

For sugar the same page has 442 reports, and 423 of them say that it meets no class [@pubchem2026, compound 5988]. This is what a real "nothing found" looks like: many people looked, and nearly all of them say so.

So "none" can mean three things: there is no such bottle, somebody has looked and found nothing, or nobody has written it down. The word is the same for all three. Which one it is you find out on the data sheet, and not in the list.

## Change one thing

Take out the 16 entries with four or five pictures and do step 5 again. Then take only the entries whose codes are all in family 3. Does the share of Danger still rise with the number of pictures? Write down what you expect before you count.
