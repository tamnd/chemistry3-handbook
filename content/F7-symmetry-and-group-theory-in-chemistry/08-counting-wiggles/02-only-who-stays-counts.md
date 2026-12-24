---
title: Only who stays counts
---

You know how many vibrations water has. But which ones? To give them their rows you need the characters of all nine arrows, one number for each class of moves. Nine arrows make a matrix of nine by nine, and there are four moves. Will you write 324 numbers? You have seen in Chapter 5 that four are enough. Here we make a fast routine of it, because you will need it again and again.

## Turn the model and look at each atom {#sec:wig-half-turn}

Do the half turn with water (@fig:wig-half-turn). Ask each atom one question: *are you still at your place?* The two hydrogen atoms have exchanged their places. Their arrows now stand at the other atom. In the matrix these numbers are off the diagonal, and they add nothing to the character. The oxygen atom is at its place, and its three arrows can answer. Its $z$ is as before and gives 1. Its $x$ and its $y$ point the other way and give −1 each. The sum is −1.

::: figure fig:wig-half-turn {fig=f7-08-half-turn-of-nine-arrows width=1 interactive=half-turn-of-nine-arrows}
The half turn of water. The hydrogen atoms go, and the oxygen atom stays. The grey arrows are those before the move.
:::

::: figure fig:wig-empty-blocks {fig=f7-08-big-matrix-with-empty-blocks width=1}
The same half turn as a square of nine by nine. The small squares of the hydrogen atoms are off the diagonal. Only one small square is on it.
:::

::: proposition prop:wig-who-stays (Atoms that stay, times one number) {lean="none: the count of prop:mtx-stay-or-go, written as a formula"}
For all $3N$ movements of a molecule the character of the move $R$ is
$$ \chi_{3N}(R) = n(R)\,(2\cos\theta \pm 1) , $$ {#eq:wig-who-stays}
where $n(R)$ is the number of atoms that stay in their places. Take the plus for $E$ and for a turn by $\theta$, and the minus for a mirror, the inversion and an improper turn.
:::

This is @prop:mtx-stay-or-go with a sign for the number of atoms. The number in the bracket is the same for all molecules, so you may keep it on a slip of paper:

| Move | $E$ | $C_2$ | $C_3$ | $C_4$ | $\sigma$ | $i$ | $S_3$ | $S_4$ | $S_6$ |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Number | 3 | −1 | 0 | 1 | 1 | −3 | −2 | −1 | 0 |

: The number of the move, for three arrows.

::: figure fig:wig-water-table {fig=f7-08-who-stays-times-what width=1}
Water in three lines: how many atoms stay, the number of the move, and the product.
:::

::: example ex:wig-count-water (The nine arrows of water, and what they are made of)
*Who stays?* $E$: all three. $C_2$: the oxygen atom. $\sigma(xz)$ stands across the plane of the molecule: the oxygen atom. $\sigma(yz)$ is the plane of the molecule: all three. That is 3, 1, 1, 3.

*Times what?* The numbers of the moves are 3, −1, 1, 1. So
$$ \chi_{3N} = 9,\ -1,\ 1,\ 3 . $$

*Which rows?* As in Chapter 7: go through the moves, multiply the character of the row with the character of the set, add up, and divide by the order of the group, here 4. With the rows of $\mathrm{C_{2v}}$ (@fig:wig-tables):
$$ \begin{aligned} n(\mathrm{A_1}) &= \tfrac14(9 - 1 + 1 + 3) = 3, & n(\mathrm{A_2}) &= \tfrac14(9 - 1 - 1 - 3) = 1, \\ n(\mathrm{B_1}) &= \tfrac14(9 + 1 + 1 - 3) = 2, & n(\mathrm{B_2}) &= \tfrac14(9 + 1 - 1 + 3) = 3 . \end{aligned} $$

*Result:* $\Gamma_{3N} = 3\mathrm{A_1} + \mathrm{A_2} + 2\mathrm{B_1} + 3\mathrm{B_2}$. *Check:* $3 + 1 + 2 + 3 = 9$, as many as the arrows.
:::

Look at the check at the end. If one of the four numbers is wrong, one of the sums will most often be no whole number, and you see at once that something has gone wrong. This is a gift. Few computations in chemistry tell you themselves that you made a slip.

::: figure fig:wig-tables {fig=f7-08-tables-of-this-chapter width=1}
The four tables that this chapter needs, with the places of $x$, $y$, $z$ and of the turns $R_x$, $R_y$, $R_z$. In $\mathrm{C_{2v}}$ the molecule lies in the plane $yz$. Many books lay it in the plane $xz$, and then $\mathrm{B_1}$ and $\mathrm{B_2}$ change places.
:::

## One move for each class {#sec:wig-classes}

With ammonia the classes begin to pay. It has six moves, but you ask three of them: $E$, one turn, one mirror. The nitrogen atom lies on every element and stays always. Under the turn all hydrogen atoms go. Under a mirror two of them change places, and the third one lies in the mirror.

::: figure fig:wig-stay-ammonia {fig=f7-08-who-stays-in-ammonia width=1 interactive=who-stays-in-ammonia}
Ammonia under $C_3$ and under one mirror. A ring marks each atom that stays.
:::

So 4, 1 and 2 atoms stay. Times 3, 0 and 1 this is $\chi_{3N} = 12,\ 0,\ 2$. Now do not forget how many moves stand in each class when you add up:
$$ n(\mathrm{A_1}) = \tfrac16(1\cdot 12 + 2\cdot 0 + 3\cdot 2) = 3 , \quad n(\mathrm{A_2}) = \tfrac16(12 + 0 - 6) = 1 , \quad n(\mathrm{E}) = \tfrac16(2\cdot 12 + 0 + 0) = 4 . $$
Together $\Gamma_{3N} = 3\mathrm{A_1} + \mathrm{A_2} + 4\mathrm{E}$. Is this twelve? The row $\mathrm{E}$ stands for two patterns each time, so it is $3 + 1 + 4 \times 2 = 12$. Yes.

::: misconception mis:wig-changed-place (An atom that changes places counts too)
**The idea:** "Under the half turn of water the two hydrogen atoms only change places. The molecule looks the same, so all three atoms have stayed. That makes $3 \times (-1) = -3$."

**What is true:** The atoms are equal, but their arrows are not. The arrow on H1 has become an arrow on H2. In the matrix this is a number beside the diagonal. "The molecule looks the same" is true for *each* move. If it were enough, all atoms would stay always, and the character would tell nothing.

We know of no study that counted this slip. It is easy to make, because the whole volume has trained you to say "it looks as before".

**A test for yourself.** Write numbers on the atoms, H1 and H2. After the move, is the *number* at its old place? The lab @lab:wig-nine-arrows does this with two balls of clay. With −3 in the place of −1 the sums do not come out: $\tfrac14(9 - 3 + 1 + 3) = 2.5$, and there is no half of a pattern.
:::

## Seven atoms, forty-eight moves {#sec:wig-sf6}

Sulfur hexafluoride looks like a lot of work. It is not. There are ten classes, and for each of them you only ask how many atoms lie on the element. The sulfur atom always does.

::: figure fig:wig-stay-sf6 {fig=f7-08-who-stays-in-sf6 width=1 interactive=who-stays-in-sf6}
Sulfur hexafluoride and four of its ten classes. The moving figure has one move of each class. The atoms that stay have a ring.
:::

A quarter turn goes through two fluorine atoms, so 3 atoms stay. The half turn about the same line keeps the same 3. The half turn $C_2'$ goes between the fluorine atoms, and only the sulfur atom stays. A mirror $\sigma_\mathrm{h}$ holds four fluorine atoms, 5 stay. A mirror $\sigma_\mathrm{d}$ stands between them and holds two, 3 stay. Three-fold axes, the inversion, $S_6$ and $S_4$ keep nothing but the middle.

| Class | $E$ | $8C_3$ | $6C_2'$ | $6C_4$ | $3C_2$ | $i$ | $8S_6$ | $6\sigma_\mathrm{d}$ | $6S_4$ | $3\sigma_\mathrm{h}$ |
| ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Atoms that stay | 7 | 1 | 1 | 3 | 3 | 1 | 1 | 3 | 1 | 5 |
| Number of the move | 3 | 0 | −1 | 1 | −1 | −3 | 0 | 1 | −1 | 1 |
| $\chi_{3N}$ | 21 | 0 | −1 | 3 | −3 | −3 | 0 | 3 | −1 | 5 |

: The twenty-one arrows of $\ce{SF6}$. With all matrices written out this would be 21,168 numbers.

You had the last line of this table in @exr:mtx-sf6-arrows, if you did that problem. There it was an exercise with sums. Now it is the first half of a statement about a real gas.

::: figure fig:wig-check-who-stays {fig=f7-08-check-who-stays width=1}
For the check: xenon tetrafluoride, $\ce{XeF4}$, is a flat square. Four of its moves.
:::

::: check chk:wig-who-stays
1. How many atoms stay under each of the four moves in @fig:wig-check-who-stays? Find $\chi_{3N}$ for them.
2. For which moves does $\chi_{3N}$ not depend on who stays?
3. In a molecule no atom lies in the middle, and $\chi_{3N}(i)$ is 0. Is this a mistake?
4. Somebody gives −2 as $\chi_{3N}$ for a mirror. Can this be?
:::
