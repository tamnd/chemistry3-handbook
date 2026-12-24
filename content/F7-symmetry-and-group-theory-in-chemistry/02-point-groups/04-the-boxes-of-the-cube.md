---
title: The boxes of the cube
---

Two kinds of molecules left the path early: those that fit into a cube or a ball, and those on a line. Now we come back to them. The first kind has so many moves that you need a way to count without a list. The second has more than anybody can count.

## Methane sits in a cube {#sec:knd-cube}

Take a cube and mark four of its eight corners, so that no two marked corners share an edge. Put a hydrogen atom on each marked corner and a carbon atom in the middle. This is methane (@fig:sha-tetrahedron-in-a-cube). Every move of methane is a move of the cube, but not the other way round: a quarter turn of the cube brings the marked corners to the unmarked ones.

::: figure fig:knd-methane-cube {fig=f7-02-methane-in-a-cube width=1 interactive=methane-in-a-cube}
Methane in a cube. An axis of order three runs through each hydrogen atom and out at the free corner opposite. The half-turn axes go through the middles of the faces. Each of them carries an $S_4$ as well.
:::

You can point at each kind of move.

- $E$: 1.
- $C_3$: four axes, one through each hydrogen atom, each with a turn by 120° and one by 240°: 8.
- $C_2$: three axes through the middles of opposite faces: 3.
- $S_4$: the same three axes, by 90° and by 270°: 6.
- $\sigma_\mathrm{d}$: a mirror through each edge of the tetrahedron and the middle of the opposite edge. There are six edges: 6.

Together $1 + 8 + 3 + 6 + 6 = 24$. The box is called $\mathrm{T_d}$. T stands for "tetrahedron", and d for the mirrors, which stand between the half-turn axes. There is no centre: opposite each hydrogen atom the corner of the cube is free.

## Count without a list

How can you be sure that nothing is missing? There is a way to count that needs no list. It asks two questions about *one* atom.

::: proposition prop:knd-count (Places times moves that stay) {lean="none: the general form is a theorem on groups, which Chapter 4 returns to"}
Choose one atom. Count the places to which the moves can carry it, its own place included. Count the moves that leave it at its place. The number of all moves is the product of the two numbers.
:::

Why is that so? Take methane, and choose the hydrogen atom at the top. The moves can carry it to 4 places. Now sort the 24 moves by the place where it lands: four heaps. We claim that the four heaps are equally large. The heap "stays at the top" holds the moves of a tripod: $E$, two turns and three mirrors, so 6. Now take one move $M$ that carries the atom from the top to the left. Do any of the six moves first, and then $M$. The atom stays at the top and then goes to the left, so all six results belong to the heap "goes to the left". They are six different moves. And there is no other one in this heap: if a move carries the atom to the left, let the reverse of $M$ follow, and the atom is back at the top, so you have one of the six. Each heap holds 6, and $4 \times 6 = 24$.

Nothing in this argument belongs only to methane. It works for any molecule and for any atom in it.

::: example ex:knd-orders (Seven molecules in seven lines)
*Given.* The models of seven molecules.

*Find.* The number of moves of each, with one atom.

| Molecule | Atom | Places | Moves that leave it | All moves | Box |
|---|---|---|---|---|---|
| water | H | 2 | 2: $E$, plane of the molecule | 4 | $\mathrm{C_{2v}}$ |
| ammonia | H | 3 | 2: $E$, one mirror | 6 | $\mathrm{C_{3v}}$ |
| $\ce{XeF4}$ | F | 4 | 4: $E$, half turn, two mirrors | 16 | $\mathrm{D_{4h}}$ |
| methane | H | 4 | 6: as ammonia | 24 | $\mathrm{T_d}$ |
| benzene | H | 6 | 4: $E$, half turn, two mirrors | 24 | $\mathrm{D_{6h}}$ |
| $\ce{SF6}$ | F | 6 | 8: as $\ce{BrF5}$ | 48 | $\mathrm{O_h}$ |
| $\ce{C60}$ | C | 60 | 2: $E$, one mirror | 120 | $\mathrm{I_h}$ |

*Check.* Use another atom. In ammonia the nitrogen atom has 1 place, and all 6 moves leave it there: $1 \times 6 = 6$. The product is the same, whichever atom you take.
:::

Methane and benzene have the same number of moves, and nobody would put them into one box. Benzene has an axis of order six, and methane has none.

## Six neighbours: the whole cube

In sulfur hexafluoride the six fluorine atoms sit at the middles of the six faces of a cube. Now every move of the cube is a move of the molecule, and there are 48.

::: figure fig:knd-sf6-cube {fig=f7-02-sf6-in-a-cube width=1 interactive=sf6-in-a-cube}
Sulfur hexafluoride in a cube. The quarter-turn axes go through the fluorine atoms, the axes of order three through the corners, and the half-turn axes through the middles of the edges.
:::

::: figure fig:knd-count {fig=f7-02-count-24-count-48 width=1}
The moves of methane and of sulfur hexafluoride in rows. The right column says where to point.
:::

Half of the 48 are turns: $1 + 8 + 6 + 6 + 3 = 24$. These are the 24 turns of the cube from @ex:kal-cube-turns. The other half you get without new work. The molecule has a centre, so each turn followed by the inversion is one more move. The box is $\mathrm{O_h}$, after the octahedron.

The trap here is a shape that is almost right. If two of the six neighbours are different, as in a complex with four ligands of one kind and two of another, the list is much shorter. The word "octahedral" in a book often means only "six neighbours at right angles". The box $\mathrm{O_h}$ needs six *equal* ones at equal distances.

## A ball of sixty

$\ce{C60}$ is a cage of sixty carbon atoms, with twelve faces of five corners and twenty faces of six. It looks like a football. All sixty atoms are alike: for any two of them some move carries one to the other.

::: figure fig:knd-ball {fig=f7-02-ball-of-sixty width=1 interactive=ball-of-sixty}
The ball of sixty carbon atoms with its six axes of order five. Each goes in at the middle of a five-sided face and comes out at the middle of another. The places are computed from the shape, with two lengths of bonds.
:::

Count the turns at the faces and edges. Twelve five-sided faces, opposite in pairs, give six axes of order five, and each has 4 turns: 24. Twenty six-sided faces give ten axes. A turn by 60° does not fit, because around such a face five-sided and six-sided neighbours take turns. So these are axes of order three, with 2 turns each: 20. The thirty edges between two six-sided faces give fifteen half-turn axes: 15. With $E$ that makes $1 + 24 + 20 + 15 = 60$ turns. The cage has a centre, so the number doubles to 120. This agrees with the last line of @ex:knd-orders. The box is $\mathrm{I_h}$, after the icosahedron, and among molecules that are not lines you will hardly meet a longer list.

A few rare boxes complete this family: $\mathrm{T}$, $\mathrm{O}$ and $\mathrm{I}$ with only the turns, and $\mathrm{T_h}$, which has the turns of methane and a centre. You will hardly meet them in small molecules. You should know that they exist, and look for the mirrors before you write the d or the h.

## Lines {#sec:knd-lines}

Hydrogen chloride and carbon dioxide are lines. Any turn about the line is a move, by 1°, by 0.1° or by an angle that has no name. Every plane through the line is a mirror. So the list has no end, and the number in the name is the sign for "without end".

::: figure fig:knd-lines {fig=f7-02-line-molecules width=1}
Hydrogen chloride and carbon dioxide. Any angle fits. Only carbon dioxide has two equal ends, and so a mirror across, a centre, and half-turn axes across without end.
:::

The two boxes differ in one thing, the ends.

- *Two different ends:* $\mathrm{C_{\infty v}}$. Examples are $\ce{HCl}$, $\ce{HCN}$, $\ce{N2O}$ and $\ce{COS}$. Look at $\ce{N2O}$ with care: the order of the atoms is N-N-O, so the ends are not alike.
- *Two equal ends:* $\mathrm{D_{\infty h}}$. Examples are $\ce{H2}$, $\ce{CO2}$ and $\ce{C2H2}$. These have a centre.

To tell them apart you ask one question: is there a centre?

::: figure fig:knd-which-cube {fig=f7-02-check-which-cube width=1}
For the check: four molecules. Three of them belong to the boxes of the cube, and one does not.
:::

::: check chk:cube
1. Which molecule in @fig:knd-which-cube does not belong to a box of the cube? What is its box?
2. Count the moves of a cube with one of its corners. How many places has it, and which moves leave it where it is?
3. Silicon tetrafluoride, $\ce{SiF4}$, has the shape of methane. How many moves are mirrors, and where are they?
4. In which box is $\ce{CS2}$, and in which $\ce{COS}$?
:::
