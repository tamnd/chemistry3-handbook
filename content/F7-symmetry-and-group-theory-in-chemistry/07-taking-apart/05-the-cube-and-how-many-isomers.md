---
title: The cube, and how many isomers
---

Methane, a cube and an octahedron have more moves than the other molecules of this chapter. Their tables look long, and they come out of the same four tools.

## The tetrahedron {#sec:apt-tetrahedron}

::: example ex:apt-table-of-td (The table of methane)
*The moves.* Methane has 24 moves in five classes: $E$, $8C_3$, $3C_2$, $6S_4$ and $6\sigma_\mathrm{d}$ (@fig:mtb-classes-methane).

*The first column.* Five squares, one of them 1, add up to 24. The only way is $1 + 1 + 4 + 9 + 9$. So there are rows with 1, 1, 2, 3 and 3 directions: two letters $\mathrm{A}$, one $\mathrm{E}$ and two $\mathrm{T}$.

*Tool 1, ones and signs.* The row of ones is $\mathrm{A_1}$. A move either keeps a right hand a right hand or makes a left hand of it. The turns keep it, and $S_4$ and the mirrors do not. This gives the signs 1, 1, 1, −1, −1, the row $\mathrm{A_2}$.

*Tool 2, the arrows $x$, $y$ and $z$.* A turn $C_3$ carries $x$ to $y$, $y$ to $z$ and $z$ to $x$: 0. A half turn about $z$ gives $-1 - 1 + 1 = -1$. An $S_4$ on $z$ exchanges the lines of $x$ and $y$ and reverses $z$: −1. A mirror $\sigma_\mathrm{d}$ through $z$ exchanges $x$ and $y$ and keeps $z$: 1. The row is 3, 0, −1, −1, 1. Is it one row or a mixture? Its squared length is $9 + 0 + 3 + 6 + 6 = 24$, which is $h$. So it cannot be cut. This is $\mathrm{T_2}$.

*Tool 3, times the signs.* $\mathrm{T_2}\times\mathrm{A_2}$ is 3, 0, −1, 1, −1. This is another row, $\mathrm{T_1}$.

*Tool 4, what is left.* One row with two directions is missing: 2, $a$, $b$, $c$, $d$. Times $\mathrm{A_2}$ it must give itself, because there is no other one of this size. So $c = d = 0$. The right angle to $\mathrm{T_2}$ says $6 - 3b = 0$, so $b = 2$. The right angle to $\mathrm{A_1}$ says $2 + 8a + 6 = 0$, so $a = -1$.
:::

::: figure fig:apt-tetrahedron {fig=f7-07-table-of-the-tetrahedron width=1}
The table of the tetrahedron grows, one tool after the other.
:::

Twenty-five numbers, and not one of them learned. *The ten right angles are checked by the program.* You can check one that no step has used, $\mathrm{T_1}$ with $\mathrm{T_2}$: $9 + 0 + 3 - 6 - 6 = 0$.

## The octahedron {#sec:apt-octahedron}

An octahedron and a cube have the same 24 turns: $E$, $8C_3$, $6C_2'$, $6C_4$ and $3C_2$. The axes $C_4$ and $C_2$ go through the corners of the octahedron, the axes $C_3$ through the middle of its faces, and the axes $C_2'$ through the middle of its edges. The group of these turns is called $\mathrm{O}$. Its table of moves has the pattern of methane, with a $C_4$ in place of each $S_4$ and a $C_2'$ in place of each mirror. So the numbers are there already.

This time $x$, $y$ and $z$ give 3, 0, −1, 1, −1. A quarter turn about $z$ leaves $z$ and exchanges the lines of the two others, which makes 1. The row is $\mathrm{T_1}$ and not $\mathrm{T_2}$. All moves of the octahedron, with its mirrors, are these 24 turns and each of them with the centre: 48 moves, ten classes, ten rows.

::: figure fig:apt-octahedron {fig=f7-07-table-of-the-octahedron width=1}
The hundred numbers of the octahedron. The block at the upper left is the one of the 24 turns. It is copied three times, once with a minus.
:::

With this table you can finish the slip of paper from the opening. The nine sums that are left wait in @exr:apt-the-slip.

## Counting things {#sec:apt-counting}

Now to the coloured balls. An octahedron with two red and four blue corners can be painted in fifteen ways: $6 \times 5/2$ choices for the red corners. Turn one of these fifteen in your hand, and it becomes another one of the fifteen. So the fifteen drawings fall into heaps. Two drawings are in one heap if a turn makes the one from the other. A heap is one *thing*. How many heaps are there?

For two red balls you can see it. Either they stand opposite each other or they are neighbours. That is easy because the numbers are small. For two red, two blue and two green balls there are 90 drawings, and nobody sees the heaps at a glance.

::: figure fig:apt-two-red {fig=f7-07-two-red-balls width=1 interactive=two-red-balls}
The fifteen drawings of two red balls. Three of them are one thing, seen from three sides. The twelve others are the second thing.
:::

Here is a surprise: this is a question about the first row of the table. Give each drawing a direction of its own. For fifteen drawings that is a space with fifteen directions, and each turn exchanges them, as the turns of ammonia exchange its three atoms. A pattern puts a number on each drawing. Which patterns are left as they are by all turns?

::: derivation der:apt-count-the-forms (The number of things is a mean) {lean="none: it follows from the mean of the characters"}
**The patterns that stay.** If no turn changes a pattern, then all drawings of one heap carry the same number, because turns carry each of them to each other one. For another heap the number can be another one. So there is one free number for each heap. The number of independent patterns that stay is *the number of heaps*.

**The character.** The matrix of a turn has a 1 on the diagonal for each drawing that the turn leaves as it is, and a 0 for each other drawing (@prop:mtx-stay-or-go). So the character of the turn is *the number of drawings that it leaves*.

**Put both into @eq:apt-ones.** The number of patterns that stay is the mean of the characters. So
$$ \text{number of different things} = \frac1h \sum_R (\text{number of drawings that } R \text{ leaves as they are}) . $$ {#eq:apt-things}
:::

*This is proved for each group*, because @der:apt-count-of-ones is. No table is needed, only the moves. Now you need only five turns, one for each class. For each of them you count the drawings that stay, among the ninety.

::: example ex:apt-octahedron-two-red (Two red, four blue)
A turn leaves a drawing as it is if each ball goes to a place with its own colour.

- *$E$, one move.* It leaves all 15.
- *$C_3$, eight moves.* It moves the corners round in two rings of three. Each ring must have one colour. Two red balls cannot fill a ring of three: 0.
- *$C_2'$, six moves.* It exchanges the corners in three pairs. The red balls must be one of the pairs: 3.
- *$C_4$, six moves.* Two corners stay, and four go round. The four must have one colour, so the two that stay are red: 1.
- *$C_2$, three moves.* Two corners stay, and there are two pairs. The red balls are the two that stay or one of the pairs: 3.

$$ \frac{1\cdot15 + 8\cdot0 + 6\cdot3 + 6\cdot1 + 3\cdot3}{24} = \frac{48}{24} = 2 $$
:::

::: figure fig:apt-leaves {fig=f7-07-what-a-move-leaves width=1}
One turn of each class, looked at along its axis, and the red pairs that it leaves.
:::

::: figure fig:apt-mean {fig=f7-07-mean-number-of-drawings width=1}
The number of drawings that each of the 24 turns leaves. The mean height is 2, and this is the number of different things.
:::

## More colours, and hands {#sec:apt-more-colors}

*Three red and three blue.* There are $6\cdot5\cdot4/6 = 20$ drawings. $E$ leaves 20. A $C_3$ leaves 2: its two rings have one colour each. $C_2'$ and $C_4$ leave none, because pairs and a ring of four cannot make three red ones. A half turn $C_2$ leaves 4: one of the two corners that stay is red, and so is one of the two pairs. The mean is $(20 + 8\cdot2 + 3\cdot4)/24 = 2$.

::: figure fig:apt-three-three {fig=f7-07-three-and-three width=1 interactive=three-and-three}
The two ways to have three of each: three at the corners of one face, or three in a belt round the middle. Chemists call them *fac* and *mer*.
:::

You know the two results from F4. There you found the forms cis and trans of $\ce{[MA4B2]}$ and the forms fac and mer of $\ce{[MA3B3]}$ by looking (@ex:cpx-count-forms). The mean agrees, and it goes on where looking gets hard.

::: example ex:apt-hands-counted (Two of each, and a pair of hands)
How many forms has a complex $\ce{[MA2B2C2]}$?

*Drawings.* $6!/(2\cdot2\cdot2) = 90$.

*What each turn leaves.* $E$: 90. $C_3$: 0, since no colour is there three times. $C_2'$ exchanges three pairs, and each pair must have one colour: $3\cdot2\cdot1 = 6$. $C_4$ needs four of one colour: 0. $C_2$ has two corners that stay and two pairs. The two that stay must have one colour too, because each colour is there twice: 6.

$$ \frac{90 + 6\cdot6 + 3\cdot6}{24} = \frac{144}{24} = 6 $$

*And with mirrors?* Now let the 48 moves of the whole octahedron act, so that a thing and its mirror image count as one. The inversion leaves 6, a mirror $\sigma_\mathrm{d}$ leaves 6, a mirror $\sigma_\mathrm{h}$ leaves 18, and $S_4$ and $S_6$ leave none. The mean is $(144 + 6 + 6\cdot6 + 3\cdot18)/48 = 240/48 = 5$.

*Six and five.* With turns only you find one more. So exactly one of the five shapes comes as a pair of hands: two forms that are mirror images of each other and cannot be turned into each other (@sec:fbd-mirror-picture). It is the one in which no colour stands opposite itself.
:::

::: figure fig:apt-two-two-two {fig=f7-07-two-two-two width=1 interactive=two-two-two}
The six forms of $\ce{[MA2B2C2]}$. The last two are mirror images of each other.
:::

## A ring, and some history {#sec:apt-ring}

In F4 you counted the forms of a benzene ring with two and with three groups on it, one case at a time. The ring has twelve moves that turn it or turn it over.

::: figure fig:apt-ring {fig=f7-07-ring-counts-of-f4 width=1}
The counts of F4 again, now as means over the twelve turns of a hexagon.
:::

The four results are 3, 3, 6 and 10, as in F4 (@fig:rin-counts).

The count by a mean is often called *Burnside's lemma*, after William Burnside, who proved it in a book of 1897. He named Georg Frobenius as the finder, with a work of 1887, and Augustin-Louis Cauchy knew it already in 1845. So a paper of 1979 has the title "A lemma that is not Burnside's" [@wikipediaburnsideslemma2026]. Frobenius is the same man who found the characters. We have not opened the old books.

And chemistry? Alfred Werner used such counts to find a shape that nobody could see. Three shapes were in question for six ligands round a metal: a flat hexagon, a prism and an octahedron. In his Nobel lecture he says that for a complex with four ligands of one kind and two of another the plane and the prism ask for three forms, and the octahedron asks for two. His group had looked at many series of cobalt compounds, and never found more than two forms [@nobel1913]. You can check his numbers in @exr:apt-werner.

::: misconception mis:apt-drawings (The number of drawings is the number of substances)
**The idea:** "I can put two red balls on six corners in fifteen ways, so there are fifteen substances."

**What is true:** The fifteen drawings show two things from many sides (@sec:apt-counting). A bottle holds molecules in all positions. Two drawings show two substances only if no turn carries one into the other.

We know of no study on this slip. It is easy to make on paper, because paper does not turn over by itself.
:::

*What does the count not say?* It counts shapes and not bottles. It does not say if a form can be made, how stable it is, or if two forms change into each other within a second. If they do, you will find one substance and not two. A count of substances can therefore be smaller than the count of forms. If you find *more* substances than the shape allows, then the shape is wrong, or they differ in something else than the places of the ligands.

::: figure fig:apt-count-square {fig=f7-07-check-count-the-square width=0.85}
For the check: a square with two red and two blue balls, and the lines about which you can turn it.
:::

::: check chk:apt-count
1. A flat square has two red and two blue balls at its corners (@fig:apt-count-square). How many drawings are there, and how many things? Use the eight turns of the square.
2. In @ex:apt-octahedron-two-red, why must you multiply the 1 of $C_4$ by six?
3. How many forms has an octahedron with five red balls and one blue ball? Say it without a sum, and then find it with the mean.
4. Somebody finds $7\tfrac12$ different things. What do you tell this person?
:::
