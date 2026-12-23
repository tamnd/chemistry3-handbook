---
title: Count Before You Draw
---

A friend shows you a skeleton and says that it is ibuprofen, $\ce{C13H18O2}$. Before you count one single corner, you can ask how many rings and double lines must be in it. The formula has the answer, and it takes one line of arithmetic. How can a formula know this, when it does not even say which atoms are neighbours?

## A ring costs two hydrogens {#sec:ske-costs-two}

Hexane has six carbons and fourteen hydrogens. It has no ring and no double line, and there is no place left for another hydrogen. @fig:ske-costs-two shows two ways to change that.

::: figure fig:ske-costs-two {fig=f4-05-ring-costs-two width=1}
Six carbons in three molecules. Each change from hexane, a double line or a ring, takes two hydrogens away.
:::

Put a double line at the end of the chain. Two carbons now share one more pair, so each of them has one hydrogen less. Or join the two ends to a ring. Again two carbons get one more bond, and again each loses a hydrogen. The formula is $\ce{C6H12}$ in both cases. It cannot say which of the two you have. But it says that you have one of them.

So the missing hydrogens are like a receipt. Each pair that is missing has paid for one ring or for one extra bond.

::: definition def:ske-unsaturation (Degree of unsaturation) {lean="none: a name for a count that the derivation below gives"}
The **degree of unsaturation** of a molecule is the number of its rings plus the number of its extra bonds. A double bond has one extra bond, and a triple bond has two.
:::

The word comes from the idea that hexane is full, or *saturated*, with hydrogen. What is the largest number of hydrogens, when there are nitrogen and oxygen too?

::: derivation der:ske-unsaturation (Rings and extra bonds from a formula)
A molecule has $C$ carbons, $N$ nitrogens, $O$ oxygens, $X$ halogen atoms and $H$ hydrogens. Carbon has four bonds, nitrogen three, oxygen two, and hydrogen and the halogens one.

1. *Only carbon, no ring, single bonds.* The $C$ carbons are held together by $C - 1$ bonds, one for each carbon after the first. All carbons together have $4C$ bonds to give, and each bond between them uses two of these. So $4C - 2(C - 1) = 2C + 2$ are left for hydrogen. Branches change nothing, because the number of lines stays the same.
2. *An oxygen adds no place.* Open any bond and put the oxygen in between. It has two bonds, and both are used.
3. *A nitrogen adds one place.* Put it into a bond in the same way. It has three bonds, two are used, and one is free for a hydrogen.
4. *A halogen takes the place of a hydrogen.* It has one bond, as hydrogen has.
5. *So the most hydrogens are* $2C + 2 + N - X$.
6. *Each ring and each extra bond* joins two atoms that are already part of the molecule. Each of the two gives up one hydrogen. This takes two away.

The number of missing hydrogens is $2C + 2 + N - X - H$, and half of it is
$$ \text{rings} + \text{extra bonds} = \frac{2C + 2 + N - H - X}{2}. $$ {#eq:ske-unsaturation}
:::

::: lean der:ske-unsaturation
**A computer checked this.** Lean checked @eq:ske-unsaturation for every molecule in which each atom has the number of bonds named here. It counted the rings as the lines that you must cut until no ring is left and the molecule is still in one piece. Charges, and atoms with another number of bonds, are not in the proof.
:::

Oxygen does not appear in the result. This looks like an error at first, and step 2 is the reason why it is none. Sulfur with two bonds behaves in the same way.

Test it with something that you can count, best with molecules that have no carbon at all. Water has no carbon and no nitrogen, so the number is $(2 - 2)/2 = 0$. Ammonia gives $(2 + 1 - 3)/2 = 0$. For caffeine, $\ce{C8H10N4O2}$, you get $(16 + 2 + 4 - 10)/2 = 6$, and @fig:ske-six finds all six in the drawing.

::: figure fig:ske-six {fig=f4-05-six-of-caffeine width=0.9}
Caffeine has two rings and four double bonds. Two and four make the six that its formula demands.
:::

If you count rings, count each side once and take the smallest rings. The outer edge of caffeine is a ring of nine, but it is made of the two others and does not count again. There is a safe way to check: the number of rings is the number of lines you must cut until no ring is left.

## Four substances on one page {#sec:ske-ledger}

@fig:ske-ledger puts the hydrogens that are there beside the hydrogens that would fit. If the figure moves on your screen, choose a formula and watch the number. Try to make it zero with caffeine's eight carbons and four nitrogens.

::: figure fig:ske-ledger {fig=f4-05-unsaturation-ledger width=1 interactive=formula-to-number}
Hydrogens in four molecules, and the empty places. Two empty places make one ring or one extra bond.
:::

::: example ex:ske-ibuprofen (Is the drawing complete?)
*Your friend's drawing.* Ibuprofen is $\ce{C13H18O2}$.

*The number.* There is no N and no halogen, so it is $(26 + 2 - 18)/2 = 5$.

*The drawing.* The first skeleton in @fig:ske-layout has one ring, three double lines in it and one double line at an O. That makes $1 + 3 + 1 = 5$. The drawing passes.

*What have you tested?* Only that no double line and no ring was lost. A methyl group in the wrong place gives the same number. If you want to be sure of the formula, you still count the carbons. The two counts together find most slips of the pencil.
:::

::: example ex:ske-aspirin (What can be in it?)
*Given.* Aspirin is $\ce{C9H8O4}$, and you have no drawing.

*The number.* It is $(18 + 2 - 8)/2 = 6$.

*What does 6 tell you?* The molecule has nine carbons and few hydrogens, so think of a benzene ring first. It takes four of the six: one ring and three extra bonds. Two are left. With four oxygens in the formula, two C=O are a good guess.

*The answer.* Aspirin has a benzene ring with two groups on it. One is $\ce{COOH}$ and the other $\ce{OCOCH3}$, and each has one C=O. Together there are one ring and five double bonds. The formula could not have told you that. It told you how many to look for.
:::

Four is a number to remember. When a formula gives 4 or more, and there are six carbons or more, a benzene ring is the first thing to think of. It is not the only one: a chain with four double bonds gives 4 as well. In @lab:ske-hidden you look for the benzene rings among 36 substances in this way, and @lab:ske-relay shows what a formula cannot pass on.

## Half a number {#sec:ske-half}

Suppose that you count a skeleton of paracetamol and write down $\ce{C8H9O2}$. The number is $(16 + 2 - 9)/2 = 4.5$. There is no half ring. What has happened? @fig:ske-half has two repairs.

::: figure fig:ske-half {fig=f4-05-half-a-number width=1}
A formula with half a number and two repairs of it. A molecule with full shells has a whole number.
:::

You have forgotten the nitrogen, and the number noticed it. Half a number means one of three things: you made a slip in counting, or the formula belongs to an ion, or the molecule has a lone electron. Nitrogen monoxide is of the third kind. With $N = 1$ and no carbon and no hydrogen it gives $(2 + 1)/2 = 1.5$. Such molecules are few, so look for the slip first.

What about an ion? Take the charge away before you count. The acetate ion is acetic acid without $\ce{H+}$, so put the hydrogen back and count $\ce{C2H4O2}$: the number is 1, for the C=O. The ammonium ion has one $\ce{H+}$ too many, so take it off and count ammonia.

And if the number is less than zero, there are more hydrogens than places. $\ce{CH6}$ would have $(2 + 2 - 6)/2 = -1$. Check the formula, or ask if two molecules have been written together. The rule is about one molecule in one piece, with atoms that have the usual number of bonds. In a salt, or in sulfuric acid where the sulfur has more than two bonds, it says nothing that you could use.

::: check chk:ske-unsaturation
1. Compute the number for vanillin, $\ce{C8H8O3}$, and find it in @fig:ske-vanillin.
2. A molecule $\ce{C5H8}$ has no ring. Name two ways to spend its number.
3. Diclofenac is $\ce{C14H11Cl2NO2}$. What does the formula give, and what do you count in @fig:ske-letters?
4. Somebody reads the formula $\ce{C7H8N}$ from a drawing. What do you tell them?
5. Why does the number not change when an OH group takes the place of a hydrogen?
:::
