---
title: Seven systems, fourteen lattices
---

Three edges and three angles describe a box. If you let all six vary, there are endless boxes. So why does every book have exactly seven crystal systems? And why is the number of lattices fourteen, when seven systems and four ways to put points into a box would give twenty-eight?

## From the turn to the box {#sec:rpt-seven-systems}

Do not begin with the box. Begin with the turn.

Suppose that a crystal has one axis of order 4. Then a quarter turn brings the lattice onto itself. Take the shortest step $\mathbf a$ across the axis. After a quarter turn it is a step again, $\mathbf b$, of the same length and at right angles to $\mathbf a$. Along the axis there is a third step $\mathbf c$. So the crystal *has* a cell with a square floor and an upright edge. Nobody chose it. The axis made it.

::: figure fig:rpt-seven-boxes {fig=m2-02-seven-boxes width=1 interactive=seven-boxes}
The seven systems. Each box carries the axes that force its shape. An axis with two, three, four or six corners on its sign has this order.
:::

Do the same with the other axes, and you get @fig:rpt-seven-boxes.

| System | What the crystal must have | What this does to the cell |
| ------------ | ----------------------------------- | -------------------------------------- |
| triclinic | nothing, or only an inversion | nothing |
| monoclinic | one direction of order 2 | $\alpha=\gamma=90°$ |
| orthorhombic | three directions of order 2 at right angles | $\alpha=\beta=\gamma=90°$ |
| tetragonal | one direction of order 4 | $a=b$, three right angles |
| trigonal | one direction of order 3 | $a=b$, $\alpha=\beta=90°$, $\gamma=120°$ |
| hexagonal | one direction of order 6 | the same cell as trigonal |
| cubic | four directions of order 3 | $a=b=c$, three right angles |

: The seven crystal systems, sorted by the axes. "Direction of order 2" means a turn, a screw or a mirror across it, and in the same way for the other orders there are turns, screws and roto-inversions.

Read the middle column first. It is the definition. The last column is what follows from it. The other way round it does not work, and we come to that in a moment.

Two lines may surprise you. *Why four axes of order 3 for the cube?* Because three axes of order 4 are not needed. The four space diagonals are enough to make all three edges equal and at right angles. Pyrite is cubic, and it has no axis of order 4 at all. *And why have the trigonal and the hexagonal system the same cell?* A turn by a third of a round forces $\mathbf a$ and $\mathbf b$ to an angle of 120°, and a turn by a sixth forces nothing more. The boxes agree, and the crystals do not. Quartz is trigonal, and ice is hexagonal.

::: remark rem:rpt-may-be-equal (Nothing forbids an accident)
Some books write $a\neq b\neq c$ for a triclinic crystal. Read this as "they need not be equal". A crystal without any symmetry can have two equal edges by accident, as far as anybody can measure. It stays triclinic [@casas2026].
:::

## A cube with no cube in it {#sec:rpt-cube-with-no-cube}

Here is the trap of this chapter. Look at @fig:rpt-cube-with-no-cube.

::: figure fig:rpt-cube-with-no-cube {fig=m2-02-cube-with-no-cube width=1}
Both cells have three equal edges and three right angles. On the left there is a ball at each corner, and the crystal is cubic. On the right a bent molecule without any symmetry sits in the same box, and the crystal is triclinic. Both are ideal, not measured.
:::

The box on the right is a perfect cube. Turn the crystal by a quarter round, and each molecule points somewhere else. Anybody can see that you did it. So there is no axis of order 4, and none of order 3 or 2, and the crystal is triclinic. The cube is an accident of the edges.

Is this only a play with drawings? No. A crystal of a phosphate of sodium, potassium and zinc, $\mathrm{NaKZnP_2O_7}$, has a cell with three right angles. By the look of the box it would be orthorhombic. Its atoms allow only one direction of order 2, and so it is monoclinic [@casas2026]. The paper that names this crystal collects wrong ideas about crystals, and it finds this one in textbooks of crystallography too. The rule is not wrong because it fails often. It is wrong because it asks the box instead of the crystal.

So the order of work is this. *First the moves, then the system, then the cell.* When a book says "cubic, because $a=b=c$", turn the sentence round: $a=b=c$, because it is cubic.

What does a program do that has measured only the edges? It guesses, and then it tests. If the spots of the X-ray picture that a quarter turn should make equal have the same strength, the guess was good. If not, the box has lied. Chapter 5 shows such pictures.

::: definition def:rpt-bravais (Bravais lattice) {lean="none: a definition of a word"}
Take one point in a crystal and all points with the same surroundings in the same direction. This set of points is the **Bravais lattice** of the crystal. Two lattices are of the same type if they have the same moves and one can be stretched slowly into the other without losing any of these moves on the way. The [[bravais-lattice]] of a crystal says how it repeats. It does not say what repeats.
:::

## Why not twenty-eight {#sec:rpt-not-28}

A box with points only at its corners is called primitive, and its letter is P. You may try to put in more points: one in the middle of the box (I), one in the middle of each face (F), or one in the middle of two opposite faces (C when they are the floor and the lid). Each new point must have the same surroundings as the corners. Points at any other place would not do: go by the new step twice, and you must again land on a point.

So take the seven boxes of the lattices and four letters. That is a table with 28 fields. Fourteen of them stay (@fig:rpt-why-not-28). Why do the others go?

::: figure fig:rpt-why-not-28 {fig=m2-02-why-not-28 width=1}
Seven boxes and four letters. The fourteen filled fields are the Bravais lattices. A field with a sign "=" is a lattice that stands in the table already, in another box. A field with a cross breaks the axis that made the box.
:::

There are two reasons, and you can test both with a pencil.

*The new point breaks the axis.* Put a point on the floor and on the lid of a cube. Then the floor has a point in the middle, and the four walls have none. A cube has four axes of order 3, and each of them carries the floor into a wall. So they are gone, and it was not a cubic crystal. A hexagonal box is another case: a turn by a third of a round carries the new point to a place where there is none. Five fields go for this reason.

*The new point gives nothing new.* Then a smaller box, or one with other edges, has the same points and shows the same axes. Nine fields go for this reason. The next example is one of them.

::: example ex:rpt-centred (A box in disguise)
*The question.* A tetragonal box has a square floor with the edge $a$ and the height $c$. We put one more point in the middle of the floor and of the lid. Is this a new lattice?

*Look from above.* The points of the floor make a net of squares with a point in the middle of each. Turn your head by 45° (@fig:rpt-centred-in-disguise). The same points make a net of smaller squares, with nothing in the middle. The new edge goes from a corner to the middle, and that is $a/\sqrt 2 = 0.707\,a$.

*Test the box.* The new box has a square floor, the same height and the axis of order 4. It has points at the corners only. So "tetragonal C" is "tetragonal P".

*Count.* The old box had the volume $a^2c$ and two points: four corners below and four above with an eighth each make one, and the two middles with a half each make another one. The new box has $a^2c/2$ and one point. Both have the same volume for each point, as they must.

*Look back.* With numbers: $a = 600$ pm and $c = 400$ pm give the new edge 424 pm. A program that reports the large box is not wrong, but it hides half of the steps. The rule is: take the smallest box that still shows all the axes.
:::

::: figure fig:rpt-centred-in-disguise {fig=m2-02-centred-in-disguise width=1}
Two boxes with extra points that are other boxes in disguise. Left: a square with a point in the middle is a smaller square. Right: a box with a square floor and a point on each face is a smaller box with a point in its centre.
:::

"Smallest box that shows all the axes" explains also why we keep centred boxes at all. The lattice of copper has a cell with one point, a rhombohedron with angles of 60°. It is small, and it hides the cube. So people take the box with four points and the letter F, and see the cube at once. *A cell is a choice, and the lattice is not.*

::: derivation der:rpt-fourteen (Fourteen, one row after the other)
Take the rows of @fig:rpt-why-not-28 from top to bottom.

*Triclinic.* No axis has to be shown. So take the smallest box, always. P stays: 1.

*Monoclinic.* The axis stands on a floor that is a parallelogram. A new point can sit in the middle of a side wall, and no smaller upright box has this lattice. P and C stay. I and F become C when you take other edges in the floor: 2.

*Orthorhombic.* All four letters stay, because each smaller box loses the right angles: 4.

*Tetragonal.* C is P, as in the example. F is I in the same way, seen from above. P and I stay: 2.

*Cubic.* C breaks the axes of order 3. P, I and F stay: 3.

*Hexagonal.* A box with a floor of 120° allows no centring that keeps an axis of order 6: 1.

*Rhombohedral.* There is one more lattice that keeps an axis of order 3. Its points above the floor stand over the middles of the triangles, first over one half of them and then over the other half. Its own box is a cube, pulled or pushed along a diagonal. The letter is R, and I and F become R again: 1.

The sum is $1+2+4+2+3+1+1 = 14$.
:::

We have shown that fourteen are enough *if* our list of possible extra points was complete. That it was complete we have only made plausible. Auguste Bravais gave the full count in 1850, and the lattices have his name [@wikipediabravais2026].

A last trap waits in the table. There are seven crystal systems and seven kinds of boxes in @fig:rpt-why-not-28, and they are not the same seven. A trigonal crystal such as quartz sits in the hexagonal box, and another one such as calcite in the rhombohedral box. So people speak of seven *crystal systems*, sorted by the axes, and seven *lattice systems*, sorted by the lattice. For five of the seven there is no difference [@casas2026].

::: figure fig:rpt-check-place-the-crystal {fig=m2-02-check-place-the-crystal width=1}
Four crystals. For each one you know its axes and its cell. Two of the cells want to lead you wrong.
:::

::: check chk:seven-systems-fourteen-lattices
1. Name the system of each crystal in @fig:rpt-check-place-the-crystal. Which column did you use?
2. A cell has $a = b = 500$ pm and $\gamma = 90°$, with a point in the middle of the floor and nowhere else inside. Which smaller cell has the same lattice?
3. Why can a cube not have a new point on the floor and the lid only? Use one axis.
:::
