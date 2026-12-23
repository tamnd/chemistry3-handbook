---
title: Two to six
---

How many groups can an atom have? One group gives no angle. Two to six cover almost every molecule that you will meet in the first years. So you need five arrangements, and @fig:sha-five-arrangements has them all. Do not learn them by heart yet. Look at each one and ask: could any group move away from the others without coming closer to another?

::: figure fig:sha-five-arrangements {fig=p1-11-five-arrangements width=1}
The best places for two to six equal groups. Above, each group is a cloud with two electrons. Below, each group holds an atom X.
:::

| Groups | Name of the arrangement | Angles | A molecule, measured |
| --- | --- | --- | --- |
| 2 | linear | 180° | $\ce{BeCl2}$ in the gas: 180° |
| 3 | trigonal planar | 120° | $\ce{BF3}$: 120° |
| 4 | tetrahedral | 109.5° | $\ce{CH4}$: 109.5° |
| 5 | trigonal bipyramidal | 120° and 90° | $\ce{PF5}$: 120° and 90° |
| 6 | octahedral | 90° | $\ce{SF6}$: 90° |

The measured angles are from one collection [@nistgeometry2022]. They agree with the model to the last digit. Do not be too impressed: in each of these molecules all the groups are alike, so there is nothing to disturb the balance. The hard cases come in the next section.

Two of the names need a word. *Trigonal planar* means a flat triangle. A *trigonal bipyramid* is two pyramids with three sides each, set base to base, and an *octahedron* is a body with eight faces. The name counts the faces. The number of groups is the number of corners, six.

## The angle in the tetrahedron

Four of the five angles come from cutting a full turn into two, three or four equal parts. The tetrahedron is different. Where does 109.5° come from? A cube shows it, as in @fig:sha-tetrahedron-in-a-cube.

::: figure fig:sha-tetrahedron-in-a-cube {fig=p1-11-tetrahedron-in-a-cube width=0.9}
Methane fits into a cube. The carbon is in the middle, and an H sits at every second corner. The triangle on the right has the same letters as the text.
:::

::: derivation der:sha-tetrahedron (The angle in a tetrahedron)
Each face of the cube has two H, at the two ends of a diagonal. So all pairs of H are equally far apart, and this is the tetrahedron. Call the edge of the cube $2a$.

1. *Up.* From the C in the middle to the centre of the top face is half an edge, $a$.
2. *Across.* From there to an H is half the diagonal of the face. The diagonal is $\sqrt{(2a)^2 + (2a)^2} = 2\sqrt2\,a$, so its half is $\sqrt2\,a$.
3. *The bond.* The line from C to H is the long side of a right triangle, $\sqrt{a^2 + 2a^2} = \sqrt3\,a$.
4. *Half of the angle.* The line up cuts the angle $\theta$ between the two bonds in half, so
$$ \cos\frac{\theta}{2} = \frac{a}{\sqrt3\,a} = \frac{1}{\sqrt3}. $$
5. *The whole angle.* With $\cos\theta = 2\cos^2\frac{\theta}{2} - 1$ you get
$$ \cos\theta = -\frac13, \qquad \theta = \qty{109.47}{}°. $$ {#eq:sha-tetrahedron}
:::

There is a second way, and it needs no cube. Four arrows of the length 1 point from the centre to the corners. They pull equally in all directions, so their sum is zero. Take the parts of all four along the first arrow. The first gives 1, and each of the other three gives $\cos\theta$. So $1 + 3\cos\theta = 0$, and here is $-\frac13$ again.

::: lean der:sha-tetrahedron
**A computer checked this.** Lean checked a little more than the text shows. Four bonds go out from one atom, and each two of them make the same angle, which is not zero. Then $\cos\theta = -\frac13$. The bonds may have different lengths, and the arrows need not add up to zero: in space, equal angles are enough. Lean did not check why four groups should make equal angles. That is the model, and the molecules test it.
:::

Chemists draw this one shape in several ways, and each way answers another question. @fig:sha-tetrahedron-four-ways has four of them. In (b) a plain line lies in the plane of the page. A solid wedge comes toward you, and a hashed wedge goes away behind the page. You will use this drawing in all of organic chemistry.

::: figure fig:sha-tetrahedron-four-ways {fig=p1-11-tetrahedron-four-ways width=1}
One molecule of methane in four drawings. The large balls in (d) show about how much room the atoms take when two molecules touch.
:::

## Five is special

Look at five groups once more. In the other four arrangements all places are equal: turn the figure, and each place can become any other. With five this is not so. Three places lie on a flat triangle and have two neighbours at 120° and two at 90°. The two other places, above and below, have three neighbours at 90°. That is a tighter spot.

Does a molecule feel the difference? @fig:sha-two-kinds-of-places shows two answers. In phosphorus pentafluoride, $\ce{PF5}$, all five neighbours are fluorine. Still the bonds are not equal. The three on the triangle are 153.4 pm long, and the two others 157.7 pm [@nistgeometry2022, phosphorus pentafluoride]. In the tight places the fluorine atoms sit a little farther out. The difference is small, but it goes the way that the model says.

::: figure fig:sha-two-kinds-of-places {fig=p1-11-two-kinds-of-places width=0.9}
Five groups. (a) Phosphorus pentafluoride has two kinds of places. (b) Another way to place five: one on top and four on a square. It is almost as good.
:::

::: example ex:sha-five (Two shapes for five, and almost no difference)
Score the double pyramid, panel (a) of the figure. The top and the bottom are 2 apart. Each of these two has three neighbours at the distance $\sqrt2$, which makes six pairs. The three on the triangle are $\sqrt3$ apart. So
$$ \frac{1}{2} + \frac{6}{\sqrt{2}} + \frac{3}{\sqrt{3}} = \qty{6.475}{}. $$
A computer finds the best pyramid on a square, with the four lower points 14° below the middle. Its sum is 6.484, only 0.009 more.
:::

The two shapes differ by about one part in 700. So five groups have no firm choice. It takes little to push a molecule from one shape to the other and back, and in doing so the groups trade their places. Shapes with five groups are easy to upset. Remember this when a lone pair joins them.

With six groups the order returns. Each of the six has four neighbours at 90° and one across, and all six places are equal.

::: simulation sim:sha-electron-pairs (Points that push each other) {sim=electron-pairs}
The program throws points on a sphere at random places and lets them push each other until they rest. It uses the score of @ex:sha-five. For five points it finds the double pyramid, with the sum 6.475.

- Change the number of points from 2 to 6 and read the angles. Then try 8. Do the points sit at the corners of a cube?
- Let the first of four points push 1.5 times as hard as the others. What happens to the angles between the other three?
- Do the same with five points. Does the strong point choose the triangle, or a place above or below it?
:::

## One atom at a time

Most molecules do not have one centre. That is no problem. Take one atom after the other, and count its groups. @fig:sha-one-centre-at-a-time does it for ethanol, the alcohol in wine.

::: figure fig:sha-one-centre-at-a-time {fig=p1-11-one-centre-at-a-time width=0.9}
Ethanol, $\ce{C2H5OH}$. Each of the two C has four bonds, and the O has two bonds and two lone pairs. So there are four groups at each of them, and the chain has a bend at the second C and at the O.
:::

Each of the three centres has four groups, so each angle should be near 109.5°. The collection gives 107.8° for the angle between the two C and the O, and 105.4° at the O [@nistgeometry2022, ethanol]. Both are a little too small, and the angle at the O is the smaller one. Keep this in mind for the next section. In ethene, $\ce{C2H4}$, each C has three groups: two single bonds and one double bond. The six atoms lie in a plane, and the angles are near 120°.

A protein has thousands of such centres. The rule for each one is the same. What the model does *not* tell you is how one centre is turned against the next. That is a question for organic chemistry.

::: check chk:two-to-six
1. Name the arrangement of the groups in $\ce{SiCl4}$, $\ce{CS2}$ and $\ce{SO3}$.
2. How many pairs of neighbours at 90° does an octahedron have? How many pairs lie across from each other? Do the two numbers add up to all pairs of six points?
3. Use the arrows for three groups: $1 + 2\cos\theta = 0$. Which angle do you get?
4. In ethanoic acid, $\ce{CH3COOH}$, one carbon has four groups and the other has three. What angles do you expect at each?
:::
