---
title: Summary
---

How far is it from one oxygen atom of ice to the next? The file gave three numbers for each atom, and Pythagoras made two wrong distances out of them. The numbers were right. What was missing was the angle between the axes. @fig:vec-chapter-map has the four questions that you can now put to a list of coordinates.

::: figure fig:vec-chapter-map {fig=f1-08-chapter-map width=1}
Four questions to a list of coordinates, and the product or the sign that answers each of them.
:::

- *Arrows.* A bond is the place of its end minus the place of its start. Arrows add component by component, and lengths do not add. If the sum of the bond dipoles is zero, the molecule has no dipole.
- *Length and angle.* Multiply the components in pairs and add. An arrow with itself gives the square of its length. Two arrows give the cosine of their angle, if both start at the same atom.
- *Four sticks.* The square of a sum is never negative. So no four directions have all their angles wider than 109.47°.
- *Planes.* The vector product stands upright on both arrows, and its length is an area. The shadow of a bond on it tells how far an atom lies out of a plane.
- *Twist.* Four atoms in a chain have a dihedral angle with a sign. Lengths and angles do not contain it.
- *Crystals.* The numbers in a crystal file are shares of three edges. Where the edges lean, the square of a distance gets one more term for each leaning pair.
- *Turn and mirror.* Both keep all lengths and all angles. A turn keeps the sign of the triple product, and a mirror changes it.

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------- | ------------ | ------------------------------ |
| $x = r\cos\alpha$, $y = r\sin\alpha$ | @eq:vec-components | the two axes are at a right angle, and $\alpha$ starts at the first one |
| $a^2 = a_1^2 + a_2^2 + a_3^2$ | @eq:vec-length | the axes are upright on each other and have the same unit |
| $a_1b_1 + a_2b_2 + a_3b_3 = ab\cos\theta$ | @eq:vec-dot | the same axes, and both arrows start at one point |
| $\cos\theta = -\frac13$ | @eq:vec-methane | four equal bonds to the corners of a tetrahedron |
| $\lvert\mathbf{a}\times\mathbf{b}\rvert = ab\sin\theta$ | @eq:vec-cross-length | always; the direction depends on the order of the two arrows |
| $\cos\varphi = \mathbf{m}\cdot\mathbf{n}/(mn)$ | @eq:vec-dihedral | no three neighbours of the chain lie on one line; the sign comes from $\mathbf{a}\cdot\mathbf{n}$ |
| $d^2 = a^2(x^2 + y^2 - xy) + c^2z^2$ | @eq:vec-ice | $a = b$, 120° between them, $c$ upright on both |
| $V = (\mathbf{a}\times\mathbf{b})\cdot\mathbf{c}$ | @eq:vec-volume | always; a minus means the other hand |

For any other box, take the full line with all three angles, @eq:vec-metric.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\mathbf{a}$, $a$ | an arrow, and its length, Å or D | @sec:arrows-and-components |
| $a_1, a_2, a_3$ | components of an arrow on upright axes, same unit | @sec:arrows-and-components |
| $\mathbf{a}\cdot\mathbf{b}$ | scalar product, a number, $\text{Å}^2$ | @sec:length-and-angle |
| $\mathbf{a}\times\mathbf{b}$ | vector product, an arrow, $\text{Å}^2$ | @sec:planes-and-twists |
| $\varphi$ | dihedral angle, from −180° to +180°; also the angle of a turn | @sec:planes-and-twists |
| $x, y, z$ | in a crystal: shares of the edges, no unit | @sec:axes-that-lean |
| $a, b, c, \alpha, \beta, \gamma$ | edges (Å) and angles of the box of a crystal | @sec:axes-that-lean |
| $T$ | triple product, $\text{Å}^3$ | @sec:turn-and-mirror |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Carbon dioxide has two polar bonds and no dipole. Which sum shows it? (@sec:arrows-and-components)
2. How do you see from the sign of a scalar product whether an angle is wider than 90°? (@sec:length-and-angle)
3. Why can no four directions do better than 109.47°? Say it with the square of a sum. (@sec:length-and-angle)
4. You know the three bond lengths and the two angles of a chain of four atoms. What is still missing? Which two arrows give it? (@sec:planes-and-twists)
5. A crystal file says 1/3, 2/3, 0. Which other numbers must you read before you compute a distance? (@sec:axes-that-lean)
6. Two files give the same distances between all atoms. How do you find out whether they are the same molecule? (@sec:turn-and-mirror)
