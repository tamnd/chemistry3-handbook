---
title: Arrows and components
---

A computer that works with a molecule of water has no picture of it. It has a list of numbers, like this one. It follows from the measured length of the bonds and the measured angle between them [@cccbdb2022].

| Atom | $x$ (Å) | $y$ (Å) | $z$ (Å) |
| --- | --- | --- | --- |
| O | 0 | 0.1173 | 0 |
| H, the first | −0.7572 | −0.4692 | 0 |
| H, the second | 0.7572 | −0.4692 | 0 |

Each line is a place: so far to the right, so far up, so far toward you. @fig:vec-coordinates shows the three places on squared paper. All the numbers for $z$ are zero, because three atoms always lie in one plane, and here it is the plane of the page.

::: figure fig:vec-coordinates {fig=f1-08-coordinates width=0.8}
Water on squared paper. One square is 0.2 Å wide. The zero of the list is a point between the atoms, and there is no atom at this place.
:::

Where is the zero? Somebody had to choose it. In this list it is the centre of the positive charge of the three nuclei. Another program puts the zero into the oxygen atom, and then every line of the list looks different. The molecule is still the same. So which numbers in the list belong to the molecule, and which only to the person who made it?

## From places to arrows {#sec:vec-from-places}

Move the whole molecule 1.0 Å to the right and 0.5 Å up. All places change. But the way from the oxygen to the first hydrogen stays the same: 0.7572 Å to the left and 0.5865 Å down. @fig:vec-same-arrow shows it.

::: figure fig:vec-same-arrow {fig=f1-08-same-arrow width=1}
The same molecule at two places. The places of the atoms are different. The arrow from O to the first H has the same two numbers.
:::

::: definition def:vec-arrow (Arrow) {lean="none: a definition, with nothing to prove"}
An [arrow]{.idx}, or [vector]{.idx}, says how far and in which direction. The arrow from the point $P$ to the point $Q$ has three numbers, its [components]{.idx}. They are the coordinates of the tip minus the coordinates of the tail:
$$ \mathbf{r} = (x_Q - x_P,\; y_Q - y_P,\; z_Q - z_P). $$ {#eq:vec-difference}
Two arrows are equal when their three components are equal. It does not matter where they are drawn.
:::

In print an arrow is a bold letter, $\mathbf{r}$. By hand you draw a small arrow above the letter. The components have a unit, and here it is Å.

For the bond from O to the first H, tip minus tail is
$$ (-\qty{0.7572}{} - 0\text{,}\; -\qty{0.4692}{} - \qty{0.1173}{}\text{,}\; 0 - 0) = (-\qty{0.7572}{}\text{,}\; -\qty{0.5865}{}\text{,}\; 0). $$
The minus signs carry the direction: to the left, and down. If you go back from H to O, all three signs change.

## Tip to tail {#sec:vec-tip-to-tail}

Walk from O to the first H, and from there to the second H. Where are you? At the second H, and you could have gone there directly. This is all that adding means. Put the tail of the second arrow at the tip of the first one. The sum goes from the start to the end, as in @fig:vec-tip-to-tail.

::: figure fig:vec-tip-to-tail {fig=f1-08-tip-to-tail width=1}
Left: from O to one H, and from there to the other H, is as good as the direct way. Right: the steps to the right add for themselves, and so do the steps up.
:::

::: derivation der:vec-add (Components add one by one) {lean="none: one subtraction for each component, and a proof would only repeat it"}
The first arrow goes from $P$ to $Q$, and the second from $Q$ to $R$. Look only at the first component.

1. The first arrow has $x_Q - x_P$.
2. The second arrow has $x_R - x_Q$.
3. The sum of the two is $x_R - x_P$, because $x_Q$ cancels.

This is the first component of the direct arrow from $P$ to $R$. The same works for $y$ and for $z$. So for two arrows $\mathbf{a}$ and $\mathbf{b}$ with the components $a_1, a_2, a_3$ and $b_1, b_2, b_3$
$$ \mathbf{a} + \mathbf{b} = (a_1 + b_1,\; a_2 + b_2,\; a_3 + b_3). $$ {#eq:vec-add}
:::

Test it with water. From O to the first H is (−0.7572, −0.5865, 0), and from there to the second H is (1.5144, 0, 0). The sum is (0.7572, −0.5865, 0). This is the arrow from O to the second H, as you can check in the list.

Now the lengths. Each O-H bond is 0.958 Å long. From one H over the O to the other H you go 1.916 Å. The direct way is only 1.514 Å. So the arrows add, and their lengths do *not*. The length of a sum can have any value between the sum of the two lengths and their difference. It depends on the angle.

An arrow can also be multiplied by a number. The arrow $2\mathbf{a}$ points the same way and is twice as long, and each of its components is twice as large. The arrow $-\mathbf{a}$ has the same length and points the other way. So you subtract an arrow by adding its opposite.

## When you know the length and the angle {#sec:vec-components}

Tables of molecules do not give components. They give lengths and angles. How do you get from there to the list?

Let an arrow have the length $r$, and let it make the angle $\alpha$ with the $x$ axis. Let light fall on it from above, and it throws a shadow on the $x$ axis. Light from the side makes a shadow on the $y$ axis. The arrow and its two shadows make a triangle with a right angle, as in @fig:vec-components. So the components are

$$ x = r\cos\alpha, \qquad y = r\sin\alpha. $$ {#eq:vec-components}

::: figure fig:vec-components {fig=f1-08-components width=0.8}
The bond from O to the second H, drawn from the zero of the axes. Its shadow on the $x$ axis is 0.757 Å long, and its shadow on the $y$ axis is 0.587 Å long and points down.
:::

::: example ex:vec-list (How the list of water was made)
Water has a bond length of 0.9578 Å and an angle of 104.48°. Let the line that cuts the angle in half point straight down. Then each bond is $104.48°/2 = 52.24°$ away from this line, and so it is $90° - 52.24° = 37.76°$ below the horizontal.

For the second H the angle is $\alpha = -37.76°$, because it is measured downward:
$$ x = \qty{0.9578}{} \times \cos(-\qty{37.76}{}°) = \qty{0.757}{}, \qquad y = \qty{0.9578}{} \times \sin(-\qty{37.76}{}°) = -\qty{0.587}{}, $$
both in Å. The first H has the same $y$ and the opposite $x$. Then move everything up by 0.117 Å, and you have the list.
:::

## A dipole without an angle {#sec:vec-dipole}

In @sec:arrows-that-add you added the dipoles of two bonds. There you needed the cosine of half the angle. With a list you do not need any angle.

Say that each O-H bond of water has a small dipole along the bond, from the negative O to the positive H. The two bonds are alike, so each dipole is the arrow of the bond times the same number. Its unit is debye per angstrom.

::: example ex:vec-dipole (Water again, from the list)
Add the two bonds, component by component:
$$ (-\qty{0.7572}{}\text{,}\; -\qty{0.5865}{}\text{,}\; 0) + (\qty{0.7572}{}\text{,}\; -\qty{0.5865}{}\text{,}\; 0) = (0\text{,}\; -\qty{1.173}{}\text{,}\; 0). $$
The parts to the left and to the right cancel. What is left points straight down and is 1.173 Å long. The measured dipole moment of water is 1.85 D [@nelson1967], so the number is $1.85/1.173 = 1.577$, in debye per angstrom. One bond is 0.9578 Å long, and its dipole is $1.577 \times 0.9578 = 1.51$ in debye. This is the value of P1, found in another way.
:::

And carbon dioxide? Its carbon is at (0, 0, 0), and its oxygen atoms are at (−1.162, 0, 0) and (1.162, 0, 0), in Å [@nistgeometry2022]. The dipoles point from each O to the C. The components of the two bonds add up to $(1.162 - 1.162,\; 0,\; 0)$. This is zero, and zero times any number is zero. @fig:vec-dipoles has both molecules. So you do not have to know how polar a C=O bond is. The list tells you that nothing is left.

::: figure fig:vec-dipoles {fig=f1-08-dipoles-co2-water width=0.95}
The dipole of each bond, and the sum. The two arrows of carbon dioxide lead back to the start. Those of water lead 1.85 D downward.
:::

The next example has three substances with the same formula, $\ce{C6H4Cl2}$. Each is a flat ring of six carbon atoms with two Cl on it. The two Cl can sit on neighbouring carbons, or with one carbon between them, or across the ring. The bonds from the ring to the Cl then make angles of 60°, 120° or 180°, as in @fig:vec-dichlorobenzenes.

Before you read on, guess. Which of the three has the largest dipole moment, and which has none?

::: example ex:vec-dichlorobenzene (Three rings)
A ring with only one Cl has a dipole moment of 1.69 D [@nelson1967]. Take this as the length of the arrow for each Cl. Let the first arrow point along the $x$ axis, (1.69, 0). The second one follows from @eq:vec-components.

| Angle | Second arrow (D) | Sum (D) | Its length (D) | Measured (D) |
| --- | --- | --- | --- | --- |
| 60° | (0.845, 1.464) | (2.535, 1.464) | 2.93 | 2.50 |
| 120° | (−0.845, 1.464) | (0.845, 1.464) | 1.69 | 1.72 |
| 180° | (−1.69, 0) | (0, 0) | 0 | 0 |

The measured values are from the same source.
:::

::: figure fig:vec-dichlorobenzenes {fig=f1-08-dichlorobenzenes width=1}
The same two arrows at three angles. The sum gets shorter when the angle gets wider.
:::

The order is right, and the zero is right. The first value is too large by 0.43 D. There the two Cl sit side by side, and each of them has less effect than it has as the only one on a ring. P1 found the same with several Cl on one carbon. Still, somebody with three bottles without labels can measure the three dipole moments and say which bottle is which.

## The third number {#sec:vec-third-number}

So far we have stayed on the page. Most molecules do not. The third component goes toward you when it is positive and away from you when it is negative. Everything on the last pages stays as it is, with one more number in each line. Paper has two directions, and a list has as many as you need. For this reason the computer keeps the list.

@fig:vec-water-three-views puts the views side by side: the drop, the molecule and its two arrows, as numbers.

::: figure fig:vec-water-three-views {fig=f1-08-water-three-views width=1}
Water in three views. You see the drop. The molecule has a shape. The list has the shape in two lines, one for each bond.
:::

::: check chk:arrows
1. Write the arrow from the second H of water to the O. Which component is zero, and why?
2. In another list of the same molecule the O is at (0, 0, 0). Where are the two H?
3. An arrow is 3 Å long, and another one is 4 Å long. What is the smallest length that their sum can have, and what is the largest? At which angle does the sum have the length 5 Å?
4. A flat molecule has a boron atom in the middle and three fluorine atoms at equal distances, with angles of 120°. The bonds point along (1, 0), (−0.5, 0.866) and (−0.5, −0.866). What is the sum of the three bond dipoles?
:::

You could add up a dipole without measuring any angle. But a chemist needs the angles too, and the list must contain them. How do you get them out?
