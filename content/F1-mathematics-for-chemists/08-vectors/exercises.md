---
title: Problems
---

One star is a first step. Two stars need two ideas, or a drawing. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, a ruler, squared paper and a calculator with $\cos$ and $\arccos$. Before each angle, say whether it is wider or narrower than 90°. Then the sign of your scalar product must agree.

## First steps

::: exercise exr:vec-formaldehyde {level=1 kind=computation}
@fig:vec-prob-angle has the places of the four atoms of formaldehyde, $\ce{CH2O}$, in Å [@nistgeometry2022]. Compute the two bond lengths and the angle between the two C-H bonds. Which other angle do you get without a new scalar product?
:::

::: figure fig:vec-prob-angle {fig=f1-08-prob-angle width=0.8}
For @exr:vec-formaldehyde. Formaldehyde on squared paper. One square is 0.25 Å wide.
:::

::: exercise exr:vec-three-bottles {level=1 kind=data views=true}
Three bottles have lost their labels. In each of them is one of the substances of @fig:vec-prob-dipoles, all with the formula $\ce{C2H2Cl2}$. The measured dipole moments are 1.90 D, 1.34 D and 0 [@nelson1967].

1. The formulas do not help here, so go to the molecules. Copy the three drawings. Draw at each C-Cl bond an arrow of 3 cm that points from the Cl to the C, and add the two arrows of each molecule tip to tail.
2. Give each bottle its molecule.
3. A molecule with only one Cl on this pair of carbons, $\ce{C2H3Cl}$, has 1.45 D. How long should your three sums be, in debye, if each arrow has this length?
:::

::: figure fig:vec-prob-dipoles {fig=f1-08-prob-dipoles width=1}
For @exr:vec-three-bottles. All the angles in the drawings are 120°.
:::

::: exercise exr:vec-nets {level=1 kind=data}
You want to build a closed cube from one piece of cardboard. Which patterns in @fig:vec-prob-nets can you fold into a cube? What goes wrong with the rest? Decide first in your head, and then test it with paper.
:::

::: figure fig:vec-prob-nets {fig=f1-08-prob-nets width=1}
For @exr:vec-nets. Three patterns of six equal squares.
:::

::: exercise exr:vec-right-angle {level=1 kind=derivation}
Two arrows are not zero, and their scalar product is zero.

1. A friend says: "A product is zero only when one of the factors is zero." Why is this right for two numbers and wrong for two arrows?
2. Write down an arrow in the plane that is at a right angle to (3, 1). How many such arrows are there?
3. Find an arrow that is at a right angle to both (1, 1, 0) and (0, 1, 1). There are two ways to do it. One of them needs no equation.
:::

::: exercise exr:vec-salt-shells {level=1 kind=computation}
In @ex:vec-salt the three nearest shells around an ion of salt were at $\frac a2\sqrt1$, $\frac a2\sqrt2$ and $\frac a2\sqrt3$, with $\frac a2$ = 2.820 Å. How far away are the fourth shell and the fifth shell? How many ions does each of them have? Do they have the same charge as the ion in the middle, or the other one?
:::

::: exercise exr:vec-rutile {level=1 kind=computation}
Rutile, $\ce{TiO2}$, is a white pigment for paint. Its cell has three right angles, with $a = b$ = 4.593 Å and $c$ = 2.959 Å [@meagher1979]. A titanium atom is at (0, 0, 0), and oxygen atoms are at (0.3051, 0.3051, 0) and at (−0.1949, 0.1949, 0.5). Turn the shares of both oxygen atoms into ångströms. How far is each of them from the titanium? What is the angle O-Ti-O?
:::

::: exercise exr:vec-two-diagonals {level=1 kind=data}
@fig:vec-prob-diagonals is the floor of the box of ice. A friend computes the distances from A to C and from D to B. He writes: "C is one step along each edge, so the distance is $\sqrt{4.506^2 + 4.506^2} = 6.37$ Å. D to B is one step along one edge and one step back along the other, and squares have no sign. So it is 6.37 Å as well." Which line of his reasoning is wrong? What are the two distances? You can see one of them in the figure without any formula. Why?
:::

::: figure fig:vec-prob-diagonals {fig=f1-08-prob-diagonals width=0.75}
For @exr:vec-two-diagonals. The floor of the box of ice, with its two diagonals.
:::

## Two ideas at once

::: exercise exr:vec-cube-angles {level=2 kind=computation}
Three lines start at one corner of a cube: an edge, a diagonal of a face and the diagonal through the middle.

1. Find the angle between the diagonal of a face and the diagonal through the middle, when the first lies right below the second.
2. Find the angle between the diagonal through the middle and an edge. What do the two angles add up to, and why?
3. Find the angle between the diagonals of two neighbouring faces. You can check this one without a formula: which triangle do they make with a third diagonal?
:::

::: exercise exr:vec-three-chains {level=2 kind=data views=true}
@fig:vec-prob-twist shows three chains A-B-C-D as your eye sees them along the bond from B to C. The marks are 15° apart.

1. Read the twist of each chain, with its sign.
2. Somebody sends you a list and no picture: A (1, 0, 0), B (0, 0, 0), C (0, 0, 1), D (−1, 1, 1). Which of the three pictures belongs to it? Compute, and use @eq:vec-dihedral and the sign.
3. Now go the other way. A, B and C stay where they are. Write down a place for D that gives picture (b).
:::

::: figure fig:vec-prob-twist {fig=f1-08-prob-twist width=1}
For @exr:vec-three-chains. A is in front and D is at the back.
:::

::: exercise exr:vec-graphite {level=2 kind=data}
@fig:vec-prob-cell shows one layer of graphite with its cell. The edges are $a = b$ = 2.464 Å with 120° between them, and $c$ = 6.711 Å points toward you [@handbookgraphite]. The two atoms of the layer are at (0, 0) and (1/3, 2/3) [@trucano1975].

1. How long is a bond in the layer?
2. The atom at (1/3, 2/3) has three neighbours. What are the shares of the arrows to them? Show that the three arrows add to zero, without any cosine.
3. The next layer lies half an edge $c$ higher. Compare this distance with the bond. What does it tell you about a pencil?
:::

::: figure fig:vec-prob-cell {fig=f1-08-prob-cell width=0.75}
For @exr:vec-graphite. A layer of graphite from above. Each point is a carbon atom.
:::

::: exercise exr:vec-best-three {level=2 kind=derivation}
Boron trifluoride is flat, with three angles of 120°. Follow the steps of @der:vec-best-four with three arrows of the length 1.

1. Show that the three cosines add up to $-\frac32$ or more.
2. Why can no three directions have all angles wider than 120°?
3. When is the sum exactly $-\frac32$? Show that the three arrows must then lie in one plane.
:::

::: exercise exr:vec-quartz {level=2 kind=context}
You find a clear pebble and want to know if it is quartz, $\ce{SiO2}$, or glass. The cell of quartz has $a = b$ = 4.9135 Å with 120° between them, and $c$ = 5.4050 Å upright on both. It holds three units $\ce{SiO2}$ [@handbookquartz].

1. What is the density of quartz, from these numbers? Take 60.08 g/mol for $\ce{SiO2}$.
2. Which value comes out if you forget that the axes lean?
3. Your pebble weighs 34.2 g. In a full glass it pushes out 12.9 mL of water. Take 2.5 g/cm³ for window glass. What do you say about the pebble, and how sure are you? The numbers of the pebble are made up.
:::

::: exercise exr:vec-ammonia-dipole {level=2 kind=computation}
The dipole moment of ammonia is 1.47 D [@nelson1967]. In @ex:vec-ammonia the arrow from the N to the first H was (−0.9377, −0.3816, 0), in Å.

1. Say that the whole dipole comes from three equal arrows along the N-H bonds. How long is each arrow, in debye?
2. How many debye would you measure if the molecule were flat?
3. Nitrogen also has a lone pair, and it has a share in the dipole. In which direction does its arrow point? What does this mean for your answer to the first question?
:::

::: exercise exr:vec-methyl {level=2 kind=estimation}
Two $\ce{CH3}$ groups sit at the ends of one C-C bond, as in ethane (@fig:vec-prob-methyl). Take 1.53 Å for C-C, 1.09 Å for C-H, and the angle of a tetrahedron everywhere.

1. How near do hydrogen atoms of the two groups come to each other when they stand in line?
2. And when one group is turned by 60°?
3. Two hydrogen atoms that are not bonded to each other keep about 2.4 Å between them if they can. What does this say about the two shapes?
:::

::: figure fig:vec-prob-methyl {fig=f1-08-prob-methyl width=1}
For @exr:vec-methyl. The dashed line is the distance that you want.
:::

## Longer ones

::: exercise exr:vec-n-arrows {level=3 kind=derivation}
Take $n$ arrows of the length 1, with the same angle $\theta$ between any two of them.

1. Show that $\cos\theta$ is never less than $-1/(n - 1)$.
2. Compute the widest angle for $n$ = 2, 3 and 4. Name a molecule for each.
3. For $n = 5$ the formula gives an angle as well. Compute it. Try to place five arrows in this way. Where does it fail, and why does the proof not warn you?
4. The angle for $n = 5$ is nearly the angle of water. Does this explain the shape of water?
:::

::: exercise exr:vec-turn-corner {level=3 kind=derivation}
A cube stands on one corner. Turn it by 120° about the line from this corner to the opposite one, as in @fig:vec-prob-turn111. The first unit arrow goes to the place of the second, the second to the place of the third, and the third to the place of the first.

1. Write the turn as a table with three columns.
2. Where does the arrow (1, 1, 1) go? And the arrow $(x, y, z)$?
3. What do you get when you turn three times? Say it in words, and then check it with $(x, y, z)$.
4. Apply the table to the four hydrogen atoms of methane from @der:vec-methane. Which one stays, and what do the others do?
5. Is it a turn by the test of @sec:turn-and-mirror? Now exchange two of its columns. What is the new move?
:::

::: figure fig:vec-prob-turn111 {fig=f1-08-prob-turn111 width=1}
For @exr:vec-turn-corner. (a) The three unit arrows and the axis. (b) The same cube when the axis points at your eye.
:::

::: exercise exr:vec-own-mirror {level=3 kind=computation views=true}
A carbon atom at zero has four different neighbours at four corners of a cube. Here are three files of the molecule CHFClBr. The numbers count in half edges of the cube.

| File | F | Cl | Br | H |
| --- | --- | --- | --- | --- |
| 1 | (1, 1, 1) | (1, −1, −1) | (−1, 1, −1) | (−1, −1, 1) |
| 2 | (−1, 1, −1) | (1, 1, 1) | (−1, −1, 1) | (1, −1, −1) |
| 3 | (−1, −1, 1) | (1, 1, 1) | (−1, 1, −1) | (1, −1, −1) |

1. Which files are the same molecule, and which one is the mirror image? Use the triple product of the arrows to F, Cl and Br, in this order.
2. Lists of numbers are one view. Give another one: draw files 1 and 2 with wedges, each with the H pointing away from you. In which direction do you go from F to Cl to Br?
3. In all three files the Br atom becomes a second H. Show with the triple product that $\ce{CH2FCl}$ is its own mirror image. What is different now?
:::

::: exercise exr:vec-ice-error {level=3 kind=estimation}
The file of ice gives $z$ = 0.0618 for the oxygen atom. Say that this number is wrong by 0.001, and that all the rest is right.

1. How many ångströms are 0.001 along $c$?
2. By how much do the upright distance (2.765 Å) and the three slanting ones (2.755 Å) change? Why does the upright one change more, and in the other direction?
3. By how much does the angle between the upright line and a slanting line change?
4. At which $z$ would all four distances be equal? Would the angles then be 109.47°?
:::
