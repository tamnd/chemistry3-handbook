---
title: Carbon in Space
---

## The square has too many {#sec:smo-flat}

Now you have the tool, and the smallest case is waiting. Methane, $\ce{CH4}$: one carbon atom with four neighbours. What does it look like?

All drawings on paper put the four neighbours up, down, left and right. It never says that this is meant. But let us take the drawing at its word for once, and count. This is how van 't Hoff begins [@richardson1901, page 37]. *Suppose* the four neighbours sit at the corners of a square, and carbon sits in the middle.

::: figure fig:smo-square {fig=f6-08-square-has-two width=1}
Flat methane with two hydrogens and two chlorines. The chlorines stand side by side or face to face. No turn makes one out of the other.
:::

With one chlorine there is one kind. With two there are two, as @fig:smo-square shows. So there should be two substances $\ce{CH2Cl2}$, with two boiling points and two labels. Only one is known. It is the same with each other pair: "clearly greater than the numbers actually known thus far", says the paper about the numbers of the flat drawing [@richardson1901, page 38].

You see the empty place on the shelf from the first picture of this chapter. And you know by now what it is worth. It is a bottle that nobody has found.

## Four corners, all alike {#sec:smo-corners}

Where else can four equal places be? Not on a line, and not on a sheet of paper.

> The theory is brought into accord with the facts if we consider the affinities of the carbon atom directed toward the corners of a tetrahedron of which the carbon atom itself occupies the center.
>
> [@richardson1901, page 38]

A tetrahedron is a pyramid with three sides and a floor, and all four faces are equal triangles. Put two chlorines on it. Wherever you put them, they sit at the two ends of an edge. The tetrahedron has six edges, and all six are alike. So there is only one kind (@fig:smo-tetrahedron).

::: figure fig:smo-tetrahedron {fig=f6-08-tetrahedron-has-one width=1}
Methane in space with the same four neighbours. The left and the right drawing look different on paper. A turn brings the one to the other.
:::

Please note how strict this is. Press the tetrahedron a little flatter, and some corners come nearer to each other than others. Then two chlorines could sit near or far, and there would be two bottles again. The count wants *all* pairs of corners equal. Of all ways to place four neighbours around a middle, only the regular tetrahedron does this.

::: example ex:smo-square-or-tetrahedron (Two shapes, two questions)
*The question.* Count the forms of $\ce{CR2R'2}$ and of a carbon atom with four different groups, once on a square and once on a tetrahedron. Here R and R' are any two groups.

*How we do it.* On the square, two equal groups are neighbours or not. This makes 2 forms. On the tetrahedron it makes 1.

Four different groups A, B, C, D on the square: ask who sits opposite A. It can be B, C or D. The other two sit left and right, and turning the paper over changes these two. So there are 3 forms. On the tetrahedron put A at the top. Below are B, C and D, and seen from A they go round with the clock or against it. No turn changes this. So there are 2 forms.

*What it means.* The flat carbon gives 2 and 3, and the carbon in space 1 and 2.

*Check.* These are the numbers of the paper of 1874, pages 37 and 38. We counted them again with a computer that tries all 24 ways to give four groups to four places.
:::

## Two forms, and no third {#sec:smo-swap}

With four different groups the tetrahedron has two forms. How do they differ? Turn to @fig:smo-swap and change two corners with each other.

:::: figure fig:smo-swap {fig=f6-08-swap-two-corners width=1 interactive=swap-two-corners}
A carbon atom with four different neighbours. After one swap you have the mirror form. After a second swap, of any two corners, you have the first form again. On the web you choose the swaps and turn the result.
::::

One swap leads to the other form, and it does not matter which two corners you take. A second swap leads back. There are only these two, and they are related like your hands. Now look what happens when two of the four groups are equal. Swap these two. Nothing has changed! But one swap always gives the mirror form. So the thing *is* its own mirror form, and there is only one.

::: derivation der:smo-tetrahedron-count (One form or two) {lean="none: a short count of the ways to place four groups"}
*Claim.* A carbon atom with four different groups at the corners of a regular tetrahedron has two forms, and they are mirror forms of each other. If at least two groups are equal, it has one.

*Four different groups.* Turn the tetrahedron until A is at the top. Three corners are left at the bottom. Turn around the upright line through A until B is in front. Now every turn is used up, because a turn that keeps A and B in place keeps everything in place. For C and D there are two ways: C on the left or C on the right. So there are two forms and not more. The mirror that contains A, B and the carbon atom changes left and right and leaves A and B where they are. So it turns one form into the other.

*Two equal groups.* Call them C and C. Again put A at the top and B in front. If A and B are equal too, or if three groups are equal, this works in the same way. The last two corners get C and C, and here "C on the left" and "C on the right" are the same. One form is left, and it is its own mirror form.
:::

## A bottle that was found {#sec:smo-found}

Up to here the tetrahedron has only one point for it: it does not ask for bottles that nobody has. This is good, but it is the weak kind of evidence. The strong kind comes now, and it comes from Pasteur's two heaps.

A flat molecule lies in a plane. Put a mirror exactly into this plane, and the molecule falls on itself. So a flat thing has no left and no right form, if we count each of its groups as a point. But the left bottle and the right bottle *exist*. Someone sorted them with tweezers, and somebody else checked it in his own room with his own acid. For tartaric acid, then, the flat drawing is not just unlikely. It is dead. There must be something in this molecule that sticks out of the plane.

And where exactly? The tetrahedron gives an answer that one can check: at a carbon atom with *four different* groups. Van 't Hoff calls it an asymmetric carbon atom. So he goes through the substances that are known to turn light in solution, and looks for such an atom in each formula. Lactic acid: a carbon atom with $\ce{CH3}$, H, OH and COOH. Malic acid, asparagine, tartaric acid, the sugars, camphor: each time he finds one. You will go through the list yourself in @lab:smo-two-papers-of-1874, and there is an exception in it.

Now turn it around, and be careful. Does each substance with such an atom turn the light? No, he says, in many cases it does not [@richardson1901, page 40]. The first reason that he gives is one that you know: the bottle may contain both forms, half and half. A zero can mean "two".

## Two young men, two ways {#sec:smo-two-papers}

This paper is dated 5 September 1874. In November of the same year a paper appears in Paris with the same result. It is by Joseph Achille Le Bel, 27 years old, from a family that owns oil works at Pechelbronn [@dsblebel].

::: figure fig:smo-two-men {fig=f6-08-two-young-men width=1}
Two roads that meet in the autumn of 1874. One starts from Kekulé's four bonds and the count of bottles, the other from Pasteur's light and from symmetry.
:::

Had one copied from the other? They had even worked in the same laboratory, that of Wurtz in Paris, whom you know from the desk. But no sign has been found that one had it from the other [@dsblebel]. And if you read both, you see that they come from different sides. Van 't Hoff starts from Kekulé's carbon atom with four bonds. He asks where the four are, he draws tetrahedra, and he counts.

Le Bel starts from Pasteur. He asks a more general question: something with four equal places, whatever it is, gets three new and different parts; when does it lose its symmetry? For this he needs no picture of a molecule at all, only that the four places do not lie in one plane. The regular tetrahedron comes in one paragraph. If one, two and three replacements give only one substance each, he says, we have to admit it, and with marsh gas, our methane, it is so [@richardson1901, page 51].

Who is the more careful of the two? Le Bel, we think. And who gave chemistry the picture that it has worked with ever since? Van 't Hoff. A careful man says no more than he must. A bold man says something that others can attack. It is good to have both, and good luck to get them in the same autumn.

::: figure fig:smo-check-pyramid {fig=f6-08-check-pyramid width=1}
One more shape: a pyramid with a square floor. The four neighbours are at the corners of the floor, and the carbon atom is at the top.
:::

::: check chk:smo-pyramid
How many forms of $\ce{CH2Cl2}$ would there be if carbon sat on top of a pyramid? Can such a carbon atom explain a left and a right bottle? Which kind of evidence speaks against the pyramid, the strong or the weak kind?
:::

## What the shelf cannot say {#sec:smo-shelf}

So this is what the young man in Utrecht had: a shelf, a pencil, and a shape that fits every bottle on it. He was right. And let us still be exact about what he knew.

He knew which places are equal, and that they do not lie in a plane. He did not know how long a bond is. He did not know how large the atoms are, and there was nothing in his count that could tell him. He could not even be sure that atoms are something real and not a good way of keeping books, and not every chemist of his time was sure of it. Almost forty years later the X-rays came, and diamond was one of the first crystals that people looked into with them. There each carbon atom has four neighbours at the corners of a tetrahedron [@wikipediaxraycrystallography2026]. Then the shape has been *measured*. In 1874 it was *concluded*.

The second one is not smaller than the first.
