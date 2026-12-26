---
title: Two functions are better
---

Now a problem without a ready answer. The floor of the box has a step. In the left half it is flat at zero, and in the right half it lies higher by twice the lowest level of the plain box (@fig:gue-step). Think of a molecule whose one end attracts the electron more than the other.

::: figure fig:gue-step {fig=q1-07-step-in-the-box width=1}
A box with a step in its floor. The right half lies higher by $2E_1$, where $E_1$ is the lowest level of the box without a step. The dashed curve is the lowest function of the plain box. The electron has no reason to stay symmetric now.
:::

What do you expect? The electron pays less on the left. So the cloud should lean to the left. But squeezing it all into the left half is expensive too, since a half box has a lowest level of $4E_1$. The best curve must be a bargain between the two.

## A mixture has two numbers {#sec:gue-mixture}

We know two good curves for a box, the states $\psi_1$ and $\psi_2$ of the plain one. The first is a hill in the middle. The second has a hill on the left and a valley on the right. Add a little of the second to the first. On the left they add up, and on the right they cancel in part. The mixture leans to the left, as we want (@fig:gue-mix-two):
$$ \phi = c_1\psi_1 + c_2\psi_2. $$ {#eq:gue-mixture}

How much is a little? We could treat the ratio $c_2/c_1$ as a knob. But this knob is special, and we can do better. Put the sum into the average energy and multiply out. Four areas appear. Two of them belong to one function each, and two are mixed:
$$ H_{11} = \int\psi_1\hat H\psi_1\,\mathrm{d}x, \qquad H_{22} = \int\psi_2\hat H\psi_2\,\mathrm{d}x, \qquad H_{12} = \int\psi_1\hat H\psi_2\,\mathrm{d}x. $$ {#eq:gue-elements}
The fourth is $H_{21}$, and it is equal to $H_{12}$. The two functions are normalized and their product has the area zero. So the energy of the mixture is
$$ E = \frac{c_1^2H_{11} + 2c_1c_2H_{12} + c_2^2H_{22}}{c_1^2 + c_2^2}. $$ {#eq:gue-mixture-energy}

::: example ex:gue-step-elements (Three numbers for the step)
We count in units of $E_1$ and use the length of the box as the unit of length.

*$H_{11}$.* The motion gives 1. The step gives 2 times the chance to be on the right. The first state is symmetric, so this chance is one half. Together $1 + 1 = 2$.

*$H_{22}$.* The motion gives $2^2 = 4$. The second state has a half on each side too. Together $4 + 1 = 5$.

*$H_{12}$.* The motion gives nothing, because the two states belong to different levels. The step gives 2 times the area under $\psi_1\psi_2$ over the right half. By the rule for a product of two sines this is $\cos\pi x - \cos3\pi x$ (@fig:gue-element-area), and
$$ \int_{1/2}^{1}(\cos\pi x - \cos3\pi x)\,\mathrm{d}x = -\frac1\pi - \frac1{3\pi} = -\frac{4}{3\pi} = -\qty{0.4244}{}. $$
So $H_{12} = 2 \times (-0.4244) = -0.8488$.
:::

(You have met $4/(3\pi)$ in the last section, in the energy of the bell. Here it comes from a cosine, and there from a bell. The two have nothing to do with each other.)

::: figure fig:gue-element-area {fig=q1-07-element-is-an-area width=1}
How a mixed element comes about. Left: the two functions. Right: their product. Over the whole box the two parts of its area cancel. The step counts only the right half, and there the area is −0.424.
:::

::: figure fig:gue-mix-two {fig=q1-07-mix-two width=1 interactive=mix-two}
You mix the second state into the first. Left: the mixture and its two parts. Right: the energy against the ratio $c_2/c_1$. The curve has one lowest place, and it is not at zero.
:::

## The lowest place without a search {#sec:gue-secular-two}

Where is the lowest place in @fig:gue-mix-two? At this place the energy must not change when you move $c_1$ a little, and also not when you move $c_2$ a little.

::: derivation der:gue-two-equations (From two slopes to a matrix)
*Step 1. Clear the fraction.* Write @eq:gue-mixture-energy as
$$ E\,(c_1^2 + c_2^2) = c_1^2H_{11} + 2c_1c_2H_{12} + c_2^2H_{22}. $$

*Step 2. Move $c_1$ and keep $c_2$.* Take the slope of both sides. On the left the product rule gives two terms, the slope of $E$ times the bracket, and $E$ times $2c_1$. At the lowest place the slope of $E$ is zero. What stays is
$$ 2c_1E = 2c_1H_{11} + 2c_2H_{12}. $$

*Step 3. The same for $c_2$:*
$$ 2c_2E = 2c_1H_{12} + 2c_2H_{22}. $$

*Step 4. Divide by 2 and write both as one line:*
$$ \begin{pmatrix} H_{11} & H_{12} \\ H_{12} & H_{22} \end{pmatrix}\begin{pmatrix} c_1 \\ c_2 \end{pmatrix} = E\begin{pmatrix} c_1 \\ c_2 \end{pmatrix}. $$ {#eq:gue-two-by-two}
:::

You know this line. It is the question of F1, Chapter 9: *which arrow keeps its direction?* The best mixture is an [[eigenvector]] of the table of areas, and its energy is the [[eigenvalue]]. F1 took the table for two orbitals as a gift from this volume (@eq:eig-level-matrix). Here is the gift with its reason: the table comes from the search for the lowest place.

There are two eigenvalues, because the slope is zero at two places. One mixture is the best and the other is the worst. @fig:gue-circle shows both. A mixture with $c_1^2 + c_2^2 = 1$ is a point on a circle, and the energy goes up and down once on half a turn.

::: figure fig:gue-circle {fig=q1-07-mixture-on-a-circle width=1}
Each mixture as a direction. Left: the arrow $(c_1, c_2)$ on a circle. Right: the energy of the mixture against the angle of the arrow. The lowest place is at 14.8° and the highest one a right angle further on.
:::

::: example ex:gue-step-in-a-box (The box with a step, by hand)
*The table* in units of $E_1$ has the rows (2, −0.8488) and (−0.8488, 5).

*The energies.* By @eq:eig-levels, with the middle at 3.5 and half of the gap at 1.5,
$$ \frac{E}{E_1} = \qty{3.5}{} \pm \sqrt{\qty{1.5}{}^2 + \qty{0.8488}{}^2} = \qty{3.5}{} \pm \qty{1.7235}{}. $$
The two are 1.7765 and 5.2235. Check: their sum is 7, as on the diagonal.

*The mixture.* The first row says $2c_1 - 0.8488c_2 = 1.7765c_1$. So $c_2 = 0.2633\,c_1$. Normalized, the arrow is (0.967, 0.255).

*The cloud.* Its chance to be on the left is $\tfrac12 + 2c_1c_2 \times 0.4244 = 0.709$.
:::

Is this good? The step in a box is one of the few cases where you can also solve the equation itself, with two pieces that must fit together at the step (Chapter 2). The right energy is $1.7658\,E_1$, and it lies below the raised floor at $2E_1$. So the piece on the left is a sine, and the one on the right is a dying curve. The right chance on the left is 0.720. In 28 percent of all measurements the electron is on the right, where a ball of this energy could not be. With the first state and nothing else we had 2, which is too high by 0.234. With two functions the error is 0.011. A single number $c_2$ has removed 95 percent of it.

So both levels have moved. The lower one went from 2 to 1.78 and the upper one from 5 to 5.22 (@fig:gue-push-apart). F1 calls this the rule of the coupling: it pushes two levels apart. Now you see it as a result of the variational principle too. The lowest mixture is at least as good as the better one of the two functions by itself. It cannot be worse, because "all of the first and nothing of the second" is one of the mixtures.

::: figure fig:gue-push-apart {fig=q1-07-two-levels-push-apart width=0.9}
The two levels before and after the mixing, in units of $E_1$. On the left the energies of $\psi_1$ and $\psi_2$ in the box with the step, and in the middle the two mixtures. On the right are the two lowest true levels, 1.766 and 5.170. Both mixtures lie above the level that they stand for.
:::

::: check chk:gue-mixture
1. The step now lies in the *left* half. What changes in the table, and what in the result?
2. Two functions have $H_{11}$ = 2, $H_{22}$ = 5 and $H_{12}$ = 0. What is the best mixture?
3. @fig:gue-which-side has two boxes with uneven floors and three clouds. Which cloud belongs to which box, and which one belongs to none?
4. Somebody chooses $c_2 = -0.2633\,c_1$ by mistake. Is the energy lower or higher than 2? Say it before you compute.
:::

::: figure fig:gue-which-side {fig=q1-07-check-mixture width=1}
For question 3 of the check. Two boxes with uneven floors, and three clouds. One of the clouds belongs to neither box.
:::
