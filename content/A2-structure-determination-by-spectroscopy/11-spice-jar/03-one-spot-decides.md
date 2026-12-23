---
title: One Spot Decides
---

Six suspects have the same groups, the same pattern and nearly the same shifts. What is different? Only who sits *beside the OH*. So we need a witness who can see the carbon atom that carries the OH, and who can say which protons are near it.

## A question with a yes and a no {#sec:noe-yes-no}

You know this witness from Chapter 10. An HMBC map joins a hydrogen atom with the carbon atoms two and three bonds away. And the carbon atom with the OH is easy to find. Oxygen pulls it far to the left. In our spectrum it is the line A at 153.6 ppm, and no other line comes near it.

Now count bonds in thymol and in carvacrol, and always from a hydrogen atom to this carbon atom.

::: figure fig:noe-who-sees {fig=a2-11-who-sees-the-oh width=1}
Three bonds to the carbon atom with the OH. In thymol the way starts at the CH of the propan-2-yl group. In carvacrol it starts at the $\ce{CH3}$ group of the ring. The other group is four bonds away in each of them.
:::

*Thymol.* The propan-2-yl group sits beside the OH. Its CH sees the carbon atom A over three bonds: H to C, C to the ring, and one bond in the ring. The $\ce{CH3}$ group has one place between itself and the OH. It is four bonds away from A, one too many.

*Carvacrol.* Here the $\ce{CH3}$ group sits beside the OH, and *its* hydrogen atoms are three bonds away. Now the CH of the propan-2-yl group is the one at four bonds.

So here is our question: *does the $\ce{CH3}$ group see A?* Thymol says no. Carvacrol says yes. No hundredth of a ppm has a part in it.

## The strip under the methyl group {#sec:noe-strip}

::: figure fig:noe-hmbc {fig=a2-11-carvacrol-hmbc width=1}
A strip of the HMBC map under the line f, the $\ce{CH3}$ group of the ring. The three tall spots stand at A, C and D. Beside them are the heights. Measured: record 1154 of the BMRB, by M. Nesterova, L. Clos, C. Stancic, M. Anderson and J. Markley, 500 MHz, in CDCl₃; we drew the strip from the raw file.
:::

In @fig:noe-hmbc you see the column of f. There are three tall spots, and the first of them stands at 153.6. The $\ce{CH3}$ group sees the carbon atom with the OH.

The record has no list for this map, so we read the heights from the raw file, in units of the noise. Here are the protons outside the ring. The letters of the carbon atoms go from left to right: A 153.6, B 148.4, C 130.8, D 120.8, E 118.8, F 113.0, G 33.7, H 24.0, I 15.3.

| Proton | Tall spots, with height | Small ones |
| --- | --- | --- |
| d, OH | A 1059, D 1344, F 1222 | |
| e, CH | B 668, E 507, F 524, H 896 | A 9 |
| f, $\ce{CH3}$ | A 7339, C 8120, D 8130 | B 498, F 344 |
| g, 2 $\ce{CH3}$ | B 10146, G 9664, H 10348 | |

::: example ex:noe-spot (One spot, and then another)
*First spot.* f and A, height 7339. The $\ce{CH3}$ group is two or three bonds from the carbon atom with the OH. Two would mean that it sits on that carbon atom, but there the OH sits. So it is three, and the $\ce{CH3}$ group is *beside* the OH.

*Strike out.* Which of the six have the $\ce{CH3}$ group beside the OH? Use the last column of the table in @sec:noe-count-them. Thymol (5) and 7 have the propan-2-yl group there. 9 and 10 have nobody. All four are excluded. Still on the list: 6, carvacrol, and 8, 2-methyl-4-(propan-2-yl)phenol.

*Not finished.* Two are left, and the herb has nothing to say about it. What is the difference between 6 and 8? In both the $\ce{CH3}$ group has the OH on one side and a CH of the ring on the other side. In carvacrol this CH has a hydrogen atom next door. In 8 the propan-2-yl group comes next, so its hydrogen atom is the lonely one.

*Second spot.* The same column has the answer. f sees three carbon atoms: A with the OH, D, on which it sits itself, and C at 130.8, which must be the CH on the other side. Which hydrogen atom sits on C? The HSQC list of the record has a spot at 130.8 and 7.03 ppm. That is a, and a is a doublet with 7.7 Hz. It has a neighbour next door.

*Strike out.* In 8 it would have to be c, the lonely one, whose carbon atom stands at 113.0. The spot is not there: it is at 130.8. So 8 is excluded, and of our ten only one is still on the list, carvacrol.
:::

::: figure fig:noe-decision {fig=a2-11-decision-tree width=1}
The way through the case. Three questions, and each answer takes names off the list. The numbers are those of @fig:noe-ten-ways.
:::

The jar has an answer. The substance in it is carvacrol, as far as our ten suspects go. Let us see how good this answer is.

## Ask the others as well {#sec:noe-second-opinion}

A good detective does not stop at the first confession. The spot of f and A has a height of 7339, and it does not come from noise. But a letter could be wrong. What if A were not the carbon atom with the OH? Let us ask two more witnesses.

*The OH itself.* Its proton d has three spots: at A, at D and at F. In carvacrol this is what you expect. From the hydrogen atom of the OH to A it is two bonds, and to the two neighbours in the ring three. These two are D, where the $\ce{CH3}$ group sits, and F, a CH. So the neighbours of the OH are *one carbon atom with the $\ce{CH3}$ group and one with a hydrogen atom*. This fits, and it needs neither f nor the shift of A. (How do we know then that D has the $\ce{CH3}$ group? B carries the propan-2-yl group, as e and g show. So A and D are left for the OH and the $\ce{CH3}$ group, and d sees both.)

(You do not often have such luck. In most tubes the proton of an OH jumps from molecule to molecule, and its spots are gone. Chapter 9 tells why.)

*The propan-2-yl group.* Its CH, line e, sits on B. It sees B, and the two neighbours of B, which are E and F. Both are CH. So nobody sits beside the propan-2-yl group. At A it has 9, and that is as good as nothing.

Is this nothing a clue? Be careful. A missing spot is a weak clue, as Chapter 10 has shown, because a coupling can be small by chance. If f and A had no spot, we could not have struck out carvacrol so easily. The strong part of our answer is the spots that *are* there. The missing one only does not disturb it.

::: remark rem:noe-weak-spots (Spots over four bonds and more)
f has two more spots, at B with 498 and at F with 344. In carvacrol F is four bonds from these hydrogen atoms, and B is even five. In a flat ring such spots happen. They are 15 to 24 times lower than the three tall ones. If you took the spot at B for one over three bonds, you would put the $\ce{CH3}$ group beside the propan-2-yl group. So compare the heights in *one* column. Do not compare those of two columns, because a sharp line of three hydrogen atoms has tall spots everywhere.
:::

::: check chk:noe-other-suspect
Suppose that thymol had been in the jar (number 5 in @fig:noe-ten-ways).

1. Which of the lines e, f and g would have a spot with the carbon atom that carries the OH?
2. To which carbon atoms would the proton of the OH have spots?
3. The $\ce{CH3}$ group of thymol sees three carbon atoms over two and three bonds. How many of them carry a hydrogen atom?
4. Which of your three answers would you choose as the one clue for a judge?
:::
