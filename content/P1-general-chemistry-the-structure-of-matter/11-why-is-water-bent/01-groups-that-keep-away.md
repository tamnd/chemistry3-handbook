---
title: Groups that keep away
---

Draw a molecule of methane, $\ce{CH4}$. You write a C, and round it four H with four lines. On the paper the lines make a cross, and the angle between two of them is 90°. Now ask somebody who has measured it. The angle in the real molecule is 109.5° [@nistgeometry2022, methane]. @fig:sha-flat-paper-lies shows both.

::: figure fig:sha-flat-paper-lies {fig=p1-11-flat-paper-lies width=0.85}
Methane on paper and in space. The drawing has right angles because the paper is flat. The model has the measured places of the atoms.
:::

Did the drawing lie? Not if you ask it the right question. A Lewis structure tells you who is bound to whom, and with how many electrons. It says nothing about directions. The cross is a habit of people who write on flat paper.

## One bottle too few

You cannot look at methane and see that it is not flat. Chemists knew it long before anybody measured an angle, and they knew it from counting bottles.

Take dichloromethane, $\ce{CH2Cl2}$. If the molecule were a flat cross, its two Cl could stand beside each other or across from each other. These would be two different molecules. They would be two substances, with two boiling points, and you could keep them in two bottles. There is only one. Nobody has ever found a second dichloromethane.

Jacobus van 't Hoff put this kind of argument into a small Dutch pamphlet in September 1874. Two months later J. A. Le Bel printed ideas of the same kind in Paris [@vanthoff1891]. In a later book he takes this same molecule. In a plane it "ought to offer a case of isomerism", he writes, that is, two substances with one formula. He sees only one way out: the four groups "occupy the angles of a regular tetrahedron" with the carbon in the centre [@vanthoff1891, pages 22 and 23].

Look at @fig:sha-not-two-forms and convince yourself. Each flat drawing has its place. But they are two views of *one* molecule. Turn it, and the first becomes the second.

::: figure fig:sha-not-two-forms {fig=p1-11-not-two-forms width=1}
Two flat drawings of dichloromethane, (a) and (c), and one model, (b) and (d). The model has the measured places of the atoms, and you see it from two sides. White balls are H.
:::

::: pitfall pit:sha-flat (The page is flat, the molecule is not)
You will draw thousands of molecules on flat paper, and we do it on each page of this book. Read such a drawing as you read a map of the underground railway. It shows the connections. It does not show the angles.
:::

## Count the groups

Why should four atoms round a carbon choose a tetrahedron? Go back to the balloons. Each balloon takes room, and it pushes the others out of this room. None of them knows what a tetrahedron is. They come to rest where no push can move them any more, and that is where each one is as far from the others as it can be.

Round an atom there are electrons in place of balloons, and electrons push each other away as well. So you need to know which electrons go together. Two pairs of a double bond lie between the same two nuclei. They cannot go off in different directions. Count them as one group.

::: definition def:sha-domain (Electron domain) {lean="none: a rule for counting in a drawing, and not a statement of mathematics"}
An **electron domain** of an atom is all the electrons that the atom holds in one direction. Each of these counts as one domain: a lone pair, a single bond, a double bond, a triple bond. A single electron that stands by itself counts as one too.
:::

In this chapter we also say *group* for short. @fig:sha-what-counts-as-a-group counts the groups in four molecules. Always count round *one* atom, and leave out the lone pairs of its neighbours. The oxygen atoms of carbon dioxide have two lone pairs each. For the shape at the carbon they do not matter.

::: figure fig:sha-what-counts-as-a-group {fig=p1-11-what-counts-as-a-group width=1}
The groups round the atom in the middle of $\ce{CO2}$, $\ce{HCN}$, $\ce{H2CO}$ and $\ce{NH3}$. Each band is one group, with two, four or six electrons.
:::

Now the balloons become a model of a molecule. It is often called VSEPR, for *valence shell electron pair repulsion*. Read its assumptions slowly. Each of them is a little wrong, and in @sec:where-the-model-fails you will see where it shows.

::: model mod:sha-domains (Groups that keep apart) {lean="none: a model of chemistry, tested on forty molecules in this chapter"}
1. The outer electrons round an atom sit in groups, one for each direction.
2. The groups push each other apart. This is the **electron-pair repulsion**.
3. All groups are equally large and equally far from the nucleus. The next sections correct this.
4. The groups come to rest where they are as far apart as possible. The atoms go where the groups that hold them go.
:::

## How far apart is far apart?

"As far apart as possible" sounds vague. You can make it a number. Put the atom at the centre of a ball with the radius 1. Each group is a point on the ball. Two points at the distance $r$ push each other, and we score this push with $1/r$, because the energy of two equal charges goes with one over their distance. Add the scores of all pairs. The best places are those with the lowest sum.

::: example ex:sha-three-points (Three groups: a T or a star?)
Put two points across from each other and the third halfway between them, as in a letter T. One distance is 2, and the other two are $\sqrt2$. The sum is
$$ \frac{1}{2} + \frac{2}{\sqrt{2}} = \qty{1.914}{}. $$
Now spread the three evenly on a circle round the centre, as the star on some cars. Each distance is $\sqrt3$, so
$$ \frac{3}{\sqrt{3}} = \qty{1.732}{}. $$
The star has the lower sum. Its angles are 120°.
:::

With more points you do not have to guess. Put them anywhere and let each one move a little in the direction in which the others push it. Repeat this until nothing moves. @fig:sha-points-on-a-sphere does it with four points.

::: figure fig:sha-points-on-a-sphere {fig=p1-11-points-on-a-sphere width=1 interactive=points-on-a-sphere}
Four points on a ball push each other apart. They start close together. In each step each point moves a little way along the ball, and the sum of $1/r$ over the six pairs falls to 3.674. Then nothing moves any more. The four points are the corners of a tetrahedron. The motion is a calculation, and not a measurement.
:::

The points find the shape of the balloons, and of methane. From any start that is not exactly balanced they come to the same end.

A careful reader asks if $1/r$ is the right score. It is not. Electrons in a molecule are clouds and not points. And there is a second reason to keep apart, which has nothing to do with their charge: Pauli's rule of Chapter 7 keeps electrons with the same spin out of the same place. The true push is hard to calculate. But try it with $1/r^2$, or with $1/r^6$. For two, three, four and six groups the best places are the same each time. It matters that the push gets weaker with the distance. How fast it does so hardly matters. A model that does not depend on what we do not know is a good model to start with.

::: check chk:groups-that-keep-away
1. How many groups does the atom in the middle have in $\ce{SO2}$, $\ce{BF3}$, $\ce{H2O}$ and $\ce{C2H2}$ (count at one carbon)?
2. A classmate counts four groups at the carbon of $\ce{CO2}$, because it has four pairs of electrons. What went wrong?
3. Four points on a circle, at the corners of a square, have four distances $\sqrt2$ and two distances 2. What is their sum of $1/r$? Compare it with the tetrahedron.
4. Suppose that somebody finds two different substances $\ce{CH2Cl2}$, with two boiling points. What would that say about the model?
:::
