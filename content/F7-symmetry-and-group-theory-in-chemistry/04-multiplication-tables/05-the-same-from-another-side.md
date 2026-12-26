---
title: The same from another side
---

A model of ammonia stands on a round table. You sit in front of place 1, and you say: "The mirror that goes through the atom in front of me." Your friend sits at place 2 and says the same sentence. You mean $\sigma_1$, your friend means $\sigma_2$. You use the same words for two moves, and neither of you can say what makes them different. The model looks the same from both chairs.

We want to call such moves *of one kind*. For this we need a test that uses only the table.

## Walk round the model {#sec:mtb-walk-round}

::: figure fig:mtb-walk {fig=f7-04-walk-round-the-model width=1 interactive=walk-round-the-model}
You walk round the table by one third. The model looks as before, and the mirror that was in front of you is now another one.
:::

Walking to the next chair or turning the model on the table: the model cannot tell. So let us turn the model. Your friend at place 2 wants to do "the mirror in front of me", but only you, at place 1, are able to do a mirror. What can you do together?

1. Turn the model back by one third. What was in front of your friend is now in front of you.
2. Do your mirror, $\sigma_1$.
3. Turn the model forward by one third.

In signs, with the first move on the right, this is $C_3\,\sigma_1\,C_3^{-1}$. Look it up in the table, or do it with the card: $C_3^{-1}$ is $C_3^2$, then $\sigma_1C_3^2 = \sigma_3$, and then $C_3\sigma_3 = \sigma_2$. It is the mirror of your friend, as it should be.

::: figure fig:mtb-qrq {fig=f7-04-q-r-q-back width=1}
Turn back, do the mirror through place 1, turn forward. The three moves together are the mirror through place 2.
:::

Do this with any two moves $Q$ and $R$. The move $QRQ^{-1}$ is the move $R$ after somebody has carried its axis or its plane along with $Q$. If $Q$ brings the line through place 1 onto the line through place 2, then $Q\sigma_1Q^{-1}$ is the mirror on the new line. The angle of a turn stays what it was, a mirror stays a mirror, and an $S_4$ stays an $S_4$. Only the place changes.

::: definition def:mtb-class (A class) {lean="none: a definition, with nothing to prove"}
Two moves $R$ and $S$ of a group belong together if the group has a move $Q$ with $S = QRQ^{-1}$. A **class of moves** is the set of all moves that belong together with one of them.
:::

Mind the words *if the group has a move* $Q$. It is not enough that you could carry the one mirror to the other with your hand. The motion that carries it must itself be a move of the molecule. The two mirrors of water stand at 90°, and a quarter turn would carry the one to the other. Water has no quarter turn. One of its mirrors holds all three atoms, and the other one exchanges the two hydrogen atoms. From no chair do they look alike.

## Three classes in ammonia {#sec:mtb-classes}

::: example ex:mtb-classes-of-ammonia (The classes of ammonia)
*Begin with $E$.* For every $Q$ we have $QEQ^{-1} = QQ^{-1} = E$. So $E$ is a class by itself.

*Take $C_3$.* With $Q$ a turn you get $C_3$ again, because turns about one axis change places. With a mirror: $\sigma_1C_3\sigma_1 = \sigma_2\sigma_1 = C_3^2$. So $C_3$ and $C_3^2$ are together. In the mirror a turn against the clock is a turn with the clock.

*Take $\sigma_1$.* $E$ and $\sigma_1$ leave it. $C_3$ makes $\sigma_2$ of it, and $C_3^2$ makes $\sigma_3$. All three mirrors are together.

Nothing is left. The classes have 1, 2 and 3 moves, and $1 + 2 + 3 = 6$.
:::

::: figure fig:mtb-classes {fig=f7-04-classes-of-ammonia width=0.85}
The table once more, with lines between the three classes. The classes cut the table into nine blocks.
:::

Books use this to make their lists short. In place of six moves they write $E$, $2C_3$, $3\sigma_\mathrm{v}$: one of the first kind, two of the second, three of the third. The number in front counts the moves in the class. The small v says that the mirror contains the main axis. It stands upright, and "vertical" is the word behind the letter. In Chapter 6 a whole table hangs on these three heads.

*What the test forbids.* Two moves in one class have the same order, and they are the same kind of move by the same angle, one way round or the other. You can use this as a first sieve. The reverse is not true, as water shows. Here is a second case where the eye helps.

::: figure fig:mtb-mirror-kinds {fig=f7-04-mirrors-of-two-kinds width=1 interactive=mirrors-of-two-kinds}
Xenon tetrafluoride, a flat square. Two upright mirrors go through fluorine atoms, two go between them. A quarter turn carries a mirror to the other one of its pair, and never to one of the other pair.
:::

Each move of the square carries a mirror through atoms to a mirror through atoms, because it carries atoms to atoms. So the four upright mirrors are two classes. Books call the first pair $2\sigma_\mathrm{v}$ and the second $2\sigma_\mathrm{d}$, with d for the diagonal between the axes.

## How large can a class be? {#sec:mtb-class-size}

In ammonia the classes have 1, 2 and 3 moves. All three numbers divide 6. For a subgroup this had to be so. A class is no subgroup, and still it is no accident.

::: derivation der:mtb-class-size (The size of a class divides the order of the group)
Take one move $R$ from a group with $h$ moves, and let $Q$ run through all of them.

*Collect those that do nothing to $R$.* $QRQ^{-1} = R$ means the same as $QR = RQ$: these are the moves that change places with $R$. $E$ is one of them. If two moves change places with $R$, then their product does, too. So they are a subgroup. Let it have $n$ moves.

*Lay out the group in rows of this subgroup,* as in @der:mtb-lagrange. There are $h/n$ rows. All moves of one row have the form $PS$, where $P$ began the row and $S$ changes places with $R$.

*All moves of a row make the same of $R$.* $(PS)R(PS)^{-1} = P\,(SRS^{-1})\,P^{-1} = PRP^{-1}$.

*Two rows make different things of it.* If $QRQ^{-1} = PRP^{-1}$, then $P^{-1}Q$ changes places with $R$. So $P^{-1}Q$ is in the subgroup, and $Q$ stands in the row of $P$.

*Count.* The class of $R$ has as many moves as there are rows:
$$ \text{size of the class} = \frac{h}{n} . $$
It divides $h$, because $n$ times the size is $h$.
:::

::: lean der:mtb-class-size
**A computer checked this.** Lean checked this for every finite group. Take the size of the class of $R$, and multiply it by the number of moves that change places with $R$. The result is the order of the group, so the size of the class divides it.
:::

Test it. $\sigma_1$ changes places with $E$ and with itself, so $n = 2$ and the class has $6/2 = 3$ moves. $C_3$ changes places with the three turns, so the class has $6/3 = 2$.

Now a surprise from @sec:mtb-order-counts comes back. We counted 18 boxes in which the order does not matter. Go through them row by row: the row of $R$ has $n$ of them. Add the $n$ over one class. There are $h/n$ moves in it, and each gives $n$, so *each class gives exactly $h$ boxes*, whether it is small or large. Ammonia has three classes and six moves, and $3 \times 6 = 18$. You can turn this round. Somebody shows you a table without names, and you count the boxes that agree when you fold it. Divide by the order, and you have the number of classes. For the four moves of water all 16 boxes agree, and $16/4 = 4$: each move is a class by itself.

::: figure fig:mtb-classes-methane {fig=f7-04-classes-of-methane width=1}
The 24 moves of methane in five classes, with one picture for each. The numbers 1, 8, 3, 6 and 6 all divide 24.
:::

For methane nobody wants to compute $QRQ^{-1}$ for all pairs. You walk round the model. It has four corners with an axis of order three each. From each corner it looks the same, and a mirror exchanges the two ways round. So the $4 \times 2 = 8$ turns are one class. The three half turns are about the lines through the middles of opposite edges, and from each of them the model looks the same again. This is quick, and it is how chemists do it. If you are in doubt, the table decides.

## What a class is not {#sec:mtb-class-not}

::: misconception mis:mtb-class (A class is a small group)
**The idea:** "The three mirrors of ammonia belong together. So they are a group of three inside the group of six. And 3 divides 6, so all is in order."

**What is true:** a class has no $E$ in it, unless it is the class of $E$. And it is not closed. Two mirrors make a turn, so of the nine products of two mirrors not one is a mirror. The size of a class divides the order of the group for another reason than the order of a subgroup does (@sec:mtb-class-size).

We know of no study that counted this slip. It is easy to make, because both words are names for a part of a group.

**A test for yourself.** Ask of a set of moves: "Is $E$ in it?" If not, it is no subgroup. Then ask: "Can I walk from each of them to each other one?" If yes, they lie in one class.
:::

::: figure fig:mtb-error-class {fig=f7-04-error-class-is-a-subgroup width=0.85}
The nine products of two mirrors. All of them are turns, so the set of the mirrors is not closed.
:::

A subgroup answers the question "What is left when the molecule loses something?" A class answers the question "Which moves need not be told apart?" You will need both words in one sentence more than once.

::: figure fig:mtb-class-check {fig=f7-04-check-same-class width=1}
For the check: four pairs of moves of benzene.
:::

::: check chk:mtb-class
1. Look at @fig:mtb-class-check. Which pairs lie in one class?
2. A propeller with three bent blades has only $E$, $C_3$ and $C_3^2$. How many classes has it? Why are the two turns not together, as they are in ammonia?
3. A group has ten moves. Can it have a class with four?
4. A group has 8 moves and 5 classes. In how many of the 64 boxes does the order not count?
:::
