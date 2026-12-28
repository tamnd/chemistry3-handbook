---
title: Heavy Water Tells If You Are Right
---

A friend draws a curve through three points and says: "It fits!" You are not surprised. Now she covers a fourth point with her hand and says where it must be. If she is right, you begin to listen. In this section you cover six points with your hand.

## Three springs from three lines {#sec:nmd-three-springs}

Water has three dances. So three lines can give three springs: $k$ for each bond, $k_{12}$ between the two bonds, and $k_\theta$ for the angle (@fig:nmd-water-springs).

::: figure fig:nmd-water-springs {fig=p5-06-three-springs-of-water width=1}
Three springs of water and their numbers. The spring of the angle is measured in aJ for one radian squared. An attojoule (aJ) is 10⁻¹⁸ J.
:::

The molecule has a middle line. The dance against each other changes its sign when you exchange the left and the right side, and the other two do not. So this one cannot mix with the others, and it has a formula of its own. For the other two we get a sum and a product. For an angle of 104.5° (@exr:nmd-two-sums shows where it comes from):

$$ \begin{aligned} \lambda_3 &= (k - k_{12})\,b, \\ \lambda_1 + \lambda_2 &= (k + k_{12})\,a + 2q\,b, \\ \lambda_1\lambda_2 &= 2\,(k + k_{12})\,q\,c. \end{aligned} $$ {#eq:nmd-water}

Here $q = k_\theta/R^2$ is the spring of the angle in N/m, and $R$ is the length of the bond. The numbers $a$, $b$ and $c$ hold only masses:
$$ a = \frac1{m_\ce{H}} + \frac{1+\cos\theta}{m_\ce{O}}, \qquad b = \frac1{m_\ce{H}} + \frac{1-\cos\theta}{m_\ce{O}}, \qquad c = \frac1{m_\ce{H}^2} + \frac2{m_\ce{H}m_\ce{O}}. $$ {#eq:nmd-abc}

| | $a$ | $b$ | $c$ |
| --- | ---: | ---: | ---: |
| with H (1.00783 u) | 1.03911 | 1.07041 | 1.10861 |
| with D (2.01410 u) | 0.54337 | 0.57467 | 0.30859 |

::: example ex:nmd-water-three-springs (The springs of water)
The lines are 3656.65, 1594.59 and 3755.79 cm⁻¹ [@nistwatervib2026]. The bond is 95.8 pm long [@nistgeometry2022]. How stiff are the springs?

A guess first. Is the angle stiffer or softer than the bond?

The sum. Divide each line by 130.279 and square it: $\lambda_1$ = 787.8, $\lambda_2$ = 149.8 and $\lambda_3$ = 831.1.

- The dance against each other gives $k - k_{12} = 831.12/1.07041 = 776.4$ N/m.
- Call $p = k + k_{12}$. Then $1.03911\,p + 2.14082\,q = 937.6$ and $p\,q = 118{,}027/2.21722 = 53{,}232$. These two equations have the solution $p$ = 757.6 and $q$ = 70.3 N/m.
- So $k = 767$ N/m and $k_{12} = -9$ N/m. And $k_\theta = qR^2 = 70.26\ \text{N/m} \cdot (95.8 \times 10^{-12}\ \text{m})^2 = 0.645$ aJ/rad².

*Look back.* The spring of the angle is eleven times softer than the one of the bond. That is why a bend lies lower than a stretching, in water and in nearly every molecule. And $k_{12}$ is small and has a *minus* sign: when one bond gets longer, the other one wants to get a little longer, too. Try it as before and take one H atom away. The bond of the piece that is left, OH, is 97.0 pm long at the lowest point of its valley [@huberherzberg2026], and that of water is 95.8 pm. The sign fits again.
:::

Two equations with a square have two solutions. The other one is $p$ = 144.8 and $q$ = 367.7 N/m. It would make the angle nearly as stiff as the bond, and the two bonds would pull at each other with two thirds of the force of a whole bond. We have thrown it away because it is absurd, and @exr:nmd-other-solution throws it away with a measured line.

There is a more serious doubt. How do we know that 3656.65 is the dance *in step* and 3755.79 the one against each other? If you exchange the two, you get springs as well: 768 and *plus* 32 N/m, with the same angle. Both sets give the three lines of water exactly. The lines of water cannot decide between them.

## Turn the page {#sec:nmd-turn-the-page}

But heavy water can. In $\ce{D2O}$ both H atoms are replaced by D. The nucleus of D has a neutron more. The electrons do not notice it, and the springs are made by the electrons. So the springs are the same, and only the table of masses is new.

Do this now with a pencil, before you read on. Take $p$ = 757.6, $q$ = 70.26 and $k - k_{12}$ = 776.4 N/m and the second row of the table. Write your three lines down.

::: example ex:nmd-heavy-water (The forecast)
$$ \lambda_3 = \qty{776.4}{} \cdot \qty{0.57467}{} = \qty{446.2}{}, \qquad \lambda_1 + \lambda_2 = \qty{492.4}{}, \qquad \lambda_1\lambda_2 = \qty{32850}{} . $$
Two numbers with this sum and this product are 412.8 and 79.6. The wavenumbers are $130.28\sqrt\lambda$: 2647, 1162 and 2752 cm⁻¹.

And this was found [@nistwatervib2026]: 2671.46, 1178.33 and 2788.05 cm⁻¹. All three forecasts are right within 1.4 percent.

With the exchanged set of springs the forecast is 2679, 1162 and 2719. The two upper lines would then be 39 cm⁻¹ apart. Found are 117, and our first set says 105. So the first set is right: in water the dance in step is the lower one.
:::

Compare this with your prediction at the start of the chapter. The three lines fall by the factors 1.369, 1.353 and 1.347. If only H and D moved, each factor would be $\sqrt{2.01410/1.00783} = 1.414$. The oxygen moves a little, too, and its mass has not changed. So the lines fall a bit less, and not all by the same factor.

::: figure fig:nmd-forecast {fig=p5-06-forecast-of-heavy-water width=1}
Nine lines. The upper three were used to find the springs. The other six were foretold and are measured [@nistwatervib2026].
:::

::: figure fig:nmd-forecast-line {fig=p5-06-forecast-against-finding width=1}
Forecast against finding. On the line both are equal. The small picture shows by how many percent each forecast is off.
:::

Which part of this success is due to the springs? Be strict. For the dance against each other the spring falls out of the ratio, as in carbon dioxide: $\sqrt{1.07041/0.57467} = 1.365$, whatever the spring is. This line tests only the picture of the motion. The other two lines test the springs as well.

## Half heavy water {#sec:nmd-hod}

Exchange only *one* H atom. The molecule HDO has no two equal sides any more. The same springs now give 1395, 2697 and 3709 cm⁻¹. Found are 1402.20, 2726.73 and 3707.47 [@nistwatervib2026].

Look at the two upper lines and at their motions (@fig:nmd-half-heavy). In the dance at 2727 cm⁻¹ the O-D bond has 99.7 percent of the stretching. In the dance at 3707 cm⁻¹ the O-H bond has 99.8 percent. Now each bond has a line nearly of its own!

::: figure fig:nmd-half-heavy {fig=p5-06-half-heavy-water width=1}
The stretching dances of water and of half heavy water. The arrows are computed with the springs of @fig:nmd-water-springs and drawn about ten times too long. The places in cm⁻¹ are measured.
:::

What has happened? In ordinary water the two bonds have the same tone, so each one takes up the swinging of the other. In HDO their tones are 1000 cm⁻¹ apart. The O-D bond is pushed in a beat that is much too fast for it, and it stays nearly quiet. The coupling is still there, but it finds no partner.

This answers the question at the start of the chapter. The line of an O-H bond that is left in peace stands at 3707 cm⁻¹. In the steam of ordinary water the coupling has split it in two, one line 51 cm⁻¹ lower and the other 48 cm⁻¹ higher.

## Why always a little too low? {#sec:nmd-one-percent}

Five of the six forecasts are too low, most of them by about one percent. A mistake that goes nearly always to the same side has a reason. Our springs pull in proportion to the stretching. A real bond gets tired (Chapter 4), and a light atom swings farther than a heavy one. So H feels the tired part of the bond more than D does.

::: figure fig:nmd-tired {fig=p5-06-why-one-percent width=1}
The valley of the O-H bond with the lowest level and the first step, for H and for D. The dashed curve is a spring that never gets tired. The two arrows show how much each step has lost.
:::

::: example ex:nmd-what-is-one-percent (The one percent, worked out)
The free piece OH has been measured well. A spring that never gets tired would put its line at 3737.8 cm⁻¹, and the correction for getting tired is 84.88 cm⁻¹ [@huberherzberg2026]. How wrong is a forecast for OD if you do not know about the correction?

*For H:* the first step is $3737.8 - 2 \cdot 84.88 = 3568.0$ cm⁻¹. The loss is 4.5 percent.

*For D:* the reduced mass is larger by the factor 1.887. The pure spring falls by $\sqrt{1.887} = 1.3736$ to 2721.1, and the correction falls by 1.887 to 44.99. The first step is 2631.2 cm⁻¹. The loss is only 3.3 percent.

*The forecast without this knowledge:* $3568.0/1.3736 = 2597.5$ cm⁻¹. It is 1.3 percent too low.

*Look back.* This is the size of the mistake in @ex:nmd-heavy-water. The springs that we found are a little too soft, because they were made from lines of tired bonds.
:::

::: figure fig:nmd-check-isotope {fig=p5-06-check-isotope-shift width=1}
For the check: the dances of carbon dioxide. Which of them move when the carbon atom gets heavier?
:::

::: check chk:nmd-isotope (Check yourself)
1. In @fig:nmd-check-isotope the carbon-12 atom is replaced by carbon-13. Which line stays, which ones move, and to which side?
2. A model has three springs and fits three lines exactly. How much does this prove?
3. In which molecule is the O-H stretching nearly a matter of one bond, in $\ce{H2O}$ or in HDO, and why?
4. You use springs from the lines of light water for tritium water, $\ce{T2O}$. Will your forecast be too high or too low?
:::
