---
title: Exchanges as a group
---

Three chairs stand in a row, and three people sit on them. In how many ways can they sit? The answer is six, and you have met this number often. It is the number of moves of ammonia. This is no accident, and the last section of the volume uses it to answer the question from its first pages.

## Orders of three things and of four {#sec:flx-orders}

Write the numbers 1, 2 and 3 on the corners of a triangle with equal sides. Each move of the triangle carries corners to corners, so each move is an exchange of the three numbers. The turns by 120° give (123) and (132). A mirror through corner 3 leaves 3 in its place and gives (12). Two different moves give two different exchanges, and there are six of each. So the group $\mathrm{C_{3v}}$ and the exchanges of three things are *the same group with two names*.

::: figure fig:flx-three {fig=f7-14-orders-of-three width=1}
The six exchanges of three things, and the six moves of a triangle.
:::

All exchanges of $n$ things together are a group. If you do two of them one after the other, you have done an exchange. One of them leaves everything where it is, and each one can be undone. This group is called the **permutation group** of $n$ things. It has $n!$ members.

The short way of writing helps with the classes. (123) is a *ring* of three: 1 goes to the place of 2, 2 to the place of 3, and 3 back to the place of 1. A number that is not written stays. Now recall what a class is: moves of the same kind, seen from different sides (@def:mtb-class). For exchanges, "seen from a different side" only means that you give the things other names. Other names change (123) into (124) or (243), but never into (12). A ring of three stays a ring of three. So **two exchanges are in the same class if their rings have the same lengths**.

::: example ex:flx-four-things (Four things)
*How many?* $4! = 24$.

*Sort by rings.* No ring: 1. One ring of two, as (12): there are six pairs, so 6. Two rings of two, as (12)(34): 3. One ring of three, as (123): choose the one that stays, 4 ways, and go round in one of two senses, so $4 \times 2 = 8$. One ring of four, as (1234): begin with 1, then the others follow in $3 \times 2 \times 1 = 6$ ways.

*Check.* $1 + 6 + 3 + 8 + 6 = 24$.

*Look for the shape.* You know a group with 24 moves in classes of 1, 8, 3, 6 and 6. It is $\mathrm{T_d}$, the group of methane. Its four hydrogen atoms can stand in 24 orders, and each order is reached by one move. The mirrors are the rings of two, the turns by 120° are the rings of three, the half turns are the pairs of rings, and the turns with a mirror, $S_4$, are the rings of four.
:::

::: figure fig:flx-four {fig=f7-14-orders-of-four width=1}
The 24 exchanges of four things in classes, beside the 24 moves of methane.
:::

So you have carried two permutation groups with you since Chapter 4, without this name. With five things it ends. $\ce{PF5}$ has 12 moves, and five atoms have 120 orders. Most of the orders cannot be reached by a move of the shape at rest.

## The group of a molecule that does not stand still {#sec:flx-large-group}

Now treat $\ce{PF5}$ as we treated ammonia. For an instrument that looks for a long time, each exchange of its atoms can happen, because the walk among the 20 forms reaches them all. With the star, the inversion of all, there are twice as many acts: $2 \times 120 = 240$. This is the exchange group of the moving molecule.

The molecule at rest can do only twelve of them. And now an old law from Chapter 4 pays back. Lay out the 240 in rows of the twelve (@der:mtb-lagrange). You get $240/12 = 20$ rows. **Each row is one of the twenty forms.** We counted them with $5!/6$, and this is the same count: if you leave out the star, both numbers become half as large.

Ammonia fits too. Its large group has 12 and the group at rest has 6. That makes two rows, the two pyramids.

::: proposition prop:flx-which-symmetry (Which symmetry has it?) {lean="none: a rule for work and no theorem"}
Say first how long you look. Then list the moves that the molecule can do in this time.

- If the shape does not change in this time, take the group of the shape at rest.
- If it goes through several equal shapes, take the exchange group with all exchanges that this can bring about.

The larger group has fewer kinds of atoms and finer names for levels.
:::

This is the answer to the question of @sec:kal-move. *What are the moves of a molecule whose atoms move?* Those that lead from what the molecule is to something that you cannot tell from it, **in the time in which you look**. In Chapter 1 the friend closed the eyes, and you did the move. Now the molecule does it by itself, and the instrument has its eyes closed.

::: figure fig:flx-means {fig=f7-14-what-symmetry-means-now width=1}
Four molecules, the time of a method, and the group that you use for it.
:::

## A molecule with more than a million forms {#sec:flx-bullvalene}

How far can this go? In 1963 people thought about a molecule that nobody had made, and they said what it should do. Soon after, Gerhard Schröder made it [@bismillah2020]. It is called bullvalene, $\ce{C10H10}$. The name comes from "Bull", the nickname of William Doering, who was one of the first to think about it. Ten carbon atoms make a cage, and each of them holds one hydrogen atom. At the bottom stands a ring of three, at the top one single atom, and three arms with one double bond each lead from the ring to the top.

::: figure fig:flx-bullvalene {fig=f7-14-bullvalene-one-step width=1 interactive=bullvalene-one-step}
One step of bullvalene. One bond of the small ring opens. A new bond closes at the other end of the two arms beside it. Two of the three double bonds take new places.
:::

The step looks wild, but each atom moves only a little. One bond of the small ring opens. The two carbon atoms at the other ends of the same two arms come together, and close a new ring of three with the atom at the top. The double bonds of these two arms move over. What have you got? A ring of three, three arms with a double bond, and one atom at the top. *It is bullvalene again*, and the atoms have changed their roles. There are three such steps from each form, one for each bond of the small ring.

::: example ex:flx-bullvalene (Bullvalene)
*The forms.* Ten atoms and ten places give $10! = 3{,}628{,}800$ orders. The shape has the group $\mathrm{C_{3v}}$, and three of its six moves are turns. So there are
$$ \frac{3{,}628{,}800}{3} = 1{,}209{,}600 \text{ forms} . $$

*Can it reach them all?* A count of forms does not say this. We let a program walk, step by step, from one form to all that can be reached. It came to every one of the 1,209,600. The farthest one is 29 steps away, and it is a single one.

*What does the magnet see?* At rest there are four kinds of hydrogen: one at the top, and three times three in the arms and in the ring. When it is cold enough, there are indeed four lines, as an encyclopedia reports [@wikipediabullvalene2026]. At room temperature each atom goes through all ten places, and there is **one** wide line for ten hydrogen atoms. When the substance gets warmer still, this line gets sharp [@bismillah2020].
:::

::: figure fig:flx-million {fig=f7-14-million-forms width=1}
The number of forms of some molecules, on a ruler of powers of ten.
:::

What is *the* structure of bullvalene? At each moment it is a cage with one ring of three. But you cannot say which three atoms are in the ring without saying when. For a chemist who has the bottle on the table, the ten hydrogen atoms are equal. No shape at rest with ten carbon atoms in such a cage could make them so. The exchange group does.

::: misconception mis:flx-no-symmetry (A molecule that moves has no symmetry)
"The atoms run about, so there is no order any more." It is the other way round. A molecule at rest can do few exchanges, and one that moves can do more. Its group is *larger*. For ammonia it goes from 6 to 12, and for $\ce{PF5}$ from 12 to 240. What you lose is the shape at one moment, and what you gain is that more atoms are equal (@sec:flx-large-group). (We know of no study that counted how often people think this. We wrote it down as an easy slip.)
:::

::: check chk:flx-exchanges
1. How many exchanges of five things are a single ring of five?
2. An exchange sends 1 to the place of 3, 3 to the place of 1, and 2 to the place of 4, and 4 to the place of 2. Write it with rings. Which move of methane is it?
3. The exchange group of a molecule has 48 members, and the group of its shape at rest has 8. How many forms are there?
4. Bullvalene has three steps from each form. How many steps are there between all the forms together, if you count each step and its way back as one?
:::
