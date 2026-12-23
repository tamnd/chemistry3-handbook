---
title: What the Hydrogens Tell
---

You have a formula and no drawing. Before you draw at random, let the formula speak once more. It knows something about the shape. In Volume F4 you met this count for the first time (@sec:ske-costs-two). Here it becomes the first tool of each case, so we look at it again, and from another side.

## Hydrogens leave in pairs {#sec:clu-pairs}

Three carbon atoms in a chain have places for eight hydrogen atoms: propane, $\ce{C3H8}$. Now take away two of them, one from each end, and join the two ends. You have a ring, $\ce{C3H6}$. Or take them from two neighbours and put a second bond between these two. You have a double bond, and again $\ce{C3H6}$ (@fig:clu-pairs).

::: figure fig:clu-pairs {fig=a2-01-pairs-of-hydrogen width=1}
Two hydrogens leave, and two carbon atoms have a free hand each. If the two take hold of each other, you get a ring or a double bond. The formula is the same.
:::

This is the whole idea. Each ring costs two hydrogens, and each second or third bond between two atoms costs two. If you know how many hydrogens would fit, you can count how many pairs are missing. The [[degree-of-unsaturation|degree of unsaturation]] $D$ is this number: the rings plus the extra bonds (@def:ske-unsaturation).

## Count the hooks {#sec:clu-count-ends}

In F4 we built the molecule atom by atom. There is a shorter way. Think of each atom as a small ball with hooks. Carbon has four, nitrogen three, oxygen two, and hydrogen and the halogens one. A bond is two hooks that hold each other. So the number of bonds is half the number of hooks, and you know it before you know a single neighbour (@fig:clu-hooks).

::: figure fig:clu-hooks {fig=a2-01-count-the-ends width=1}
The hooks of $\ce{C3H6O}$: 20 of them, so 10 bonds. To hold ten balls together you need nine. One bond is left over, and it makes a ring or a second bond.
:::

::: theorem thm:clu-count (Rings and double bonds from a formula) {lean="none: Lean has checked this count in Volume F4, der:ske-unsaturation, and here we prove it again in words"}
A molecule in one piece has $C$ carbon, $N$ nitrogen, $O$ oxygen and $H$ hydrogen atoms and $X$ halogen atoms, and each atom has its usual number of bonds: four, three, two, one and one. Then the number of its rings plus the number of its extra bonds is
$$ D = \frac{2C + 2 + N - H - X}{2}. $$ {#eq:clu-count}
:::

::: derivation der:clu-count (Why the count is right)
1. *All hooks.* The atoms together have $4C + 3N + 2O + H + X$ hooks. None is free, and each bond uses two. So there are
$$ B = \tfrac12\,(4C + 3N + 2O + H + X) $$
bonds, where a double bond counts as two.

2. *The bonds that hold it together.* Lay the $A$ atoms on a table, where $A = C + N + O + H + X$. The first bond joins two of them. Each further atom needs one bond to join the rest. So $A - 1$ bonds are enough to make one piece, and with fewer it falls apart.

3. *The bonds that are left.* There are $B - (A - 1)$. When you put in one of these, its two atoms belong to the piece already. If they are neighbours, it becomes a second or a third bond between them. If they are not, it closes a ring. In both cases it counts one for $D$.

4. *The sum.* $D = B - A + 1$. Carbon gives $2 - 1 = 1$ for each atom, nitrogen $\tfrac32 - 1 = \tfrac12$, oxygen $1 - 1 = 0$, hydrogen and the halogens $\tfrac12 - 1 = -\tfrac12$. Together with the 1 this is @eq:clu-count.
:::

Look at step 4 for the oxygen. It gives nothing. An oxygen atom has two hooks, so it can sit inside any bond without a change for the others. This is why the formula has no $O$ in it.

You can try it in @fig:clu-builder. Change one number at a time, and watch which ones move $D$ and which one does not.

::: figure fig:clu-builder {fig=a2-01-unsaturation-builder interactive=unsaturation-builder width=1}
The count at work. Choose the numbers of the atoms. A formula with a half in its answer has no molecule in which all electrons are in pairs.
:::

::: example ex:clu-five-formulas (Five formulas)
*The two bottles.* $\ce{C3H6O}$: $D = (6 + 2 - 6)/2 = 1$. One ring or one double bond, and not both.

*Benzene.* $\ce{C6H6}$: $D = (12 + 2 - 6)/2 = 4$. One ring and three double bonds.

*Carvone, which smells of caraway or of spearmint.* $\ce{C10H14O}$: $D = (20 + 2 - 14)/2 = 4$. Again 4, and no benzene ring in it: one ring, two C=C and one C=O.

*A substance with nitrogen.* $\ce{C12H11NO}$: $D = (24 + 2 + 1 - 11)/2 = 8$. The nitrogen adds one place for a hydrogen, so it stands with a plus.

*A substance with chlorine.* $\ce{C2H2Cl2}$: $D = (4 + 2 - 2 - 2)/2 = 1$. Each chlorine sits where a hydrogen could be.
:::

## What four can mean {#sec:clu-four-means}

A formula with $D = 4$ and six or more carbon atoms makes a chemist think of benzene at once. It is a good first guess. It is not a clue, because nothing has been struck out yet. @fig:clu-eight has eight molecules with $D = 4$.

::: figure fig:clu-eight {fig=a2-01-eight-of-four width=1}
Eight molecules with $D = 4$. Three of them have a ring of benzene. Pyridine has the same kind of ring with a nitrogen in it, and four have nothing of the kind.
:::

Maltol smells of caramel, and uracil is one of the four letters of RNA. Butadiyne is a rod of four carbon atoms with two triple bonds, and it has no ring and no double bond at all. So $D$ is a sum. It tells you how much there is to find, and it never tells you what it is.

## Half a ring {#sec:clu-half}

Now and then the count gives a half, for example 3.5. There is no half ring, so something is wrong with the formula or with the usual number of bonds. F4 has the three reasons (@sec:ske-half): a slip of the pen, an ion, or a molecule with an electron that has no partner. In this volume the third case comes often. The mass spectrometer makes such things all day, and Chapter 2 needs the half as a tool.

::: check chk:clu-rings
@fig:clu-check-rings has five skeletons.

1. Read $D$ from each drawing: count the rings and the extra bonds.
2. Write the five formulas and compute $D$ from them. Do the two ways agree?
3. Which two of the five have the same formula?
4. A friend writes $\ce{C7H9}$ for one of them. How do you see at once that this is wrong?
:::

::: figure fig:clu-check-rings {fig=a2-01-check-rings width=1}
For the check. Five molecules without their names and formulas.
:::
