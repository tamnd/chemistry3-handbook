---
title: The first guess
---

Begin with a box, because there we can check each step. It is 1 nm long, with hard walls, and one electron is in it. With a flat floor its lowest level is $E_1 = 0.3760$ eV and the next one is four times as high (Chapter 2).

## A floor with a tilt {#sec:nud-tilt}

Now tilt the floor. At the left wall it stays at zero, and at the right wall it is 0.2 eV high (@fig:nud-floor). An electric field along the box does this to an electron. What is the lowest level now?

::: figure fig:nud-floor {fig=q1-09-floor-with-a-tilt width=0.95}
The box with a flat floor and the box with a tilted one. The gray lines are the levels of the flat box. The tilt from wall to wall is about half as large as the lowest level.
:::

The equation of the tilted box has a solution in curves that are in no school book. We do not need them yet. Write the operator of the energy as a sum,
$$ \hat H = \hat H_0 + \hat H'. $$ {#eq:nud-split}
The first part is the problem that we have solved. The second part is what is new: here it is $\hat H' = (\qty{0.2}{eV})\,x/L$. We call it the **disturbance**. The usual name of the whole method is **perturbation theory**, and to perturb is an old word for to disturb. States and levels of $\hat H_0$ are the *undisturbed* ones.

What would you guess for the new energy, if you had one minute? The electron is spread over the box. In the left half the floor is low, in the right half it is high, and the cloud is the same on both sides. So on average the electron stands on a floor of 0.1 eV. The new level should be about $0.376 + 0.100 = 0.476$ eV.

This guess is the first tool of the chapter. It says: *leave the function as it was, and take the average of what is new.*

::: figure fig:nud-average {fig=q1-09-first-order-is-an-average width=1}
The guess as an area. Left: the cloud $\psi_1^2$ of the flat box. Middle: the tilt of the floor. Right: the product of the two. The area under it is 0.100 eV.
:::

::: law law:nud-first-order (First order) {evidence=xp:nud-stark lean="none: a statement about the slope of a level; planned for the Lean phase of the volume"}
A small disturbance $\hat H'$ changes the energy of a state $\psi_0$ that has its level for itself by
$$ E^{(1)} = \int \psi_0\,\hat H'\,\psi_0\,\mathrm{d}\tau, $$ {#eq:nud-first-order}
up to terms with the square of the disturbance. This is the average of the disturbance in the undisturbed state.
:::

The number in brackets, as in $E^{(1)}$, counts how often the disturbance comes in. "First order" means once. "Second order" means that the disturbance is multiplied by itself, so half the disturbance gives a quarter of the change. We write $E^{(0)}$ for the undisturbed energy.

Why is the guess right, and not only plausible? You have the reason from Chapter 7. A guess for the function that is a little wrong has an energy that is wrong only by the square of the error.

::: derivation der:nud-first-order (The average is the slope) {lean="none: the steps use law:gue-variational of Chapter 7; planned for the Lean phase of the volume"}
*Step 1. Put a knob on the disturbance.* Take $\hat H_0 + \lambda\hat H'$. At $\lambda = 0$ nothing is disturbed, and at $\lambda = 1$ we have the full disturbance. The lowest level is a curve $E(\lambda)$.

*Step 2. Keep the old function.* For each $\lambda$ the old function $\psi_0$ is a guess for the new problem. Its energy is
$$ \int\psi_0\,(\hat H_0 + \lambda\hat H')\,\psi_0\,\mathrm{d}\tau = E^{(0)} + \lambda\int\psi_0\,\hat H'\,\psi_0\,\mathrm{d}\tau. $$
In a graph against $\lambda$ this is a straight line.

*Step 3. No guess lies too low.* By Chapter 7 the curve $E(\lambda)$ lies on this line or below it, to the left of zero and to the right of it. At $\lambda = 0$ the two meet, because there $\psi_0$ is the right function.

*Step 4. A smooth curve that touches a line from below and does not cross it has the slope of the line there.* So near zero $E(\lambda)$ grows with the slope $\int\psi_0\hat H'\psi_0\,\mathrm{d}\tau$. That is @eq:nud-first-order.
:::

For a higher state step 3 does not hold, since the bound of Chapter 7 belongs to the lowest level. The law holds all the same. An error $\epsilon$ in the function costs $\epsilon^2$ in the energy for each state, up or down. The error is as small as the disturbance, so what we lose is of the second order.

The derivation gave us more than we asked for. For the lowest level the first guess is always *too high*. It is the energy of a trial function, and nothing else.

::: example ex:nud-bump (A bump in the middle)
*In the middle of the flat box the floor is raised by 0.5 eV, over a tenth of the length. How much does the lowest level rise?*

*The average.* The disturbance is 0.5 eV in the middle tenth and zero elsewhere. So its average is 0.5 eV times the chance to find the electron in the middle tenth.

*The chance.* The cloud of state 1 is $\frac{2}{L}\sin^2(\pi x/L)$. In the middle it is high, and the area over the middle tenth is 0.198. That is about twice the share of the length.

*The first order.* It gives $0.5 \times 0.198 = 0.099$ eV.

*The test.* The box with a bump can be solved with sines that are fitted together at the edges of the bump. The right change is 0.0947 eV. The first guess is 5 percent too large, and it lies above, as it must.
:::

::: figure fig:nud-add-a-bump {fig=q1-09-add-a-bump interactive=add-a-bump width=1}
A bump of growing height in the middle tenth of the box. The straight line is the first order, the curve is the right answer. For a bump of 0.1 eV you cannot see a difference. At 2 eV the first order gives 0.40 eV and the right answer is 0.33 eV.
:::

The curve in @fig:nud-add-a-bump bends down on both sides. A hole of 1 eV instead of a bump gives −0.198 eV in first order, and the right change is −0.218 eV. Why does it bend down, and never up? Keep the question for the next section.

## Where a bump matters {#sec:nud-where}

The first order asks one thing about the electron: how often is it where the disturbance is? So the same bump can matter much for one state and nearly nothing for another. @fig:nud-where has the middle bump and three states.

::: figure fig:nud-where {fig=q1-09-where-a-bump-matters width=1}
One bump and the clouds of the states 1, 2 and 3. State 2 has a node in the middle. Only 0.6 percent of its cloud lies on the bump, against 19.8 percent for state 1 and 18.6 percent for state 3.
:::

The bump of 1 eV lifts the level 2 by 6.5 meV and the levels 1 and 3 by about 190 meV. A chemist can use this. Chapter 2 put the electrons of a dye into a box. If you exchange one atom in the middle of the chain, you give the box a bump or a hole in the middle. States with a node there hardly feel it, and the others do. So the colour changes in a direction that you can predict (@exr:nud-dye).

And the tilt? Each cloud of the flat box is the same on the left and on the right. So the average of the tilt is 0.100 eV for *every* level. All levels go up by the same amount, no distance between two levels changes, and no line in the spectrum moves. In first order the whole tilt is only a floor that is 0.1 eV higher.

That cannot be all. If the floor is lower on the left, the electron should be on the left a little more often. But the first order never asked about this. It takes the old cloud and leaves it where it was.

::: pitfall pit:nud-old-cloud (The first order does not know the new cloud)
The energy up to the first order comes from the *old* function. So you cannot use it to say how the cloud has changed. Nor does a good first-order energy mean that the function has not changed. The error of the energy is the square of the change, and a square hides much (@fig:nud-error-moves).
:::

::: check chk:nud-first
1. The floor of a box is raised by 0.03 eV everywhere. What does the first order give, and what is the right answer?
2. A bump of 0.2 eV lies between $0.2L$ and $0.3L$ (@fig:nud-check-bump). In which of the three states does the level move most? Guess from the picture and then use the shares in the caption.
3. A friend computes the lowest level of a disturbed box in first order and gets 0.5012 eV. A computer gives 0.5033 eV. Which of the two has made a mistake?
4. An electron is in the lowest state. The left half of the floor goes up by 0.1 eV and the right half goes down by 0.1 eV. What is the first order?
:::

::: figure fig:nud-check-bump {fig=q1-09-check-bump width=1}
For question 2 of the check. A bump between 0.2 and 0.3 of the box, and the clouds of the states 1, 2 and 3. The shares of the clouds on the bump are 10.0, 19.4 and 10.0 percent.
:::

In question 4 the first order is zero. Is the change of the energy zero too?
