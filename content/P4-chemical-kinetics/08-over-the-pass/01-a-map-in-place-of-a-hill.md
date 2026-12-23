---
title: A map in place of a hill
---

You know the picture of a reaction as a hill. A curve goes up from the left and down to the right, and the height at the top is the price of the reaction (@sec:fas-energy-profile in P2, @def:hil-energy-profile in O1). It is a good picture. But look at its lower axis. In most books it says "way of the reaction" or "progress", and it has no numbers. What is it that goes from left to right there?

A molecule has no "progress". It has atoms, and the atoms have places. So let us begin with the atoms.

## Two distances, one energy {#sec:pas-two-distances}

Take the smallest reaction with a bond that breaks and a bond that forms:
$$ \ce{H + H2 -> H2 + H}. $$
An atom of hydrogen comes to a molecule of hydrogen and takes one of its two atoms away. After it, everything looks as before. It is a real reaction all the same, and you can follow it, as @sec:pas-against-the-flask shows.

::: figure fig:pas-three-atoms-two-distances {fig=p4-08-three-atoms-two-distances width=0.9}
Three hydrogen atoms in a row. The distance $a$ is the bond that forms, and $b$ is the bond that breaks. At the start $a$ is large and $b$ is short. At the end it is the other way round.
:::

Let the three atoms stand in a straight line. Then two distances say everything: $a$, from the coming atom to the middle one, and $b$, from the middle one to the last (@fig:pas-three-atoms-two-distances). For each pair of numbers $a$ and $b$ we can ask quantum mechanics one question. Hold the three nuclei still at these distances. What is the lowest energy that the electrons can have?

The answer is one number for each pair. Write it on a sheet of paper at the point $(a, b)$, do the same for all other points, and join the points of equal energy with lines. You have a map (@fig:pas-surface-as-a-map).

::: definition def:pas-surface (Potential energy surface) {lean="none: a definition"}
A [potential energy surface]{.idx} gives the energy of a group of atoms for each arrangement of their nuclei, with the nuclei at rest and the electrons in their lowest state. Its lowest regions, the valleys, are the substances. (This is a first look. P14 is the home of these surfaces.)
:::

::: figure fig:pas-surface-as-a-map {fig=p4-08-surface-as-a-map width=0.95}
The map of three hydrogen atoms in a row. Lines of equal energy, in kJ/mol above $\ce{H + H2}$. Computed by us for this book at 946 points, with the exact energy of the three electrons in a set of 42 functions.
:::

Read the map slowly, as you would read a new city.

- *At the lower right* $a$ is large and $b$ is 74 pm. This is a free atom and a molecule: the start. The floor of the valley runs to the right without an end, because the energy does not change when an atom far away goes still further.
- *At the upper left* the letters have changed places: the end. The map is its own mirror image, because all three atoms are alike.
- *At the lower left* all atoms are squeezed together, and the energy shoots up like a wall.
- *At the upper right* both distances are large. Three single atoms stand there on a high plain. The plain lies 453 kJ/mol above the valley: this is what it costs to pull $\ce{H2}$ apart.

The first way that you might think of is the way over the plain: break the bond, and then make the new one. It costs more than 450 kJ/mol. The map has something better.

## The lowest place on the ridge {#sec:pas-lowest-place}

Between the valleys a ridge comes down from the plain and goes up again at the wall. Where is it lowest? By the mirror it must be on the line $a = b$. Walk along this line and look for the lowest point. In our computation it lies at 93 pm for both distances, and its energy is 41.6 kJ/mol. The best published surface that we use later has the same place and 40.2 kJ/mol [@boothroyd1996].

Look at what this means. Both bonds are 93 pm long there, a quarter longer than a bond in $\ce{H2}$. The old bond is not broken, and the new one is not finished. The three atoms share their electrons. In this way they get over for less than a tenth of the price of the plain.

::: definition def:pas-pass (The pass, or transition state) {lean="none: a definition"}
The **transition state** is the pass of the surface: the point where the energy is highest along the way from one valley to the other, and lowest in all directions across the way. It has no slope in any direction, and in exactly one direction it is a top. The atoms at the pass get a double dagger, $\ddagger$. Many books call the group of atoms there the *activated complex*.
:::

"Highest and lowest" sounds like a contradiction. It is none, and @fig:pas-pass-in-two-directions shows why. Cut the map through the pass along the way: the curve has a top. Cut it across: the curve has a bottom. A saddle of a horse has the same shape.

::: figure fig:pas-pass-in-two-directions {fig=p4-08-pass-in-two-directions width=1}
Two cuts through the pass of $\ce{H3}$. Left, one distance gets longer by as much as the other gets shorter: the pass is the top. Right, both distances grow together: the pass is the bottom. Dots: our computation with a larger set of functions. Lines: curves through them.
:::

::: figure fig:pas-three-views-pass {fig=p4-08-three-views-pass width=1}
Three pictures of one event: walkers on a pass, three atoms, and the point on a curve. All three show the same moment.
:::

## The way becomes the axis {#sec:pas-way-becomes-axis}

Now draw the best way on the map. Start at the pass and go down where it is steepest, on both sides, until you are in the valleys. Then take the way like a piece of string and pull it straight. Its length becomes the lower axis, and the energy along it becomes the curve. This is the hill that you know (@fig:pas-from-map-to-hill).

::: figure fig:pas-from-map-to-hill {fig=p4-08-from-map-to-hill width=1}
Left, the best way on the map. Right, the same way pulled straight, with the energy above it. The letters mark the same points in both pictures. Computed from the map of @fig:pas-surface-as-a-map.
:::

::: figure fig:pas-roll-over-the-pass {fig=p4-08-roll-over-the-pass width=0.9 interactive=roll-over-the-pass}
The same surface as a model in three dimensions, with the way drawn on it. On the web page you can turn it and look along the way and across it.
:::

So the lower axis was a way on a map all the time, and "progress" is a length along it. The hill is honest, but it is only one cut. It hides two things. It does not show *how wide* the pass is, and it does not show the ways that miss the pass. For the first question of kinetics, "how high?", the cut is enough. For the second one, "how many?", you need the map.

::: figure fig:pas-stretch-while-you-push {fig=p4-08-stretch-while-you-push width=1 interactive=stretch-while-you-push}
A point on the way, and the three atoms that belong to it. On the web page you move the point. Watch the old bond while the new atom comes near.
:::

::: example ex:pas-read-the-way (What happens on the way up?)
How much does the old bond give way while the atom comes? Read the best way of @fig:pas-stretch-while-you-push at some places.

| $a$, pm | $b$, pm | energy, kJ/mol |
| --- | --- | --- |
| 200 | 74.5 | 4 |
| 150 | 75.6 | 17 |
| 120 | 79.2 | 32 |
| 110 | 82.2 | 37 |
| 100 | 87.3 | 40.5 |
| 93 | 93.0 | 41.6 |

On this map the free molecule has a bond of 74.3 pm. When the atom has come to 150 pm, the bond is only 1 pm longer, and 17 of the 42 kJ/mol are paid. At 120 pm three quarters of the price are paid, and the bond is 5 pm longer. Most of the stretch comes at the end: the last 10 kJ/mol bring 14 pm. So the atom first pushes against a stiff molecule, and only near the top does the old bond give way.
:::

A last warning. The map belongs to three atoms in a line. Three atoms can also bend, and then there are three distances and no sheet of paper is large enough. For $\ce{H + H2}$ we lose nothing: every bend makes the pass higher, so the straight one is the pass of the full surface as well. A molecule with $N$ atoms has $3N - 6$ of these directions. For ethane this is 18. Nobody can draw such a map. But the definition does not need a drawing: no slope anywhere, a top in one direction, a bottom in all others. A program can test this for any number of atoms, and this is how passes are found today.

::: check chk:a-map-in-place-of-a-hill
1. In @fig:pas-check-find-the-pass, which letter marks a valley, which the pass, which the high plain and which a place on the ridge that is not the pass?
2. On the map of $\ce{H3}$, where do you find three atoms with $a$ = 74 pm and $b$ = 250 pm? Which substance is this?
3. A point has no slope in any direction and is a bottom in *every* direction. What is it?
4. A point is a top in two directions. Why does the best way not go over it?
:::

::: figure fig:pas-check-find-the-pass {fig=p4-08-check-find-the-pass width=0.8}
For the check question 1. Lines of equal energy on an invented surface, with four letters.
:::

The map tells you where to sit down and count. Now we do it.
