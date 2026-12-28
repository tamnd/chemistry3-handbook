---
title: Which ion fits
---

Sodium in salt has six neighbours, zinc in sphalerite four. Why does sodium take the large holes and zinc the small ones? The first idea is simple. Large guests need large rooms.

## Two triangles {#sec:hol-two-triangles}

How large is a room? That is a question about balls, and it has an exact answer.

::: derivation der:hol-sizes (The largest guest of each hole) {lean="none: two right triangles; the arithmetic is one line each"}
Let equal balls of the radius $r$ touch each other, and let the guest have the radius $x$.

*Large hole.* Cut through the four balls of the middle plane (@fig:hol-size-that-fits). Their middles form a square with the side $2r$. The guest sits in the middle of the square and touches all four when $r+x$ is half the diagonal:
$$ r+x = \sqrt2\,r, \qquad \frac{x}{r} = \sqrt2-1 = 0.414 . $$ {#eq:hol-large}

*Small hole.* Put the four balls on four corners of a cube, so that no two are joined by an edge (@fig:hol-size-that-fits-four). Two balls touch along the diagonal of a face. So the diagonal of a face is $2r$ and the edge of the cube is $\sqrt2\,r$. The diagonal of the space is $\sqrt3\cdot\sqrt2\,r$, and half of it is $r+x$:
$$ r+x = \sqrt{\tfrac32}\,r, \qquad \frac{x}{r} = \sqrt{\tfrac32}-1 = 0.225 . $$ {#eq:hol-small}
:::

::: figure fig:hol-size-that-fits {fig=m2-04-size-that-fits width=1}
The large hole. Right: the cut through the four balls of the middle plane, with the triangle.
:::

::: figure fig:hol-size-that-fits-four {fig=m2-04-size-that-fits-four width=1}
The small hole. Four balls sit on four corners of a cube. Right: the cut through two of them and the hole.
:::

Compare it with your guess from the first page. The answer is 0.4, and not 0.7. Most people guess too much. The hole looks larger than it is, because the eye sees the wide funnel between three balls and not the narrow middle.

In the same way you find 0.155 for a hole between three balls in a plane, and 0.732 for the middle of a cube of eight. The four numbers belong together: 3, 4, 6 and 8 neighbours.

::: example ex:hol-size (The rooms in copper)
Copper has the radius 127.8 pm (@ex:ccp-copper). How large are its holes?

*Large.* $0.414\cdot127.8 = 52.9$ pm.

*Small.* $0.225\cdot127.8 = 28.7$ pm.

*Check.* The large hole lies in the middle of an edge, 361.5 pm long. So $\frac12\cdot361.5-127.8 = 52.95$ pm. It fits.
:::

Which guest is so small? In the table of radii that we use, no positive ion of a metal in this chapter is below 39 pm. So into copper goes nothing but the smallest atoms. Into a stack of *large* negative ions many more can go. Chloride has 181 pm, and its large hole takes 75 pm. Iodide has 220 pm, and its large hole takes 91 pm.

But wait. Sodium has 102 pm. That is much more than 75. How can it sit in the large hole of chloride?

It pushes. In salt the chloride ions do not touch each other. A gap of 37 pm is between two neighbours. And this is even good for the crystal. Chloride ions repel each other, and what they want is to touch *sodium*.

So the numbers 0.414 and 0.225 have a second meaning. They are not the largest guests. They are the *smallest* ones that still touch all their neighbours. A guest below the limit would rattle in its room. It would do better in a smaller one.

## A radius needs company {#sec:hol-company}

Now test it with real ions. For this you need their radii, and you know that a radius is half of a trick. The distance is measured. The cut is agreed (@sec:cyc-sizes).

There is one more thing. The same ion has different distances in different company. With more neighbours each one is a little farther away, because the neighbours push each other. So a good table gives a radius *with* the number of neighbours. The one that most people use is by Robert Shannon, from 1976 [@shannon1976]. We did not read his paper. We took the numbers from two copies of the table that were made by different people [@shannonpymatgen2023; @shannoncompiled2026], and a script found them equal in all 484 values that both have.

::: figure fig:hol-radius-changes-with-company {fig=m2-04-radius-changes-with-company width=1}
The radius of four ions against the number of their neighbours, from Shannon's table. Potassium grows by 27 pm between 4 and 12 neighbours. Oxide hardly changes.
:::

Sodium is 99 pm with four neighbours and 139 pm with twelve (@fig:hol-radius-changes-with-company). So "the radius of sodium" has no answer until you say where the ion sits. If a book prints one number for each ion, it is nearly always the number for six neighbours.

## Ten salts on a line {#sec:hol-ten-salts}

The old rule goes like this. Divide the smaller radius by the larger one. Below 0.225 expect three neighbours, up to 0.414 four, up to 0.732 six, and above it eight.

We took ten salts, wrote down the ratio from the radii for six neighbours, and compared it with the crystal (@fig:hol-limits-on-a-line).

::: figure fig:hol-limits-on-a-line {fig=m2-04-limits-on-a-line width=1}
Ten salts and the rule of the sizes. The fields say what the rule expects, the column on the right what the crystal has. The choice of the ten salts is ours.
:::

Seven of ten. That is not bad, and it is not good. Look at the three that fail. Silver iodide should have six neighbours and has four. Potassium chloride and potassium fluoride should have eight and have six.

And be careful with the number seven. *We* chose the salts. With ten others it could be five or nine. Volume I1 took 17 salts of the alkali metals, and the rule was right for 10 of them (@sec:cyc-size-ratio). To know how good a rule is, one must not choose. One must take all.

## Five thousand oxides {#sec:hol-five-thousand}

In 1929 Linus Pauling wrote five rules about crystals of ions [@pauling1929]. They stand in most textbooks, and the ratio of the sizes is the first of them. For ninety years people used them, and each had a feeling for how good they were. In 2020 a group around Janine George and Geoffroy Hautier took about 5000 oxides from a database and let a computer check each rule on each crystal [@george2020].

In our words the five rules say:

1. The ratio of the radii gives the number of neighbours.
2. Each negative ion gets, from its neighbours together, just the charge that it needs. A neighbour with the charge $z$ and $n$ neighbours of its own gives $z/n$.
3. Polyhedra that share an edge, and still more a face, make a crystal less stable.
4. Positive ions with a high charge and few neighbours do not like to share anything with each other.
5. A crystal has few different kinds of surroundings.

::: figure fig:hol-five-thousand-oxides {fig=m2-04-five-thousand-oxides width=1}
How many oxides, or how many of their surroundings, follow the rules [@george2020]. Rule 3 needs other numbers and comes in @sec:hol-price-of-a-face.
:::

The first rule was right for 66 percent of the surroundings of a metal ion that they could test. Two of three. The second one, which sounds like bookkeeping, holds nearly exactly for only about 20 percent of the oxygen atoms. And only 13 percent of the crystals obey the rules 2 to 5 all together.

So are the rules wrong? Think of what they were made for. In 1929 the crystals that people had solved were few and simple. A rule was a help to guess the next one, and then a measurement decided. As a *first guess* 66 percent is much better than nothing. As a *reason* it is poor. "It has six neighbours because the ratio is 0.56" explains nothing if the same sentence fails for each third crystal.

This is the use that we make of the rule in this volume. Compute the ratio, say what it expects, and look in the record. If the record says something else, the record is right.

## When electrons move over {#sec:hol-soft}

One failure is worth a closer look. For silver iodide the radii do not only give the wrong number of neighbours. They also give the wrong distance (@fig:hol-soft-and-hard-ions).

::: figure fig:hol-soft-and-hard-ions {fig=m2-04-soft-and-hard-ions width=1}
Two iodides, drawn to scale. Potassium and iodide lie as far apart as their radii say, within one or two percent. Silver and iodide are much closer. The bent shape of the iodide ion is our sketch.
:::

Silver and iodide are 282 pm apart [@cod1529745]. The radii add up to 320. A miss of 12 percent is far outside of what the table does for fluorides or oxides.

You have met this in Volume I1. The silver ion pulls the outer electrons of iodide toward itself. A part of the charge moves over, and the two are held by a bond that is partly covalent. The clouds go into each other, so the distance is short. And a covalent bond wants few neighbours in fixed directions, not as many as possible. This is why silver sits in a small hole here though it is too large for it.

So there is a warning sign that you can compute. *If the measured distance is much shorter than the sum of the radii, stop thinking about balls.* In the data lab you look for this sign in fifteen crystals (@lab:hol-radii-or-not).

::: check chk:which-ion-fits
1. The radii for six neighbours are 72 pm for Mg²⁺ and 140 pm for O²⁻. Which number of neighbours does the rule expect in MgO? How far apart would two oxide ions be if they touched, and how far apart are they in a crystal with the edge 421 pm?
2. Why does the same ion have a larger radius with more neighbours?
3. A rule is right in 66 of 100 cases. A second rule says "six neighbours" for every metal ion. How would you find out whether the first rule is better than the second one?
:::

Sizes say something about one hole. The next section asks what happens between two holes that are both filled.
