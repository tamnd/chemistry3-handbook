---
title: Put the Hydrogens Back
---

A drawing without hydrogens is of use only if you can put them back, each one, without a list. In hexane this was easy, because every carbon had single lines. On the mug there are double lines, rings and other atoms. Does one rule still do for all of it?

## Four minus the lines {#sec:ske-hidden}

Put your finger on a corner and count the lines that end there. A double line stands for two bonds, so it counts as two. What is missing to four bonds is hydrogen, and there is nothing else that it could be, because every other atom has its letter in the drawing.

::: law law:ske-hidden-hydrogens (Hidden hydrogens) {evidence=lab:ske-hidden lean="none: a rule of counting that rests on the four bonds of carbon, and those are a fact of experience"}
A carbon without a letter and without a charge has
$$ \text{hidden hydrogens} = 4 - \text{lines}, $$ {#eq:ske-hidden}
where a double line counts as two and a triple line as three.
:::

@fig:ske-lines-give-h goes through all cases. You will soon know them without arithmetic: an end has three, a plain corner has two, a corner with a branch has one, and a full corner has none.

::: figure fig:ske-lines-give-h {fig=f4-05-three-lines-one-h width=1}
A corner with one to four lines, and the hydrogens that it hides. The dotted ends mean that the molecule goes on there. In the lower row one of the lines is double.
:::

How far can you trust the rule? It has the same limits as the four bonds of carbon. Carbon monoxide breaks it, and so do a few molecules that live for a tiny part of a second, in which a carbon has only three bonds and one lone electron. A careful writer gives such a carbon its letter or its dot. When a drawing shows a bare corner, the rule holds. You can test it with real substances in @lab:ske-hidden, where 36 formulas stand beside the counts of rings and double bonds. That tests the sum over a whole molecule, and not each corner alone.

::: example ex:ske-caffeine (The ten hydrogens of caffeine)
*Carbons.* On the skeleton of @fig:ske-count-hidden there are three ends and five corners without a letter. That gives 8 carbons.

*The three ends.* Each has one line, so each hides $4 - 1 = 3$ hydrogens. That makes 9.

*The corner of the small ring between two nitrogens.* It has one single line and one double line, so it hides $4 - 3 = 1$.

*The four other corners.* Each has a double line and two single ones. That is four, and $4 - 4 = 0$.

*The formula.* The sum is $9 + 1 = 10$ hydrogens. With four N and two O the formula is $\ce{C8H10N4O2}$, and with 194.19 g/mol its molar mass is the one in the database [@pubchem2026].
:::

::: figure fig:ske-count-hidden {fig=f4-05-count-by-colour width=1 interactive=count-the-hidden}
Caffeine with the number of hidden hydrogens on each carbon. If the figure moves, go from carbon to carbon, and say the number before the figure does.
:::

Now you know where the eighteen atoms of the opening are: eight at the ends and corners, and ten more that follow from them.

It helps to go in a fixed order, always the same. First count the carbons. Then go round once more for the hidden hydrogens and add them up as you go. Last, read the letters, and do not forget a hydrogen that is written beside O or N. Whoever counts carbons and hydrogens in one round loses one of them sooner or later.

::: example ex:ske-vanillin (Hidden and written hydrogens)
Vanillin gives vanilla its smell. Its skeleton stands on the left in @fig:ske-vanillin.

*Carbons.* The ring has six corners. One end hangs on an oxygen. One corner outside the ring has a double line to O. That makes 8.

*Hidden hydrogens.* The end has 3. The corner outside the ring has one single line and one double line, so it has 1. In the ring each corner has one single and one double line from the ring itself, which is three. Three of the corners have one more line to the outside and hide nothing. The three others hide 1 each. The sum is $3 + 1 + 3 = 7$.

*Letters.* There are three O, and one of them has an H beside it.

*The formula.* The hydrogens are $7 + 1 = 8$, and vanillin is $\ce{C8H8O3}$.
:::

::: figure fig:ske-vanillin {fig=f4-05-vanillin-counted width=1}
Vanillin as a skeleton, and with the count at each carbon. Seven hydrogens are hidden, and the eighth is written in OH.
:::

## A carbon with five bonds {#sec:ske-five}

The same count finds the most common mistake in drawings by hand. If the lines at a corner add up to five, then $4 - 5$ gives a hydrogen count of minus one, and the drawing is wrong. @fig:ske-five-bonds has four such cases. A carbon has room for four shared pairs in its outer shell, and a fifth does not fit.

::: figure fig:ske-five-bonds {fig=f4-05-five-bonds width=1}
Four faulty drawings and a repair of each. In the first one the double line in the ring is easy to miss. In the third one the letters say $\ce{CH3}$, and the two lines add two bonds to those three.
:::

Five plain lines at one corner catch the eye, as in the second drawing of @fig:ske-five-bonds. The other three slip through more easily, and they have something in common: a part of the bonds does not look like a line. It is in the second stroke of a double line, or in the small 3 of $\ce{CH3}$. So look at two places first when you check a drawing: a corner of a ring with a double line, and letters in the middle of a chain.

There can be more than one repair. The drawing with the ring shows only that something is wrong, and it cannot say which molecule its author had in mind.

## A charge changes the count {#sec:ske-charge}

Some corners have a plus or a minus. You will meet them in Chapter 7, where they appear for a moment in the middle of a reaction. What do they hide?

Count electrons. A carbon atom has four electrons in its outer shell, one for each bond. With a plus it has lost one, so it has three left and forms three bonds. With a minus it has five. Two of them stay together as a lone pair, and the three others form three bonds. So the number is the same for both signs, and @fig:ske-charge has the examples:
$$ \text{hidden hydrogens at } \ce{C+} \text{ or } \ce{C-} = 3 - \text{lines}. $$

::: figure fig:ske-charge {fig=f4-05-charge-changes-count width=1}
Methane and two ions with one carbon, and below them a corner with two lines. A charge at the corner, plus or minus, costs one hydrogen.
:::

::: pitfall
You might expect that a plus takes a hydrogen away and a minus adds one. Both take one away. If you add $\ce{H+}$ to the ion $\ce{CH3-}$, you get methane, and if you add $\ce{H-}$ to $\ce{CH3+}$, you get methane too.
:::

::: check chk:ske-hidden
1. How many hydrogens hide at a corner with one double and one single line? And at an end with a double line?
2. A skeleton is a ring of six corners with no double line and no letter. What is its formula?
3. The same ring has one double line. What is the formula now?
4. A zigzag of three lines has OH at one of its ends, drawn as a fourth line to the letters. What is the formula of this molecule?
5. Somebody writes $\ce{CH2}$ at the end of a chain. How many bonds has this carbon, and what is the repair?
:::
