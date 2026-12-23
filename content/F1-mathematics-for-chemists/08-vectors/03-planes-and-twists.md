---
title: Planes and twists
---

To build a molecule of hydrogen peroxide you ask for its measurements. The answer is short: O-O is 1.452 Å, each O-H is 0.962 Å, and each angle O-O-H is 100.0° [@herberth2021]. Three friends of yours build a model each. All three measure with care, and @fig:vec-missing-number has their results.

::: figure fig:vec-missing-number {fig=f1-08-missing-number width=1}
Three models of $\ce{H2O2}$ with the same bond lengths and the same bond angles. The arrow has the distance between the two H, in Å.
:::

The list of measurements has a gap, and you can count it. Four atoms have twelve coordinates. Three of these say where the molecule is, and three more say which way it is turned. So the shape itself has $12 - 6 = 6$ numbers. Three lengths and two angles are only five. The sixth is a twist, and this section computes it from the coordinates.

## An arrow for a plane {#sec:vec-upright}

A twist is an angle between two planes. We have a tool for the angle between two arrows, so we want one arrow that stands for a whole plane. An arrow *in* the plane is no use, because there are too many of them. But only one line stands upright on the plane, like a flagpole on a square. Take an arrow along this line.

Two arrows $\mathbf{a}$ and $\mathbf{b}$ that start at the same point, in different directions, span a plane. We look for an arrow $\mathbf{n}$ that is at a right angle to both. You know the test for a right angle: the scalar product is zero.

::: derivation der:vec-cross (An arrow that is upright on two others)
1. *Two conditions.*
$$ a_1 n_1 + a_2 n_2 + a_3 n_3 = 0, \qquad b_1 n_1 + b_2 n_2 + b_3 n_3 = 0. $$
There are two equations for three unknown numbers. So one thing stays free, and this is right: an upright arrow may have any length.
2. *Remove $n_3$.* Multiply the first equation by $b_3$ and the second by $a_3$, and take the difference:
$$ (a_1 b_3 - a_3 b_1)\,n_1 + (a_2 b_3 - a_3 b_2)\,n_2 = 0. $$
3. *Choose.* This line is true when $n_1 = a_2 b_3 - a_3 b_2$ and $n_2 = a_3 b_1 - a_1 b_3$, for then the two parts cancel.
4. *The third component.* Put both into the first condition. What is left is $n_3 = a_1 b_2 - a_2 b_1$.

So this arrow is upright on both:
$$ \mathbf{n} = (a_2 b_3 - a_3 b_2,\;\; a_3 b_1 - a_1 b_3,\;\; a_1 b_2 - a_2 b_1). $$ {#eq:vec-cross}

*How long is it?* Multiply out the squares of the three components, and add the square of the scalar product. Everything with a minus sign cancels, and nine products are left:
$$ |\mathbf{n}|^2 + (\mathbf{a}\cdot\mathbf{b})^2 = (a_1^2 + a_2^2 + a_3^2)(b_1^2 + b_2^2 + b_3^2) = a^2 b^2. $$
With $\mathbf{a}\cdot\mathbf{b} = ab\cos\theta$ this gives $|\mathbf{n}|^2 = a^2 b^2 (1 - \cos^2\theta)$, and so
$$ |\mathbf{n}| = ab\sin\theta. $$ {#eq:vec-cross-length}
:::

::: definition def:vec-cross (Vector product) {lean="none: a definition, with nothing to prove"}
The **vector product** $\mathbf{a}\times\mathbf{b}$ is the arrow of @eq:vec-cross. It stands upright on $\mathbf{a}$ and on $\mathbf{b}$, and its length is $ab\sin\theta$.
:::

It is also called the cross product, because of the sign. The three components look worse than they are. In the first one you see the numbers 2 and 3, in the second 3 and 1, in the third 1 and 2. Each time the product in this order counts plus, and the crossed one counts minus.

You have met $ab\sin\theta$ before, in another place. In @fig:vec-cross-product the two arrows are two sides of a leaning four-sided figure, a parallelogram. Its base is $a$, and its height is $b\sin\theta$. So the length of $\mathbf{a}\times\mathbf{b}$ is an area. The scalar product is largest when the arrows go the same way. The vector product is zero then, because there is no area and no plane.

::: figure fig:vec-cross-product {fig=f1-08-cross-product width=1 interactive=cross-turn}
Two arrows of the lengths 3 and 2 lie on the floor, with the angle $\theta$ between them. The third arrow is $\mathbf{a}\times\mathbf{b}$. Its length is the area of the grey figure.
:::

Upright on the floor there are two directions, up and down. Which one does the formula take? Try it with $\mathbf{a} = (1, 0, 0)$ and $\mathbf{b} = (0, 1, 0)$. The result is $(0, 0, 1)$. Exchange the two arrows, and the result is $(0, 0, -1)$. *The order counts.* This is new, because $\mathbf{b}\cdot\mathbf{a}$ is the same as $\mathbf{a}\cdot\mathbf{b}$.

You need no formula to see the side. Think of the lid of a jar, as in @fig:vec-lid-rule. Turn it from $\mathbf{a}$ to $\mathbf{b}$, by the shorter way. When this opens the jar, the lid comes up, and $\mathbf{a}\times\mathbf{b}$ points up. When this closes the jar, the lid goes down, and $\mathbf{a}\times\mathbf{b}$ points down.

::: figure fig:vec-lid-rule {fig=f1-08-lid-rule width=1}
The rule of the lid. The lid moves along $\mathbf{a}\times\mathbf{b}$ when you turn it from $\mathbf{a}$ to $\mathbf{b}$. On the right the two names are exchanged.
:::

The rule holds for axes like ours: when the first one goes to the right and the second one goes away from you, the third one goes up. Other books call it the rule of the right hand.

## How flat is ammonia? {#sec:vec-ammonia}

In ammonia, $\ce{NH3}$, three hydrogen atoms make a triangle, and the nitrogen is not in their plane. How far is it above the plane? No single bond shows this height. But now you have an arrow for the plane, as @fig:vec-ammonia-height shows.

::: example ex:vec-ammonia (The height of the nitrogen)
The nitrogen is at zero. The three hydrogen atoms are at (−0.9377, −0.3816, 0), (0.4689, −0.3816, 0.8121) and (0.4689, −0.3816, −0.8121), in Å.

1. *Two arrows in the plane.* From the first H to the other two: $\mathbf{a} = (1.4066, 0, 0.8121)$ and $\mathbf{b} = (1.4066, 0, -0.8121)$.
2. *The upright arrow.* The first and the third component of $\mathbf{a}\times\mathbf{b}$ are zero, because $a_2 = b_2 = 0$. The second one is
$$ a_3 b_1 - a_1 b_3 = \qty{0.8121}{} \times \qty{1.4066}{} + \qty{1.4066}{} \times \qty{0.8121}{} = \qty{2.2846}{}. $$
3. *The shadow.* The arrow from the N to the first H is the bond, (−0.9377, −0.3816, 0). Its shadow on the upright direction is
$$ \frac{0 + (-\qty{0.3816}{}) \times \qty{2.2846}{} + 0}{\qty{2.2846}{}} = -\qty{0.3816}{}. $$

So the hydrogen atoms lie 0.382 Å below the nitrogen. You can see this in the list, because the second coordinate of all three H is −0.3816. We chose an easy list as a test. The three steps work in the same way when the molecule is turned, and then no eye can read the height from the numbers.

*The area comes for free.* Half of the parallelogram is the triangle of the three H, $\qty{1.142}{Å^2}$.
:::

::: figure fig:vec-ammonia-height {fig=f1-08-ammonia-height width=1}
Two arrows in the plane of the three H give the upright arrow. The shadow of a bond on it is the height of the N above the plane.
:::

The method is the same for each question of the form "how far is this atom out of that plane?" Is a ring flat? Is a metal atom in the middle of its four neighbours, or above them? Three atoms give the plane, and the fourth one gives the shadow.

## The twist of a chain {#sec:vec-dihedral}

Back to the three models. Hydrogen peroxide is a chain, H-O-O-H. The first three atoms lie in a plane, and so do the last three. The two planes share the bond in the middle, like the two halves of an open book share the back. The twist is the angle of the book, as in @fig:vec-two-planes.

::: figure fig:vec-two-planes {fig=f1-08-two-planes width=0.9}
Hydrogen peroxide with its two planes. Each plane has three of the four atoms. They meet in the O-O bond.
:::

::: definition def:vec-dihedral (Dihedral angle) {lean="none: a definition, with nothing to prove"}
Four atoms A, B, C and D make a chain. The **dihedral angle** of the chain is the angle between the plane of A, B, C and the plane of B, C, D. It is 0° when A and D are on the same side of the middle bond, and 180° when the chain is stretched.

Look along the middle bond, with B in front. The angle is positive when you turn with the clock from A to D, and negative when you turn against it.
:::

This is the turn angle of the drawing that you know from @def:dep-newman. There you read it from a picture. Here it comes from numbers.

::: derivation der:vec-dihedral (The twist from four places)
Take three arrows along the chain: $\mathbf{a}$ from A to B, $\mathbf{b}$ from B to C, and $\mathbf{c}$ from C to D.

1. *Two upright arrows.* $\mathbf{m} = \mathbf{a}\times\mathbf{b}$ stands on the first plane, and $\mathbf{n} = \mathbf{b}\times\mathbf{c}$ stands on the second plane.
2. *Their angle.* Both are at a right angle to the middle bond. Look along this bond, and you see both in full length. When the second plane turns by some angle, its upright arrow turns by the same angle. So the angle between the planes is the angle between the arrows, if the two agree in one case.
3. *Check one case.* Put A, B, C and D in one plane, with A and D on the same side. The way from A to D then bends twice to the same side. So the lid turns in the same direction both times, and $\mathbf{m}$ and $\mathbf{n}$ point the same way. The angle is 0°, as the definition says.

With @eq:vec-dot we get
$$ \cos\varphi = \frac{\mathbf{m}\cdot\mathbf{n}}{m\,n}, \qquad \mathbf{m} = \mathbf{a}\times\mathbf{b}, \quad \mathbf{n} = \mathbf{b}\times\mathbf{c}. $$ {#eq:vec-dihedral}

*The sign.* The cosine cannot tell $+\varphi$ from $-\varphi$. But the number $\mathbf{a}\cdot\mathbf{n}$ can. It is zero when A lies in the plane of the other three. It changes its sign when A passes from one side of this plane to the other. With our order of the arrows, plus means with the clock.
:::

::: lean der:vec-dihedral
**A computer checked this.** Lean checked that the angle between $\mathbf{m}$ and $\mathbf{n}$ is the angle that you see along the middle bond. This is the angle between the arrow from B to A and the arrow from C to D. For the sign it put the middle bond on an axis and turned D by an angle $\varphi$ with the clock. Then $\mathbf{a}\cdot\mathbf{n}$ is a positive number times $\sin\varphi$. For the vector product it checked the length in @eq:vec-cross-length. It also checked that each arrow that is upright on both $\mathbf{a}$ and $\mathbf{b}$ is a multiple of the arrow in @eq:vec-cross. One condition went in as it is: no three atoms that follow each other lie on one line, because then there is no plane.
:::

::: example ex:vec-peroxide (The missing number of hydrogen peroxide)
Here are the four atoms in the order of the chain, all in Å:

- H at (0.8929, 0.5181, 0.7932),
- O at (0.7259, 0, 0),
- O at (−0.7259, 0, 0),
- H at (−0.8929, 0.5181, −0.7932).

1. *Along the chain.* $\mathbf{a} = (-0.1670, -0.5181, -0.7932)$, $\mathbf{b} = (-1.4518, 0, 0)$, $\mathbf{c} = (-0.1670, 0.5181, -0.7932)$.
2. *Upright.* $\mathbf{m} = (0, 1.1516, -0.7522)$ and $\mathbf{n} = (0, -1.1516, -0.7522)$.
3. *The angle.* The scalar product is $-1.3261 + 0.5658 = -0.7604$. Both arrows have the square $1.3261 + 0.5658 = 1.8919$. So
$$ \cos\varphi = \frac{-\qty{0.7604}{}}{\qty{1.8919}{}} = -\qty{0.4019}{}, \qquad \varphi = \qty{113.7}{}°. $$
4. *The sign.* $\mathbf{a}\cdot\mathbf{n} = 0.5966 + 0.5966 = 1.193$. It is positive, so you turn with the clock.

*A second way.* The O-O bond lies on the first axis. Look along this axis, and the first coordinate disappears. What you see of the O-H bonds is (0.5181, 0.7932) and (0.5181, −0.7932). Each makes the angle $\arctan(0.7932/0.5181) = 56.85°$ with the second axis, one above it and one below it. Together this is 113.7°.
:::

@fig:vec-along-the-bond shows the second way. You need no formula there, but you need luck: the bond must lie on an axis. With @eq:vec-dihedral the molecule may lie in any position.

::: figure fig:vec-along-the-bond {fig=f1-08-along-the-bond width=1 interactive=peroxide-3d}
Hydrogen peroxide while your eye moves to the end of the O-O bond. From the side the two O-H bonds seem to be nearly in line. From the end you see the twist of 113.7°.
:::

So the sixth number is 113.7°, and the second of the three models was right. The H atoms are 2.39 Å apart. The other two models are not molecules of another substance. They are hydrogen peroxide in a shape that it does not keep, because its energy is higher there.

## Plus and minus {#sec:vec-twist-sign}

There is one more model with the right numbers. Turn the back H by 113.7° *against* the clock. All lengths, all angles and the distance of the two H are the same as before. Only the sign of the twist is different. @fig:vec-twist-sign has both.

::: figure fig:vec-twist-sign {fig=f1-08-twist-sign width=1}
Hydrogen peroxide with the twist +113.7° and with −113.7°, seen along the O-O bond. Each is the mirror image of the other one.
:::

Can you turn one of them so that it lies on the other? It does not help to look from the other end. From there the first model has the twist +113.7° too. The proof is in the formula: read the chain backwards, and each arrow changes its sign and the order is reversed, so $\mathbf{m}$ and $\mathbf{n}$ exchange their places. The cosine stays, and the sign stays as well. A twist to the right is a twist to the right from both ends, like the thread of a screw. The two forms are related like a left and a right hand, and @sec:turn-and-mirror comes back to them.

::: pitfall pit:vec-twist-order (The order of the four atoms)
You click on the four atoms of hydrogen peroxide in a program, and it says 113.7°. The next day you click on the same four atoms, and it says −113.7°. Did somebody exchange the molecule for its mirror image?

No, you exchanged the two O. The dihedral angle belongs to a chain in its order, A-B-C-D, and each atom must be bonded to the next one. The chain backwards, D-C-B-A, has the same angle. Every other order asks a different question, and the program answers that question.
:::

A chain of ten atoms has nine bonds, eight angles and seven twists. Together these are $24 = 3 \times 10 - 6$ numbers, as many as the shape needs. When a protein folds, the lengths and the angles change little. Almost all of the change is in the twists. So the shape of a chain with thousands of atoms can be written as a list of dihedral angles.

::: check chk:planes-and-twists
1. Compute $(1, 2, 0)\times(3, 1, 0)$. Which area is this?
2. What is $\mathbf{a}\times\mathbf{a}$? Give the answer from the formula and from the area.
3. Two arrows in the plane of a benzene ring go from the centre to two neighbouring carbon atoms. Both are 1.397 Å long, and the angle is 60°. How long is their vector product? How large is the area of the whole ring?
4. Which dihedral angle has the chain $(0, 1, 0)$, $(0, 0, 0)$, $(1, 0, 0)$, $(1, 0, 1)$? Draw it first, then compute.
:::

Each number in this section stood on three axes at right angles. For a molecule you may choose them so. A crystal brings its own axes, and they do what they like. Take out your vote about the ice.
