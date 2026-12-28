---
title: The Saddle That Turns
---

## A ball that cannot stay {#sec:msp-saddle}

Put a small ball on a saddle, in the middle. It rolls off to the left or to the right. Along the back of the horse it would stay, because there the ground rises on both sides. Across the back the ground falls.

Now turn the saddle, slowly at first. The ball still rolls off. Turn it faster. At the right speed something strange happens: the ball stays. It trembles around the middle and does not fall.

::: figure fig:msp-turning-saddle {fig=a3-10-turning-saddle width=1}
A ball on a saddle. When the saddle stands still, the ball rolls off. When it turns at the right speed, each push outwards is followed by a push inwards before the ball is gone.
:::

Wolfgang Paul had such a disc with him when he gave his lecture for the Nobel Prize in 1989. A few turns in each second were enough for a steel ball [@paul1989]. It is worth asking why. While the ball starts to roll down, the ground under it changes. A moment later the place where it stands rises towards the outside, and the ball comes back. Before it gets far on this side, the ground has changed again.

Two things matter: how fast the saddle turns, and how quickly the ball gets away. In a field a heavy ion needs more time to get going, because it is slow to react. A light one is gone at once. So the same swing can hold one ion and lose another. This is the whole idea of the four rods.

## Four rods and two voltages {#sec:msp-rods}

Look along the tube, so that you see the ends of the four rods. The rods that face each other are connected. The pair on the left and right gets a voltage, and the pair above and below gets the same voltage with the opposite sign.

For a positive ion in the middle, a positive pair pushes back from both sides: in this direction it lies in a valley. The negative pair pulls: in the other direction it lies on a ridge. Together this is a saddle. If the voltages stand still, the ion hits one of the negative rods soon.

::: figure fig:msp-rods-at-four-moments {fig=a3-10-rods-at-four-moments width=1}
Four moments of one swing, seen along the tube. The arrows show the force on a positive ion: inwards from the rods with plus, outwards to the rods with minus. After half a swing the two pairs have changed their parts.
:::

So the instrument lets them change their parts, 1.5 million times in one second for the numbers of this chapter. The ion flies through the tube along the rods, slowly enough to feel more than a hundred of these swings, and it trembles around the middle.

::: definition def:msp-quadrupole (Quadrupole) {lean="none: the name of a part"}
A **quadrupole** is a set of four rods side by side. Rods that face each other have the same voltage, and the two pairs have opposite voltages. A steady voltage $U$ and a swinging voltage with the height $V$ are added in it.
:::

What is the steady voltage good for? Take the pair on the left and right first. There $U$ is positive. It pushes the ion back to the middle, and only the swing can drive it out. Light ions follow the swing with large steps and hit these rods. So this pair throws out what is *too light*.

Now take the pair above and below. There the steady voltage is negative, and it pulls the ion outwards all the time. Only the swing can bring it back. A heavy ion follows the swing with small steps, and these are too weak to hold it. So this pair catches what is *too heavy*.

Between the two there is a narrow gap for one kind.

::: figure fig:msp-three-ions-three-paths {fig=a3-10-three-ions-three-paths width=1 interactive=ramp-both-voltages}
Three ions between the same rods, computed. Above, the distance to the left or right. Below, the distance up or down. The lightest one hits a rod after two swings, on the side. The heaviest one hits a rod above or below. The ion of caffeine stays. On the screen you raise both voltages together, and another ion passes.
:::

## The tip of a triangle {#sec:msp-tip}

Which ions stay can be computed once and for all. Two numbers are enough. The first goes with the steady voltage and the second with the swinging one:

$$ a = \frac{8zeU}{m\,r_0^2\,\Omega^2} , \qquad q = \frac{4zeV}{m\,r_0^2\,\Omega^2} . $$ {#eq:msp-a-and-q}

Here $r_0$ is the distance from the middle to a rod, and $\Omega$ is $2\pi$ times the number of swings in one second. All ions with the same $a$ and $q$ behave in the same way, whatever the instrument looks like.

A computer lets ions with all values of $a$ and $q$ fly. The ones that stay lie in a figure with three corners (@fig:msp-tip-of-the-triangle). Its left edge belongs to the pair above and below, and its right edge to the pair on the sides. They meet in a tip.

::: figure fig:msp-tip-of-the-triangle {fig=a3-10-tip-of-the-triangle width=1}
Where ions stay between the rods, computed by us. Each ion is one point. With a fixed ratio of the two voltages all points lie on one line through the corner at zero, the light ions far out and the heavy ones close to zero.
:::

::: law law:msp-quadrupole-tip (Only the tip passes) {lean="none: the edges come from a computer"}
Keep the ratio of the two voltages fixed. Then the points of all ions lie on one straight line through zero, $a/q = 2U/V$. If this line runs just below the tip at $a = 0.237$ and $q = 0.706$, only the ions pass whose points lie at the tip:
$$ \frac{m}{z} = \frac{4eV}{\qty{0.706}{}\;r_0^2\,\Omega^2\,u} . $$
Here $u$ is the atomic mass unit in kilograms. The $m/z$ that passes goes with the voltage $V$, unit by unit.
:::

Where does the triangle end when there is no steady voltage, $a = 0$? At $q = 0.908$ in our computation. Paul's lecture prints 0.92 for the same point [@paul1989]. We have computed the edge twice with different steps, and we keep 0.908. Everything with a smaller $q$ passes, and this means every ion that is heavy enough. Rods without a steady voltage are a tube that guides ions and hardly sorts them. You will need this in @sec:msp-three-sets.

::: example ex:msp-voltages-for-caffeine (Two voltages for one ion)
The rods stand 4.0 mm from the middle, and the voltage makes 1.5 million swings in one second. Which voltages let $m/z = 195.0877$ pass?

$\Omega = 2\pi \times \qty{1.5e6}{1/s} = \qty{9.425e6}{1/s}$. The mass is $195.0877 \times \qty{1.6605e-27}{kg} = \qty{3.239e-25}{kg}$. From $q = 0.706$ it follows that
$$ V = \frac{\qty{0.706}{} \times \qty{3.239e-25}{} \times (\qty{4.0e-3}{})^2 \times (\qty{9.425e6}{})^2}{4 \times \qty{1.602e-19}{}} = \qty{507}{V} . $$
From $a = 0.237$ the same way gives $U = \qty{85}{V}$. The ratio $U/V$ is 0.168.

For $m/z = 138.0662$ all is smaller by the factor $138.07/195.09$: 359 V and 60 V. For each unit of $m/z$ you need 2.6 V more.
:::

## Turn both knobs {#sec:msp-scan}

Now you can read what the instrument does in a scan. It raises both voltages together, and their ratio stays the same. At each moment one kind of ion passes, first the light ones and then the heavier ones. The detector counts what comes. A line on the screen at 195 means: "when the voltages were 507 V and 85 V, ions came through."

::: figure fig:msp-ramp-both-voltages {fig=a3-10-ramp-both-voltages width=1}
A scan on paper. The height of the swing grows from the left to the right, and with it the steady voltage. Above each voltage stands the ion that passes. The three bars belong to three ions of caffeine at a middle energy of the collision.
:::

What happens at an $m/z$ where you have no ion? Nothing passes, and the detector is quiet. It still counts something, a few pulses from its own noise. This is the ground of the spectrum.

What does it cost to look at all of it? The rods let one kind pass at each moment, and all other ions are lost on the rods. If you scan from 50 to 550, each kind gets 1/500 of the time. If you stay on one mass, it gets all of the time. So one ion is measured far better when you do not ask for the whole spectrum. This choice is called *watching one ion*, and @sec:msp-pair makes a strong tool from it.

How sharp is the choice? The closer the line runs to the tip, the narrower is the gap. With $U/V = 0.160$ our rods let everything from 193 to 206 pass, together with caffeine. With 0.167 it is 194.8 to 196.1. The price is that ions of the right kind are lost too, because their paths come close to the rods. And the ions must feel enough swings. A fast ion is through before the rods have decided.

::: check chk:msp-which-passes
Use @fig:msp-check-which-ion-passes. The line has the ratio of our example.

1. Which of the three ions passes, and what happens to the two others?
2. You raise both voltages by a tenth. Where do the three points move, and which ion could pass now?
3. You raise only the steady voltage. What does the detector see?
:::

::: figure fig:msp-check-which-ion-passes {fig=a3-10-check-which-ion-passes width=1}
For @chk:msp-which-passes. Three ions as points near the tip.
:::

**If it were not there.** You watch $m/z = 195$, and the detector counts 4,000 pulses in a second. What would it count without caffeine? You do not know, before you have looked. Another molecule can have the same mass. The last sample can still sit in the needle. So a blank runs *after* a strong sample, and it is part of the number.
