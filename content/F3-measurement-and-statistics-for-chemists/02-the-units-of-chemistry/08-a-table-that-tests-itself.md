---
title: A table that tests itself
---

**A lab on paper.** You need a computer with a spreadsheet. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

The Mississippi of this chapter comes from a table in an old report [@hem1985, Table 3]. The table has four waters: one sample from the Amazon, the Mississippi, and two estimates of the mean river of the world, from 1963 and from 1979. Each ion stands there twice, once in mg/L and once in meq/L. Why would anybody print the same thing twice?

One reason is comfort. But a table with everything in two units has a second use that its author may not have planned. One factor leads from the one number to the other, and you know the factor. So each row can be tested, decades later, by a person who has never seen the water. Is there a wrong number in the table?

Write down what you expect before you open the file: of the 32 pairs, ______ will not fit.

::: lab lab:usi-rivers (A table that tests itself) {kind=data data=rivers-hem-1985}

**Get the table.** It is `data/P2/rivers-hem-1985/extract/rivers.csv` in the files of this book. Each line has the river, the ion, its charge, the mg/L and the meq/L. In four places the word `nan` stands for an empty box in the report. Nobody gave a value there, and it does not mean zero.

**Part one, the test.**

1. **The factor.** Beside each ion write its molar mass: Ca 40.08, Mg 24.305, Na 22.99, K 39.10, $\ce{HCO3-}$ 61.02, $\ce{SO4^2-}$ 96.06, Cl 35.45, F 19.00, $\ce{NO3-}$ 62.00 g/mol. Write down with units how you get from mg/L to meq/L.
2. **Compute.** Make a new column with your own meq/L from the mg/L.
3. **Compare.** Make one more column: printed meq/L minus your meq/L, times 1000. This is the difference in units of the last printed digit.
4. **Decide.** Suppose that the author began with the printed mg/L, as you did, and rounded only the result. How large may the difference be then? Mark each row where it is larger.

**Part two, the suspects.**

5. **Backwards.** For each marked row go the other way: which mg/L belongs to the printed meq/L? To which number would you round it?
6. **A witness.** The charges in a water must balance. Add up the plus charges and the minus charges of the marked water, once with the printed numbers and once with yours. Which fits better? Is the answer strong enough to convict somebody?
7. **A story.** Find one single thing that the author could have done that explains all marked rows. Which other rows would look strange if your story were right?

**Part three, what the unit leaves out.**

8. **Silica.** The file `other.csv` beside the first one has the silica of the four waters, $\ce{SiO2}$ with 60.08 g/mol. Compute its mmol/L in the Amazon and find its place among the ions of the Amazon by count. In which of the three units mg/L, mmol/L and meq/L would nobody ever notice that it is there?

:::

## Compare

Do your own work first.

**The test.** A difference of 0.5 in the last digit is the most that one rounding of the result can do. Of the 32 pairs, 30 stay inside it, and @fig:usi-table-test shows all of them. Two do not, and both belong to the mean river of 1963. The nitrate is too high by 0.9 of the last digit, and the sulfate by 10.

::: figure fig:usi-table-test {fig=f3-02-table-test width=1}
Printed meq/L minus the meq/L that follow from the printed mg/L, in units of the last printed digit. Each dot is one ion in one water. The band is what one rounding of the result allows. Data: `data/P2/rivers-hem-1985`, from [@hem1985, Table 3].
:::

**Backwards.** The printed 0.239 meq/L of sulfate are 11.5 mg/L, and the table has 11. The printed 0.017 meq/L of nitrate are 1.05 mg/L, and the table has 1.

**The witness.** With the printed numbers the river of 1963 has 1.419 meq/L of plus and 1.427 meq/L of minus. With ours the minus side is 1.416. Both balances are good to one percent. Hem allows 1 or 2 percent for careful work, and more for a water as thin as this one [@hem1985, page 164]. The witness saw nothing.

**The story.** Suppose that the author had 11.48 mg/L of sulfate and 1.05 mg/L of nitrate, or numbers near them. Suppose that he changed them into meq/L first and shortened them to 11 and 1 only afterwards, for the table. Then both marks are explained at once, and no number is wrong (@fig:usi-two-roads-to-a-table). The other rows of this river fit too. Is this what happened? We do not know. The report names its source for these numbers, a work by Livingstone of 1963, and we have not read it. If you find it in a library, look up the sulfate.

So the test has found something, and it is not a mistake in the river. It is a trace of the way in which a table was made. Somebody who uses the 11 mg/L gets a sulfate that is 4 percent smaller than somebody who uses the 0.239 meq/L, and both cite the same page.

::: figure fig:usi-two-roads-to-a-table {fig=f3-02-two-roads-to-a-table width=1}
Our story for the sulfate of 1963. Both printed numbers can come from one value by an honest road, and still they do not fit each other. The 11.48 mg/L are supposed. No source that we have read gives them.
:::

**What the unit leaves out.** The Amazon has 7.0 mg/L of silica, which is 0.117 mmol/L. By count this is the second place, after hydrogencarbonate with 0.311 and before calcium with 0.107. In meq/L it has no place at all, because it carries no charge. A balance of charges can be perfect, and nearly a fifth of the dissolved mass can be missing from your list.

## Change one thing

- Put a mistake into the table: exchange two digits in one mg/L, as a tired person would. Let a friend find it. Does the test find *each* such mistake?
- The label on a bottle of mineral water gives only mg/L. Which test is left for it, and what does it find? @exr:usi-stained-label has one.
- Compare the two mean rivers of 1963 and 1979 ion by ion. Which ion differs most, as a fraction? The rivers did not change by that much. What else can make two estimates differ?
