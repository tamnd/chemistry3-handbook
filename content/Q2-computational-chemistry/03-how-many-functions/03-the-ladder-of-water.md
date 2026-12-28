---
title: The ladder of water
---

One molecule, one shape, one method, and more and more functions. Which numbers come to rest, and where? We computed water by HF in sixteen sets. The shape is always the same: 95.78 pm for the bonds and 104.48 degrees for the angle. Nothing changes but the set.

## The energy comes down {#sec:bas-ladder-energy}

| Set | Functions | Energy, $E_\mathrm{h}$ | Above cc-pV5Z, kJ/mol | Dipole moment, D |
| --- | --- | --- | --- | --- |
| STO-3G | 7 | −74.96303 | 2898.6 | 1.73 |
| 3-21G | 13 | −75.58541 | 1264.5 | 2.44 |
| 6-31G | 13 | −75.98397 | 218.1 | 2.63 |
| 6-31G\* | 18 | −76.00911 | 152.1 | 2.22 |
| 6-31G\*\* | 24 | −76.02261 | 116.7 | 2.18 |
| cc-pVDZ | 24 | −76.02677 | 105.7 | 2.06 |
| 6-311++G\*\* | 36 | −76.05280 | 37.4 | 2.24 |
| cc-pVTZ | 58 | −76.05713 | 26.0 | 2.03 |
| cc-pVQZ | 115 | −76.06479 | 5.9 | 2.01 |
| cc-pV5Z | 201 | −76.06705 | 0 | 2.00 |

Table: One water molecule by HF at one shape. Computed here.

Read the third column from top to bottom. The energy falls from line to line, and the steps get smaller. Is it a law that it must fall?

::: law law:bas-lower (More functions, lower energy) {evidence=lab:bas-has-it-settled lean="none: thm:gue-more-functions, used for one determinant"}
If a small set lies inside a larger one, the HF energy in the larger set is lower or the same. For the dipole moment, the shape and every other number there is no such law.
:::

The reason is @thm:gue-more-functions. Every orbital of the small set is still allowed in the larger one, so the best energy cannot go up. The word "inside" matters. 6-31G lies inside 6-31G\*, because the star only adds. cc-pVDZ does not lie inside cc-pVTZ, because its bells are other ones. There the energy falls because the set is better, and not because it must.

::: figure fig:bas-ladder-energy {fig=q2-03-ladder-of-energies width=1}
The energy of water by HF against the number of functions, in sixteen sets. The scale of the functions has equal steps for equal factors. The dashed line is our estimate of the end, from @sec:bas-trust. Computed here.
:::

In @fig:bas-ladder-energy the points of one family lie on a smooth curve. Points of different families do not. With 24 functions there are three energies, and they lie up to 173 kJ/mol apart.

## The dipole moment wanders {#sec:bas-ladder-dipole}

Now the last column. Going down the table the dipole moment is 1.73, 2.44, 2.63, 2.22, 2.18, 2.06, 2.24, 2.03, 2.01 and 2.00 D. It goes up, comes down, goes up again and comes to rest near 2.0. So the right letter of the question at the beginning is C.

::: figure fig:bas-ladder-dipole {fig=q2-03-ladder-of-dipoles width=1}
The dipole moment of water by HF in the same sixteen sets. The black line is the measured value, 1.855 D. Open circles are computed here.
:::

And it does not come to rest at the measured value of 1.855 D [@cccbdb2022]. The sets with wide functions are the best for this number, and they give 1.98 D. A set with a billion functions would not repair the rest. The rest belongs to the method: HF leaves out how the electrons avoid each other.

So a computed number has two errors, and they have two causes.

::: figure fig:bas-two-errors {fig=q2-03-two-errors-two-causes width=1}
Two errors as two arrows, for the dipole moment of water in 6-31G. The first arrow is the error of the set, and more functions make it shorter. The second is the error of the method, and no number of functions touches it.
:::

::: example ex:bas-two-errors (Two errors for one dipole moment)
*HF/6-31G gives 2.63 D for water, and the measured value is 1.855 D. How much of the error belongs to the set?*

*The whole error.* $2.631 - 1.855 = +0.776$ D.

*The error of the method.* The end of the ladder is near 1.984 D, the value in aug-cc-pVTZ. So this part is $1.984 - 1.855 = +0.129$ D.

*The error of the set.* $2.631 - 1.984 = +0.647$ D.

*The same for STO-3G.* The error of the set is $1.725 - 1.984 = -0.259$ D. The error of the method is again $+0.129$ D. Together they give $-0.130$ D.

*Read it.* The smallest set of all is as near to the measured value as the largest one, on the other side. If you know only the measured value, you could think that STO-3G is an excellent set for dipole moments.
:::

::: figure fig:bas-cancel {fig=q2-03-when-they-cancel width=1}
Five sets, two arrows each. Grey: the error of the method, always the same. Orange: the error of the set. The end of the two arrows is what you see when you compare with the measured value.
:::

This is a trap for everybody who chooses a set by comparing with one measured number. In @fig:bas-cancel the smallest set does well by luck, and with the next molecule the luck may be gone. Compare instead with the end of the ladder of your own method. Then you test the set, and nothing else.

## Not everything settles at once {#sec:bas-settle}

So far the shape was held. Now we let the program search the bottom of the valley in each set, and we ask for three numbers at once: the length of the bond, the wavenumber of the bend and the dipole moment.

The length of the bond settles first. In STO-3G it is 5 percent too long. From 6-31G on, each set gives it within 1 percent of the last one, 94.10 pm. The bend starts 24 percent too high and is within 5 percent after one step. The dipole moment is the restless one. It is 29 percent too high in 6-31G, comes down, and jumps up again, to 9 percent, in def2-TZVP. This set has 43 functions, but no wide one.

So there is no "good set" for a molecule. There is a good set for a question.

::: figure fig:bas-three-settle {fig=q2-03-three-numbers-settle width=1}
Three numbers of water by HF, each at the bottom of the valley of its own set. The height is the distance from the value in the last set, aug-cc-pVTZ. The number under each name counts the functions. Computed here.
:::

::: figure fig:bas-add-rung {fig=q2-03-add-one-rung width=1 interactive=add-one-rung}
Step by step up the ladder of Dunning. After each step you see how far three numbers moved. The question of each number is whether the last step still matters for you.
:::

A large set costs time, and @law:lev-scaling tells you how much. So nobody asks for the largest set. The right question is: which is the smallest one in which *my* number stands still? You need no measured value for the answer. You need one more step.

::: check chk:bas-settled
1. @fig:bas-check-settled has four short tables. In which of them has the number settled, if you need it to 1 percent?
2. Water has a lower HF energy in 6-311++G\*\* than in cc-pVDZ. Is this an example of @law:bas-lower?
3. A colleague gets a dipole moment of 1.86 D with a small set and stops there. What do you ask him?
:::

::: figure fig:bas-check-settled {fig=q2-03-check-has-it-settled width=1}
For question 1 of @chk:bas-settled. Four numbers, each in three or four sets.
:::
