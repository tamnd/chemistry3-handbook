---
title: Problems
---

Take 1 pm³ for each cell as $6.022\times 10^{-7}$ cm³ for a mole of cells. "Balls" means equal hard balls, if the problem does not say more.

## A line or two

::: exercise exr:ccp-square-to-hexagon {level=1 kind=derivation}
Rows of circles touch each other. Push one row along the next. The piece that repeats is a rhombus with the side $2r$, and its angle $\theta$ goes from 90° (squares) down to 60° (hexagon).

- *(a)* Show that the filled share is $\pi/(4\sin\theta)$.
- *(b)* Compute it for 90°, 75° and 60°.
- *(c)* Why does the push end at 60°?
:::

::: exercise exr:ccp-silver {level=1 kind=computation}
Silver has a face-centred cell with $a = 408.62$ pm at 25 °C [@swanson1953a], and the molar mass is 107.87 g/mol.

- *(a)* Compute the radius of an atom.
- *(b)* Compute the density.
- *(c)* A ring of silver weighs 10 g. How many cubic centimetres of it lie outside of all balls?
:::

::: exercise exr:ccp-letters {level=1 kind=derivation views=true}
Four rows of letters, and each one goes on without end:

- P: A B C B
- Q: B C A C
- R: A B C C A B
- S: A B C A

Do this with them:

- *(a)* Two of the four rows are no close packing. Which ones, and why? Look at the end of a row, too.
- *(b)* Show that the other two are the same stack under two names.
- *(c)* Write the marks h and c under P.
- *(d)* Draw P from the side, eight layers high, as in @fig:ccp-letters-of-a-stack.
:::

::: exercise exr:ccp-cubic-metre {level=1 kind=estimation}
A ball for table tennis has a diameter of 40 mm. A box is a cube of 1 m.

- *(a)* Estimate how many balls go in if somebody pours them.
- *(b)* How many could go in at the best, by @prop:ccp-kepler?
- *(c)* The walls change the numbers a little. In which direction, and why does it matter less for a larger box?
- *(d)* How many atoms of copper are in the same box? Use $r = 127.8$ pm.
:::

## With more thought

::: exercise exr:ccp-one-cube-into-the-other {level=2 kind=derivation}
Take two face-centred cubes side by side. Between them you can cut out a smaller box with a square floor of the side $b = a/\sqrt2$ and the height $a$. It has atoms at its corners and one in its middle.

- *(a)* Make a drawing of two floors side by side, seen from above, and find the square.
- *(b)* So copper is a "body-centred" box with $x = \text{height}/b = \sqrt2$. Which $x$ has iron?
- *(c)* Now squeeze the box slowly from $\sqrt2$ to 1. The nearest neighbours are those between corner and middle. Show that the filled share is
$$ \varphi(x) = \frac{\pi}{3x}\left(\frac12+\frac{x^2}{4}\right)^{3/2} . $$
- *(d)* Compute it for $x = 1.414$, 1.2, 1.1, 1.0 and 0.9. Where is the emptiest box, and what does that tell you about iron?
:::

::: exercise exr:ccp-tungsten-and-gold {level=2 kind=computation}
Tungsten and gold have nearly the same density. A balance and a cup of water cannot tell a bar of one from a bar of the other. Tungsten is body-centred with $a = 316.48$ pm, and gold is face-centred with $a = 407.86$ pm [@swanson1953a]. The molar masses are 183.84 and 196.97 g/mol.

- *(a)* Compute both densities.
- *(b)* Compute both radii, and the volume that belongs to one atom.
- *(c)* Which of the three things makes the two densities equal: mass of the atom, size of the atom, or stack? Give each one as a factor, gold divided by tungsten.
:::

::: exercise exr:ccp-two-coins {level=2 kind=computation views=true}
In a packed layer of coins a small coin just fits between each three large ones (@fig:ccp-problem-layer-of-coins).

- *(a)* Show that its radius is $(2/\sqrt3-1)\,R = 0.155\,R$.
- *(b)* How many small coins are there for each large one?
- *(c)* Which share of the table is covered now, and which share before?
- *(d)* A friend lays small coins that are a bit larger, $0.2\,R$, into the same places. What happens to the large ones? Compute the share for this pattern.
:::

::: figure fig:ccp-problem-layer-of-coins {fig=m2-03-problem-layer-of-coins width=1}
A packed layer of large coins with a small coin in each gap.
:::

::: exercise exr:ccp-carbide {level=2 kind=data views=true}
Four stacks of silicon carbide as strips of marks (@fig:ccp-problem-stack-strip). The table has their numbers from an encyclopedia [@wikipediasicpolymorphs2026]. For K we computed the height along the stack from the edge of the cube. The gap is an energy. If it is small, the crystal swallows a part of visible light.

| Stack | Layers in the cell | Height of the cell, pm | Gap, eV |
| ----- | ---: | -----: | ---: |
| K | 3 | 755.1 | 2.3 |
| L | 6 | 1511 | 3.0 |
| M | 4 | 1005.3 | 3.2 |
| N | 2 | 504.8 | 3.3 |

- *(a)* Compute the share of h from each strip.
- *(b)* Write the letters of L and M, beginning with A B at the first two layers. After how many layers do they repeat?
- *(c)* Compute the height of one layer for all four.
- *(d)* Draw the gap against the share of h. What can you say, and what can you not say from four points?
:::

::: figure fig:ccp-problem-stack-strip {fig=m2-03-problem-stack-strip width=1}
Twelve layers of each stack, from left to right. Dark means h, light means c. The rows go on without end in the same way.
:::

::: exercise exr:ccp-square-floor {level=2 kind=derivation views=true}
Another way to pile oranges begins with a *square* layer. Each orange of the next layer sits in a hollow between four. The pile gets smaller, and it ends with one orange at the top.

- *(a)* Compute the height of a layer above the one below, in units of the diameter $d$.
- *(b)* Compute the filled share, far from the edges.
- *(c)* How many neighbours has an orange in the middle?
- *(d)* The four slanted sides of the pile show a pattern. Which one? So is this pile hexagonal or cubic?
:::

::: exercise exr:ccp-gold-is-heavy {level=2 kind=context}
"Gold is so heavy because its atoms are packed more densely than those of other metals." All five metals of the table have the same stack. The edges are from an old circular [@swanson1953a], the densities from a table [@hubbell2004].

| Metal | $a$, pm | $M$, g/mol | Density, g/cm³ |
| --------- | -----: | -----: | -----: |
| aluminium | 404.94 | 26.98 | 2.70 |
| copper | 361.50 | 63.55 | 8.96 |
| silver | 408.62 | 107.87 | 10.50 |
| gold | 407.86 | 196.97 | 19.32 |
| lead | 495.05 | 207.2 | 11.35 |

- *(a)* Which share of space is filled in each of them?
- *(b)* Compare gold with silver. Which number makes the difference?
- *(c)* An atom of lead is heavier than one of gold. Why is lead still lighter?
- *(d)* Write a better sentence than the one above.
:::

## A longer way

::: exercise exr:ccp-six-layers {level=3 kind=derivation}
How many different stacks repeat after six layers?

- *(a)* How many rows of six letters begin with A B and never have two equal neighbours?
- *(b)* The row goes on without end, so its last letter must differ from the first one. How many rows are left? List them.
- *(c)* Write the marks for each row of your list. Rows whose marks are the same up to the starting point and the direction are the same crystal.
- *(d)* Two of the crystals already repeat after two or three layers. How many new ones are there?
:::

::: exercise exr:ccp-tall-zinc {level=3 kind=context}
Zinc has a hexagonal cell with $a = 266.5$ and $c = 494.7$ pm [@swanson1953a]. The molar mass is 65.38 g/mol.

- *(a)* Compute $c/a$, and the distances to the six neighbours in the layer and to the six in the next layers.
- *(b)* Draw balls that touch in the layer. Which share of space do they fill?
- *(c)* Your friend says: "So zinc is not close packed, and the word hexagonal close packed is wrong for it." Another says: "It is close packed, only the balls are not round." Write one sentence for each of them, for or against.
- *(d)* Where would you expect a crystal of zinc to split most easily, between two layers or across them? Say how sure you are.
:::

::: exercise exr:ccp-sandpit {level=3 kind=estimation}
Sand is mostly quartz, and quartz has a density of 2.65 g/cm³. A sandpit is a square of 2 m with 30 cm of sand in it.

- *(a)* Choose a filled share from @fig:ccp-pour-and-shake, say why, and estimate the density of the dry sand.
- *(b)* How much sand is in the pit?
- *(c)* It rains until all gaps are full of water. How dense is the wet sand, and how much water is in the pit?
- *(d)* Children jump on it for a week, and the share goes from 0.60 to 0.64. By how much does the surface sink?
:::

::: exercise exr:ccp-proof-nobody-read {level=3 kind=context}
The referees of 1998 to 2003 were "99 percent certain". Later a program checked the proof.

- *(a)* What can go wrong when persons check a long proof? What can go wrong when a program does?
- *(b)* The program that checks is short. Why does this matter?
- *(c)* A structure in a database was solved by a program, and nobody has looked at each atom. Is this the same case? Name one likeness and one difference.
- *(d)* Would you say "it is proved"? Answer in three sentences for a reader of a newspaper.
:::

::: exercise exr:ccp-one-in-a-hundred {level=3 kind=computation}
A piece of copper has a fault after each hundred layers, on the average. A fault costs 75 mJ/m², and an atom owns $5.66\times10^{-20}$ m² of its layer.

- *(a)* How much energy do the faults bring for a mole of copper?
- *(b)* Compare with the 338 kJ/mol that take the metal apart, and with the heat for one degree. A mole of a metal needs about 25 J for it.
- *(c)* At 25 °C the energy $RT$ is 2.5 kJ/mol. A mole of atoms in a fault costs about the same. So do faults come and go by themselves, by the push of heat? Compute the energy of a fault with an area of 1 µm², and compare it with $k_\mathrm{B}T = 4.1\times10^{-21}$ J.
- *(d)* Where do the faults come from, then?
:::
