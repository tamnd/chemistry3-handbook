---
title: What happens when the set grows
---

Chapter 3 taught you a good habit: when you doubt a number, take a larger set and look whether it moves. For an energy this works. The numbers climb down a ladder, and the steps get smaller. Let us do the same with the charge of the oxygen atom in methanol.

## Four sets, five lines {#sec:chg-four-sets}

@fig:chg-set has four sets in a row, from STO-3G with @@nsto@@ functions to aug-cc-pVTZ with @@naug@@. The shape of the molecule is the same in all runs.

::: figure fig:chg-set {fig=q2-11-charges-against-the-set width=1}
The charge of the oxygen atom in methanol by five rules and four sets, all with B3LYP at the minimum of B3LYP/6-31G*. A line that is flat on the right has a limit.
:::

@@settext@@

::: example ex:chg-five-rules (One atom in twenty numbers)
*Methanol, the charge of oxygen in units of $e$, B3LYP.*

@@tablefive@@

*Read a column.* @@colread@@

*Read a line.* @@lineread@@
:::

What goes on in the restless lines? Think of the last step. The set aug-cc-pVTZ adds wide functions to each atom. Their centres are at the nuclei, but most of their volume is over the neighbours (@fig:chg-wide). The energy hardly changes, because the cloud was good before. But now there are many ways to write *the same cloud*, some with more functions of carbon and some with more functions of oxygen. The program takes the one that has the lowest energy by a hair. Mulliken's rule reads this hair as if it were chemistry.

So the prediction from the start has its answer. A larger set makes the *cloud* better. It does not make every *rule* better. A rule that counts functions gets worse when the functions no longer belong to one atom.

## The dipole moment stands still {#sec:chg-dipole-still}

@fig:chg-dipole-set has the dipole moment of the cloud for the same four runs.

::: figure fig:chg-dipole-set {fig=q2-11-dipole-hardly-moves width=1}
The dipole moment of methanol, water and formaldehyde from the cloud (@eq:chg-dipole), over the same four sets. Open circles: computed with B3LYP. Filled circles: measured [@cccbdbdipoles2022].
:::

@@dipsettext@@

In @fig:chg-watch you can go up the ladder yourself and look at both things at once. Watch the molecule, not the numbers. The atoms do not move, and the cloud does not change in a way that you could see. Only the labels jump.

::: figure fig:chg-watch {fig=q2-11-add-functions-watch-charges width=1 interactive=add-functions-watch-charges}
Step up the sets and choose a rule. The numbers at the atoms of methanol are the charges, and the arrow is the dipole moment of the cloud. B3LYP, the shape is the same in all steps.
:::

::: check chk:chg-which-line
@fig:chg-check-lines has the carbon atom of formaldehyde in the same four sets, for three rules, without names. Which line is the rule of Mulliken? What did you look for?
:::

::: figure fig:chg-check-lines {fig=q2-11-check-which-line-is-mulliken width=1}
Three rules for one atom, B3LYP. The names are missing.
:::

## A test for charges {#sec:chg-test}

For a charge there is no measured value. But there is one for the dipole moment, and charges make one too. You put them at the places of the nuclei and add up. In @fig:chg-from-charges you see how near each rule comes to the dipole moment of its own cloud.

::: figure fig:chg-from-charges {fig=q2-11-dipole-from-charges width=1}
The dipole moment from the charges of each rule against the one of the cloud, for six molecules, B3LYP/def2-TZVP. On the line the two agree.
:::

@@fromcharges@@

Is a rule bad, if its charges miss the dipole moment? Not by this test. Charges on the nuclei are one part of the story. The cloud around a single atom can also lean to one side, as it does at the lone pairs of oxygen. The atom then has a small arrow of its own. The rules that cut the room can compute these arrows. Thomas Manz did so for water [@manz2020]. With the charges of Hirshfeld's rule the dipole moment comes out 56 % too small. Add the small arrows of the three atoms, and the error is zero, as it must be: then nothing of the cloud is left out.

So choose by the use. A force field has no arrows on its atoms, only charges. For it the charges must do all the work by themselves, and a rule that fits the potential is the natural one. A chemist who wants to compare two carbon atoms needs a rule that stays calm, and may forget the dipole moment.

## Twenty answers for water {#sec:chg-twenty}

Our five rules are no odd collection. @fig:chg-twenty has the oxygen atom of one computed water molecule and twenty rules. All of them have a limit for large sets, so here the set is not to blame.

::: figure fig:chg-twenty {fig=q2-11-twenty-answers-for-water width=1}
The charge of the oxygen atom in water by twenty rules, for one molecule computed with PBE0/def2-TZVPP. Triangles: computed by others [@manz2020]. The line is the charge at −0.69 that three points need for the dipole moment of this cloud.
:::

The smallest is −0.29 and the largest −1.21, more than four times as much. Most rules lie between −0.6 and −0.9. So when a paper says "the oxygen atom has a charge of −0.7", you have learned the sign and the order of size. The second digit belongs to the rule.
