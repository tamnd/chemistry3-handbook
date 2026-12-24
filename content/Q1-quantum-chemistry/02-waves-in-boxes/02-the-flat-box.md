---
title: The flat box
---

Let us test the equation where we already know the answer. An electron moves on a line of length $L$. Between the ends nothing pulls at it, so $V = 0$. At the ends stand walls that no electron can pass.

What does a wall without mercy do to a wave? Outside, the electron is never found, so $\psi$ is zero there. The function has no jump, so it is zero *at* the walls, too. That is the tied string again. This time it follows from something.

## Four lines to the levels {#sec:box-four-lines}

::: derivation der:box-levels (The levels of a flat box) {lean="none: a sine, two conditions at the walls"}
*Step 1. Which curves does the floor allow?* With $V = 0$ the equation says that the bend is the same negative multiple of the height at each place. Only waves do this. Put the zero of $x$ at the left wall. The curve starts there with height zero, so it is a sine and not a cosine:
$$ \psi = A \sin\frac{2\pi x}{\lambda}. $$

*Step 2. What does the right wall ask for?* The sine must be zero at $x = L$. A sine is zero after each half wave. So there must be a whole number of half waves in the box, $L = j\lambda/2$, with $j = 1, 2, 3, \ldots$

*Step 3. Which numbers are left out?* With $j = 0$ the function is zero everywhere. Then there is no electron. A negative $j$ gives the same function with the opposite sign, and this is the same state. In the pictures of this chapter the first hill is always positive.

*Step 4. The energy.* Put $\lambda = 2L/j$ into @eq:box-motion.
:::

::: law law:box-levels (Functions and levels of a flat box) {evidence=lab:box-the-dyes-of-kuhn lean="none: the result of the derivation above"}
An electron in a flat box with hard walls has the functions and the levels
$$ \psi_j = A\sin\frac{j\pi x}{L}, \qquad E_j = \frac{j^2h^2}{8m_\mathrm{e}L^2}, \qquad j = 1, 2, 3, \ldots $$ {#eq:box-levels}
:::

This is the **particle in a box**. The energies are those of @eq:orb-box in P1. So the equation passed its first test: it gives back what we put into it, for the case that we put in. The new thing is that we have the function, and we will use it all the time from now on.

::: example ex:box-constant (One number for all boxes)
For an electron the constant is
$$ \frac{\const[6]{h}^2}{8 \times \const[6]{m_e}} = \qty{0.376}{eV.nm^2}. $$
So a box of $L$ nanometres has the levels $0.376\,j^2/L^2$ in eV. A box of 0.50 nm has its lowest level at $0.376/0.25 = 1.50$ eV. For the third level of a box of 2 nm it is $0.376 \times 9/4 = 0.846$ eV.
:::

::: figure fig:box-box-functions-1-to-4 {fig=q1-02-box-functions-1-to-4 width=0.8}
The first four functions of a box of 1 nm. The axis of each one is moved to the line of its level. The dots are the nodes.
:::

## A level is not a place {#sec:box-level-is-not-a-place}

@fig:box-box-functions-1-to-4 is a drawing that you will find in each book on this subject. It is practical, and it misleads. It uses the direction *up* for two things at once.

Up is the energy, for the horizontal lines. Up is also the value of $\psi$, for the curves. And the direction to the right is a place in the box. So the drawing seems to show an electron in level 4 that runs along near the ceiling. There is no ceiling. The box is a line, and it has a left and a right and no height. @fig:box-level-is-not-a-place takes the drawing apart.

::: figure fig:box-level-is-not-a-place {fig=q1-02-level-is-not-a-place width=1}
Left: energies, and nothing else. The width of the lines says nothing. Middle: one function over the box, on its own axis. Right: the usual drawing, which lays both on each other.
:::

If you want to know where the electron is, look at the middle drawing. If you want to know what it costs, look at the left one.

## Counting nodes {#sec:box-nodes}

A place inside the box where $\psi$ is zero is a node. At a node the function changes its sign.

::: derivation der:box-nodes (Nodes of the function number $j$) {lean="none: zeros of a sine"}
The function $\sin(j\pi x/L)$ is zero where $jx/L$ is a whole number, that is at $x = 0, L/j, 2L/j$ and so on up to $L$. These are $j + 1$ places. The first and the last are the walls. So $j - 1$ nodes are left inside.
:::

Each new node presses one more half wave into the box, and each half wave must bend more. More nodes mean more energy. This rule does not need a flat floor. In every well on a line the lowest state has no node, the next has one, and so on. You can see why. Raise $E$ slowly in @eq:box-pencil-form, and the curve bends more at each place. So its zeros move in from the right, one after another, and each time one of them arrives at the wall, there is a level. In a new problem count the nodes first. Then you know which level you have.

## The height of the wave {#sec:box-normalize}

The equation does not care about $A$. Double $\psi$, and the bend doubles too, and both sides still agree. So what fixes the height?

Something outside the equation. In P1, $\psi^2$ was the density of the dots (@def:orb-density). There is one electron, and it is somewhere. So all chances together must be one.

::: definition def:box-normalized (Normalized) {lean="none: a choice of the factor in front"}
A function on a line has **normalization**, or is *normalized*, when the area under its square is one:
$$ \int \psi^2\,\mathrm{d}x = 1. $$ {#eq:box-normalized}
Then the area under $\psi^2$ between two places is the chance to find the electron between them.
:::

For the box this is short work. The square of a sine is on average one half, and the box holds whole half waves. So the area under $A^2\sin^2$ is $A^2L/2$ (@fig:box-normalize-by-area). It is one when
$$ A = \sqrt{\frac{2}{L}}. $$ {#eq:box-height}

::: figure fig:box-normalize-by-area {fig=q1-02-normalize-by-area width=0.95}
The same function before and after. On the left the area under the square is half the length of the box. On the right the function has the factor $\sqrt{2/L}$, and the area is one.
:::

Look at the unit. $\psi^2$ is a chance for each nanometre, so it has the unit 1/nm. In a box of 1 nm it goes up to 2 for each nm at the hills. A number above one is no mistake here. Only an area is a chance.

::: figure fig:box-box-chances-1-to-4 {fig=q1-02-box-chances-1-to-4 width=0.95}
The squares of the first four functions in a box of 1 nm. Each filled area is one. All hills reach 2 for each nm, and there are $j$ of them.
:::

## The chance of a piece {#sec:box-chance}

How likely is it to find the electron between $a$ and $b$? Take the area under $\frac{2}{L}\sin^2(j\pi x/L)$. With $\sin^2 u = \frac12 - \frac12\cos 2u$ the integral is a line and a sine:
$$ P(a, b) = \frac{b - a}{L} - \frac{1}{2\pi j}\left(\sin\frac{2\pi j b}{L} - \sin\frac{2\pi j a}{L}\right). $$ {#eq:box-chance}

The first part is what a ball would give that rolls to and fro: a piece of one tenth of the box has one tenth of the chance. The second part is the wave.

::: example ex:box-middle-third (The middle third)
How likely is the middle third of the box? Here $a = L/3$ and $b = 2L/3$.

For $j = 1$ the two sines are those of 240° and 120°, which are $-0.866$ and $0.866$. So
$$ P_1 = \frac{1}{3} + \frac{\qty{1.7321}{}}{2\pi} = \qty{0.609}{}. $$
For $j = 2$ they are the sines of 480° and 240°, which are $0.866$ and $-0.866$:
$$ P_2 = \frac{1}{3} - \frac{\qty{1.7321}{}}{4\pi} = \qty{0.196}{}. $$
:::

In the lowest state the electron is in the middle third in six of ten tries. In the second state the middle is a node, and it is there in only two of ten. @fig:box-chance-in-a-window lets you put the window where you like.

::: figure fig:box-chance-in-a-window {fig=q1-02-chance-in-a-window width=0.9 interactive=chance-in-a-window}
A window over the square of a function. The area in the window is the chance. On the web page you move the window and choose the level.
:::

Now let $j$ grow. The second part of @eq:box-chance has $j$ under the line, so it dies out. At $j = 30$ the middle third has 0.333, as for the ball (@fig:box-many-nodes-one-third). The hills are still there. But each window that you can open holds many of them, and only the mean is left. This is how the world of waves becomes the world of balls: not at some border, but slowly, with more and more nodes.

::: figure fig:box-many-nodes-one-third {fig=q1-02-many-nodes-one-third width=0.95}
The square for $j = 1$ and for $j = 30$. The middle third holds 0.609 of the area in one case and 0.333 in the other.
:::

## The length does the most {#sec:box-length}

Back to your prediction. $L$ stands under the line, and it is squared. Twice the length gives a *quarter* of the energy. If you wrote "a half", you thought of the wavelength, which doubles. The bend knows the square of it.

And where is the electron? Still most often in the middle. A longer box stretches the function and lowers it, and the picture stays the same. All boxes look alike, and only the scale is different (@fig:box-length-of-the-box).

::: figure fig:box-length-of-the-box {fig=q1-02-length-of-the-box width=0.9 interactive=length-of-the-box}
The levels of three boxes. The step from one level to the next shrinks with the square of the length. On the web page you pull the wall yourself.
:::

::: check chk:box-flat
1. A function in a box of 3 nm has five nodes inside. Which level is it, how long is its wave, and what is its energy?
2. Put the four windows of @fig:box-check-area in order, from the smallest chance to the largest. Do it by eye first.
3. Somebody normalizes a function in nanometres and then writes the length in picometres. By which factor does $\psi$ change?
4. A friend says: "In level 2 the electron cannot get from the left half to the right half, because it is never in the middle." What do you answer?
:::

::: figure fig:box-check-area {fig=q1-02-check-area width=0.95}
For the second question. Four windows of the same width over the squares of the first two functions.
:::
