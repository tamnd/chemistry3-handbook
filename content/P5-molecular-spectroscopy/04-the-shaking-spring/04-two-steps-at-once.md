---
title: Two Steps at Once
---

In a perfect spring with a straight dipole, two steps at once are forbidden. Yet the line stands there, at 5668 cm⁻¹. In Chapter 2 you computed how strong it is. Now you can say why it is there at all, and why the weakest lines of this kind are the ones that we can see with our own eyes.

## Two cracks in the door {#sec:shk-two-cracks}

::: definition def:shk-overtone (Overtone) {lean="none: a definition"}
An **overtone** of a bond is a band that takes the shaking up by two or more steps at once, with one photon.
:::

The word comes from music. A string that sounds a note also sounds, more softly, notes with twice and three times the frequency. The picture has a limit. The overtones of a string are *there*, together with the ground tone, in one swing of one string. The overtones of a molecule are jumps to another state, one photon for each jump. And they do not stand at exactly twice and three times the first line.

The rule of one step had two assumptions, and both are nearly right.

- *The spring is not perfect.* The shapes of the states in a crooked valley are not the shapes of the spring. State 2 has a little of state 1 in it. So the way from 0 to 2 borrows from the open way from 0 to 1.
- *The dipole is not a straight line.* If the curve of the dipole bends, the integral gets a part with $(R - R_\mathrm e)^2$. This part opens the way over two steps, also in a perfect spring.

@fig:shk-two-steps shows the arrow and the two cracks. In a real bond both are at work, and they can add up or cancel.

::: figure fig:shk-two-steps {fig=p5-04-two-steps-at-once width=1}
The way from the lowest rung to the third one, and what opens it: a crooked valley, or a bent dipole.
:::

## A ladder of weakness {#sec:shk-weaker}

Each further step costs dearly. @fig:shk-weakness shows the areas for hydrogen chloride, which you know from @lab:jmp-how-forbidden. From one step to two the band gets 41 times weaker, from two to three 130 times, and from three to four 260 times.

::: figure fig:shk-weakness {fig=p5-04-ladder-of-weakness width=1}
The area of the bands of hydrogen chloride for one to four steps, on a scale of powers of ten, and the place of each one. From the sums over the lists of ExoMol.
:::

This has a side that is useful. A strong band takes all of its light in a thin layer. In a thick layer nobody can say more than "it is black". A weak band goes deep into a sample. So people who measure the water in grain, or fat in milk, often use light between 800 and 2500 nm. There stand overtones, and the light goes through millimetres and centimetres.

## The blue of water {#sec:shk-blue-of-water}

Now go up the ladder of the O-H bond in water. Liquid water has humps in its absorption at 1453 nm and 976 nm, a hump near 750 nm, and two shoulders near 606 and 515 nm [@kou1993; @pope1997]. Turn the wavelengths into wavenumbers, and count.

| Steps $n$ | Place, nm | $\tilde\nu_n$, cm⁻¹ | $\tilde\nu_n/n$, cm⁻¹ | Light left after 1 cm |
| ------ | ------------ | ------------ | ------------ | ------------ |
| 2 | 1453 | 6880 | 3441 | nothing (10⁻¹⁴) |
| 3 | 976 | 10,250 | 3415 | 61 % |
| 4 | 750 | 13,330 | 3333 | 97 % |
| 5 | 606 | 16,500 | 3300 | 99.7 % |
| 6 | 515 | 19,420 | 3236 | 99.96 % |

The numbers in the fourth column fall slowly, as @eq:shk-per-step says. They lie on a line to about one percent. So one bond makes all five bands. The fourth, fifth and sixth rung stand in the visible, in the red, in the orange and in the green.

::: figure fig:shk-blue {fig=p5-04-blue-of-water width=1}
How much light pure water takes, for each metre of the way. Points: measured values. The line is drawn to guide the eye. The numbers name the steps of the O-H bond.
:::

::: example ex:shk-deep-pool (What is left after five metres?)
Pure water has the absorption 0.0092 per metre at 450 nm, in the blue, and 0.340 per metre at 650 nm, in the red [@pope1997]. After the way $\ell$ the share $\mathrm e^{-\alpha\ell}$ is left.

*After one metre:* 99 % of the blue and 71 % of the red.

*After five metres:* 95.5 % of the blue and 18 % of the red.

*After twenty metres:* 83 % of the blue and 0.1 % of the red.

*Look back.* A glass of water is 6 cm wide. It takes 2 % of the red light. Nobody sees that.
:::

This is the answer to the question of the opening. The red has gone into the shaking of O-H bonds, by four, five and six steps at once. (Lists of the bands share the steps out between the two stretches of the molecule. Then the band near 740 nm has four steps of O-H, one of one stretch and three of the other. The band at 660 nm is a mixture: four steps of O-H and one step of the bend [@wikipediawatercolor2026]. Two bonds that share one oxygen are not two lonely springs, as Section 5 and Chapter 6 tell.)

Why do so few things have their colour from this? Most bonds between heavy atoms have small steps. C=O would need eight steps or more to reach the red, and so many steps at once leave hardly anything. Only a light atom on a stiff spring gets to the visible with four. And only something that is there in metres shows it.

## A test with heavy water {#sec:shk-heavy-water}

If the story is true, then it must break when you change the mass. In heavy water, $\ce{D2O}$, the electrons are the same, and the bond O-D is the same spring. Its mass is nearly twice as large. All steps shrink to 0.73 of their size. Then the four steps that stand near 750 nm must move to about 1000 nm, out of the visible. What moves into the red is a jump over six steps, and it is far weaker.

::: figure fig:shk-heavy {fig=p5-04-heavy-water-is-clear width=1}
The places of the steps of O-H and of O-D, computed with two constants. The strip of colours is the visible light. Four steps of O-H stand at its red end. Four steps of O-D are far outside.
:::

So a long tube of heavy water should have no colour. This is what is reported [@wikipediawatercolor2026]. A dye could not do this. An electron does not care much whether the nucleus next to it is heavy or light. A shake does.

::: check chk:shk-visible-or-infrared
Four bonds in four molecules have the steps of @fig:shk-check-visible. Take the shrinking of the steps into account.

1. Which of the four overtones can a human eye see, if the layer is thick enough?
2. Which one is the weakest, if each further step costs a factor of a hundred?
3. Why is a colour from an overtone always a pale one?
:::

::: figure fig:shk-check-visible {fig=p5-04-check-visible-or-infrared width=1}
For the question. The constants are rounded, and the names are left out.
:::

## Lines from higher rungs {#sec:shk-hot}

Up to now all lines started from the lowest rung. In a hot gas some molecules stand on the next one.

::: definition def:shk-hot-band (Hot band) {lean="none: a definition"}
A **hot band** is a band that starts from a shaking state above the lowest one.
:::

In a perfect spring a hot band would hide exactly under the strong line. In a real one it stands a little lower, by $2\,\tilde\omega_\mathrm ex_\mathrm e$. For $\ce{HCl}$ that is 2782 in place of 2886 cm⁻¹.

::: example ex:shk-hot-share (How many start higher up?)
The share of the second rung, compared with the lowest one, is $\mathrm e^{-hc\tilde\nu_1/k_\mathrm BT}$. For $\ce{HCl}$ at 298 K the exponent is $2886/207.1 = 13.9$, and the share is one in a million. At 1500 K it is $2886/1043 = 2.77$, and one molecule stands on the second rung for each 16 on the lowest. In $\ce{CO}$ at 2300 K there is one for each four.

*Look back.* A hot band is a thermometer that you do not have to touch. The ratio of two bands gives the temperature of a flame or of a star.
:::

::: figure fig:shk-hot {fig=p5-04-hot-molecules-show-more width=1}
The band of carbon monoxide at 298 K and at 2300 K, computed from its constants. At the high temperature a second and a third band stand under the first, each one moved to the left. The fine lines are smeared out.
:::

Hot molecules also send out the light of these bands, each one with its own colours. A flame glows in the infrared at the places where its gases have their bands. Nitrogen in the same flame does not.
