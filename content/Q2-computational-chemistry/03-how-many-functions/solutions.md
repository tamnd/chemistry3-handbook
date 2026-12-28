---
title: Solutions
---

## Check yourself

::: answer chk:bas-bells
1. B has more bells. Its top at the nucleus is higher, and far out it stays longer near the dashed line. In the middle you see no difference.
2. Each function is a bundle of three, so there are 21 bells.
3. The matrices count bundles. One bundle has one line and one column, whether two or ten bells are in it. The bells cost time in the integrals.
:::

::: answer chk:bas-count
1. In 6-31G\* the heavy atoms have 42 functions, the hydrogen atoms 12, together 54. In cc-pVDZ it is 42 and 30, together 72. In cc-pVTZ it is 90 and 84, together 174. STO-3G has 15 and 6, together 21.
2. The 3 is a bundle of three bells for each outer orbital. The 1 is a second, single bell for each outer orbital. The star adds one set of the kind d on each heavy atom.
3. $4 + 3 \times 3 = 13$.
4. 6-31G\*\* and cc-pVDZ. In 6-31G\* only the heavy atoms get the higher kind, and STO-3G has only what the free atom needs.
:::

::: answer chk:bas-settled
1. Only in A. Its last step is 0.5 percent. In B it is 9 percent and in C 8 percent. In D the number stands still, but the two last sets are not two rungs of one ladder. They are two sets of the same size, and the agreement says little.
2. No. cc-pVDZ does not lie inside 6-311++G\*\*, so no law is at work. The larger set has more and better functions, and this is why its energy is lower.
3. "How large is the change with the next set?" A number that agrees with the measurement has shown nothing yet, because the error of the set and the error of the method can cancel.
:::

::: answer chk:bas-star-or-plus
1. The angle of ammonia needs functions for leaning. The extra electron of chlorine needs wide functions. The bond of ethane in def2-TZVP has all it needs. The answer of water to a field in cc-pVTZ needs wide functions. The pair of water molecules in 6-31G needs both, and first the ones for leaning.
2. Down, from 2.63 to 2.22 D. This is toward the end of the ladder.
3. Nothing pulls its cloud to a side, so the best cloud is round. A function of the kind p would make it lean, and the best weight for it is zero.
:::

::: answer chk:bas-ghost
1. For the counterpoise sum you need 1, 3 and 5: the pair, and each molecule with the functions of both. The plain recipe takes 1, 2 and 4. Run 6 has the nuclei of one molecule and only the functions of the other, and nobody needs it.
2. Not for HF. With the functions of the partner the energy of a molecule falls or stays. So the plain sum is always as low as the corrected one or lower.
3. The loan is 7 kJ/mol. The mean is −20.5 kJ/mol. A distance of 7 between the two sums says that the set is small for this question.
:::

::: answer chk:bas-end
1. A needs cc-pVTZ, and cc-pVQZ is the test: it changes the number by 1.0. B needs cc-pV5Z. The last step is 1.5, and about as much can still be missing after it. So stop there, and write the 1.5 beside your number. On cc-pVQZ you could be 3 away from the end. C can stay at cc-pVDZ, because the next rung changes it by 0.4.
2. $E_\infty = (64 \times (-109) - 27 \times (-100))/37 = -115.6$.
3. The functions of a chain sit on the same kinds of atoms as those of propane. The error of the set in propane therefore tells you what kind of error to expect, and how large it is for each carbon atom.
:::

## First steps

::: solution exr:bas-count-three
*(a)* 8, 20, 29 and 72.

*(b)* Two heavy atoms and four hydrogen atoms: 14, 36, 48 and 116.

*(c)* Three heavy atoms and eight hydrogen atoms: 23, 58, 82 and 202.

*(d)* In cc-pVTZ $8 \times 14/202 = 55$ percent, in cc-pVDZ $8 \times 5/82 = 49$ percent. In a hydrocarbon the hydrogen atoms cost as much as the carbon atoms or more.
:::

::: solution exr:bas-star-or-plus
*(a)* Functions for leaning. *(b)* Wide functions. *(c)* Wide functions first; 6-31G\* has functions for leaning on carbon and none on hydrogen. *(d)* Nothing. *(e)* Both: wide functions, and higher kinds as well, because the two clouds have to lean toward each other far out. The loan is large there, too.
:::

::: solution exr:bas-which-label
*(a)* Two functions: a bundle of three bells and one single bell. Four bells.

*(b)* 6-31G. STO-3G has one function. 6-31G\*\* and cc-pVDZ also have functions of the kind p on hydrogen, and the table has none.

*(c)* The single bell with the exponent 0.16128. An ion $\ce{H-}$ holds its second electron weakly, and this bell is too narrow for it. The set needs a wide function, as in 6-31++G.
:::

::: solution exr:bas-second-star
*(a)* One set of the kind p on each hydrogen atom, $2 \times 3 = 6$ functions.

*(b)* $0.01350 \times 2625.5 = 35.4$ kJ/mol.

*(c)* The first star lowered the energy by $0.02514 \times 2625.5 = 66.0$ kJ/mol, or 13.2 for each function. For the second it is 5.9 for each.

*(d)* No. The dipole moment changes by −0.41 D with the first star and by −0.04 D with the second. Here the order is the same, and no law says that it must be.
:::

::: solution exr:bas-methods-paragraph
*(a)* For example: the set has no wide functions, and ions and pairs need them. A method that is "well tested" can still have a large loan in a small set. Four digits of a dipole moment mean nothing if the next set changes the second one. And B3LYP has no far pull in its recipe.

*(b)* The two molecules of the pair with the functions of both. This shows how large the loan is.

*(c)* For example: "In def2-TZVPD the binding energy is so much, with and without the counterpoise correction, and the change from the smaller set is so much."
:::

## A pencil and a little time

::: solution exr:bas-one-fit-for-all
*(a)* $\mathrm e^{-g(\zeta r)^2} = \mathrm e^{-(\zeta^2g)r^2}$. The weights stay, because every bell becomes narrower by the same factor.

*(b)* $130.709/2.22767 = 58.68$, $23.8089/0.40577 = 58.68$, $6.44361/0.10982 = 58.67$. All three have the same ratio.

*(c)* $\zeta = \sqrt{58.68} = 7.66$. The nucleus of oxygen has the charge number 8, and the other electron of the shell shields a little of it.

*(d)* $3.42525/2.22767 = 1.5376$, so $\zeta = 1.24$. In molecules the cloud of hydrogen is tighter than in the free atom. The set was made for molecules.
:::

::: solution exr:bas-two-rungs
*(a)* The last step is 0.015, and 73 percent of it is still missing (@sec:bas-trust). So −0.291 is the good guess.

*(b)* $E_\infty = (64 \times (-0.28000) + 27 \times 0.26500)/37 = -0.29095\ E_\mathrm{h}$.

*(c)* $0.01095 \times 2625.5 = 28.7$ kJ/mol. The last step was 39.4 kJ/mol, so more than two thirds of a last step are still missing.

*(d)* $A = (E_3 - E_\infty) \times 27 = 0.7005$. For $X = 5$ the formula gives $-0.29095 + 0.7005/125 = -0.28534\ E_\mathrm{h}$. The computed value is −0.28530. This fits well.

*(e)* $(125 \times (-0.28530) + 64 \times 0.28000)/61 = -0.29086\ E_\mathrm{h}$. It is 0.2 kJ/mol higher than the first one. The second limit is the better one, because it rests on higher rungs. That both agree is worth more than either of them.
:::

::: solution exr:bas-jumping-dipole
*(a)* Wide functions. With them two sets of different families agree to 0.002 D, and without them they differ by 0.133 D.

*(b)* Take 1.985 D as the end. Anna is 0.17 D away and Ben 0.04 D.

*(c)* Anna. Her energy is lower by 4.9 kJ/mol, and her dipole moment is the poorer one. The energy does not tell you how good another number is.

*(d)* The measured value contains what HF leaves out, and no set can bring it in. The question was how good the set is, and for this the end of the HF ladder is the measure. Ben is nearer to it, so he is right for another reason.
:::

::: solution exr:bas-too-strong
*(a)* The loan is 14.5, 5.6 and 2.4 kJ/mol. The mean is −23.75, −22.2 and −21.6 kJ/mol.

*(b)* Between −22.8 and −20.4 kJ/mol, if both sums go on in the direction in which they went so far. The plain sum rises and the counterpoise sum falls. In the mean the two movements work against each other, so it moves by 2.2 kJ/mol in all, and the plain sum by 8.2.

*(c)* Plain: $(64 \times (-22.8) + 27 \times 25.0)/37 = -21.2$ kJ/mol. Counterpoise: $(64 \times (-20.4) + 27 \times 19.4)/37 = -21.1$ kJ/mol. They agree within 0.1 kJ/mol. We supposed that the missing part of a *binding* energy falls with the cube, too. The rule is made for the correlation part, and here HF is in the sum. That both ways meet speaks for it, but it is no certainty.

*(d)* Ask first for the two single molecules with the functions of the pair, in the same set. The counterpoise sum then tells how large the loan is. Here it is nearly half of the number. A run on the next rung is worth more, and it also costs more.
:::

::: solution exr:bas-one-rises-one-falls
*(a)* In the drawing the old path is a line in a wider country with hills. The lowest point of the country cannot be higher than the lowest point of the line, because the line belongs to it.

*(b)* For example: "I choose the shades of the squares so that the picture comes as near to the cup as possible. With more squares I can always do as well as before. But the height of the cup in my picture was never what I optimized. It may be right with few squares by accident and worse with more."

*(c)* The dipole moment is computed from the best mixture, after the search. It is a mean over the cloud, and no lowest value.

*(d)* It is right to say that you know none. In this chapter there is none.
:::

::: solution exr:bas-count-cube
*(a)* $X = 2$: three s, two sets of p, one set of d, 3s2p1d. $X = 3$: 4s3p2d1f. Both fit the table of @sec:bas-count.

*(b)* $\tfrac16 \times 3 \times 4 \times 7 = 14$, $\tfrac16 \times 4 \times 5 \times 9 = 30$, $\tfrac16 \times 5 \times 6 \times 11 = 55$, $\tfrac16 \times 6 \times 7 \times 13 = 91$.

*(c)* $91 + 2 \times 55 = 201$.

*(d)* Both go with the cube. So for a tenth of the error you need about ten times more functions, and a step that grows as $K^4$ takes ten thousand times longer. This is why @eq:bas-two-rungs is so popular.
:::

## An evening

::: hint exr:bas-one-night
How many times 10 s fit into one night? The fourth root of this number is the factor for $K$.
:::

::: solution exr:bas-one-night
*(a)* Ten hours are 36 000 s, 3600 times 10 s. The fourth root of 3600 is 7.75. So $7.75 \times 72 = 558$ functions.

*(b)* Ethanol has 345 functions in cc-pVQZ and takes $(345/72)^4 \times 10\ \mathrm s = 5300$ s, about an hour and a half. In cc-pV5Z it has $3 \times 91 + 6 \times 55 = 603$ functions and needs 14 hours. So it is cc-pVQZ.

*(c)* cc-pVTZ and cc-pVQZ for both shapes. The four runs take about 3 hours. The change of the *difference* from one set to the other tells you whether it is enough.

*(d)* In cc-pVQZ the time is 81 times longer, about 5 days. In cc-pVTZ it is $(174/72)^4 \times 10\ \mathrm s \times 81 = 28\,000$ s, 8 hours for one shape. So take cc-pVDZ and cc-pVTZ for the large molecule in two nights, and test cc-pVQZ on ethanol.
:::

::: hint exr:bas-loan-grows
Compare the loan with a number that does not grow with the chain, for example with the 2 or 3 kJ/mol between two shapes.
:::

::: solution exr:bas-loan-grows
*(a)* The pull is 8, 24 and 80 kJ/mol, and the loan is 6, 18 and 60 kJ/mol.

*(b)* The loan is always 75 percent of the pull. But one does not compare the pull with itself. One compares it with the price of a bend or with another shape, and these are some kJ/mol. A loan of 6 kJ/mol may still leave the order of two shapes as it is. A loan of 60 kJ/mol turns it around.

*(c)* The folded shape, by about $6 \times 3 = 18$ kJ/mol.

*(d)* The halves are bound to each other. If you take one of them away, you cut a bond, and the rest is another molecule. You can take a larger set and see how the difference of the two shapes moves. Or you compute two separate shorter chains side by side, with and without ghosts, and learn from them how large the loan is for each pair of groups.
:::

::: hint exr:bas-another-method
In HF each electron feels only the mean cloud of the others. What do two electrons do in a method that lets them avoid each other? Look at @fig:lev-mean-cloud.
:::

::: solution exr:bas-another-method
*(a)* At one moment the two electrons of a pair are often on opposite sides of the cloud: left and right, near and far, or one on each side of the axis. To describe a small region that one of them leaves free, one needs functions with more changes of sign: d, f and g.

*(b)* The set was chosen to make one number small, the energy of one determinant. Functions that help only the correlation got no weight in this choice.

*(c)* Correlation consistent. Each rung adds together those functions that bring about the same amount of correlation energy.

*(d)* The density is smooth and has no hole for each electron. So one expects that a functional needs the high kinds less. The test: the functional and CCSD(T), each in three rungs of one family for a small molecule. For both, look at the change of a reaction energy from rung to rung.
:::

::: hint exr:bas-find-the-set
Two unknowns, the heavy atom and the hydrogen atom, and two counts. Carbon and oxygen get the same number.
:::

::: solution exr:bas-find-the-set
*(a)* Let $a$ be the functions of the heavy atom and $b$ those of hydrogen. $a + 4b = 34$ and $a + 2b = 24$ give $b = 5$ and $a = 14$. This is 3s2p1d and 2s1p, or a set with the same count: 6-31G\*\*, cc-pVDZ and def2-SVP.

*(b)* At our shape 6-31G\*\* gives −76.0226, cc-pVDZ −76.0268 and def2-SVP −75.9610 $E_\mathrm{h}$. So 6-31G\*\* is likely. A slightly other shape changes the energy by much less than the 0.004 between the first two, unless the shape is poor.

*(c)* One function more for each heavy atom. The program took six functions of the kind d and not five.

*(d)* The name of the set, the number of functions, whether five or six functions of the kind d were used, the program with its version, and the shape.
:::
