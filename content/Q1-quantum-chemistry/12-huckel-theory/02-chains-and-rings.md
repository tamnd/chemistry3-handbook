---
title: Chains and rings
---

A table with ten rows has ten eigenvalues, and nobody wants to find them by hand. But two families of molecules give theirs away, the chain and the ring. For the first you need a string, and for the second a compass.

## A chain is a string with beads {#sec:huc-chain}

Four carbon atoms in a row are butadiene. The chain with six is hexatriene. In F1 you drew the coefficients of such chains as beads and saw that they lie on a wave (@fig:eig-string-of-beads). Now ask *why* they do.

::: derivation der:huc-chain (Why the beads lie on a sine) {lean="none: a sum rule of the sine and two ends; a statement for the Lean phase of the volume"}
Try $c_r = \sin(r\theta)$ with an angle $\theta$ that we do not know yet. The rule of the neighbours asks for $c_{r-1} + c_{r+1}$. The sum of two sines is
$$ \sin\bigl((r-1)\theta\bigr) + \sin\bigl((r+1)\theta\bigr) = 2\cos\theta\,\sin(r\theta). $$
So the rule holds at each atom with two neighbours, for *every* $\theta$, and $x = 2\cos\theta$.

Now the ends. Atom 1 has no left neighbour. The rule holds there too if the wave is zero at the place 0, and $\sin 0$ is zero. Atom $N$ has no right neighbour. So the wave must be zero at the place $N + 1$, and this is not true for every angle: $\sin((N+1)\theta) = 0$ asks for
$$ \theta = \frac{j\pi}{N+1}, \qquad j = 1, 2, \ldots, N. $$
These are $N$ angles with $N$ different values of $x$, so they are all.
:::

You have seen this before, in Chapter 2. The electron in the box must have the value zero at both walls, and so only some waves fit. Here the walls stand one step outside the last atoms (@fig:huc-chain-as-a-string).

::: law law:huc-chain (Levels of a chain) {evidence=lab:huc-what-is-beta lean="none: follows from der:huc-chain; planned for the Lean phase"}
A chain of $N$ equal atoms has the levels
$$ E_j = \alpha + 2\beta\cos\frac{j\pi}{N+1}, \qquad j = 1, 2, \ldots, N, $$ {#eq:huc-chain}
and the coefficients $c_{jr} = \sqrt{\frac{2}{N+1}}\,\sin\frac{jr\pi}{N+1}$.
:::

::: figure fig:huc-chain-as-a-string {fig=q1-12-chain-as-a-string width=1}
The first four functions of hexatriene. The bars are the coefficients at the six atoms, and the thin curves are the tones of a string that is held one step outside. The number of zero places between the atoms grows by one from level to level, and the level goes up.
:::

::: example ex:huc-butadiene (Four in a row)
*What does the coupling of two double bonds bring to butadiene?*

*The levels.* $N = 4$, and the angles are 36°, 72°, 108° and 144°. Twice the cosine is 1.618, 0.618, −0.618 and −1.618.

*The filling.* Four electrons fill the first two levels. The sum is $4\alpha + 2(1.618 + 0.618)\beta = 4\alpha + 4.472\beta$.

*The comparison.* Two separate double bonds have $4\alpha + 4\beta$. The gain is $0.472\beta$.
:::

@fig:huc-levels-of-chains has the chains from two to ten atoms. Three things can be read there. All levels stay between $\alpha + 2\beta$ and $\alpha - 2\beta$, however long the chain is. The levels lie in pairs, one above and one below $\alpha$ at the same distance. And the step from the highest filled level to the lowest empty one gets smaller. These two levels have names that you will meet in each paper on this subject: [HOMO]{.idx} for the highest occupied molecular orbital and [LUMO]{.idx} for the lowest unoccupied one. We call the two together the *border*.

::: figure fig:huc-levels-of-chains {fig=q1-12-levels-of-chains width=1}
Levels of the chains with two to ten atoms. Dark lines are filled with two electrons and pale ones are empty. A chain with an odd number of atoms has one more level in the middle, with one electron. Computed from @eq:huc-chain.
:::

## A ring is a compass {#sec:huc-ring}

Now join the ends. Each atom has two neighbours, no atom is special, and there is no wall any more. In its place stands the condition that the wave must close.

::: derivation der:huc-ring (The levels of a ring) {lean="none: the sum rule of the cosine and a turn; a statement for the Lean phase of the volume"}
Try $c_r = \cos(r\theta)$. As before, the two neighbours of atom $r$ add up to $2\cos\theta$ times $c_r$, so $x = 2\cos\theta$. After $N$ steps you are back at the first atom, and the wave must be what it was. So $N\theta$ has to be a whole number of full turns:
$$ \theta = \frac{2\pi j}{N}, \qquad j = 0, 1, 2, \ldots $$
The same works with $\sin(r\theta)$. For $j = 0$ the sine is zero at all atoms, so there is one function only. For a $j$ between 0 and $N/2$ there are two functions, the cosine and the sine, *with the same $x$*. If $N$ is even, $j = N/2$ gives a cosine that changes its sign from atom to atom, and the sine is zero again. Count them: for $N = 6$ it is $1 + 2 + 2 + 1 = 6$.
:::

::: law law:huc-ring (Levels of a ring) {evidence=lab:huc-ring-in-a-circle lean="none: follows from der:huc-ring; planned for the Lean phase"}
A ring of $N$ equal atoms has the levels
$$ E_j = \alpha + 2\beta\cos\frac{2\pi j}{N}. $$ {#eq:huc-ring}
The lowest level, $j = 0$, comes once. All others come in twos, but for an even $N$ the highest one comes once too.
:::

And here is the compass. $2\cos\theta$ is the height of a point on a circle with the radius 2. The angles $2\pi j/N$ are the corners of a polygon. So draw a circle, put the polygon of the molecule into it *with one corner at the bottom*, and read the heights of the corners (@fig:huc-ring-in-a-circle). The centre is $\alpha$. The lowest corner is $\alpha + 2\beta$. You do not need the formula. Arthur Frost and Boris Musulin printed this drawing in 1953, on two pages [@frost1953].

::: figure fig:huc-ring-in-a-circle {fig=q1-12-ring-in-a-circle width=1}
Benzene in the circle. The hexagon stands on one corner. Its corners are at 2, 1, 1, −1, −1 and −2 in units of the size of $\beta$, and these are the six levels.
:::

::: example ex:huc-benzene (Six in a ring)
*What is the cloud of benzene worth?*

*The levels.* The heights are 2, then 1 twice, then −1 twice, then −2.

*The filling.* Six electrons: two at 2 and four at 1. The sum is $6\alpha + (4 + 4)\beta = 6\alpha + 8\beta$.

*The comparison.* Three double bonds that do not notice each other have $6\alpha + 6\beta$. The gain is $2\beta$, more than four times that of butadiene.
:::

Turn the polygon yourself in @fig:huc-turn-the-polygon, or do it with real paper in @lab:huc-ring-in-a-circle.

::: figure fig:huc-turn-the-polygon {fig=q1-12-turn-the-polygon width=1 interactive=turn-the-polygon}
Rings of four, five and seven in the circle. On a screen you choose the number of corners from 3 to 12 and see the levels beside the circle.
:::

@fig:huc-rings-three-to-eight compares the rings. In each of them the lowest level is at $\alpha + 2\beta$, and it has no partner. Above it come pairs. A level that sits exactly at $\alpha$ appears only for 4, 8, 12 and so on, where a corner lies at the height of the centre. Remember this. In the next section all the bad luck of the square comes from there.

::: figure fig:huc-rings-three-to-eight {fig=q1-12-rings-three-to-eight width=1}
Levels of the rings with three to eight atoms. Two lines side by side are two levels with the same energy. Computed from @eq:huc-ring.
:::

## Six functions seen from above {#sec:huc-six-functions}

A level is a number. What does the function look like? @fig:huc-six-functions-of-benzene shows the six functions of benzene from above. In the lowest one all six atoms have the same sign, and the cloud is a ring. In the next two a line cuts the ring into a plus half and a minus half. The two are equally good, and any mixture of them is one too, with the line at another angle. In the highest function each neighbour has the opposite sign, and no two atoms work together.

::: figure fig:huc-six-functions-of-benzene {fig=q1-12-six-functions-of-benzene width=1}
The six functions of benzene from above. The area of a disc grows with the square of the coefficient, and blue and orange are the two signs. Dashed lines go through the places where the sign changes. The sum of squares over the filled functions is the same at each atom.
:::

::: pitfall pit:huc-equal-partners (Two equal levels are one thing)
In a drawing the first function of the pair has a small coefficient at two atoms and a large one at the others or zero at two of them. It looks as if benzene had special corners. It has none. The pictures of the two functions depend on where you began to count, and only the two *together* mean something. Add their squares, and every atom gets the same. Whoever reads a chemical fact out of one function of such a pair reads the choice of the artist.
:::

::: check chk:huc-chains-and-rings
1. @fig:huc-check-circle has a ring of five in the circle. Read the five levels. Which ones are filled if there are six electrons?
2. Which is lower, the lowest level of a chain with a hundred atoms or that of a ring with three?
3. A chain and a ring have six atoms each. Which one has a smaller step at the border?
4. How many times does the function of the highest level of a chain with seven atoms change its sign?
:::

::: figure fig:huc-check-circle {fig=q1-12-check-circle width=0.8}
For @chk:huc-chains-and-rings. A circle with the radius 2, and a pentagon that stands on one corner.
:::
