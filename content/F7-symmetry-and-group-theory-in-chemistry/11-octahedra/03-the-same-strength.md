---
title: The same strength
---

Two d orbitals meet the ligands. One has four lobes and touches four balls. The other one has two long lobes, touches two balls with them, and meets the four others with its thin ring. The table says that both feel the ligands equally. Now check it.

## How much does one ball feel? {#sec:oct-one-ball}

Take one ball and one d cloud. All that you may change is the direction in which the ball stands. When the ball stands on a long lobe of $z^2$, the overlap is as large as it can be. Call it $S$. Now move the ball to another place at the same distance. What is the overlap there?

::: derivation der:oct-look-along (Look along the line to the ball) {lean="none: it uses the same row or nothing, and the five d functions of another axis"}
**Choose the axis of the ball.** Let the ball stand in the direction $\mathbf n$. Draw five new d orbitals that have $\mathbf n$ as their long axis, in place of $z$. One of them has its long lobes along $\mathbf n$. Call it $d_{\mathbf n}$.

**The old one is a mixture of the new ones.** A turned d orbital is a mixture of the five, and so is ours. So $f = c\,d_{\mathbf n} + {}$ four others.

**Four of them give nothing.** The four others are the leaves of the new axis. Each of them changes its sign under some turn about $\mathbf n$, and the ball does not change. So their overlap with the ball is zero (@prop:cmb-same-row). Only $c\,d_{\mathbf n}$ counts, and the overlap is $c\,S$.

**How large is $c$?** Look at the values of all these functions in the direction $\mathbf n$. The four others have a node there and give 0. If we measure $d_{\mathbf n}$ so that it has the value 1 at the end of its long lobe, then $f$ has the value $c$ there. So $c = f(\mathbf n)$.
$$ \text{overlap with a ball in the direction } \mathbf n = f(\mathbf n)\,S $$ {#eq:oct-overlap}
:::

*This is proved for each ligand cloud that is round about its bond.* So you need only the values of the five functions in the directions of the balls. On a ball of radius 1, with $x^2 + y^2 + z^2 = 1$, they are:

| Orbital | value in the direction $(x, y, z)$ | on $z$ | on $x$ | on $y$ |
| ---- | -------------------- | ---- | ---- | ---- |
| $z^2$ | $\tfrac12(2z^2 - x^2 - y^2)$ | 1 | −½ | −½ |
| $x^2-y^2$ | $\tfrac{\sqrt3}{2}(x^2 - y^2)$ | 0 | $\tfrac{\sqrt3}{2}$ | $-\tfrac{\sqrt3}{2}$ |
| $xy$ | $\sqrt3\,xy$ | 0 | 0 | 0 |
| $xz$ | $\sqrt3\,xz$ | 0 | 0 | 0 |
| $yz$ | $\sqrt3\,yz$ | 0 | 0 | 0 |

The factors $\tfrac{\sqrt3}2$ and $\sqrt3$ make all five clouds equally large: each holds one electron in the whole space. The ring of $z^2$ is half as high as its lobes and has the other sign.

## Three and three {#sec:oct-three-three}

A d orbital meets six balls at once. How do you add six overlaps? Not one by one, because the ligands do not act singly. They act as a combination.

::: definition def:oct-strength (Strength) {lean="none: a definition"}
The *strength* of an orbital $f$ of the middle atom is the sum of the squares of its values in the directions of all ligands:
$$ s = f(\mathbf n_1)^2 + f(\mathbf n_2)^2 + \dots $$
The unit is one ligand at the end of a long lobe of $z^2$.
:::

::: derivation der:oct-equal-strength (Why the squares count) {lean="none: the longest sum for an arrow of length 1, done on the page"}
**The combination that fits best.** Mix the ligand clouds with the numbers $c_1, c_2, \dots$, whose squares add up to 1. The overlap of $f$ with this mixture is $S\,(c_1 f(\mathbf n_1) + c_2 f(\mathbf n_2) + \dots)$. The bracket is the product of two arrows. It is largest if the two arrows have one direction. Then it is the length of the second arrow, and this is $\sqrt s$. So the best overlap is $S\sqrt s$. The mixture that gives it has the numbers $f(\mathbf n_1), f(\mathbf n_2), \dots$, up to a factor. This is the pattern of @der:oct-six-combinations.

**The push.** Let the levels of the ligands lie far below the level of the metal, and let the coupling $\beta$ grow as the overlap does. Then the upper level goes up by $\beta^2$ divided by the distance of the two levels, as in the last question of *Are you ready?* So the push goes with the square of the overlap, and that is $s\,S^2$. *Twice the strength is twice the push.* We call the push of one ligand at the end of a long lobe $e_\sigma$. An orbital with the strength $s$ is pushed by $s\,e_\sigma$.
:::

The first part is exact, as long as the ligands do not overlap with each other. The second part is a model. It holds if the push is small beside the distance of the levels.

::: example ex:oct-three-and-three (Three and three)
*The orbital $z^2$.* Two ligands on $z$ have the value 1. Four ligands on $x$ and $y$ have −½.
$$ s = 1^2 + 1^2 + 4\cdot\left(\tfrac12\right)^2 = 1 + 1 + 1 = 3 $$

*The orbital $x^2-y^2$.* Two ligands on $z$ have 0, and four have $\pm\tfrac{\sqrt3}{2}$.
$$ s = 4\cdot\tfrac34 = 3 $$

*The three others* have 0 at each of the six places: $s = 0$.

Three and three. The two feel the ligands equally, to the last digit. In the prediction $z^2$ and $x^2 - y^2$ share the first place, and $xy$ is last.
:::

::: figure fig:oct-one-strength {fig=f7-11-two-shapes-one-strength width=1 interactive=two-shapes-one-strength}
The share of each ligand. For $z^2$ two shares are large and four are small. For $x^2-y^2$ four are equal and two are nothing. Both add up to 3.
:::

::: figure fig:oct-squares {fig=f7-11-strength-as-squares width=0.85}
The squares, place by place. Each column adds up to 1 as well.
:::

Look at the columns of @fig:oct-squares. In each of them the numbers add up to 1. This is no accident, and it makes the whole sum shorter.

::: derivation der:oct-one-each (Each ligand gives away exactly one) {lean="none: a turn does not change the length of an arrow"}
Put one ligand on the $z$ axis. The five d orbitals have the values 1, 0, 0, 0, 0 there, and the squares add up to 1.

Now put the ligand somewhere else. This is the same as to leave it and to turn the five orbitals. A turn mixes them by a matrix that keeps lengths. So the five values are the parts of an arrow that is still 1 long, and their squares still add up to 1.
:::

So six ligands have 6 to give away. The set $\mathrm t_{2g}$ takes nothing. Two orbitals are left, and they are a pair, so they must get the same. This makes 3 for each, and nobody had to look at a lobe.

## Why the table was so sure {#sec:oct-why-sure}

The pair has no preferred member. We chose $z^2$ and $x^2 - y^2$ because they are easy to write. Take a mixture of the two, $\cos\varphi$ of the one and $\sin\varphi$ of the other. At $\varphi = 30°$ you get a leaf in the plane of $y$ and $z$. At 120° you get the shape with the ring again, but its long lobes lie along $x$. All these clouds have the strength 3.

::: figure fig:oct-any-mixture {fig=f7-11-strength-of-any-mixture width=1 interactive=strength-of-any-mixture}
The strength of a mixture of $z^2$ and $x^2-y^2$ for each angle of mixing. The shares of the three pairs of ligands go up and down. Their sum stays at 3.
:::

*Why must this line be flat?* The strength of the mixture contains only $\cos^2\varphi$, $\sin^2\varphi$ and $\cos\varphi\sin\varphi$. Such a sum is a number plus one wave that comes back after 180°. But a turn of the octahedron by 120° about a corner of the cube carries each mixture to the one that stands 120° further. The ligands do not notice this turn, so the curve must come back after 120° too. A wave that comes back after 180° cannot do this, unless its height is zero. This is what the letter $\mathrm E$ in the table knows.

::: misconception mis:oct-looks-different (It looks different, so it has another energy)
**The idea:** "The orbital $z^2$ touches only two ligands with its lobes, and $x^2-y^2$ touches four. So $z^2$ is pushed less and lies lower."

**What is true:** Each of the two lobes of $z^2$ is longer, and a square makes long things count more. The ring brings the rest. The sum is 3 for both (@sec:oct-three-three).

This idea is a sensible one, because a picture shows the lobes and not their squares. We know of no study on it.
:::

::: figure fig:oct-error-lobe {fig=f7-11-error-lobe-means-high width=0.95}
The slip and the repair. If you count lobes that touch, you find two against four. If you add the squares, you find three against three.
:::

::: pitfall
"The pair lies above the set of three, so it has more energy in each surrounding." The two and the three hold in each octahedron. The order holds if the pair is the one that meets the ligands. In a cube of eight ligands it is the other way round (@exr:oct-cube-of-eight).
:::

::: figure fig:oct-check-xy {fig=f7-11-check-strength-of-xy width=0.85}
For the check: the orbital $xy$ with four ligands on the axes, and with four ligands on the lines between the axes.
:::

::: check chk:oct-strength
1. Compute the strength of $xy$ for the two cases of @fig:oct-check-xy. In the second one the ligands stand in the directions $(\pm\tfrac{1}{\sqrt2}, \pm\tfrac{1}{\sqrt2}, 0)$.
2. One ligand stands in the direction (1, 1, 1). Its values for $xy$, $xz$ and $yz$ are all $\tfrac{1}{\sqrt3}$. What are the two other values? Use @der:oct-one-each, and then check with the formulas.
3. Two of the six ligands go away, the ones on $z$. Which strength has $z^2$ now?
4. Why must you not add the values themselves, 1 + 1 − ½ − ½ − ½ − ½?
:::
