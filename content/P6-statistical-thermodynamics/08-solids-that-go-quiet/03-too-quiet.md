---
title: Too quiet
---

The coldest point of diamond did not fit. It was one point of an old series, and one could shrug. So go to a solid that was measured far down into the cold: copper.

## A test that fails {#sec:qui-too-quiet}

Fix the step of copper at 100 K. There the heat is 16.0 J/(K mol), and this gives $\theta_\mathrm{E}$ = 236 K. Now go down.

| $T$ in K | from one step, J/(K mol) | measured, J/(K mol) | measured / one step |
| ---: | -----------: | --------: | --------: |
| 100 | 16.0 | 16.0 | 1 |
| 50 | 5.04 | 6.12 | 1.2 |
| 20 | 0.0261 | 0.448 | 17 |
| 10 | 0.00000078 | 0.0486 | 62,000 |

Table: Copper in the cold. "Measured" is the part of the atoms: the small part of the electrons is taken off as in @sec:low-third-power. The numbers go back to [@nsrds1968].

::: figure fig:qui-too-quiet {fig=p6-08-too-quiet width=1}
Dots: the heat of the atoms in copper [@nsrds1968]. Falling line: one step of 236 K. Straight line: a third power of $T$. On both axes each mark is ten times the one before.
:::

At 10 K the model is wrong by a factor of 60,000. Where does its number come from? The exponent does it. At 10 K the first step costs 23.6 $kT$, so of $10^{11}$ springs only six are off the ground. A crystal made of equal springs would be nearly dead at 10 K. Real copper goes quiet too, but *slowly*. In @fig:qui-too-quiet its points lie on a straight line of the slope three.

So there must be steps in copper that cost much less than 236 K. Where are they?

::: pitfall pit:qui-good-fit (A good fit in the wrong place)
One step fits copper between 100 and 300 K. This does not make it a true picture of the crystal. In the warm, any set of steps gives $3R$ in the end, so the heat cannot tell them apart. A model is tested where its rivals say something else, and here this is in the cold.
:::

The author knew it. In 1907 he wrote that his assumption is a rough one: atoms are not independent, and other frequencies must be there as well [@einstein1907].

## Neighbours shake together {#sec:qui-together}

Look at the picture that we used. One atom shakes, and its neighbours stand still like walls. But the neighbours are atoms too. They give way, they push the next ones, and so the shake runs through the crystal.

Take a row of ten balls with springs between them, and a wall at each end (@fig:qui-together). Now let all balls move to the right for a while, and then all to the left. Each spring between two balls is hardly stretched, because its two ends move nearly together. So there is hardly a force that brings the balls back, and the motion is slow. Next let each ball move against its neighbours. Now each spring is squeezed or pulled from both sides. The force is large, and the motion is fast.

::: figure fig:qui-together {fig=p6-08-neighbours-shake-together width=1}
A row of ten balls and eleven springs. Above: all balls move together, and the springs hardly change. Below: neighbours move against each other, and each spring is pulled or squeezed. The arrows show the way of each ball from its place.
:::

A motion in which all balls swing with the same frequency we call a *tone*. A guitar string has such tones as well: one long wave, then two halves, then three. The row of ten balls has ten of them, and no more. A wave needs at least one ball for each half of it.

::: figure fig:qui-row {fig=p6-08-row-of-balls width=1 interactive=row-of-balls}
Four of the ten tones of the row. To make the way of the balls visible, it is drawn upwards and downwards. The frequency stands beside each one, in units of the slowest tone. In the moving figure you choose the tone.
:::

The slowest tone of @fig:qui-row has only a seventh of the frequency of the fastest one. And the row is short. In a row of a thousand balls the slowest tone is 640 times as slow as the fastest one.

::: law law:qui-count-tones (No shake is lost) {lean="none: a count of coordinates; a set of n linear equations has n solutions"}
A crystal with $N$ atoms has $3N$ tones, as many as there were springs for single atoms. The tones do not disturb each other as long as the shakes are small. Each tone with the frequency $\nu$ is a ladder with the step $h\nu$.
:::

This is the count of @law:stp-count-motions. For a large crystal the six motions of the whole block do not matter. So the hot limit is safe: $3N$ ladders that are all awake give $3R$ for one mole of atoms, whatever their steps are.

## Long waves are cheap {#sec:qui-long-waves}

Now the cold is no puzzle any more. The step of a tone is $h\nu$. Slow tones have small steps. When $kT$ is small, the fast tones sleep, but the slowest ones are still awake.

::: figure fig:qui-long-waves {fig=p6-08-long-waves-are-cheap width=1}
Left: one step for all atoms, higher than $kT$. Right: the ladders of six tones of a crystal, from slow to fast. The slow ones have many steps below $kT$.
:::

You can hear such tones. Sound is a long wave in a crystal, with a wavelength of centimetres or metres. A bell rings with one of the slowest tones of its bronze, and it costs so little that a small knock starts it.

A crystal at 10 K is therefore not dead. It is like an orchestra in which the high instruments have stopped. The low ones play on.

You know already how the count must end. Volume P3 showed that the heat of a cold crystal goes with the third power of the temperature, for benzoic acid and for copper (@sec:low-third-power). There it was a rule from measurements. @fig:qui-recall has the line of copper once more. If you draw $C_p/T$ against $T^2$, a third power gives a straight line, and the electrons give the height at which it starts. The next section gets the 3 from a count.

::: figure fig:qui-recall {fig=p6-08-recall-t-cubed width=1}
Copper between 1 and 5 K [@nsrds1968], drawn as in Volume P3. The slope belongs to the atoms and the height at 0 K to the electrons.
:::

::: check chk:qui-which-wave
@fig:qui-check-wave shows four tones of the row of ten balls. *(a)* Order them by the energy of their first step, the cheapest first. *(b)* The slowest tone has a step of 40 K, and the crystal is at 100 K. A tone is half awake when $T$ is a third of its step. Which of the four are more than half awake?
:::

::: figure fig:qui-check-wave {fig=p6-08-check-which-wave width=1}
Four tones of ten balls, in no order. The number of half waves tells you the tone.
:::
