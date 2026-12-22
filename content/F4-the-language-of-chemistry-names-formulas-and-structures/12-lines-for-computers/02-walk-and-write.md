---
title: Walk and Write
---

Two lists for the 13 atoms of aspirin fill half a page, and most of the space goes to numbers. *Atom 1 is bonded to atom 2* takes eight words. Is there a shorter way to say that two atoms are neighbours?

Write them next to each other.

Put your finger on the end carbon of ethanol and go along the bonds to the oxygen, as in @fig:smi-walk. Write each atom as you come to it: C, C, O. The letters stand in the order of your walk, so neighbours on the paper are neighbours in the molecule. The numbers are gone, because the place in the line does their work.

::: figure fig:smi-walk {fig=f4-12-a-walk-through-ethanol width=0.85}
A walk through ethanol. The numbers count your steps, and nobody has to write them.
:::

::: definition def:smi-smiles (SMILES) {lean="none: a rule for writing"}
A **line notation** writes a molecule as one line of plain signs. In the line notation *SMILES* the line is a walk through the molecular graph:

- Write the symbol of each atom when you first meet it. Leave out the hydrogens.
- Two atoms next to each other in the line are joined by a single bond. For a double bond write `=` between them, and for a triple bond `#`.
- When the way forks, put a side trip in round brackets. After the closing bracket you are back at the atom before the opening one.
:::

The name is short for Simplified Molecular Input Line Entry System. David Weininger began it in the 1980s at a laboratory of the US Environmental Protection Agency in Duluth, Minnesota [@wikipediasmiles2026], and described it in a paper in 1988 [@weininger1988]. Since 2007 there is also an open description that anyone can read, OpenSMILES, and this chapter follows it [@opensmiles2016].

## Start where you like {#sec:smi-start}

The rule says nothing about where the walk begins. @fig:smi-four has every walk through ethanol. You can start at the carbon end or at the oxygen. You can also start in the middle. Then the way forks at once, and one of the two directions becomes a side trip.

::: figure fig:smi-four {fig=f4-12-four-lines-one-molecule width=1}
Four walks through one molecule, and four lines. The numbers count the steps of each walk.
:::

::: example ex:smi-ethanol (Four lines for ethanol)
Start at the end carbon, and you write `CCO`. Start at the oxygen, and you write `OCC`. Start at the carbon in the middle, and you have a choice. If you visit the oxygen first, come back and go on to the other carbon, the line is `C(O)C`. If you visit the carbon first, it is `C(C)O`.

There is no fifth walk. So ethanol has four lines, and each of them is correct. (We count the lines without needless signs. You could also write each single bond as `-`, and hardly anyone does.) If you predicted one, you may have thought of the molecular formula, and a molecule does have only one of those.

How do you know that `OCC` and `C(C)O` mean the same molecule? Draw both. In each you find an oxygen that is bonded to one carbon, and that carbon is bonded to the other one.
:::

This is the price of the short form. A line is easy to read and easy to write, but two people can write two lines for one molecule. When you compare two lines, compare the molecules and not the letters.

## Out and back {#sec:smi-branch}

Rubbing alcohol is propan-2-ol. Its middle carbon has three neighbours, so each walk needs a side trip somewhere. @fig:smi-side takes the oxygen as the side trip: `CC(O)C`. Without the brackets, `CCOC` would say that the last carbon is bonded to the oxygen, and that is another molecule.

::: figure fig:smi-side {fig=f4-12-side-trip width=0.85}
Propan-2-ol. The opening bracket says *remember this place*, and the closing one says *go back to it*.
:::

The last way on from an atom never needs brackets, because you do not come back from it. You may still take whichever branch you like as the last one. `CC(C)O` is as good as `CC(O)C`.

An atom can have more than one side trip, and a side trip can have one of its own. @fig:smi-trips reads a line with three brackets step by step. Two of them stand side by side, `C(C)(C)C`, and both belong to the same carbon.

::: figure fig:smi-trips {fig=f4-12-two-side-trips width=1}
Reading `CC(C)CC(C)(C)C`. After each closing bracket you stand again on the atom before the opening one. The molecule is 2,2,4-trimethylpentane.
:::

## Double and triple {#sec:smi-bonds}

The sign for the bond stands between the two atoms, on the side of the second one. In @fig:smi-bonds you find it also inside a bracket: in acetic acid, `CC(=O)O`, the way to the first oxygen is a double bond, and the way to the second is a single one. The sign goes into the bracket, because it belongs to the side trip.

::: figure fig:smi-bonds {fig=f4-12-bond-signs width=1}
No sign, `=` and `#`. Say *single* to yourself when there is nothing between two letters.
:::

::: example ex:smi-glycerol (From drawing to line and back)
Glycerol has a chain of three carbons with an OH group on each.

*There.* Start at one of the end oxygens and walk the chain: `OCC`. You stand on the middle carbon now. Its oxygen is a side trip, `(O)`. Then go on to the last carbon and its oxygen, `CO`. The line is `OCC(O)CO`.

*And back.* Read the line as if you had never seen the drawing. Six letters: three carbons and three oxygens. The bracket hangs an oxygen on the second carbon. The hydrogens follow from the bonds: the first carbon has two bonds and gets two, the second has three bonds and gets one, the third gets two, and each oxygen gets one. That is $\ce{C3H8O3}$, and glycerol it is.

*Test yourself with the formula.* It catches a forgotten bracket sign or a letter too many. It does not catch an atom at a wrong place, so look at the neighbours too.
:::

## Letters that carry their hydrogens {#sec:smi-hydrogen}

You have used the rule for hydrogen without a word about it. Here it is: a reader adds hydrogens to an atom until it has its usual number of bonds. @fig:smi-fill lists this number for the ten elements that may stand in a line as bare letters. When an element has more than one, the reader takes the smallest that is large enough.

::: figure fig:smi-fill {fig=f4-12-hidden-hydrogen-rule width=1}
The usual number of bonds for ten elements [@opensmiles2016]. A bare letter is filled up with hydrogen.
:::

So a line can be a single letter. `O` is not an oxygen atom, it is water. `C` is methane, and `N` is ammonia.

::: pitfall
`CO` is not carbon monoxide. The carbon has one single bond and gets three hydrogens, and the oxygen gets one: this is $\ce{CH3OH}$, methanol. In a line you never see the hydrogens, but the reader always adds them.
:::

What if you do not want this help? Then the atom goes into square brackets, as in @fig:smi-square. Inside, nothing is added. You say everything yourself: the hydrogens with an `H`, the charge with a sign, and the mass number in front when it matters. All elements outside the ten need square brackets too, so a cobalt atom is `[Co]`.

::: figure fig:smi-square {fig=f4-12-when-square-brackets width=1}
Five atoms that need square brackets. The three ions could stand in the salts of Chapter 3.
:::

You have met square brackets with two other meanings. Around a formula they can stand for a concentration, and in Chapter 4 they hold a complex. In a SMILES they hold one atom.

A salt has no bond between its ions, so no walk leads from one to the other. Here a dot helps: it says *no bond here*, and a new walk begins. Table salt is `[Na+].[Cl-]`, and baking soda is `[Na+].OC(=O)[O-]`. Read the second one slowly. The hydrogencarbonate ion has a carbon in the middle, with an OH group, a double bond to an oxygen, and a single bond to an oxygen that carries the charge.

::: check chk:walks
1. Draw `CCCCO`, `CC(C)CO` and `CCOCC`. Which two have the same formula, or do all three?
2. Write two different lines for acetic acid.
3. How many hydrogens has the molecule `CC(C)(C)O`?
4. Somebody writes ammonium as `N+`. What is wrong, and what is the right line?
5. Is `[Na]Cl` a good line for table salt? What does it say?
:::
