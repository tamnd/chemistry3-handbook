---
title: Which one for me?
---

Back to the shop with the nine boxes. By now you can read the names. What remains is the second line on each box: how far was it wrong?

## Fifteen reactions {#sec:lev-fifteen-reactions}

For the energy that takes a small molecule apart into its atoms there are reference values that are much better than anything in our shop. The set W4-11 has them for many molecules [@karton2011]. We took the eighteen molecules of it that this chapter needs, and wrote fifteen reactions with them: ammonia from its elements, ethanol from ethene and water, the burning of methane, and others. The page of the data has all of them. One is a ring of two carbon atoms and one oxygen atom that opens to acetaldehyde. This ring, oxirane, is poisonous and it burns [@wikipediaethyleneoxide2026]. Many of the other gases burn too, and several are poisonous, carbon monoxide among them [@epaco2026]. Here all of them are only names in an equation.

The energies by our nine methods are from the same database as the map of water [@cccbdbenergy2022]. Each method stands at the structure that it found itself. There is one exception: for ethanol CCSD(T) stands at the structure of B3LYP/6-31G*. The error is the computed energy minus the reference.

::: figure fig:lev-errors {fig=q2-02-errors-for-fifteen-reactions width=1}
The errors of nine methods for fifteen reactions, in kJ/mol. Each point is one reaction. Zero is the reference from W4-11 [@karton2011]. The errors are computed from the energies in CCCBDB [@cccbdbenergy2022].
:::

::: example ex:lev-fifteen (Mean, mean size, worst case)
*What does one row of @fig:lev-errors say?*

Take the row of B3LYP/cc-pVTZ.

*The mean.* It is +9.8 kJ/mol. Ten errors are positive and five negative, so the reaction energies come out too high more often than too low.

*The mean size.* It is 16.7 kJ/mol. About half of the errors are smaller than 8, and a few are much larger.

*The worst case.* The burning of methane is wrong by +76.3 kJ/mol. Its energy is −811.8, and B3LYP gives −735.5.

*Read it.* The next worst is the burning of hydrogen, with +58.5. Both use oxygen gas. Without these two reactions the mean size is 8.9 kJ/mol. So the row says two things: good for most, poor with $\ce{O2}$.

*What was left out.* The mean does not know which reaction is yours.
:::

Now go down the rows. HF is wrong by 135 kJ/mol in the smallest set and by 28 in cc-pVTZ. B3LYP goes from 43 to 17 with a better set, and CCSD(T) from 30 to 9.0. So the set matters as much as the method. The two best rows have no clear order. MP2 has 8.5 kJ/mol and CCSD(T) 9.0, and fifteen reactions cannot decide such a small difference. We will also see that a part of the success of MP2 is luck (@fig:lev-higher).

::: figure fig:lev-price-error {fig=q2-02-error-against-price width=1}
The mean size of the error for the fifteen reactions, against the price of a molecule of twice the size. The price counts the power of the method (@law:lev-scaling) and leaves the size of the set out. Left and low is good.
:::

If money always bought a better number, the points would fall from left to right. They do not. In the column of 16 times you find errors from 17 to 135 kJ/mol. In the column of 128 times one box has 9 and the other one 30. Nobody should buy CCSD(T)/cc-pVDZ for a reaction. The dear method finds how the electrons avoid each other, and the small set gives them no room to do it.

A mean hides the bad case, and your molecule may be the bad case. So look also at the worst one (@fig:lev-worst).

::: figure fig:lev-worst {fig=q2-02-worst-reaction-named width=1}
The largest error of each method, and the reaction where it happened.
:::

For eight of the nine it is the burning of methane. The molecule $\ce{O2}$ has two electrons that sit apart and share no bond, and most methods lose something when these find partners. If your reaction uses oxygen gas, expect the bad case.

## The same for both sides {#sec:lev-same}

A reaction energy is a small difference between large numbers (@sec:pln-what-cancels). It is good because errors cancel, and they cancel only when they are the same errors.

::: law law:lev-same-for-both (The same for both sides) {lean="none: a rule of good practice and no statement of mathematics"}
All energies of one difference come from the same method, the same set, the same grid and the same correction. If one of them changes on one side, it changes on all sides.
:::

It sounds like a rule that nobody would break. It is broken when a large molecule was "too expensive in the large set", or when a number is taken from an old table. The nonsense that comes out is large, as @fig:lev-mixing will show.

## Another question, another order {#sec:lev-other-question}

Is the best method for reactions also the best for shapes? In a reaction bonds break and form. In a turn of a chain no bond changes, and the ends of the chain come near each other and pull a little.

::: figure fig:lev-other {fig=q2-02-same-method-other-question width=1}
Eight methods, two questions. Left, the mean size of the error for our fifteen reactions. Right, the size of the error for one gap, that between the two shapes of butane. The reference for it is 2.50 kJ/mol, from the set ACONF [@goerigk2017]. A line joins the two places of one method. HF/STO-3G is not shown.
:::

The lines cross. For reactions B3LYP/cc-pVTZ and ωB97X-D/cc-pVTZ are equally good. For butane ωB97X-D is wrong by 0.15 kJ/mol, and B3LYP by 1.2, nearly half of the whole gap. In the bent shape the ends of the chain come close and pull at each other, and B3LYP does not know this pull. CCSD(T)/cc-pVDZ, a bad buy for reactions, is not bad here: 0.33 kJ/mol. One gap is a thin test, and Chapter 7 has more of them.

So "the best method" is no full sentence. The best for what?

## A choice for five tasks {#sec:lev-choice}

::: figure fig:lev-choice {fig=q2-02-choice-table width=1}
Five tasks and a first choice for each. The last column is the price of a molecule of twice the size. The error is from @fig:lev-errors where the table shows a number. The last line has words only, because no metal is in our table.
:::

**A structure.** Structures forgive much. A functional with a correction and a set like def2-SVP or def2-TZVP is enough for most molecules. Whether the hybrid pays here is doubtful: Bursch and others take one for structures only when there is a good reason [@bursch2022].

**A reaction energy.** A hybrid with the far pull, in cc-pVTZ, def2-TZVP or better, for both sides. If the molecule is small, one energy by CCSD(T) as a test.

**A pass.** Bonds are half broken there, and functionals without exchange from HF often put the pass too low. A hybrid is the safer start, and Chapter 5 shows how to test it.

**Two molecules that touch.** Nothing without a correction for the far pull. And the set needs functions that reach out, the subject of Chapter 3.

**A metal with a half filled d shell.** Ask first whether one determinant is allowed (@law:lev-one-determinant). If you do not know, no number of this chapter helps you. Q4 has a chapter on it.

You can always defend a choice in two sentences. The first one says why this method fits the question. The second one says how large its error was in a case with a known answer. If you cannot write the second sentence, make the test first (@law:pln-known-first).

## How far to trust it {#sec:lev-trust}

Our table has fifteen reactions, all with small molecules of hydrogen, carbon, nitrogen and oxygen. This is a small test. It shows large differences well: a factor of ten between two methods will not go away with more reactions. It does not decide small ones. When the mean errors of two methods differ by 1 kJ/mol, another fifteen reactions could turn their order around.

The sets matter as well. CCSD(T) in cc-pVTZ is not the best that CCSD(T) can do. For the energy of making water its error falls from 14 kJ/mol in this set to less than 1 in the largest set of @fig:lev-map. MP2 looks better in our table than it is. In the same step its error goes from +4 to −12 kJ/mol.

The energies are from a table of others. We did not run them again. We looked at the errors of all fifteen reactions, and none of them is so large that a wrong line in the table must stand behind it. And each method has its own structures, so a small part of each error belongs to the structure.

For a better answer, look at larger tests. Goerigk and others compared 217 variations of functionals on 1505 relative energies and wrote that they do not recommend several popular ones, B3LYP among them [@goerigk2017]. Liang and Head-Gordon compared 29 functionals on 137 sets of data [@liang2025]. Chapter 12 shows how such a test is made, and how to make your own.

::: check chk:lev-defend
1. @fig:lev-defend has three choices with a reason each. One of them is poor. Which one, and what would you say to its author?
2. The errors of a method for three reactions are +6, −9 and +3 kJ/mol. What are the mean, the mean size and the worst case?
3. Why is "B3LYP/def2-TZVP for the reactants, B3LYP/6-31G* for the large product" not allowed?
:::

::: figure fig:lev-defend {fig=q2-02-check-defend-a-choice width=0.95}
For question 1 of @chk:lev-defend. Three people defend a choice.
:::
