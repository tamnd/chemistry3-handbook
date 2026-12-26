---
title: Four corners
---

Not all complexes have six ligands. Four ligands can stand at the corners of a tetrahedron, or at the corners of a flat square. The tools are the same, and the results are not.

## The tetrahedron in the cube {#sec:oct-tetra}

Put the four ligands on four corners of the cube, as the hydrogen atoms of methane: (1, 1, 1), (1, −1, −1), (−1, 1, −1) and (−1, −1, 1). The metal is at the middle, and the axes $x$, $y$ and $z$ go through the faces as before.

::: figure fig:oct-four-in-cube {fig=f7-11-four-in-a-cube width=1 interactive=four-in-a-cube}
Four ligands in the cube, with the orbitals $xy$ and $z^2$. A lobe of $xy$ looks at the middle of an edge. A lobe of $z^2$ looks at the middle of a face. No lobe looks straight at a ligand.
:::

*The rows.* The five d orbitals have the list 5, −1, 1, −1, 1 again, in the order $E$, $C_3$, $C_2$, $S_4$, $\sigma_\mathrm d$, and this is $\mathrm e + \mathrm{t_2}$. The four ligands are $\mathrm{a_1} + \mathrm{t_2}$, as in methane (@sec:cmb-one-and-three). There is no small g, because a tetrahedron has no centre.

*Who meets whom?* This time the set of three finds a partner, and the pair finds none. The roles are exchanged.

::: example ex:oct-tetrahedron-strength (The strengths in a tetrahedron)
The first ligand stands in the direction $(1, 1, 1)/\sqrt3$.

*The orbital $xy$* has the value $\sqrt3\cdot\tfrac{1}{\sqrt3}\cdot\tfrac{1}{\sqrt3} = \tfrac{1}{\sqrt3}$ there, and the square is ⅓. The other three ligands have $\pm\tfrac{1}{\sqrt3}$. So $s = 4\cdot\tfrac13 = \tfrac43$, and the same holds for $xz$ and $yz$.

*The orbital $z^2$* has $\tfrac12(2 - 1 - 1)/3 = 0$. All four ligands stand on the cone where it is zero. For $x^2 - y^2$ you get $1 - 1 = 0$ too.

*The check* with @der:oct-one-each: four ligands give away 4, and three equal orbitals take it, $4/3$ for each.

*The split.* Three orbitals are pushed up by $\tfrac43 e_\sigma$ and two not at all. In the octahedron the split was $3e_\sigma$. The ratio is $\tfrac43 : 3 = \tfrac49$.
:::

::: proposition prop:oct-four-ninths (Four ninths) {lean="none: a quotient of two sums of squares, done on the page"}
Take the same metal and the same ligands at the same distance, and let only the σ clouds count. Then the split in a tetrahedron is $\tfrac49$ of the split in an octahedron, and the order of the two levels is reversed.
:::

::: figure fig:oct-four-ninths {fig=f7-11-four-ninths width=1}
The strengths for four and for six ligands on one ruler. The numbers count orbitals.
:::

I2 found $\tfrac49$ in another way, with point charges and no overlap at all (@der:cfs-four-ninths). Two models with different reasons give one number. So the number cannot come from the reasons. It comes from what they share: each ligand acts by itself, the pushes add up, and the directions are those of the cube. The side clouds do not change the ratio either (@exr:oct-side-clouds-four).

*When does it fail?* In a real complex the distance is not the same: four ligands often sit closer to the metal than six do. And a tetrahedron has no centre, so the p orbitals of the metal are $\mathrm{t_2}$ as well and can mix with the three d orbitals. Take $\tfrac49$ as a good first guess. I2 compares it with measured gaps (@ex:cfs-cobalt-four-against-six).

## The square {#sec:oct-square}

Go back to the octahedron and take away the two ligands on the $z$ axis. Four are left, at the corners of a flat square. This box is $\mathrm{D_{4h}}$, with 16 moves (@sec:apt-square).

::: figure fig:oct-square-from {fig=f7-11-square-from-octahedron width=1 interactive=square-from-octahedron}
The two ligands on the $z$ axis lose their hold, from 1 for full to 0 for none. The pair comes apart at once. The three others stay at zero, as long as only σ clouds count.
:::

::: example ex:oct-square-strength (Four levels or three?)
*The rows.* The list of the five d orbitals falls into four rows: $\mathrm{a_{1g}}$ for $z^2$, $\mathrm{b_{1g}}$ for $x^2-y^2$, $\mathrm{b_{2g}}$ for $xy$, and $\mathrm{e_g}$ for $xz$ with $yz$. The four ligands are $\mathrm{a_{1g}} + \mathrm{b_{1g}} + \mathrm{e_u}$.

*The strengths.* For $x^2 - y^2$ nothing has changed, since it never met the two that left: 3. For $z^2$ only the ring is left: $4\cdot\tfrac14 = 1$. The three others have 0. *The check:* $3 + 1 = 4$, one for each ligand.

*How many energies?* Symmetry allows four. With σ clouds only, $\mathrm{b_{2g}}$ and $\mathrm{e_g}$ are both at 0, so you see three. No move asks for this. It is a result of the model. Side clouds part them: $xy$ then has the strength 4 and each of $xz$ and $yz$ has 2.
:::

::: figure fig:oct-square-levels {fig=f7-11-levels-of-the-square width=1}
The four rows of the square, their orbitals and their strengths, for clouds from the front and from the side.
:::

This is a good place to see the two kinds of "equal". The orbitals $xz$ and $yz$ have one energy in *each* square, because a quarter turn carries the one into the other. The orbitals $xy$ and $xz$ have one energy here *because we left something out*. The table tells you which kind it is.

::: pitfall
The name $\mathrm{e_g}$ means $z^2$ with $x^2-y^2$ in an octahedron, and $xz$ with $yz$ in a square. A name belongs to its table. Always say the box together with the name.
:::

And the order of the lower levels? The 1 of $z^2$ is not the last word. The s orbital of the metal is $\mathrm{a_{1g}}$ too, and in a square nothing forbids that it mixes with $z^2$ and pushes it down. I2 warns that the order of the lower levels is not firm (@mis:cfs-same-order-everywhere). Only one thing is safe: $x^2-y^2$ meets four ligands head on and lies at the top.

What happened when two ligands left? Forty-eight moves became sixteen. Rows of three and of two fell apart into smaller ones. This is a general story, and you can read it from the tables before you compute any energy. Chapter 12 tells it.

::: check chk:oct-four
1. Why has no d orbital in a tetrahedron the small letter g?
2. Four ligands leave an octahedron, and the two on $z$ stay. Which strengths do the five d orbitals have? How many levels do you see?
3. In a tetrahedron, can a p orbital of the metal meet the same combination of ligands as $xy$ does?
4. A complex with six ligands has a gap of $\qty{9000}{cm^-1}$. What do you expect for four of the same ligands in a tetrahedron, and why is this only a first guess?
:::
