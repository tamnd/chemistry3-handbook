---
title: A drop that stays
---

It rains against the window. Small drops land and stay where they are, for minutes, on a wall of glass. Then two of them meet, and the larger drop runs down and takes others with it. Why did the small ones stay? The balance of @sec:wtn-the-balance has no answer. On a perfect floor a drop would glide at the smallest push. So the window is not a perfect floor.

## A front and a back {#sec:wtn-front-and-back}

::: figure fig:wtn-drop-on-a-window {fig=p8-03-drop-on-a-window width=0.95}
A drop on a window, seen from the side. Its lower rim is steep, its upper rim is flat. One drop, one glass, and two angles.
:::

Look at such a drop from the side. Its weight pulls it down, and it has become crooked. Below it is fat, and the angle there is large. Above it is thin, and the angle there is small. *The rim stands still in both places.* So the same glass and the same water allow more than one angle. There is a whole range of angles at which the rim does not move.

::: definition def:wtn-hysteresis (Two limits of the angle) {lean="none: a definition of a measured quantity"}
A rim that moves out over dry solid has the *advancing* angle $\theta_\mathrm{a}$. A rim that draws back has the smaller *receding* angle $\theta_\mathrm{r}$. Between them the rim stays where it is. The difference $\theta_\mathrm{a}-\theta_\mathrm{r}$ is the **contact angle hysteresis**.
:::

You can measure both with a drop on a needle. Press more water in, and the drop first gets steeper and then begins to spread. Suck it back with the needle, and it first gets flatter and then begins to shrink.

| Solid | advancing | receding | difference | range of $\gamma\cos\theta_\mathrm{c}$, mN/m |
| -------------------- | ------------ | ------------ | ------------ | ------------------------ |
| acrylic glass | 77.6° | 60.7° | 17° | 15.6 to 35.5 |
| Teflon | 107.2° | 87.6° | 20° | −21.4 to 3.0 |
| nylon | 91.0° | 52.5° | 39° | −1.3 to 44.1 |

Table: Water at 22 °C on three plastics. Means of at most three pictures from [@saini2026]. The last column is computed.

So which angle is *the* contact angle? For real solids there is none. The angles of @sec:wtn-look-inside-the-water were advancing angles, and that should have stood beside them. It is good practice to give both.

## What holds the rim {#sec:wtn-what-holds-the-rim}

::: figure fig:wtn-pinned-rim {fig=p8-03-pinned-rim width=1}
Two things that hold a rim. On the left it stands at an edge of the floor, and it must become steeper before it can go over. On the right a spot of grease holds the water less than its surroundings, and the rim stops in front of it.
:::

Two things hold a rim, and each real floor has both. The first is *form*. At the edge of a scratch the floor bends down. A rim that wants to go on needs the right angle to the new direction of the floor, and so it must first get steeper. You know this from a glass that is filled to a little over its rim. The second is *dirt*. Where a spot of the floor is greasy, the water has less to win. The rim waits in front of it until the drop is steep enough. On the way back it is the other way round. A clean spot holds the water longer than its surroundings do.

Each scratch and each spot is a small step in the energy, and the drop needs a push to get over it. So the two angles are not a property of water and glass. They tell you how uneven the glass is. *The angle measures the solid, and its spread measures the disorder of the solid.*

## How large a drop can the window hold? {#sec:wtn-how-large-a-drop}

At the upper rim the glass holds the drop up, with $\gamma\cos\theta_\mathrm{r}$ for each metre of width. At the lower rim the drop is drawn down, with $\gamma\cos\theta_\mathrm{a}$. If the drop has the width $w$, the difference is

$$ F_\mathrm{hold} = k\,\gamma\,w\,(\cos\theta_\mathrm{r}-\cos\theta_\mathrm{a}). $$ {#eq:wtn-hold}

The number $k$ takes care of the form of the rim. In the simplest picture of a drop it is 1. Experiments find values from about 0.5 to a little above 1 [@stern2025]. We take 1 and remember that the answer may be wrong by half. The drop runs when its weight along the floor, $\rho V g\sin\alpha$, is larger than this. For a window $\alpha = 90°$.

::: example ex:wtn-window (A drop on a window)
A drop on a dusty window is 5.0 mm wide. It has 60° below and 30° above. How large may it be before it runs?

*Hold.* $\cos 30°-\cos 60° = 0.866-0.500 = 0.366$. So $F_\mathrm{hold} = 0.0727\times 5.0\times10^{-3}\times0.366 = \qty{1.33e-4}{N}$.

*Volume.* $V = F_\mathrm{hold}/(\rho g) = 1.33\times10^{-4}/(998\times9.81) = \qty{1.36e-8}{m^3}$. That is 14 mm³.

*Look back.* A cap of this width with an angle of 45° has 11 mm³, so it stays. A cap that is 6 mm wide has 19 mm³ and is held only up to 16, so it runs. You can check this in the next rain.
:::

Why does size decide? The weight grows as the cube of the width, and the hold grows only as the width. Make the drop twice as wide, and it is eight times as heavy and is held twice as well. So *each wall has a largest drop*, and there is always a small one that stays.

::: figure fig:wtn-stays-or-runs {fig=p8-03-stays-or-runs width=0.95}
The largest drop that a vertical wall holds, against the difference of the two cosines. Computed with $k = 1$ for a cap whose angle lies in the middle, for solids with about 80°. The points are three plastics with their own angles, measured in [@saini2026]. The band shows values of $k$ from 0.5 to 1.2.
:::

There is a fine test of this. On a smooth piece of silicon with a greasy layer, a drop of 50 mm³ began to glide when the floor was tilted by 8.6°, and a drop of 20 mm³ at 15.1°. A drop of 3 mm³ did not glide at all, not even on a vertical wall [@beitollahpoor2022]. The drop with two and a half times the volume needed only a little more than half of the slope.

And the lotus? A drop of 10 mm³ was pressed on a leaf and lifted off again. The leaf held it with 8 to 18 millionths of a newton at most [@ensikat2011]. That is a tenth to a fifth of the weight of the drop. A leaf that holds so little has nearly the same angle in front and behind. Then the bracket in @eq:wtn-hold is nearly zero, and the hold is nearly zero, too. *Drops run because the difference of the angles is small, and not because the angle is large.*

::: remark
**What does the edge cost?** A drop that glides has as much new edge in front as it gives back at the rear. On a perfect floor the bill is zero. On a real floor the rim jumps from step to step. At each jump a little water rushes on, and its energy becomes heat. The hold times the way is this heat. For the drop on the window it is about a tenth of a millijoule for each metre.
:::

::: check chk:a-drop-that-stays
1. A drop sits on a level floor and dries up. Its rim does not move for a long time. What happens to the angle on the way?
2. Water does not wet Teflon. Does a drop therefore run off easily? Use the table.
3. Two equal drops on a window join and make one round drop. By how much does the weight grow, and by how much the hold?
4. On a dirty window the rain leaves small drops, and on a clean window it leaves a thin film. Which angle has the cleaning changed, and in which direction?
:::
