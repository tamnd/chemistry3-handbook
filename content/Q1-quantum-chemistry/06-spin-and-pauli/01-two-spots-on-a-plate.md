---
title: Two spots on a plate
---

A beam of silver atoms flies through a magnet that is stronger on one side than on the other. Behind it stands a cold glass plate. You know from P1 what the plate shows: two lines, and nothing between them (@xp:orb-stern-gerlach). The one electron of silver that has no partner is a small magnet, and it answers the field in two ways only (@fig:spi-two-spots).

::: figure fig:spi-two-spots {fig=q1-06-two-spots width=1}
The experiment of Stern and Gerlach. The field between the poles is not even, so a small magnet is pulled to one side. Each atom lands in one of two places. Schematic, the spots are drawn too far apart.
:::

Silver has 47 electrons, and you could say that so many of them hide something. So the same experiment was done with the simplest atom. In 1927 Phipps and Taylor sent hydrogen atoms in their lowest state through such a magnet, and they found two spots as well [@phipps1927; @wikipediasterngerlach2026]. Hydrogen has one electron, in an orbital with $\ell = 0$ that has no magnet of its own (@fig:spi-spots-of-hydrogen). Nothing else is left that could do it.

::: figure fig:spi-spots-of-hydrogen {fig=q1-06-spots-of-hydrogen width=0.9}
What small magnets in all directions would give on the plate, and what a spin gives. Grey: all places between the two ends are filled evenly. Colour: two spots. Computed for one speed of the atoms and a beam of some width, not measured.
:::

::: law law:spi-half (Two answers for each direction) {evidence=xp:orb-stern-gerlach lean="none: a law of nature, tested by experiments with beams"}
Measure the spin of an electron along any direction. You get $+\tfrac12\hbar$ or $-\tfrac12\hbar$ along this direction, and never a value between them.
:::

"Any direction" is the strange part. Turn the whole magnet on its side, so that it asks "left or right" in place of "up or down". Again you get two spots. An atom has no arrow that points up, waiting to be looked at. If it had one, the magnet on its side would find the arrow standing across its field and pull at it neither way.

## Three magnets in a row {#sec:spi-three-magnets}

Take the atoms of the upper spot only, and send them through a second magnet like the first. All of them go up again. So the first magnet did something definite: it made atoms that are "up along $z$", and they stay so.

Now put a magnet between the two that asks along $x$, across the beam. Half of the atoms go to one side, half to the other. Take one side only and send it through the last magnet, which asks along $z$ (@fig:spi-magnet-after-magnet). You selected "up along $z$" at the start. But now half of the atoms go *down*.

::: figure fig:spi-magnet-after-magnet {fig=q1-06-magnet-after-magnet width=1}
Three magnets in a row. Each box asks along the direction that stands on it, and one of its two beams is stopped. The question along $x$ has wiped out the answer along $z$.
:::

"Up along $z$" and "up along $x$" are two facts that an electron cannot have at the same time. You have met this before with the place and the speed (Chapter 3).

## Two numbers for a spin {#sec:spi-two-numbers}

In Chapter 3 a state was a sum of other states, and the squares of the shares were the chances. For a spin there are only two answers along $z$. So two shares are enough:
$$ \text{spin} = a\,{\uparrow} + b\,{\downarrow}, \qquad a^2 + b^2 = 1 . $$ {#eq:spi-two-shares}
Here $\uparrow$ is the state "up along $z$" and $\downarrow$ is "down along $z$". The chance to find "up" is $a^2$. Draw $a$ to the right and $b$ upward, and the state is an arrow of length 1 on your paper. Up is the arrow $(1, 0)$, and down is $(0, 1)$.

Look at these two arrows. In the room, up and down are half a turn apart. On the paper they stand at a *right angle*. States that exclude each other always do so (Chapter 3). This little misfit between 180° and 90° gives the whole behaviour of the spin.

::: derivation der:spi-half-angle (The chance after a turn)
**What we want.** An atom is up along $z$. The next magnet asks along a direction that is turned by the angle $\theta$ away from $z$. How large is the chance for "up along this direction"?

**Step 1.** The state "up along the turned direction" is also an arrow on the paper. Call its angle on the paper $\alpha(\theta)$.

**Step 2.** No direction in space is special. So a turn by 20° must turn the arrow by the same amount wherever you start, and two turns by 20° must do as much as one by 40°. Then $\alpha$ grows evenly with $\theta$.

**Step 3.** A turn by $\theta$ = 180° leads from up to down, so $\alpha$ = 90° there. It follows that $\alpha = \theta/2$, and
$$ \text{up along } \theta \;=\; \cos\tfrac{\theta}{2}\,{\uparrow} + \sin\tfrac{\theta}{2}\,{\downarrow} . $$ {#eq:spi-half-angle}

**Step 4.** The chance is the square of the share that the two arrows have in common, $(1,0)$ and $(\cos\frac\theta2, \sin\frac\theta2)$:
$$ P_\uparrow = \cos^2\tfrac{\theta}{2} . $$ {#eq:spi-chance}

**Check.** Take the average over many atoms, with $+1$ for up and $-1$ for down. It is $\cos^2\frac\theta2 - \sin^2\frac\theta2 = \cos\theta$. This is exactly the shadow that a compass needle of length 1 throws on the turned direction. A single atom gives only $+1$ or $-1$, but a beam of many behaves as a magnet should.
:::

::: example ex:spi-turned-magnet (A magnet at 60 degrees)
Eight hundred atoms are up along $z$. The second magnet is turned by 60°. How many go up along its direction?

The chance is $\cos^2 30° = 3/4$. So about 600 go up and 200 go down. The average is $(600 - 200)/800 = 0.5$, and $\cos 60°$ is 0.5, too. At 90° it is half and half, as in the row of three magnets. At 180° nobody goes up.
:::

In @fig:spi-turn-the-magnet you can turn the magnet yourself. Watch the two arrows. The one in the room goes twice as fast as the one on the paper.

::: figure fig:spi-turn-the-magnet {fig=q1-06-turn-the-magnet width=1 interactive=turn-the-magnet}
Left: the direction of the second magnet in the room. Middle: the state on paper, at half the angle. Right: the shares of up and down. The printed page shows 60°.
:::

::: remark
**A full turn.** Turn the magnet once around, by 360°. You are back where you began, and each experiment gives the same result as before. But the arrow on the paper has made only half a turn. It is $(-1, 0)$, the state with a minus sign. No chance feels this sign, because a chance is a square. Still, a thing that needs *two* full turns to come back to itself is no small ball. The sign will be back in the next section, and there it has consequences.
:::

So what turns? Nothing that you could draw. In P1 you computed how fast a ball of the size of a proton would have to spin, and it came out at more than 500 times the speed of light (@ex:orb-spinning-ball, @fig:spi-is-no-ball). The word spin stays because the electron does carry angular momentum, $\tfrac12\hbar$ along each direction that you ask for. A picture of how it does that does not exist, and nobody needs one to compute with it. Two numbers will do.

::: figure fig:spi-is-no-ball {fig=q1-06-spin-is-no-ball width=0.85}
A picture that does not work, and what is left of the spin without it: two shares and two chances.
:::

::: remark
**Shares with an imaginary part.** We have turned the magnet only in one plane, from $z$ toward $x$. For directions out of this plane the shares $a$ and $b$ get imaginary parts, like the running waves of Chapter 3. The chances are then $|a|^2$ and $|b|^2$. This chapter gets along without them.
:::

::: check chk:spi-magnets
1. Atoms are up along $z$. The next magnet is turned by 120°. How many of 1000 go up along it?
2. Atoms leave the first magnet of @fig:spi-check-magnets up along $z$. The second one is turned by 60°, the third by 120°, and from each we keep the upper beam. How many of 1600 atoms are left at the end?
3. Now take the second magnet away. How many are left? What is strange about it?
4. A friend says: "Half of the atoms from the oven are up and half are down, and the magnet only sorts them." Which experiment of this section speaks against it?
:::

::: figure fig:spi-check-magnets {fig=q1-06-check-magnets width=1}
For questions 2 and 3. Three magnets, turned by 0°, 60° and 120°. The lower beam of each is stopped.
:::
