---
title: Axes that lean
---

At the opening of this chapter two neighbours of one oxygen atom in ice came out at 2.31 Å and at 3.48 Å. You voted: both numbers are right, or the calculator is wrong, or the distances are equal and both numbers are wrong. One line of the file was still unused. It says `_cell_angle_gamma 120`.

Two edges of the box do not meet at a right angle. They lean away from each other, at 120°. The theorem of Pythagoras needs a right angle, and nobody asked whether there was one.

## Shares of an edge {#sec:vec-shares}

A crystal is a box, repeated in three directions. Its three edges are arrows, and we call them $\mathbf{a}$, $\mathbf{b}$ and $\mathbf{c}$. They need not have the same length, and they need not stand at right angles. The file gives the three lengths $a$, $b$, $c$ and three angles. The angle between $\mathbf{a}$ and $\mathbf{b}$ is $\gamma$, the one between $\mathbf{a}$ and $\mathbf{c}$ is $\beta$, and the one between $\mathbf{b}$ and $\mathbf{c}$ is $\alpha$. Each angle has the letter of the edge that it does not touch.

::: definition def:vec-fractional (Fractional coordinates) {lean="none: a definition, with nothing to prove"}
The **fractional coordinates** $x$, $y$, $z$ of an atom are shares of the three edges. The way from the corner of the box to the atom is
$$ \mathbf{r} = x\,\mathbf{a} + y\,\mathbf{b} + z\,\mathbf{c}. $$ {#eq:vec-fractional}
:::

So 0.3333, 0.6667, 0.0618 is a description of a way. Go one third of the first edge, then two thirds of the second edge *in its own direction*, then a small part of the third edge. The numbers have no unit. Their unit is the edge.

@fig:vec-leaning-axes shows the first two steps. On square axes the atom would stand 3.36 Å from the corner. On the real axes the second step goes back to the left as far as the first one went to the right. So the atom is straight above the corner in the drawing, and only 2.60 Å away.

::: figure fig:vec-leaning-axes {fig=f1-08-leaning-axes width=1 interactive=lean-the-axes}
The same shares, 1/3 and 2/3, on square axes and on the axes of ice. You look down on the floor of the box. Lengths are in Å.
:::

::: remark rem:vec-next-box (The same atom in the next box)
Add 1 to a share, and you are at the same place in the neighbouring box. So 0.9382 and −0.0618 are the same kind of place, one box apart. A share of 1.27 is not an error, and a negative share is not an error either. When you look for the nearest neighbour of an atom, you must look into the boxes around it too. The second neighbour of the opening has $x = -0.3333$, so it stands in the box to the left.
:::

## Three more terms {#sec:vec-metric}

Now the distance. The way from one atom to another one is again a sum of three steps along the edges. We know how to get the length of an arrow from the arrow itself: take the scalar product with itself.

::: derivation der:vec-metric (A distance on leaning axes)
Let $x$, $y$ and $z$ be the *differences* of the shares of two atoms. The way between the atoms is $\mathbf{d} = x\,\mathbf{a} + y\,\mathbf{b} + z\,\mathbf{c}$.

1. *Multiply out.* The square of the length is $\mathbf{d}\cdot\mathbf{d}$. Three terms times three terms are nine products. Three of them are an edge with itself, and the other six are three pairs, each counted twice.
2. *Put in the edges.* An edge with itself gives $a^2$. A pair gives $\mathbf{a}\cdot\mathbf{b} = ab\cos\gamma$, by @eq:vec-dot. So
$$ d^2 = \underbrace{x^2a^2 + y^2b^2 + z^2c^2}_{\text{Pythagoras}} + \underbrace{2xy\,ab\cos\gamma + 2xz\,ac\cos\beta + 2yz\,bc\cos\alpha}_{\text{one term for each leaning pair}}. $$ {#eq:vec-metric}
3. *Check.* When all three angles are 90°, the cosines are zero and Pythagoras is back.
:::

You have seen this before. With two edges and the third share zero it is the law of cosines, @eq:vec-cosines. The minus sign there became a plus, because here the second step starts at the tip of the first one. The six numbers $a$, $b$, $c$, $\alpha$, $\beta$, $\gamma$ are all that a crystal has to say about its axes.

Most crystals need less than the whole line. Here is what is left of @eq:vec-metric in four kinds of boxes.

| the box | the angles | the square of the distance |
|---|---|---|
| a cube | three times 90° | $a^2(x^2 + y^2 + z^2)$ |
| three unequal edges, upright | three times 90° | $x^2a^2 + y^2b^2 + z^2c^2$ |
| ice: $a = b$, an upright $c$ | 90°, 90°, 120° | $a^2(x^2 + y^2 - xy) + z^2c^2$ |
| nothing is equal | any | all six terms |

For ice the only leaning pair is $\mathbf{a}$ and $\mathbf{b}$, and $2\cos 120° = -1$. So its line is
$$ d^2 = a^2(x^2 + y^2 - xy) + c^2z^2. $$ {#eq:vec-ice}

## The vote {#sec:vec-ice}

::: example ex:vec-ice (The four neighbours of an oxygen in ice)
The edges are $a = \qty{4.506}{Å}$ and $c = \qty{7.346}{Å}$. The atom is at (1/3, 2/3, 0.0618).

1. *The first neighbour,* (2/3, 1/3, −0.0618). The differences are $x = \frac13$, $y = -\frac13$, $z = -0.1236$. Then $x^2 + y^2 - xy = \frac19 + \frac19 + \frac19 = \frac13$, and
$$ d^2 = \frac{\qty{4.506}{}^2}{3} + (\qty{0.1236}{} \times \qty{7.346}{})^2 = \qty{6.768}{} + \qty{0.824}{} = \qty{7.592}{}, \qquad d = \qty{2.755}{Å}. $$
2. *The second neighbour,* (−1/3, 1/3, −0.0618). Now $x = -\frac23$, $y = -\frac13$, and $x^2 + y^2 - xy = \frac49 + \frac19 - \frac29 = \frac13$. The rest is the same, so $d = \qty{2.755}{Å}$ again.
3. *A third one,* (2/3, 4/3, −0.0618), has $x = \frac13$, $y = \frac23$, and $\frac19 + \frac49 - \frac29 = \frac13$. Also 2.755 Å.
4. *The one straight above,* (1/3, 2/3, 0.4382). Only $z = 0.3764$ is left, and $d = 0.3764 \times 7.346 = \qty{2.765}{Å}$.
:::

So the third voters were right. Both distances are equal, and 2.31 and 3.48 are both wrong. The error is not small, and it is not the same for both. @fig:vec-wrong-distance shows why. For the first neighbour the two steps on the floor go more or less the same way, so the real way is longer than Pythagoras thinks. For the second neighbour they go more or less against each other, so the real way is shorter.

::: figure fig:vec-wrong-distance {fig=f1-08-wrong-distance width=1}
The steps to the two neighbours, on the floor of the box. The true way is 2.60 Å in both cases. Pythagoras would give 2.12 Å for the first and 3.36 Å for the second. The small step down, 0.91 Å, still comes on top.
:::

The four neighbours are at 2.755 and 2.765 Å. Do they stand like the four sticks in the ball of clay? The scalar product answers this too, with the leaning pair in it. For two ways with the shares $x$, $y$, $z$ and $x'$, $y'$, $z'$ the same multiplication gives
$$ \mathbf{d}\cdot\mathbf{d}' = a^2\Bigl(xx' + yy' - \tfrac12(xy' + yx')\Bigr) + c^2zz'. $$

For the first two neighbours this is $-\frac{a^2}{6} + 0.824 = -2.560$, in $\text{Å}^2$. Divide by $d^2 = 7.592$. The cosine is −0.3371, and the angle is 109.7°. Between a lower neighbour and the upper one it is 109.2°. Compare with 109.47°. Each oxygen in ice sits in the middle of a tetrahedron that is almost perfect, as in @fig:vec-ice-neighbours. You have got this out of five numbers of a text file, with a pencil.

::: figure fig:vec-ice-neighbours {fig=f1-08-ice-neighbours width=0.85}
One oxygen atom in ice with its four neighbours. All distances are in Å.
:::

::: pitfall pit:vec-bare-numbers (Three numbers are not a place)
Somebody sends you "O at 0.333, 0.667, 0.062" and nothing else. Is this near the corner of the box? You cannot say. In ångströms on square axes the atom is 0.75 Å from the zero. As shares of the edges of ice it is 2.64 Å away. In another crystal the same three numbers are another distance.

A list of coordinates needs its axes: three lengths and three angles. Never copy the numbers without them. @fig:vec-bare-numbers has the same numbers on three sets of axes.
:::

::: figure fig:vec-bare-numbers {fig=f1-08-bare-numbers width=1}
The pair (1/3, 2/3) on three floors. The numbers are the same, and the place is not.
:::

## How much room is in the box? {#sec:vec-volume}

The volume of a box is the area of its floor times its height. When the box leans, as in @fig:vec-cell-volume, two things need care. The floor is a parallelogram, and the height is not the length of the third edge. Both are already in this chapter.

::: derivation der:vec-volume (The volume of a leaning box)
1. *The floor.* The area of the parallelogram of $\mathbf{a}$ and $\mathbf{b}$ is the length of $\mathbf{a}\times\mathbf{b}$, by @eq:vec-cross-length.
2. *The height.* It is measured upright on the floor. The arrow $\mathbf{a}\times\mathbf{b}$ stands upright on the floor, so the height is the shadow of $\mathbf{c}$ on this arrow.
3. *The product.* A length times the shadow of another arrow on it is a scalar product:
$$ V = (\mathbf{a}\times\mathbf{b})\cdot\mathbf{c}. $$ {#eq:vec-volume}
:::

::: lean der:vec-volume
**A computer checked this.** Lean measured the set of all points in the box and checked that its volume is the size of the number in @eq:vec-volume, for any three edges. It also checked @eq:vec-metric for any three edges and any three differences, and the short line for ice, @eq:vec-ice. In that line the angles 90°, 90° and 120° went in as they are. That real ice has them is a result of measurements.
:::

::: figure fig:vec-cell-volume {fig=f1-08-cell-volume width=0.9}
A leaning box. Its volume is the area of the floor times the upright height $h$, and not times the edge $c$.
:::

This number is called the triple product of the three arrows. It is negative when $\mathbf{c}$ points to the other side of the floor than $\mathbf{a}\times\mathbf{b}$. For a volume you leave the sign out. In the next section the sign becomes the main thing.

::: example ex:vec-ice-density (The density of ice from its box)
In ice the edge $c$ is upright, so the height is $c$. The floor has the area $a^2 \sin 120° = 4.506^2 \times 0.8660 = \qty{17.58}{Å^2}$. So
$$ V = \qty{17.584}{} \times \qty{7.346}{} = \qty{129.2}{Å^3} = \qty{1.292e-22}{cm^3}. $$
The file says that there are four water molecules in the box. One mole of them has 18.015 g. Four molecules have the mass
$$ m = 4 \times \frac{\qty{18.015}{g/mol}}{\const[4]{N_A}} = \qty{1.197e-22}{g}. $$
The density is $1.197/1.292 = \qty{0.926}{g/cm^3}$.

*Compare.* A cubic centimetre of ice at 0 °C weighs 0.917 g [@iapws2009, Table 6]. Our crystal was at 243 K, 30 degrees colder, and cold ice takes a little less room. So a part of the difference is real, and all of it is 1 percent. With a square floor you would get $4.506^2 \times 7.346 = \qty{149.2}{Å^3}$ and 0.802 g/cm³. A scale and a ruler can tell you that this is wrong.
:::

Liquid water has 1.00 g/cm³. So the crystal is the lighter one, and the file shows where the room goes. Look down along the edge $c$, as in @fig:vec-ice-rings. The oxygen atoms stand in rings of six, one layer exactly above the other, and the middle of each ring is empty. These are channels through the whole crystal. When ice melts, the rings break and molecules move into the empty places. The whole story is in @sec:the-hydrogen-bond.

::: figure fig:vec-ice-rings {fig=f1-08-ice-rings width=0.85}
Ice from above, along the edge $c$. The leaning floor of one box is marked. Each line is a hydrogen bond between two oxygen atoms. In the middle of each ring there is a channel.
:::

## When the axes stand upright {#sec:vec-salt}

Table salt is easier. Its box is a cube with an edge of 5.6402 Å [@swanson1953]. An ion $\ce{Na+}$ sits in a corner, and an ion $\ce{Cl-}$ in the middle of each edge.

::: example ex:vec-salt (Three distances in salt)
Start at the $\ce{Na+}$ in the corner and look at the three nearest kinds of neighbours, as in @fig:vec-salt-neighbours.

- Along the edge, at (1/2, 0, 0), is a $\ce{Cl-}$. Its distance is $\frac a2 = 2.820$ Å.
- In the middle of a face, at (1/2, 1/2, 0), is another $\ce{Na+}$, at $\frac a2\sqrt2 = 3.988$ Å.
- In the middle of the cube, at (1/2, 1/2, 1/2), is a $\ce{Cl-}$ again, at $\frac a2\sqrt3 = 4.885$ Å.

The squares of the three distances are as 1 to 2 to 3. The nearest neighbour has the other charge, the next one has the same charge, and the third one has the other charge again.
:::

::: figure fig:vec-salt-neighbours {fig=f1-08-salt-neighbours width=0.85}
A small cube of salt, one eighth of the box. From the $\ce{Na+}$ in front there are ways to the three kinds of neighbours. Lengths are in Å.
:::

The square root of 2 and the square root of 3 come from Pythagoras once and Pythagoras twice. In a cube the leaning terms are zero, and you may forget them. In every other crystal, read the three angles first.

::: check chk:axes-that-lean
1. A crystal has $a = b = \qty{5.00}{Å}$ and $\gamma = 90°$. Two atoms have the differences $x = 0.3$, $y = 0.4$, $z = 0$. How far apart are they? And how far when $\gamma = 120°$?
2. For which two leaning steps does the leaning term make the distance longer than Pythagoras says?
3. In ice, how long is the longer diagonal of the floor, from (0, 0) to (1, −1)? And the shorter one, from (0, 0) to (1, 1)?
4. What is the triple product of the three arrows $(1, 0, 0)$, $(0, 1, 0)$ and $(5, 7, 1)$? Which volume does the box have, and why do the 5 and the 7 not matter?
:::

You can now measure in every box. One thing is left on the list of the goals. We have moved arrows, but we have not yet turned a molecule. A turn changes all coordinates at once, and it changes no distance and no angle. How do you write such a thing down?
