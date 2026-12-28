---
title: What happens when the set grows
---

Chapter 3 taught you a good habit: when you doubt a number, take a larger set and look whether it moves. For an energy this works. The numbers climb down a ladder, and the steps get smaller. Let us begin the same with the charge of the oxygen atom in water.

## Two sets, five lines {#sec:chg-two-sets}

@fig:chg-set has two sets, STO-3G with 7 functions and 6-31G* with 18. The shape of the molecule is the same in both runs.

::: figure fig:chg-set {fig=q2-11-charges-against-the-set width=1}
The charge of the oxygen atom in water by five rules and two sets, both with B3LYP at the minimum of B3LYP/6-31G*. Two points are a beginning. They do not show whether a line has a limit.
:::

All five lines go down, but not side by side. The two rules that count every function of the set, Mulliken's and Löwdin's, fall most. Hirshfeld's rule, which looks only at the cloud, falls least. The lines even cross: in the small set the fit to the field gives the most negative oxygen atom, and in the larger one Mulliken's rule does.

::: example ex:chg-five-rules (One atom in ten numbers)
*Water, the charge of oxygen in units of $e$, B3LYP.*

| Rule | STO-3G | 6-31G* | change |
| ------------ | ---: | ---: | ---: |
| Mulliken | −0.36 | −0.79 | −0.44 |
| Löwdin | −0.25 | −0.62 | −0.37 |
| intrinsic | −0.46 | −0.68 | −0.21 |
| Hirshfeld | −0.23 | −0.34 | −0.12 |
| field | −0.58 | −0.75 | −0.17 |

*Read a column.* With one cloud the answers lie 0.36 apart in STO-3G and 0.45 apart in 6-31G*. This is what the rule does.

*Read a line.* With one rule the answer moves by 0.12 to 0.44. This is what the set does. The changes were worked out before rounding.
:::

So the prediction from the start has a first answer. From 7 to 18 functions the five rules did not come closer. A larger set makes the *cloud* better. It does not make the *rules* agree, for they answer different questions.

::: remark rem:chg-sets-to-come (Numbers that are still to come)
Our runs for water in the larger sets def2-TZVP and aug-cc-pVTZ have not ended yet, and neither have those for methanol and formaldehyde. When they have, this section will show which of the five lines become flat. Until then you find no number of ours for them. We leave the places open and put nothing into them.
:::

You can still think ahead. The set aug-cc-pVTZ adds wide functions to each atom. Their centres are at the nuclei, but most of their volume is over the neighbours. Now there are many ways to write nearly *the same cloud*, some with more functions of hydrogen and some with more functions of oxygen. The program takes the one with the lowest energy, by a hair. A rule that counts functions reads this hair as if it were chemistry. The end of this road is the case of Section 2, with all functions on one atom.

## The dipole moment has a judge {#sec:chg-dipole-judge}

The dipole moment of the same two clouds moves too, from 1.66 to 2.09 D. So a part of what the charges did is no trick of the counting. In the larger set the cloud leans further to oxygen.

But for the dipole moment you know where the road has to end. The measured value is 1.86 D [@cccbdbdipoles2022]. The small set stands 0.19 D below it, and the larger one 0.23 D above it. You can say of each run how wrong it is. For the charge of the oxygen atom you have −0.36 and −0.79 by one rule, and no instrument that tells which of them is nearer to anything. This is the difference between the two boxes of @fig:chg-boxes.

## A test for charges {#sec:chg-test}

For a charge there is no measured value. But charges make a dipole moment too. You put them at the places of the nuclei and add up. Then you can compare the result with the dipole moment of the cloud from which the charges were cut. In @lab:chg-dipole-by-three you do this for water. With Hirshfeld's rule and 6-31G* the charges make 0.99 D, and the cloud has 2.09 D.

Is a rule bad, if its charges miss the dipole moment? Not by this test. Charges on the nuclei are one part of the story. The cloud around a single atom can also lean to one side, as it does at the lone pairs of oxygen. The atom then has a small arrow of its own. The rules that cut the room can compute these arrows. Thomas Manz did so for water [@manz2020]. With the charges of Hirshfeld's rule the dipole moment comes out 56 % too small, near to the 53 % of our run. Add the small arrows of the three atoms, and the error is zero, as it must be: then nothing of the cloud is left out.

So choose by the use. A force field has no arrows on its atoms, only charges. For it the charges must do all the work by themselves, and a rule that fits the potential is the natural one. A chemist who wants to compare two carbon atoms needs a rule that stays calm, and may forget the dipole moment.

## Twenty answers for water {#sec:chg-twenty}

Our five rules are no odd collection. @fig:chg-twenty has the oxygen atom of one computed water molecule and twenty rules. All of them have a limit for large sets, so here the set is not to blame.

::: figure fig:chg-twenty {fig=q2-11-twenty-answers-for-water width=1}
The charge of the oxygen atom in water by twenty rules, for one molecule computed with PBE0/def2-TZVPP. Triangles: computed by others [@manz2020]. The line is the charge at −0.69 that three points need for the dipole moment of this cloud.
:::

The smallest is −0.29 and the largest −1.21, more than four times as much. Most rules lie between −0.6 and −0.9. So when a paper says "the oxygen atom has a charge of −0.7", you have learned the sign and the order of size. The second digit belongs to the rule.
