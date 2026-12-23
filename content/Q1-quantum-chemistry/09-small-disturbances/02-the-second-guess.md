---
title: The second guess
---

On the tilted floor the electron has a cheap side and a dear side. To be on the cheap side more often, its function must change. What can it change into? Chapter 3 gives the answer: every curve between the walls is a sum of the states of the flat box. So the new function is the old one with *a little of the other states* mixed in.

There are endlessly many other states. If you see an endless sum in front of you and want to close the book, do not. We take one single neighbour first. For the tilted box this gives 99.9 percent of the answer.

## One neighbour {#sec:nud-one-neighbour}

Take state 1 and add a little of state 2. In the left half both are positive, so they add up. In the right half state 2 is negative, so it takes something away. The cloud leans to the left, to the cheap side (@fig:nud-one-neighbour).

::: figure fig:nud-one-neighbour {fig=q1-09-one-neighbour-is-enough width=1}
Left: state 1 and a little of state 2, drawn with a share of 0.2 so that you can see it. Right: the cloud before (gray) and after (filled). It leans to the low side of the floor. In the tilted box the share is only 0.032.
:::

How much of state 2 is right? This is the problem of two functions from Chapter 7. You need the two levels, and you need the coupling, the area
$$ H'_{12} = \int\psi_1\,\hat H'\,\psi_2\,\mathrm{d}\tau. $$ {#eq:nud-coupling}
We call the distance of the two levels $D = E_2 - E_1$ and write $b$ for the coupling $H'_{12}$. The first order has moved both levels already. For the tilt it moves them alike, so we can leave it out here and count from the shifted levels.

::: derivation der:nud-one-neighbour (Two levels far apart) {lean="none: the root of a quadratic equation and its first terms; planned for the Lean phase of the volume"}
*Step 1. The exact answer.* Two levels with the distance $D$ and the coupling $b$ become two new levels. From the middle between them, each lies at the distance $\sqrt{(D/2)^2 + b^2}$ (@eq:eig-levels). So the lower level goes down by
$$ \sqrt{\left(\tfrac{D}{2}\right)^2 + b^2} - \tfrac{D}{2}, $$ {#eq:nud-exact-two}
and the upper one goes up by the same amount.

*Step 2. A small coupling.* Take $D/2$ out of the root. What is left is $\sqrt{1 + 4b^2/D^2}$. For a small $x$ the root of $1 + x$ is nearly $1 + \tfrac12x$ (@sec:apx-small-table), so
$$ \tfrac{D}{2}\left(1 + \frac{2b^2}{D^2}\right) - \tfrac{D}{2} = \frac{b^2}{D}. $$

*Step 3. The share.* The first row of the matrix equation says $E_1c_1 + bc_2 = Ec_1$ for the lower level, and the second says $bc_1 + E_2c_2 = Ec_2$. With $c_1$ nearly 1 and $E$ nearly $E_1$ the second row gives
$$ c_2 = -\frac{b}{D}. $$ {#eq:nud-share}
:::

So the shift is the *square* of the coupling, divided by the gap. Read both parts. The square says that the sign of the coupling does not matter. It decides only to which side the cloud leans. The gap says that a near neighbour matters more than a far one (@fig:nud-gap).

::: example ex:nud-tilted-floor (The tilted floor, second order)
*How far does the tilt of 0.2 eV push the lowest level of the box down, beyond the first order?*

*The coupling.* The area $\int\psi_1\,x\,\psi_2\,\mathrm{d}x$ is $-\frac{16L}{9\pi^2} = -0.1801$ nm for our box. The tilt is 0.2 eV per nm. So $b = -0.0360$ eV.

*The gap.* $D = 4E_1 - E_1 = 3 \times 0.3760 = 1.128$ eV.

*The shift.* $b^2/D = 0.001298/1.128 = 0.00115$ eV. It goes down, by 1.15 meV.

*The share.* $c_2 = 0.0360/1.128 = 0.032$. A measurement would find the electron in state 2 in 0.1 percent of all cases.

*All together.* The level lies at $0.37603 + 0.10000 - 0.00115 = 0.47488$ eV. The exact solution gives 0.47488 eV.
:::

The cloud has moved too. The average place of the electron went from 0.500 to 0.4885 nm, by 11.5 pm. That is $2c_2$ times the area in the example. So the place changes in step with the disturbance, and the energy with its square.

::: figure fig:nud-levels-push {fig=q1-09-levels-push width=1}
Two levels with a coupling push each other apart. The lower one goes down by $b^2/D$, and the upper one goes up by the same distance. The upper one gets the share with the other sign, and its cloud leans to the dear side.
:::

The upper level is worth a look in @fig:nud-levels-push. State 2 gets a bit of state 1 with the *other* sign. So its cloud leans to the high side of the floor, and its energy goes up. Two levels that are coupled always part.

## Half is paid back {#sec:nud-half}

The tilted box gains energy because the cloud goes to the cheap side. How much does it gain there? The average of the tilt falls by $2b^2/D$. But the level went down by $b^2/D$ only. Where is the other half?

It is paid for the mixing. A share of state 2 costs energy, because state 2 lies higher by $D$. The chance is $c_2^2 = b^2/D^2$, and times the gap this is $b^2/D$. So the account is
$$ \underbrace{-\frac{2b^2}{D}}_{\text{gained on the cheap side}} + \underbrace{\frac{b^2}{D}}_{\text{paid for the mixing}} = -\frac{b^2}{D}. $$ {#eq:nud-account}

You know this account from a spring. Hang a weight on it. The weight gives away energy, the spring takes half of it, and the other half is what you win. A cloud in its lowest state is such a spring, and the gap says how stiff it is. A large gap is a stiff cloud. Remember the half. It comes back in the next section.

::: figure fig:nud-gap {fig=q1-09-gap-and-coupling width=0.95}
The shift against the distance of the levels, for one coupling $b$. The curve $b^2/D$ of the second order runs to infinity when the levels come near. The exact shift stays finite and ends at $b$. At a distance of four couplings the two differ by 6 percent, and beyond it by less.
:::

## And all the others {#sec:nud-others}

Now let every state mix in. It costs one more thought and no new idea.

::: derivation der:nud-second-order (Each neighbour has its own knob) {lean="none: the lowest point of a parabola for each share; planned for the Lean phase of the volume"}
*Step 1. The guess.* Take $\phi = \psi_0 + c_1\psi_1 + c_2\psi_2 + \cdots$, where $\psi_0$ is the state that we ask for and all shares are small. They are of the size of the disturbance.

*Step 2. Its energy, up to the second order.* Each share $c_j$ brings two parts. It gains with the coupling, $2c_jH'_{j0}$, and it pays with the gap, $c_j^2\,(E_j - E_0)$. A product of two shares and a coupling is of the third order, and we leave it out. So
$$ E = E_0 + E^{(1)} + \sum_j\left[\,2c_jH'_{j0} + c_j^2\,(E_j - E_0)\right]. $$ {#eq:nud-knobs}

*Step 3. Turn each knob to its best place.* The brackets have nothing to do with each other. Each is a parabola in one share. Its slope $2H'_{j0} + 2c_j(E_j - E_0)$ is zero at
$$ c_j = -\frac{H'_{j0}}{E_j - E_0}. $$ {#eq:nud-shares}

*Step 4. Put it back.* The gain is twice the cost, and the bracket gives $-\lvert H'_{j0}\rvert^2/(E_j - E_0)$.
:::

::: law law:nud-second-order (Second order) {evidence=lab:nud-soft-atoms lean="none: a statement about the curvature of a level; planned for the Lean phase of the volume"}
The energy of a state 0 that has its level for itself changes in second order by
$$ E^{(2)} = -\sum_j \frac{\lvert H'_{j0}\rvert^2}{E_j - E_0}, $$ {#eq:nud-second-order}
where the sum runs over all other states $j$.
:::

For the lowest state this is the best guess of Chapter 7 with tiny steps. For a higher state we do not look for the lowest place. We look for the place where the slope is zero, and the result has the same form. Then some of the gaps are negative.

::: figure fig:nud-all-others {fig=q1-09-all-the-others width=1}
What each state adds to the second order of the lowest level, for the tilt (left) and for the bump of 1 eV in the middle (right). The tilt couples state 1 only to the even states, and the first of them does all the work. The bump couples it only to the odd ones, and here the sum is slower.
:::

Look at the two sides of @fig:nud-all-others. In the tilted box state 2 gives 1.1505 meV, state 4 gives 0.0015 meV and state 6 nearly nothing. With the narrow bump the parts are 12.2, 3.6 and 1.5 meV for the states 3, 5 and 7. A narrow bump needs a narrow dent in the cloud, and for that you need quick waves. So the sum converges slowly, and one neighbour is not enough: it gives two thirds. The word "near" in "near neighbours matter more" is only half of the rule. The other half is the coupling.

Some couplings are zero, and you can see it without a computation. The tilt has one sign to the left of the middle and the other sign to the right, if you count from its average. The states 1 and 3 are both the same on the left and on the right. In the product the two halves cancel. So the tilt does not couple 1 with 3. Nothing in this argument needs a number.

## Always down {#sec:nud-always-down}

What sign has the second order? The numerators are squares, so only the gaps count. For the lowest state each neighbour lies above, and each gap is positive. So *the second order lowers the lowest level, whatever the disturbance is* (@fig:nud-always-down).

::: figure fig:nud-always-down {fig=q1-09-always-down width=0.9}
Each neighbour pushes a level away from itself. For the lowest level all neighbours push from above, so it goes down. The level in the middle is pushed from both sides.
:::

This answers the question about the bump. The straight line of the first order is the slope at zero. The second order bends the curve down, for a bump and for a hole. And it fits to Chapter 7, which said that the first guess is too high.

::: example ex:nud-level-two (A level with neighbours on both sides)
*What does the tilt of 0.2 eV do to level 2 of the box, in second order?*

*From below.* State 1 lies at the distance −1.128 eV, and the coupling is −0.0360 eV. So it gives $+1.150$ meV.

*From above.* State 3 lies at $9E_1$, so its gap is $5E_1 = 1.880$ eV. The coupling of 2 and 3 is −0.0389 eV. It gives $-0.0389^2/1.880 = -0.805$ meV.

*Together.* State 5 adds −0.002 meV. The sum is $+0.343$ meV. Level 2 goes *up*, because the neighbour below it is nearer. The exact solution gives +0.343 meV.
:::

::: check chk:nud-second
1. A coupling of 0.02 eV joins two levels that are 0.5 eV apart. How far does each level move? What becomes of the shift if the disturbance is three times as strong?
2. In @fig:nud-check-sign a level has one neighbour above and one below. The couplings are the same. Does the level go up or down?
3. The sign of the tilt is turned round, so that the low side is on the right. What changes: the first order, the second order, the cloud?
4. "The second order of the second-lowest level must be positive." Is this right?
:::

::: figure fig:nud-check-sign {fig=q1-09-check-sign width=0.8}
For question 2 of the check. The level in the middle has a neighbour 1 eV below it and one 2 eV above it, and the same coupling of 0.1 eV to both.
:::

You have the tool now. Let us take it to an atom.
