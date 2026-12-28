---
title: Count without Missing One
---

Here are the two bottles again, with what is in them.

::: figure fig:cis-two-colours {fig=i2-03-same-analysis-two-colours width=1}
Two solutions, two arrangements, one formula. In the green ion the two chlorides are across from each other, in the violet one they are neighbours. The arc stands for the two carbon atoms of en. The colours are drawn, not measured, and the shapes are ideal.
:::

If you want to count forms, you do it with drawings like the ones in the middle of @fig:cis-two-colours. And there the trouble begins.

## Two, or one twice? {#sec:cis-same-or-different}

::: figure fig:cis-same-or-different {fig=i2-03-same-or-different width=1 interactive=turn-and-compare}
Three drawings of an octahedron with two B and four A. Two of them are the same ion, seen from two sides. On the web page you turn one of two models until it fits on the other, or until you are sure that it never will.
:::

Three drawings. How many ions? Take your time.

In the first drawing the two B are above and at the lower left. In the second they are both in front. In the third they are above and below. The first two look different on paper, and they are the same thing: take the first ion between your fingers, tip it forward, and you hold the second. In both there is a right angle between the two B. The third one has them on one line. No turn makes a right angle straight, so it is another form.

This is the oldest trap of the whole subject. *A drawing is a thing seen from one side.* Turn the thing, and you get another drawing of the same thing. An ion in a bottle turns all the time and has no front. So the question is never "Do the drawings look alike?" It is "Can I turn the one into the other?"

::: remark rem:cis-turn-and-compare (Turn, compare, cross out)
To count the forms of a complex:

1. Write down *all* ways to put the ligands on the places, without thinking about turns. Compute first how many there must be, so that you know when the list is full.
2. Take the first one that is left. Turn it in all ways. Each arrangement that you meet on the list is the same form: cross it out.
3. Go on with the next one that is left, until the list is empty. The number of times you had to begin is the number of forms.
4. At the end, hold a mirror to each form. If its image is on the list of *another* form, the two are a pair of hands.
:::

Nothing in this needs a good eye. It needs patience. The list tells you when to stop, and that is the difference from the lab in F4 (@lab:cpx-models), where you stopped when you had found nothing new for a while.

Two forms with the same parts and the same bonds, of which no turn makes one into the other, are *isomers*. Cis and trans are one kind. Hands are another kind, and in the last section there will be a third.

## Fifteen pairs {#sec:cis-fifteen}

::: example ex:cis-count-ma4b2 (Four A and two B)
How many forms has $\ce{[MA4B2]}$ as an octahedron, and how many as a flat hexagon?

*How long is the list?* The first B has six places, the second has five, and it does not matter which came first. So there are $6 \times 5/2 = 15$ pairs of places. The four A fill the rest.

*The octahedron.* Take the pair "above, below". Turning brings it onto "left, right" and onto "front, behind". That is 3 pairs, all with 180° at the metal. Cross them out. 12 are left. Take "above, front". A quarter of a turn about the upright line gives "above, right", and so on, and tipping the ion gives the rest. All 12 have a right angle, and each can be turned into each. The list is empty, and we began twice: 2 forms.

*The hexagon.* The 15 pairs are 6 pairs of neighbours, 6 pairs with one place between them, and 3 pairs across. No turn changes the distance of two corners. So we begin three times: 3 forms.

*Check.* $3 + 12 = 15$ and $6 + 6 + 3 = 15$. Nothing is lost.
:::

::: figure fig:cis-fifteen {fig=i2-03-fifteen-pairs width=1}
All fifteen ways to mark two of the six corners of an octahedron. Twelve have a right angle at the metal, and three are straight. The list is complete, because it has fifteen drawings.
:::

You can see all of it at once in @fig:cis-fifteen. Fifteen bottles could have been filled. They would hold two substances.

## A tree for six ligands {#sec:cis-tree}

With $\ce{[MA2B2C2]}$ the list has 90 lines: 15 pairs of places for the two A, then 6 pairs for the two B in the four that are left, and then the C have no choice. $15 \times 6 = 90$. You can write 90 lines on a rainy Sunday. Or you ask questions, always the same one: *are these two across from each other?*

::: figure fig:cis-tree {fig=i2-03-count-in-a-tree width=1}
The count for two A, two B and two C as a tree. Each fork asks whether two equal ligands are across from each other. The tree has six ends, and the last two are a pair of hands.
:::

::: example ex:cis-count-ma2b2c2 (Two of each)
How many forms has an octahedron with two A, two B and two C?

*The two A are across.* The other four places are a square, and it holds two B and two C. Either the B are across, and then the C are too, or the B are neighbours, and then the C are too. That is 2 forms.

*The two A are neighbours, the two B are across.* Then the C fill the last two places, and they are neighbours. 1 form.

*The two A are neighbours, the two C are across.* The same with other letters. 1 form.

*No pair is across.* Across from one A there is a B, across from the other A there is a C, and the last B and the last C face each other. This can be done in two ways, and they are mirror images of each other. No turn brings one onto the other. 2 forms.

*Together* $2 + 1 + 1 + 2 = 6$. If you count a form and its mirror image as one, there are 5. Both numbers are right. They answer two different questions, so always say which one you mean.
:::

Take the last case in your hand, if you do not believe it. In F4 you could build it (@lab:cpx-models). It is the first ion of this chapter that has a left and a right, and no carbon atom was needed for that. Keep it in mind for later.

## Count by turning {#sec:cis-average}

There is a third way, and it needs no list and no tree. It needs only the turns. An octahedron has 24 of them. Each one moves the six corners among themselves, so it is a way to shuffle six numbers. Does a turn leave an arrangement as it was? If you can answer that, you can count.

::: derivation der:cis-count-of-forms (Forms from turns)
*The claim.* Take each turn of the shape and count the arrangements that it leaves unchanged. Add these numbers up, and divide by the number of turns. What comes out is the number of forms.

*Why.* Think of one form and of all its drawings, say $k$ of them. Take one of these drawings and turn it in all 24 ways. You meet each of the $k$ drawings, and you meet each of them equally often, namely $24/k$ times. So you meet the drawing itself $24/k$ times too. This says that $24/k$ turns leave it unchanged. Now add this up over the $k$ drawings of the form: $k \times 24/k = 24$. It is always 24, for a form with many drawings and for one with few. So all forms together give 24 times the number of forms. Divide by 24.

*Four A and two B on the octahedron.* The turn that does nothing leaves all 15 arrangements unchanged. For the other turns ask where the two B can sit.

- 6 turns by a quarter about a line through two corners: the B can sit on this line only. $6 \times 1 = 6$.
- 3 turns by a half about such a line: on the line, or on one of the two other lines. $3 \times 3 = 9$.
- 8 turns by a third about a line through the middle of two faces: every corner moves in a group of three. $8 \times 0 = 0$.
- 6 turns by a half about a line through the middle of two edges: the corners change places in three pairs, and the B can be any of the three. $6 \times 3 = 18$.

The sum is $15 + 6 + 9 + 0 + 18 = 48$, and $48/24 = 2$.

*Six different ligands.* There are $6 \times 5 \times 4 \times 3 \times 2 \times 1 = 720$ arrangements. A turn that moves a corner puts another ligand there. So only the turn that does nothing leaves an arrangement unchanged, and the sum is 720. The octahedron has $720/24 = 30$ forms.

*The hexagon.* It has 12 turns: six in its plane and six that turn it over. For four A and two B the sum is 36, and $36/12 = 3$. All agrees with the list.
:::

::: lean der:cis-count-of-forms
**A computer checked this.** Lean checked the rule of counting for each finite set of turns that is a group, and for each finite list of arrangements. Then it counted for itself. The octahedron has 24 turns, and the flat hexagon has 12. Four A and two B have 2 forms on the octahedron and 3 on the hexagon. Six different ligands have 30 forms on the octahedron.
:::

In these numbers a form and its mirror image are two, because no turn makes one into the other. If you want them as one, let the mirror images take part, as 24 more moves, and divide by 48.

The way of @der:cis-count-of-forms is good for large numbers. The tree is better for understanding, and the list is better when somebody doubts you. All three agree.

## The numbers in one table {#sec:cis-table}

Here is what you get for three shapes. The first number counts a form and its mirror image as two, and the number in brackets counts them as one. In a flat hexagon there is no difference between the two. AA is a ligand like en that reaches from one place to a neighbour and no further.

| Formula | Octahedron | Prism | Flat hexagon | Example |
| --- | --- | --- | --- | --- |
| $\ce{MA5B}$ | 1 (1) | 1 (1) | 1 | $\ce{[CoCl(NH3)5]^2+}$ |
| $\ce{MA4B2}$ | 2 (2) | 4 (3) | 3 | $\ce{[CoCl2(NH3)4]+}$ |
| $\ce{MA4BC}$ | 2 (2) | 5 (3) | 3 | $\ce{[CoCl(H2O)(NH3)4]^2+}$ |
| $\ce{MA3B3}$ | 2 (2) | 4 (3) | 3 | fac and mer |
| $\ce{MA3B2C}$ | 3 (3) | 10 (6) | 6 | see the check below |
| $\ce{MA2B2C2}$ | 6 (5) | 18 (11) | 11 | the tree |
| $\ce{M(AA)2B2}$ | 3 (2) | 5 (4) | 2 | $\ce{[CoCl2(en)2]+}$ |
| $\ce{M(AA)3}$ | 2 (1) | 2 (2) | 1 | $\ce{[Co(en)3]^3+}$ |
| MABCDEF | 30 (15) | 120 (60) | 60 | six different ligands |

::: figure fig:cis-count-table {fig=i2-03-count-table width=1}
Five rows of the table for the octahedron, with the forms drawn small: how many arrangements there are, and how many drawings belong to each form. The numbers under each row add up to the length of its list.
:::

Look at the row with six different ligands. An octahedron has 30 forms, and a chemist who found two of them would know next to nothing. Counting is a good witness only when the numbers are small.

::: figure fig:cis-check-draw-all {fig=i2-03-check-draw-all width=1}
For @chk:cis-draw-all. Three drawings of a complex with three A, two B and one C.
:::

::: check chk:cis-draw-all
The three drawings of @fig:cis-check-draw-all have three A, two B and one C.

1. Two of the three are the same form. Which two? Say what is across from what.
2. The table of @sec:cis-table gives three forms for $\ce{MA3B2C}$. Which one is missing in the figure? Draw it.
3. A list for this formula has 60 lines. Where does the number come from?
4. Has any of the three forms a left and a right?
:::
