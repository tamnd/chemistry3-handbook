---
title: Reading a symbol
---

Now we have all pieces: fourteen lattices, turns, mirrors, the inversion, screws and glides. A crystal has a certain set of them, all at once. How many sets are possible, and how do you write one down without a drawing?

## Two hundred and thirty {#sec:rpt-two-hundred-and-thirty}

You cannot choose the moves freely. If a crystal has two moves, it also has the move "first this one, then that one". Take a mirror, and a second mirror across it at right angles. Then you have a turn by half a round as well, if you want it or not. So the moves come in closed sets.

::: definition def:rpt-space-group (Space group) {lean="none: a definition of a word"}
The **space group** of a crystal is the set of all moves that bring the crystal onto itself: the steps of its lattice, the turns, mirrors and inversions, the screws and the glides. Two crystals have the same type of [[space-group]] if one set can be stretched into the other, and turned, but not mirrored.
:::

::: proposition prop:rpt-count (The number of space groups) {lean="none: a count from a published classification; it is stated here and not proved"}
In three dimensions there are 230 types of space groups. If a group and its mirror image are counted as one, there are 219.
:::

The count is a piece of mathematics. Nobody measured it, and no new crystal can change it. It was first done by hand, in 1891, by Fedorov in Russia and by Schönflies in Germany, each for himself. Fedorov had left out two and written one twice. Schönflies had left out four and written one twice too. They exchanged letters, compared their lists, and by 1892 the list was right. Barlow in England was a little later, and he had left out four [@wikipediaspacegroup2026]. A number that two people get in two ways, with different mistakes, is a good number. In 2001 Conway and three colleagues counted again in a new way, with pictures that hang on 17 plane patterns, and found 219 once more: 35 with much symmetry and 184 others [@conway2001].

Where does the difference of 11 come from? From the stairs with a hand. A group with $3_1$ has a partner with $3_2$, and in the same way for the other pairs. There are eleven such pairs, 22 groups [@fecher2022]. Count each pair once, and $230-11 = 219$.

::: figure fig:rpt-map-of-230 {fig=m2-02-map-of-230 width=1}
The number of space groups in each system. The dark part has only turns, screws and steps, so that a left hand stays a left hand. All dark parts together make 65.
:::

Now go back to your guess. Fourteen is the number of lattices, thirty-two the number of classes that are left when you forget all pushes (@prop:wlp-count-of-classes), and 230 the number of patterns of moves. And "as many as you like" is right for another question: how many different crystals can there be? For the cell may hold anything.

## A sentence with three words {#sec:rpt-sentence}

A symbol has a first letter and then up to three places. Read it in three steps.

1. *The letter.* It names the lattice: P, C, I, F or R. A and B are the same as C, with the points on other faces.
2. *The places.* Each place belongs to one direction in the cell. It says what lies along this direction or across it. A number is a turn or a screw *along* the direction. A letter $m$, $a$, $b$, $c$, $n$ or $d$ is a mirror or a glide *across* it. With a stroke both are there: $4/m$ is an axis of order 4 with a mirror across it. A bar over the number adds an inversion, so $\bar 1$ is an inversion and nothing else.
3. *The word.* Leave out all pushes. Screws become turns, glides become mirrors. What remains is the class, and it tells the system.

::: figure fig:rpt-symbol-as-a-sentence {fig=m2-02-symbol-as-a-sentence width=1}
The symbol $P2_1/c$, taken apart. The letter speaks of the lattice, the number of the axis along $b$, the letter behind the stroke of the plane across $b$. Under it stands the list of its four moves.
:::

Which direction is meant? That depends on the system, and it is the only thing you must look up (@fig:rpt-places-in-the-symbol).

::: figure fig:rpt-places-in-the-symbol {fig=m2-02-places-in-the-symbol width=1}
What each place of a symbol speaks about. In the cubic system the second place always has a 3. That is how you know a cubic symbol at once.
:::

Try three of them.

*$Fm\bar 3m$, the name of salt.* F: points at the corners and on the faces. The second place is a $\bar 3$, so the crystal is cubic. The first place says: mirrors across the edges. The last one: mirrors across the diagonals of the faces. With so much symmetry a list of atoms can be short.

*$P2_1/c$, the name of aspirin.* P: only corners. One place only, so there is one special direction, and the crystal is monoclinic. Along it runs $2_1$. Across it stands a glide with the push along $c$. A screw and a glide together make an inversion too, although nobody has written it down.

*$P4_2/mnm$, the name of rutile.* P again. The first number is a 4, so the crystal is tetragonal, and the first place speaks of the edge $c$: turn by a quarter, climb by a half, with a mirror across. The second place stands for the edges $a$ and $b$: glides with a diagonal push. The third stands for the diagonals of the floor: mirrors.

::: derivation der:rpt-inversion-comes-free (Why $P2_1/c$ has an inversion)
Take a screw along $b$ and a glide across $b$. The book of all groups puts the origin so that they read
$$ S: (x,y,z)\to(-x,\ y+\tfrac12,\ \tfrac12-z), \qquad G: (x,y,z)\to(x,\ \tfrac12-y,\ z+\tfrac12) . $$ {#eq:rpt-p21c}
Do first $S$ and then $G$. From $(-x,\ y+\tfrac12,\ \tfrac12-z)$ the glide makes
$$ \left(-x,\ \tfrac12-y-\tfrac12,\ \tfrac12-z+\tfrac12\right) = (-x,\,-y,\ 1-z) . $$
This is $(-x,-y,-z)$ and one step along $c$. So the inversion through the origin is in the set. Together with "do nothing" we have four moves, and any two of them give one of the four again, up to steps of the lattice.
:::

This also shows what the word "closed" is good for. A symbol names two or three moves, enough to make all the others. $Fm\bar 3m$ has one letter and three places, and it stands for 192 moves in one cell.

## Which ones do crystals use? {#sec:rpt-most-used}

There are 230 kinds. Do crystals use them all alike? One can count. The Crystallography Open Database had 535,110 entries on 28 December 2026, and its search page tells for each symbol how many it has [@codgroups2026].

::: figure fig:rpt-most-used-groups {fig=m2-02-most-used-groups width=1}
Share of the entries in the Crystallography Open Database for eight frequent space groups and the group of salt, counted on 28 December 2026 [@codgroups2026]. The first three groups hold about 61 of 100 entries. Several ways to write one group are added up.
:::

It is far from even (@fig:rpt-most-used-groups). One single group, $P2_1/c$, has 30 of 100 entries, and $P\bar 1$ has 23. Salt's group $Fm\bar 3m$, which fills the textbooks, has less than one in a hundred.

Read such a picture with care. The database holds what people measured. Most entries are molecules with carbon, and a chemist who makes one new molecule makes ten more like it. So the figure does not say how "nature" chooses. It says what has been put into drawers. A drawer with only minerals would give another picture.

::: remark rem:rpt-two-names (One group, several names)
Is $P2_1/n$ another group than $P2_1/c$? No. The edges $a$ and $c$ of a monoclinic floor can be chosen in more than one way. The glide that runs along $c$ in one choice runs along a diagonal in another one. We found 92,200 entries with the first symbol and 65,639 with the second. Whoever forgets the second one would put $P\bar 1$ into the first place. Before you count names, ask which of them mean the same thing.
:::

::: figure fig:rpt-check-read-three {fig=m2-02-check-read-three width=1}
Three symbols and six sentences. Each symbol has two true ones.
:::

::: check chk:reading-a-symbol
1. Match the sentences in @fig:rpt-check-read-three with the symbols.
2. To which systems do $I4_1/a$, $P6_3/mmc$, $C2/c$ and $Ia\bar 3d$ belong?
3. $Pbca$ has three letters after the P. What stands across the three edges? Which class remains when you leave out the pushes?
4. In the database 551 entries have $P3_121$ and 453 have $P3_221$. What is the relation of the two groups? Would you expect the numbers to be equal?
:::
