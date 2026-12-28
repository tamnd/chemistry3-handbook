---
title: Where the levels crowd
---

A band has a bottom, a top and a width. Is this all? It would be, if the levels were spread evenly between the two ends. They are not. You saw it with the corners on the circle: many at the bottom, many at the top, few in the middle. In a solid this matters, because the electrons fill the ladder from below, and what happens at the place where they stop depends on how many rungs there are.

## Turn the band on its side {#sec:rtb-on-its-side}

You need a ruler for this and no formula. Take the curve of the band. Put dots on it with equal steps in $k$, as the waves of the chain have equal steps. Now forget $k$. Look at the dots from the side, so that only their height is left.

::: figure fig:rtb-turned {fig=m2-07-band-turned-on-its-side width=1}
Forty waves of a chain. Left, the dots on the curve. Middle, their heights. Right, the number of levels in each step of energy.
:::

Where the curve is flat, many dots have almost the same height, and the lines crowd. Where the curve is steep, the dots are far apart in height, and the lines are thin on the ground. Count them in eight equal steps and you get 9, 4, 4, 3, 3, 4, 4, 9. The sum is 40, as it must be.

::: definition def:rtb-density-of-states (Density of states) {concept=density-of-states lean="none: a definition of a word, with nothing to prove"}
The **density of states** $g(E)$ says how many levels a solid has in a small step of energy at $E$, divided by the size of the step. We count for each atom, so its unit is 1/eV.
:::

The name is long and the idea is short: *a flat band is dense, a steep band is thin.* "State" is the word of physics for one orbital in its place on the ladder.

For the chain you can also get $g$ from @eq:rtb-band. The steeper the curve, the fewer levels, so $g$ goes as one over the slope. The slope of the cosine is a sine, and a sine at the height $E$ is a square root:

$$ \frac{g(E)}{g(\alpha)} = \frac{1}{\sqrt{1 - \left(\dfrac{E - \alpha}{2\beta}\right)^2}} $$ {#eq:rtb-crowd}

Exercise @exr:rtb-density-by-slope does this step by step.

::: example ex:rtb-crowd (How much denser near the end?)
*How many more levels does the chain have near $\alpha + 1.9\beta$ than in the middle, for the same small step of energy?*

*Put it in.* $(E - \alpha)/2\beta = 1.9/2 = 0.95$, and $0.95^2 = 0.9025$. So the ratio is $1/\sqrt{1 - 0.9025} = 1/0.3122 = 3.2$.

*Check.* At the middle, $E = \alpha$, the ratio must be 1, and it is. At the limits the root goes to zero, so $g$ shoots up. This is the flat end of the curve.

*Back.* In @fig:rtb-turned the lowest bar has 9 levels and the middle one 3. The ruler and the root tell the same story.
:::

::: figure fig:rtb-density {fig=m2-07-density-of-a-chain width=1}
The density of states of a chain. Energy goes up, as in all our drawings, so the curve lies on its side. The dark part is filled when each atom brings one electron.
:::

Does every solid have such horns at both ends? No. They belong to the chain, where the curve runs flat into its ends. In nets and in crystals there are many directions for a wave, the horns are washed out, and each solid has its own profile, with hills and valleys. The rule behind it stays: flat is dense.

## Fill it {#sec:rtb-fill}

Now the electrons go in, two to a level, from below. Say each atom brings one electron. A chain of $N$ atoms has $N$ levels with $2N$ seats, and $N$ electrons take half of them. The band is **half filled**, and the filling stops at $\alpha$, right in the middle.

The place where it stops has a name in physics, the *Fermi level*. Remember it as the water line. Below it all seats are taken, above it all are free. In a half-filled band the next free seat lies 20,000 times closer than the thermal energy (@ex:rtb-step), so the electrons at the water line can go up at any time. Chapter 8 makes a wire out of this.

::: check chk:rtb-half-filled
::: figure fig:rtb-check-filled {fig=m2-07-check-half-filled width=1}
A band with four lines. The dotted lines show at which share of the $k$ axis each one meets the curve: a quarter, half, three quarters, all.
:::

1. Up to which line is the band filled when each atom brings one electron?
2. Up to which line with one and a half electrons for each atom?
3. Line a lies much lower than halfway to line b. Yet it stands for a quarter of the seats. Why is there no conflict?
:::

## The lower half binds, the upper half pushes {#sec:rtb-bonding-below}

What does all this do for the piece of metal? Look again at the orbitals next to @fig:rtb-band-over-k. Near the bottom, neighbours have like signs, and the links bind. Near the top they have unlike signs, and the links push. In the exact middle a link does nothing. So the band is cut in two halves: a *bonding* half below $\alpha$ and an *antibonding* half above it.

Pour in electrons and watch the gain. At first each new electron goes into a level that binds, and the solid holds together better and better. This goes on until the bonding half is full. From there on, each new electron goes into a level that pushes, and it takes back what the others gave. When the whole band is full, nothing is left of the gain, just as with two helium atoms, where the second pair of electrons undoes the first.

::: figure fig:rtb-bonding {fig=m2-07-bonding-below width=1}
Left, the two halves of the band. Right, what each atom gains when the band fills. The most is gained at half filling, $4|\beta|/\pi$ for each atom.
:::

::: derivation der:rtb-gain (The gain at any filling) {lean="none: a sum over the levels of a model that turns into an integral, done by hand here"}
Each atom brings $n$ electrons, with $n$ from 0 to 2. They fill the levels from $ka = 0$ to $ka = \pi n/2$, and each level has two of them.

For each atom the energy below $\alpha$ is the mean over the waves:
$$ \frac{2}{\pi}\int_0^{\pi n/2} 2\beta\cos\theta\,d\theta = \frac{4\beta}{\pi}\sin\frac{\pi n}{2}. $$

*Test it.* For $n = 1$ it is $4\beta/\pi = 1.273\beta$, the number at which the rings settled (@ex:rtb-energy-settles). For $n = 2$ it is zero. For $n = 0.5$ it is $0.90\beta$: the first half electron brings 70 percent of all there is to gain.
:::

Is this more than a game with chains? Go to the periodic table and look for a row of metals that fill a band one electron after the other. From potassium to zinc, each metal has one more outer electron than the one before it. If the picture is right, the metals in the middle of the row should hold together best. A solid that holds together well melts late, so look at the melting points.

::: figure fig:rtb-melting {fig=m2-07-melting-points-of-a-row width=1}
Melting points of the metals from potassium to zinc [@robie1995]. Scandium has no value in our table, so its place stays empty.
:::

There is the hill. It starts at 336 K with potassium, goes to more than 2100 K at vanadium and chromium, and ends at 693 K with zinc. And there is a dent at manganese that the picture does not explain. We count this as a success with a warning. The picture has one orbital on each atom and one link, and a real metal of this row has an s and five d orbitals, and in some of them the electrons keep their spins parallel, as Chapter 10 will tell. A melting point is also not pure "holding together", because a liquid metal has bands too. The lab in @lab:rtb-melting-row lets you decide how much of the hill you give to the band.

One more case, because it is so neat. There are salts in which flat ions with a platinum atom in the middle stand on each other like plates. In the usual salt the platinum atoms are about 330 pm apart. The upper edge of the filled band there is made of orbitals that push the platinum atoms apart. Now take away about 0.3 electrons for each platinum. They leave from the *top*, that is, from the levels that push. What should happen? The plates should move closer, and so they do: the distances in such salts are 270 to 300 pm [@hoffmann1988]. Take electrons away, and the bond gets shorter. In a molecule you would call this odd. With a band and its two halves it is what you expect.
