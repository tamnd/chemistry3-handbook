---
title: What the count does not say
---

You gave this chapter a drawing and a table, and it gave back the number of vibrations, their patterns' rows and the pairs that share a place. That is much for so little. It is tempting to ask for more: at which place is the band? How strong is it? What exactly do the atoms do? Here the count is silent, and it is good to know exactly where it stops.

## No place and no strength {#sec:wig-no-place}

Water and hydrogen sulfide, $\ce{H2S}$, have the same shape and the same group. The count gives $2\mathrm{A_1} + \mathrm{B_2}$ for both, and it could not do anything else, because the masses and the springs never came into it. But the bands lie at other places. So no place of a band can follow from the count. The same is true for its strength. To know *how strong* you must know how much the charges move, and symmetry does not know.

Symmetry can sometimes say that the strength is zero. This is the subject of the next chapter. One sentence rules it, and it is good to hear it early. **The integral is zero unless the product under it contains the row that no move changes.** **If it does contain this row, symmetry says nothing on the size.** You need not understand it yet. Remember only its form: a hard no, and never a "how much".

::: figure fig:wig-what-it-says {fig=f7-08-what-the-count-says width=1}
What you can ask the count, and what you must ask others.
:::

## Two patterns with the same row may mix {#sec:wig-may-mix}

For a row that comes once, the row fixes the pattern almost completely. The pattern $\mathrm{B_2}$ of water has no freedom: the hydrogen atoms move along their bonds, one out and one in, and the oxygen atom goes so that the molecule as a whole does not travel or turn. You can draw it with no knowledge of springs. (Look closely at @fig:wig-patterns and you find that the hydrogen atoms go a little beside their bonds. The reason is this same condition: without it the molecule would turn.)

The two patterns $\mathrm{A_1}$ are another matter. "Both bonds longer" does not change under any move. "The angle opens" does not change under any move. A mixture of the two does not change either. Symmetry says that there are two patterns in this row and that they have nothing to do with $\mathrm{B_2}$. It does not say how much bend there is in the stretch (@fig:wig-may-mix).

::: figure fig:wig-may-mix {fig=f7-08-same-row-may-mix width=1}
Three pairs of patterns, all of the row $\mathrm{A_1}$. Each pair would be allowed by symmetry. Only the springs and the masses choose one.
:::

In water the choice is easy for the molecule. The two rhythms are far apart, 1595 and 3657, and patterns with very different rhythms mix little. So one is nearly a pure bend and the other nearly a pure stretch. In a molecule like $\ce{SF6}$, where the two $\mathrm{T_{1u}}$ lie at 616 and 948 cm⁻¹, "stretch" and "bend" are only names for what there is more of.

## Two close stretches {#sec:wig-close-pair}

Water stretches at 3657 and 3756 cm⁻¹. Can we at least say why these two are so near to each other, and which one is lower? Yes, but not with symmetry. We need the springs of Volume F1.

::: example ex:wig-two-close-stretches (Which stretch of water is higher?)
*A simple model.* Two equal springs for the bonds, and nothing else. Let $a$ be the angle at the oxygen atom. Volume F1 did this for a straight molecule (@sec:eig-co2). For a bent one the same work gives the ratio of the two frequencies:
$$ \frac{\nu(\mathrm{B_2})}{\nu(\mathrm{A_1})} = \sqrt{\frac{1/m_\mathrm{H} + (1 - \cos a)/m_\mathrm{O}}{1/m_\mathrm{H} + (1 + \cos a)/m_\mathrm{O}}} . $$
*A check.* For $a = 180°$ the cosine is −1, and the ratio is $\sqrt{1 + 2m_\mathrm{H}/m_\mathrm{O}}$. This is the formula of F1 for three atoms in a line.

*Water.* With $a = 104.48°$, $m_\mathrm{H} = 1.008$ and $m_\mathrm{O} = 15.995$ the ratio is 1.015.

*The measurement:* $3756/3657 = 1.027$.

*What do we learn?* The order is right: $\mathrm{B_2}$ is higher. The reason is the angle. It is larger than 90°, so when one hydrogen atom goes out and the other one comes in, the oxygen atom moves more along the bonds than when both go out. It helps to pull. The amount is only half right. So the bonds do feel each other in a way that our two springs do not know.

*What did symmetry do?* It told us that there are two patterns and that they cannot mix. It did not say which of them is higher.
:::

The oxygen atom is heavy and hardly moves, and so the two bonds hear little of each other. This is why the two stretches of water are close, and why those of carbon dioxide are far apart: there the atom in the middle is the *lighter* one. It also shows when it is fair to speak of "the O-H band". A light atom on a heavy one shakes nearly by itself, and its band lies nearly at the same place in many molecules. Chemists use this every day to recognize the parts of an unknown molecule.

## More bands than the count {#sec:wig-more-bands}

One more warning, for the day on which you hold a real spectrum. The count is the number of *simple* rhythms. A spectrum may show more places than that. A vibration can be hit twice at once, or two of them can be hit by the same light, and then weak bands appear at about the double or at about the sum. Volume F1 showed a case in which such a guest is not weak at all (@sec:eig-fermi). And a spectrum may show fewer places, because some vibrations do not take light. So the rule for the use of this chapter is: the count tells you how many vibrations *there are*. It does not tell you how many lines you will *see*.

| You want to know | Who can tell you |
| ---------------------------- | ------------------------------------ |
| how many vibrations, in which rows, which ones share a place | this chapter |
| which of them take infrared light, and which show in Raman light | Chapter 9 |
| at which place, for three masses and two springs | Volume F1, Chapter 9 |
| at which place, for a real molecule; what the lines beside the bands mean | Volume P5 |
| at which place, computed without a measurement | Volume Q2 |

: Where the next answers are.

::: check chk:wig-not-said
1. Hydrogen sulfide has the same group as water. What do you know about its spectrum without looking it up, and what do you not know?
2. In sulfur dioxide, $\ce{SO2}$, somebody finds the two stretches and says: "Symmetry tells us that $\mathrm{B_2}$ is higher." What is wrong with the sentence?
3. Suppose a spectrum of water vapour shows a weak band near 5350 cm⁻¹. Must the count be corrected? Look at the three numbers of water first.
:::
