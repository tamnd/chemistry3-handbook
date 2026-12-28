---
title: Which one for me?
---

Back to the shop with the eleven boxes. By now you can read the names. What remains is the second line on each box: how far was it wrong?

## Fifteen reactions {#sec:lev-fifteen-reactions}

For the energy that takes a small molecule apart into its atoms there are reference values that are much better than anything in our shop. The set W4-11 has them for many molecules [@karton2011]. We took the twenty molecules of it that this chapter needs, and wrote fifteen reactions with them: ammonia from its elements, ethanol from ethene and water, the burning of methane, and others. The page of the data has all of them. One is a ring of two carbon atoms and one oxygen atom that opens to acetaldehyde. This ring, oxirane, is poisonous and it burns [@wikipediaethyleneoxide2026]. Many of the other gases burn too, and several are poisonous, carbon monoxide among them [@epaco2026]. Here all of them are only names in an equation.

For each reaction we computed the energy by eleven methods. The error is the computed energy minus the reference.

::: figure fig:lev-errors {fig=q2-02-errors-for-fifteen-reactions width=1}
The errors of eleven methods for fifteen reactions, in kJ/mol. Each point is one reaction. Zero is the reference from W4-11 [@karton2011]. Computed here.
:::

::: example ex:lev-fifteen (Mean, mean size, worst case)
*What does one row of @fig:lev-errors say?*

{{FIFTEEN}}
:::

{{ERRTEXT}}

::: figure fig:lev-price-error {fig=q2-02-error-against-price width=1}
The mean size of the error for the fifteen reactions, against the processor time for all twenty molecules. Both scales have equal steps for equal factors. Left and low is good. Computed and measured here.
:::

{{PRICETEXT}}

A mean hides the bad case, and your molecule may be the bad case. So look also at the worst one (@fig:lev-worst).

::: figure fig:lev-worst {fig=q2-02-worst-reaction-named width=1}
The largest error of each method, and the reaction where it happened. Computed here.
:::

## The same for both sides {#sec:lev-same}

A reaction energy is a small difference between large numbers (@sec:pln-what-cancels). It is good because errors cancel, and they cancel only when they are the same errors.

::: law law:lev-same-for-both (The same for both sides) {lean="none: a rule of good practice and no statement of mathematics"}
All energies of one difference come from the same method, the same set, the same grid and the same correction. If one of them changes on one side, it changes on all sides.
:::

It sounds like a rule that nobody would break. It is broken when a large molecule was "too expensive in the large set", or when a number is taken from an old table. The nonsense that comes out is large, as @fig:lev-mixing will show.

## Another question, another order {#sec:lev-other-question}

Is the best method for reactions also the best for shapes? In a reaction bonds break and form. In a turn of a chain no bond changes, and the ends of the chain come near each other and pull a little.

::: figure fig:lev-other {fig=q2-02-same-method-other-question width=1}
Six methods, two questions. Left, the mean size of the error for our fifteen reactions. Right, the mean size of the error for fifteen gaps between shapes of butane, pentane and hexane [@goerigk2017]. A line joins the two places of one method. Computed here.
:::

{{OTHERTEXT}}

So "the best method" is no full sentence. The best for what?

## A choice for five tasks {#sec:lev-choice}

::: figure fig:lev-choice {fig=q2-02-choice-table width=1}
Five tasks and a first choice for each. The errors and times are from our own runs where the table shows a number. The last line has words only, because we computed no metal.
:::

**A structure.** Structures forgive much. A functional with a correction and a set like def2-SVP or def2-TZVP is enough for most molecules. Whether the hybrid pays here is doubtful: Bursch and others take one for structures only when there is a good reason [@bursch2022].

**A reaction energy.** A hybrid with D4 in def2-TZVP or better, for both sides. If the molecule is small, one energy by CCSD(T) as a test.

**A pass.** Bonds are half broken there, and functionals without exchange from HF often put the pass too low. A hybrid is the safer start, and Chapter 5 shows how to test it.

**Two molecules that touch.** Nothing without a correction for the far pull. And the set needs functions that reach out, the subject of Chapter 3.

**A metal with a half filled d shell.** Ask first whether one determinant is allowed (@law:lev-one-determinant). If you do not know, no number of this chapter helps you. Q4 has a chapter on it.

You can always defend a choice in two sentences. The first one says why this method fits the question. The second one says how large its error was in a case with a known answer. If you cannot write the second sentence, make the test first (@law:pln-known-first).

## How far to trust it {#sec:lev-trust}

Our table has fifteen reactions, all with small molecules of hydrogen, carbon, nitrogen and oxygen. This is a small test. It shows large differences well: a factor of ten between two methods will not go away with more reactions. It does not decide small ones. When the mean errors of two methods differ by 1 kJ/mol, another fifteen reactions could turn their order around.

The sets matter as well. HF, the functionals and the two wave function methods stand in the shop with different sets, because each kind is usually bought like this. CCSD(T) in cc-pVTZ is not the best that CCSD(T) can do. In a larger set its errors would shrink.

For a better answer, look at larger tests. Goerigk and others compared 217 variations of functionals on 1505 relative energies and wrote that they do not recommend several popular ones, B3LYP among them [@goerigk2017]. Liang and Head-Gordon compared 29 functionals on 137 sets of data [@liang2025]. Chapter 12 shows how such a test is made, and how to make your own.

::: check chk:lev-defend
1. @fig:lev-defend has three choices with a reason each. One of them is poor. Which one, and what would you say to its author?
2. The errors of a method for three reactions are +6, −9 and +3 kJ/mol. What are the mean, the mean size and the worst case?
3. Why is "B3LYP/def2-TZVP for the reactants, B3LYP/6-31G* for the large product" not allowed?
:::

::: figure fig:lev-defend {fig=q2-02-check-defend-a-choice width=0.95}
For question 1 of @chk:lev-defend. Three people defend a choice.
:::
