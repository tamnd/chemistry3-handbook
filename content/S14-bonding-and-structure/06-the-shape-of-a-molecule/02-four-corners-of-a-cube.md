---
title: Four corners of a cube
---

Methane has four groups around its carbon. On paper the best that four lines can do is a cross, with 90° between neighbours. But a molecule does not live on paper.

## Off the paper {#sec:shp-off-the-paper}

@fig:shp-balloons-two-three-four has the answer to the question at the start of the chapter. Two balloons make a line. Three make a flat triangle. Four do not stay flat. They leave the plane, and the answer is B: one up, and three like the legs of a stool.

::: figure fig:shp-balloons-two-three-four {fig=s14-06-balloons-two-three-four width=1}
Two, three and four balloons of one size, tied together at one point. This is a drawing from computed places, and no photograph.
:::

Why is this better than the cross? In @fig:shp-cross-against-tetrahedron look at one group and ask for its nearest neighbour. In the cross it is 90° away. Above and below the plane there is empty room that nobody uses. If two groups bend up and two bend down, all angles between neighbours grow. They stop at 109.5°, and now all six angles are equal.

::: figure fig:shp-cross-against-tetrahedron {fig=s14-06-cross-against-tetrahedron width=1}
Four groups in a flat cross, and four groups in space. Below each stands the angle to the nearest neighbour. In space it is larger.
:::

::: definition def:shp-tetrahedral (Tetrahedral shape) {lean="none: a name for a shape"}
A molecule has a **tetrahedral shape** when four atoms stand around a fifth one at the corners of a tetrahedron. A *[tetrahedron]{.idx}* is a solid with four corners and four equal triangles as faces. The angle between two bonds is 109.5°.
:::

## The cube on your table {#sec:shp-the-cube}

A tetrahedron is hard to imagine, and a cube is easy. So let the cube help. Look at @fig:shp-cube-with-four-corners. Start at one corner and put a dot there. Go across a face to the opposite corner of that face, and put a dot there too. Do it again, until no new corner comes. You have four dots, and four corners are empty.

::: figure fig:shp-cube-with-four-corners {fig=s14-06-cube-with-four-corners width=1}
Left, a cube with four marked corners. No two of them share an edge. Right, the same cube with lines between the marked corners: a tetrahedron.
:::

Each marked corner is across a face from the other three. So all six distances between the dots are equal. Put a carbon atom in the middle of the cube and an H at each dot, and you have methane.

The same solid can be made from one piece of paper. @fig:shp-net-of-a-tetrahedron shows how: a large triangle, with lines that join the middles of its sides. The three outer triangles fold up, and their tips meet. The lab in @sec:which-angles-do-balloons-choose uses such a tetrahedron as a gauge.

::: figure fig:shp-net-of-a-tetrahedron {fig=s14-06-net-of-a-tetrahedron width=1}
From a flat triangle to a tetrahedron. The dashed lines are the folds. All edges are equally long.
:::

## Where 109.5° comes from {#sec:shp-where-the-angle-comes-from}

Most books give this number without a reason. You can find it with a cube and a calculator.

::: example ex:shp-the-angle (The angle in the middle of a cube)
Take a cube with edges of length 1. The carbon is in the middle, and H stands at the four marked corners. @fig:shp-three-lengths-in-a-cube shows the three lengths that we need.

*From H to H.* The two corners lie across a face. The face is a square with the side 1. So the distance is $\sqrt{1^2 + 1^2} = 1.414$.

*From C to H.* This is half of the long way through the cube, from a corner to the opposite corner. The long way is $\sqrt{1^2 + 1^2 + 1^2} = 1.732$, and half of it is 0.866.

*The triangle.* So C and two H make a triangle with the sides 0.866, 0.866 and 1.414. Call the angle at C $\theta$ (say "theta"), and cut the triangle in half through C. In each half a right angle appears. The side across from half the angle is 0.707, and the longest side is 0.866:
$$ \sin\left(\frac{\theta}{2}\right) = \frac{\qty{0.707}{}}{\qty{0.866}{}} = \qty{0.816}{} . $$
So half the angle is 54.7°, and the whole angle is $\theta = 109.5°$.

*Check without a calculator.* For a right angle at C, the two H would have to be $0.866 \times 1.414 = 1.22$ apart. They are 1.41 apart. That is more, so the angle must be larger than 90°. Good.
:::

::: figure fig:shp-three-lengths-in-a-cube {fig=s14-06-three-lengths-in-a-cube width=1}
Left, the cube with edge 1, with C in the middle and two of the four H. Right, the triangle of C and two H, taken out of the cube.
:::

The size of the cube does not matter. Make it twice as large, and all three lengths double. The angle stays. So each molecule with four equal atoms, and no lone pair, around one atom has this angle: $\ce{CH4}$, $\ce{CCl4}$, $\ce{SiH4}$. The measured angle in these three is 109.5° [@nistgeometry2022].

## How to draw depth {#sec:shp-wedges}

A drawing of a tetrahedron needs a sign for "toward you" and one for "away from you". Chemists use three kinds of lines, and @fig:shp-wedge-and-dashes shows them.

- A plain line lies in the plane of the paper.
- A full *[wedge]{.idx}* comes toward you. Its wide end is near you.
- A row of short dashes goes away from you, behind the paper.

::: figure fig:shp-wedge-and-dashes {fig=s14-06-wedge-and-dashes width=1}
Left, a hand holds a model of methane so that two bonds lie on the page. Right, the same molecule in lines. Follow each bond from the left to the right.
:::

For a tetrahedron, draw two plain lines that make a wide V. Then put the wedge and the dashes side by side in the gap on the other side. A common mistake is to put the wedge between the two plain lines. Look at the model: no bond is there.

@fig:shp-methane-in-three-drawings has the same molecule in three ways. The lines say which atom is in front. Balls and sticks show the angles. The third drawing gives the atoms the size at which they touch other molecules. There you see no sticks and no room between C and H. It is the nearest to the truth about size, and the worst for counting bonds.

::: figure fig:shp-methane-in-three-drawings {fig=s14-06-methane-in-three-drawings width=1}
Methane in three drawings. Each one shows something that the others hide.
:::

::: figure fig:shp-three-views-methane-shape {fig=s14-06-three-views-methane-shape width=1}
Methane in three views. What you see is a flame, and the gas itself has no colour. The particles are tetrahedra that turn freely. The symbols have a wedge and dashes, so that the shape is not lost on paper.
:::

## Only one bottle {#sec:shp-only-one-bottle}

Now we can answer the question of the chapter.

::: example ex:shp-one-bottle (One form of dichloromethane)
Put C in the middle of the cube. Choose any two of the four marked corners for the Cl. H takes the two others. How many different molecules can you make?

On a cross there are two kinds of pairs: neighbours, 90° apart, and opposites, 180° apart. So there would be two molecules.

On a tetrahedron there are six pairs of corners. Each pair is across a face from each other, and each has the same angle at C. No pair is special. So wherever you put the two Cl, you can turn the molecule until it lies on any other of the six. There is one molecule, one substance and one bottle.
:::

::: figure fig:shp-one-bottle {fig=s14-06-one-bottle width=1}
One molecule of dichloromethane, seen from two sides. Flattened on paper, the first view gives the drawing with neighbours, and the second gives the drawing with opposites.
:::

A Dutch chemist, Jacobus van 't Hoff, used this argument in the 1870s. Nobody could see a molecule or measure an angle then. He counted substances, and he took the corners of a tetrahedron as the way out [@vanthoff1891, pages 22 and 23]. A bottle that is not there told him the shape.

::: misconception mis:shp-the-drawing-is-the-shape (The Lewis structure shows the shape)
*"In the drawing the angle is 90°, so it is 90° in the molecule."* The drawing on the left of @fig:shp-misconception-flat-cross is a good Lewis structure. It says that C shares a pair with each H. It says nothing about angles, as a map of the underground railway says nothing about the distances. A study with students at all levels found that students still have trouble with these drawings, and that many do not see what the drawings are for [@cooper2010]. They are for this: to tell what a substance is like. So after each Lewis structure take one more step: count the groups, and let them part (@sec:shp-count-groups).
:::

::: figure fig:shp-misconception-flat-cross {fig=s14-06-misconception-flat-cross width=1}
The same cross, read in two ways. As a list of shared pairs it is right. As a shape it is wrong.
:::

::: check chk:shp-wedges-and-corners
1. A friend draws methane with four wedges. What does this drawing say, and why can it not be right?
2. Mark four corners of a cube as in @fig:shp-cube-with-four-corners. What do you get when you join the four *other* corners?
3. How many forms would $\ce{CH3Cl}$ have on a flat cross? Would this molecule have shown that the cross is wrong?
:::
