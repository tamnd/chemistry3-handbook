---
title: Into space
---

A crystal is not flat. How much of the last pages do we have to learn again? Less than you may fear. The five orders stay the same, as we saw. What is new is a third step, and room for one more kind of move.

## Fourteen lattices {#sec:wlp-fourteen}

Three steps that do not lie in one plane make a lattice in space, and the box between them is a cell. The cells are sorted by their shape into seven systems. Some of the boxes can also carry one more point in the middle, or points on their faces, without losing a single turn or mirror. If you count all of them, you come to 14 (@fig:wlp-fourteen).

| Shape of the box | Lattices | Largest turn |
| ------------------------ | ------------ | ---------- |
| triclinic: nothing special | 1 | none |
| monoclinic: one edge at right angles to the other two | 2 | 2 |
| orthorhombic: three right angles | 4 | 2 |
| tetragonal: a square floor | 2 | 4 |
| rhombohedral: a cube pulled along its diagonal | 1 | 3 |
| hexagonal: a floor of 60° and 120° | 1 | 6 |
| cubic | 3 | 4 |

: The seven systems with their 14 lattices.

::: figure fig:wlp-fourteen {fig=f7-13-fourteen-lattices width=1 interactive=fourteen-lattices}
The 14 lattices in space, one box of each. The points in the middles of boxes and faces are points of the lattice like the others.
:::

The sum in the middle column is 14. We state this number and do not show it. The name of a lattice begins with a letter: P when the points sit only at the corners, I when there is one in the middle of the box, F when there is one on each face, C when there is one on the floor and on the lid. The rhombohedral one has the letter R. The three lattices of the cube are the ones that you find in S14 as boxes of metals. There an atom sits on each point. In general nothing need sit there.

## A turn that climbs {#sec:wlp-screw}

On the plane the mirror could take a push along its line, and the glide was born. In space the turn can do the same along its axis. Such a move is called a [screw]{.idx}: a turn, and at the same time a push along the axis (@fig:wlp-screw). You know it from a spiral staircase. No step of the stairs lies over the one before. Turn by one step *and* climb by one step, and all fits.

::: figure fig:wlp-screw {fig=f7-13-screw-in-a-crystal width=1 interactive=screw-in-a-crystal}
Four axes of order 3 and 6. From one body to the next you turn by the angle and climb by the part of the cell that the small number tells.
:::

How far may one climb? Do the move $n$ times. The turns add up to a full round, so a pure push is left, and this must be a step of the lattice. For the axis $n_m$ the push is $m/n$ of the cell. So $2_1$ is half a turn with half a cell, and $6_3$ is a turn by 60° with 3/6 of the cell, which is one half. The axis $3_1$ climbs by one third, and $3_2$ by two thirds. Look at the two in the picture: they are the same staircase, once as a right screw and once as a left one. Each is the mirror image of the other. That is how a crystal can have a hand, even if its atoms have none.

The mirror gets more room too. In space it is a plane, and the push of a glide can go in any direction *in* this plane. The letter in a name says which way: $a$, $b$ or $c$ for half a cell along one of the three steps, $n$ for a diagonal.

## Thirty-two classes {#sec:wlp-classes}

A single flake of snow does not show any of this. Nobody can see on its outside that some moves come with a push of a few tenths of a nanometre. What remains when we forget the pushes?

::: definition def:wlp-crystal-class (Crystal class) {lean="none: a definition"}
Take all moves of a crystal, and leave out every push. What remains is a group of turns and improper turns about one point. It is called the **crystal class** of the crystal.
:::

So the class is a point group, one of those that you met in Chapter 2. But only five orders are allowed. This makes the list short, and you can count it on paper.

| Family of Chapter 2 | Members | Number |
| -------------------------------- | -------------------------------------- | ---- |
| $\mathrm{C}_n$: one axis | $\mathrm{C}_1$, $\mathrm{C}_2$, $\mathrm{C}_3$, $\mathrm{C}_4$, $\mathrm{C}_6$ | 5 |
| $\mathrm{C}_{n\mathrm{v}}$: mirrors along the axis | $n = 2, 3, 4, 6$ | 4 |
| $\mathrm{C}_{n\mathrm{h}}$: a mirror across the axis | $\mathrm{C_s}$ and $n = 2, 3, 4, 6$ | 5 |
| $\mathrm{D}_n$: half turns across the axis | $n = 2, 3, 4, 6$ | 4 |
| $\mathrm{D}_{n\mathrm{h}}$ | $n = 2, 3, 4, 6$ | 4 |
| $\mathrm{D}_{n\mathrm{d}}$ | $n = 2, 3$ | 2 |
| improper axis by itself | $\mathrm{C_i}$, $\mathrm{S_4}$, $\mathrm{S_6}$ | 3 |
| cube and tetrahedron | $\mathrm{T}$, $\mathrm{T_h}$, $\mathrm{T_d}$, $\mathrm{O}$, $\mathrm{O_h}$ | 5 |

: The crystal classes, counted by families.

Only one line needs a thought. Why does $\mathrm{D}_{n\mathrm{d}}$ stop at 3? These groups have an improper axis of twice the order. $\mathrm{D_{4d}}$ would need $S_8$ and $\mathrm{D_{6d}}$ would need $S_{12}$. The turning part of these has the order 8 or 12, and a lattice does not allow that.

::: proposition prop:wlp-count-of-classes (Thirty-two classes) {lean="none: counted here, and by a program"}
There are 32 crystal classes. Of these

- 11 have an inversion centre;
- 11 have only turns, so that their crystals can come in a left and a right form;
- 10 leave one direction as it is, so that their crystals can have a plus end and a minus end;
- 20 can give an electric voltage when you press them.
:::

Two of these lines are easy to see. An arrow from minus to plus must fit after each move. A centre turns it round, and so does a half turn across it. What is left are the families $\mathrm{C}_n$ and $\mathrm{C}_{n\mathrm{v}}$ with $\mathrm{C_s}$: 5 and 4 and 1 make 10. Pressing is a different matter, because a press has no front and no back. It is the same from both sides. With a centre no voltage can come from it: turn everything round, and the press is the same, but the voltage would have to change its sign. So the 11 classes with a centre are out, and 21 remain. One of these, $\mathrm{O}$, has so many turns that they too forbid it. That makes 20. (The program that counted them is in the data set of this chapter.) Read such a line with care. It says what the moves *allow*. How large the voltage is, or if you can measure it at all, no group will tell you.

::: figure fig:wlp-classes {fig=f7-13-thirty-two-classes width=1}
The 32 classes with both of their names. The signs say what each class allows.
:::

The same table shows the second set of names, the one of the crystal people. They write the axes in order, a bar over the number for an axis with inversion, and an m for a mirror. $4/m$ is an axis of order 4 with a mirror across it. In Chapter 2 it was $\mathrm{C_{4h}}$.

## Two hundred and thirty {#sec:wlp-ice}

Put it all together: a lattice, a class, and for each turn and mirror the question if it comes with a push. All moves of a crystal together, with their steps and pushes, are its [space group]{.idx}. There are 230. If you count a group and its mirror image once, there are 219, because 11 of them come in pairs like $3_1$ and $3_2$. We state this too. Fedorov and Schoenflies found them in 1891, each by himself, and compared their lists by letter [@wikipediaspacegroup2026].

::: figure fig:wlp-three-numbers {fig=f7-13-from-class-to-space-group width=1}
Three lists of names, and what is counted in each. The three numbers belong to three different questions.
:::

Is this not a terrible number to learn? Nobody learns it. You read the name, letter by letter.

::: example ex:wlp-ice (Reading the name of ice)
The name is $P6_3/mmc$ (@fig:wlp-three-views). Say it aloud: "P six three over m m c". The structure is known from X-rays: the box has a floor of 120° with $a$ = 4.506 Å and a height $c$ = 7.346 Å at 243 K, and it holds four molecules of water [@goto1990].

*P.* The lattice has points only at the corners of the box. There are four molecules in the box and one lattice point. So the molecules are not the lattice.

*$6_3$.* The axis turns by 60° and climbs by half of $c$. That is 3.67 Å.

*$/m$.* Across this axis lies a mirror.

*m.* The next letter speaks of the planes across the steps $\mathbf a$. They are mirrors.

*c.* The last letter speaks of the planes between these. They are no mirrors by themselves. They are glides with a push of half of $c$.

*What does the flake keep?* Leave out all pushes: $6/mmm$, or $\mathrm{D_{6h}}$ in the names of Chapter 2, with 24 moves. A program went through the 24 kinds of moves in the file of the structure. Twelve come without a push, and the other twelve need half of $c$. The turn by 60° is one of these. *Not one line through the ice crystal lets you turn it by 60° and find each atom at its place.* You must also climb by 3.67 Å. On the flake you see six equal arms, because nobody can see 3.67 Å.
:::

::: figure fig:wlp-ice {fig=f7-13-ice-and-its-moves width=1 interactive=ice-and-its-moves}
The oxygen atoms of ice, with one screw axis and one glide plane. A turn by 60° without the push puts the atoms beside their places.
:::

One word on honesty. In ice each oxygen atom has a place, but the hydrogen atoms do not keep to one. Between two oxygen atoms there are two places for hydrogen, and on average each is half full. The name $P6_3/mmc$ belongs to this *average*. A single piece of ice, with each hydrogen atom where it is now, has not one of these moves. Symmetry in a crystal is often a sentence about the mean over many cells.

::: figure fig:wlp-check-names {fig=f7-13-check-read-the-name width=1}
For the check: three names, letter by letter, with empty boxes.
:::

::: check chk:wlp-names-in-space
1. Fill the empty boxes of @fig:wlp-check-names: the lattice, the crystal class, and which signs come with a push.
2. You do the move of a $4_1$ axis four times. Where are you? And with $4_2$?
3. A crystal has the class $\mathrm{C_{2h}}$. Can it give a voltage when you press it?
4. Why is there no class $\mathrm{C_{5v}}$, although molecules have this group?
5. There are 17 names for wallpaper and 32 classes for crystals. How many classes would you find for wallpaper, if you leave out the pushes there?
:::
