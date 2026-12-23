---
title: Charge on paper
---

A sequence is a list of letters. What can you find out about a protein when you have nothing but this list? You can find its charge at each pH, and then you can compare with a measurement. You need a pencil and a calculator, and you touch no substance.

::: lab lab:ami-charge-on-paper (The charge of lysozyme from its letters) {kind=data data=lysozyme-letters}

Here is lysozyme from the white of a hen's egg, one letter for each amino acid, in rows of thirty [@uniprotlysozyme2026]. It begins with the amino end.

| From | Letters |
| ---- | ---------------------------------------- |
| 1 | KVFGRCELAA AMKRHGLDNY RGYSLGNWVC |
| 31 | AAKFESNFNT QATNRNTDGS TDYGILQINS |
| 61 | RWWCNDGRTP GSRNLCNIPC SALLSSDITA |
| 91 | SVNCAKKIVS DGNGMNAWVA WRNRCKGTDV |
| 121 | QAWIRGCRL |

1. *Count.* How many K, R, H, D, E, Y and C are there? Go through the list once for each letter. Then count a second time from the end, because everybody misses one.
2. *Whole numbers.* At pH 7 count each K and R as $+1$ and each D and E as $-1$. What is the charge? Why may you leave out the two ends?
3. *Shares.* All eight C are joined in pairs by S-S bonds, so they have no proton to lose. Use the values for a chain from @sec:ami-add-shares and @eq:ami-mean-charge. Compute $z$ at pH 7, 9, 10 and 11.
4. *The zero.* Between which two pH values is it? Try 10.5 and 10.8 and find the pI to one decimal.
5. *Compare.* The measured isoelectric point is 11.35 [@wikipedialysozyme2026]. How far off are you, and in which direction?
6. *Search for the fault.* Try two changes, one at a time. First, put 13.8 for arginine, a newer value than 12.3. Second, suppose that the three Y are held inside the protein so that they never lose their proton. Which change brings you nearer?

:::

::: figure fig:ami-lysozyme-curve {fig=b1-03-lab-lysozyme-charge width=0.95}
The charge of lysozyme against the pH, computed from its letters in three ways. Look at it only when you have your own numbers.
:::

## Compare {#sec:ami-data-compare}

*Step 1.* K 6, R 11, H 1, D 7, E 2, Y 3, C 8.

*Step 2.* $17 - 9 = +8$. The amino end is about $+1$ and the acid end $-1$, and they cancel.

*Step 3.* $+8.2$ at pH 7, $+6.5$ at pH 9, $+3.5$ at pH 10 and $-1.1$ at pH 11. Titrations gave $+8$ at pH 7.8 [@lysozymecharge2009], and our formula gives $+7.6$ there.

*Step 4.* The zero is at 10.7. Around it lysine and tyrosine do the work, because their values, 10.40 and 9.84, are close by.

*Step 5.* The computed value is too low by 0.6. This is not a fault of your arithmetic. All groups in the formula stand in water, each for itself, and in a folded protein they do not.

*Step 6.* The new value for arginine moves the zero from 10.7 to 10.8 only. At this pH arginine has lost only one proton in forty, so its value hardly matters. Without the tyrosines the zero goes to 11.5, a little *beyond* the measured value. So "tyrosine keeps its proton longer than in a short chain" is a good suspect. It is not a proof. A lysine with a minus neighbour would hold its proton longer, too, and it would also raise the zero.

This is how such a model is used in earnest. *It gives a number that is good to about half a unit, and the rest is a question to the structure.* For most proteins that is enough to say on which side of pH 7 the zero lies, and in which direction the protein moves between two plates.
