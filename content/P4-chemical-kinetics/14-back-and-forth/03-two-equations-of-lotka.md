---
title: Two equations of Lotka
---

One substance that helps itself gives one steep rise and then an end. For a swing something must take the helper away again, and it must come late. The oldest model of this has two substances. Alfred Lotka wrote on periodic reactions in 1910, and in 1920 he published "Undamped oscillations derived from the law of mass action" [@lotka1910; @lotka1920].

## One feeds on the other {#sec:osc-one-feeds}

Take A as an endless meadow. X are rabbits that graze on it. Y are foxes that hunt the rabbits. Foxes die at their own pace. In formulas:
<!-- chb:allow Q002 a scheme with letters: the last step turns one substance into another -->
$$ \ce{A + X -> 2X}, \qquad \ce{X + Y -> 2Y}, \qquad \ce{Y -> P}. $$ {#eq:osc-lotka-steps}

::: figure fig:osc-two-equations {fig=p4-14-two-equations width=1}
The three steps in a row. The first two have a helper that makes more of itself, and the third takes the second helper away.
:::

What will happen? With few foxes the rabbits grow. Many rabbits make many foxes. Many foxes leave few rabbits. The foxes starve, and with few foxes the rabbits grow again. The words already go round in a circle. Do the numbers do it too?

Each step has its rate from the amounts, as in P2. We write $[\ce{A}] = a$ and keep it constant. X gains from the first step and loses in the second. Y gains in the second and loses in the third.

::: law law:osc-lotka (The two equations of Lotka) {lean="none: a model, with the rates of three steps added up"}
$$ \frac{\mathrm{d}[\ce{X}]}{\mathrm{d}t} = k_1 a\,[\ce{X}] - k_2\,[\ce{X}][\ce{Y}], \qquad \frac{\mathrm{d}[\ce{Y}]}{\mathrm{d}t} = k_2\,[\ce{X}][\ce{Y}] - k_3\,[\ce{Y}]. $$ {#eq:osc-lotka}
Nothing changes when $[\ce{X}] = k_3/k_2$ and $[\ce{Y}] = k_1a/k_2$. This is the place of rest.
:::

It saves ink to count both substances in parts of their place of rest: $x = k_2[\ce{X}]/k_3$ and $y = k_2[\ce{Y}]/(k_1 a)$. We also choose the case $k_1 a = k_3$ and take $1/k_3$ as the unit of time. Then no constant is left:
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = x\,(1-y), \qquad \frac{\mathrm{d}y}{\mathrm{d}t} = y\,(x-1). $$ {#eq:osc-lotka-short}

Read them aloud. X grows while $y$ is less than one. Y grows while $x$ is more than one. The rest is at $x = y = 1$.

## A round with a pencil {#sec:osc-by-hand}

You do not need a computer to see what these equations do. Take steps of half a unit of time. In each step compute the new $x$ from the old numbers, and then the new $y$ with the new $x$:
$$ x_\mathrm{new} = x + \tfrac12\,x\,(1-y), \qquad y_\mathrm{new} = y + \tfrac12\,y\,(x_\mathrm{new}-1). $$ {#eq:osc-by-hand}

Start with twice the rabbits, $x = 2$ and $y = 1$. In step 1, $x$ stays 2.00, because $1-y$ is zero. Then $y = 1 + 0.5 \times 1 \times 1 = 1.50$. In step 2, $x = 2.00 - 0.5 \times 2.00 \times 0.50 = 1.50$, and $y = 1.50 + 0.5\times1.50\times0.50 = 1.88$. Go on yourself for a few lines before you look at the table.

::: figure fig:osc-by-hand {fig=p4-14-by-hand-ten-steps width=1}
Thirteen steps of half a unit from the start (2, 1). The table has the first eight. The grey loop is what a computer finds with steps that are 250 times smaller.
:::

After 13 steps you stand at (2.01, 1.03), almost where you began. One round takes about 6.5 units of time. The computer finds 6.61. For a pencil that is good work.

::: pitfall pit:osc-old-x (The old x gives a spiral)
Use the *old* $x$ for the new $y$, and the points run outwards: after four steps you are at $x$ = 0.05 and $y$ = 2.20 instead of 0.54 and 1.33. This spiral belongs to your steps and not to the equations. Before you believe a picture of a swing, halve the step and draw it again. F1, Chapter 13, has more on steps that lie.
:::

## Each start has its own loop {#sec:osc-own-loop}

Now start with 1.05, with 2, with 3 and with 4 times the place of rest.

::: figure fig:osc-loops {fig=p4-14-loops-of-lotka width=0.8}
Four starts and four loops. The point in the middle is the place of rest. Each number is the time for one round. The larger the loop, the slower the round.
:::

::: example ex:osc-lotka (Three starts, three periods)
How long does a round take when the start is $x$ = 1.05, 2 or 4, with $y$ = 1?

*By computer.* With steps of 0.002 the periods are 6.28, 6.61 and 8.06.

*Check for the small loop.* Close to the rest write $x = 1+u$ and $y = 1+v$, and leave out the product $uv$. Then $\mathrm{d}u/\mathrm{d}t = -v$ and $\mathrm{d}v/\mathrm{d}t = u$. A cosine and a sine do this: $u = u_0\cos t$, $v = u_0\sin t$. The period is $2\pi = 6.28$.

*Read it.* For a small swing the period does not depend on the size. For a large one it does. At the start of 4 the rabbits fall to 0.08 of their place of rest, and it takes them long to recover.
:::

Why does each loop close so exactly? There is a number that stays the same along the way, as the energy does for a pendulum without friction.

::: derivation der:osc-loop-of-lotka (The number that stays) {lean="none: one quotient, two integrals"}
Divide one line of @eq:osc-lotka-short by the other. The time drops out:
$$ \frac{\mathrm{d}y}{\mathrm{d}x} = \frac{y\,(x-1)}{x\,(1-y)}. $$
Bring $y$ to the left and $x$ to the right:
$$ \left(\frac1y - 1\right)\mathrm{d}y = \left(1 - \frac1x\right)\mathrm{d}x. $$
The integrals are $\ln y - y$ and $x - \ln x$, up to a constant. So
$$ V = x - \ln x + y - \ln y $$ {#eq:osc-loop-number}
has the same value at each point of the way. It is smallest at the rest, where $V = 2$, and it grows in each direction from there. A way on which $V$ stays the same is a closed loop round the rest.
:::

Test it with your pencil. At (2, 1) the number is $2 - 0.693 + 1 = 2.307$. At step 7, with the values 0.53 and 0.53, it is $2\times(0.53+0.635) = 2.33$. The steps are coarse, and still it holds to one percent.

So a loop never forgets its start. What does a push do then? In @fig:osc-push you can try it.

::: figure fig:osc-push {fig=p4-14-push-the-loop width=1 interactive=push-the-loop}
Let it run on its loop, choose a moment and push $x$ up or down. It goes on along another loop, for ever, with another period. The same push of +1 makes the loop larger at the time 1 and smaller at the time 2. Can you see why from the map?
:::

## What is wrong with it as chemistry {#sec:osc-why-not}

It is a good story, and as chemistry it has three faults.

::: figure fig:osc-why-not {fig=p4-14-why-not-chemistry width=1}
Three faults of the equations of Lotka, when you read them as a mixture.
:::

*No way back.* Each real step has its reverse. Without the reverse steps there is no state of rest at the bottom of a valley, and @law:osc-no-crossing has nothing to say.

*Food without end.* We held A constant. In a closed vessel A runs out. In @fig:osc-down-the-hill we mended both faults, and the swing lived on but it aged.

*It forgets nothing.* This is the serious fault. Real oscillating mixtures do not have a loop for each start. Fill two cells with the same mixture in a slightly different way, and after a while both swing alike. A bubble, a knock or a speck of dust pushes the state a little all the time. On the loops of Lotka each knock would change the height of the swing for good, and after a hundred knocks the record would be a mess. The record of @fig:osc-opening is no mess.

So a real swing must have something that Lotka's equations lack: a loop that it finds again. That is the next section.

::: check chk:two-equations-of-lotka
1. @fig:osc-check-loop shows one loop with four marks. Which substance is at its peak first, X or Y? What does X do while Y is at its peak?
2. At the marks P and R the value of $y$ is the same. How large must it be, and why?
3. You start exactly at (1, 1). What happens? And after a small push?
:::

::: figure fig:osc-check-loop {fig=p4-14-check-loop width=1}
For questions 1 and 2. One loop of Lotka, with the start 3. The arrows show the direction, and the open ring is the rest.
:::
