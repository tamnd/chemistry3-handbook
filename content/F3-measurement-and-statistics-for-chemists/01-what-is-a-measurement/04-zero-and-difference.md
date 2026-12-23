---
title: Zero and difference
---

A powder cannot lie on the pan of a balance. It needs a container. So whoever weighs a powder weighs too much, and has to weigh a second time to find out how much too much. That sounds like a nuisance. In fact it is one of the best tricks that chemists have, because the second weighing takes away more than the container.

What can be wrong with a balance? Two things come first. It may show something when nothing lies on it. That is a wrong zero. And it may show a little too much for each gram, say 1.01 g for each 1 g. That is a wrong factor. Both together make a straight line, as in @fig:val-offset-and-factor.

::: figure fig:val-offset-and-factor {fig=f3-01-offset-and-factor width=1 interactive=offset-and-factor}
The display of a balance against the mass on its pan. The dashed line is a balance without fault. (a) A wrong zero moves the line, and all displays are wrong by the same amount. (b) A wrong factor tilts it, and a large mass is more wrong than a small one. Both faults are drawn much larger than they are on a real balance.
:::

::: derivation der:val-offset (What a difference takes away) {lean="none: one subtraction"}
Let $c$ be the factor and $z$ the zero, the display of the empty pan. A mass $m$ gives the display $R$
<!-- chb:allow U003 R is the display in grams and z the zero in grams, and the check reads other meanings of the letters -->
$$ R = c\,m + z. $$ {#eq:val-display}

1. The container with the mass $m_\mathrm{c}$ goes on the pan first, and gives the display $R_1$. The powder with the mass $m$ goes into it, and gives $R_2$.
2. Write @eq:val-display for each of them:
<!-- chb:allow U003 R is the display in grams and z the zero in grams, and the check reads other meanings of the letters -->
$$ R_1 = c\,m_\mathrm{c} + z, \qquad R_2 = c\,(m_\mathrm{c} + m) + z. $$
3. Subtract the first display from the second. The container is in both, and so is the zero:
<!-- chb:allow U003 R is the display in grams and z the zero in grams, and the check reads other meanings of the letters -->
$$ R_2 - R_1 = c\,m. $$ {#eq:val-difference}
:::

The zero is gone, and you never had to know it. @fig:val-difference-removes-the-zero shows why. The zero sits in both displays as a piece of the same height, and the difference looks only at what was added.

::: figure fig:val-difference-removes-the-zero {fig=f3-01-difference-removes-the-zero width=0.85}
Two displays with the same wrong zero of 3 g. It is in both of them, and it is not in their difference.
:::

The button "zero" or "tare" on a kitchen scale does the same. It remembers the display of this moment and takes it off all later displays. The bowl vanishes, and the wrong zero with it.

The worn ruler can be saved in this way too. Do not begin at the worn end. Lay the stack between the marks 10 mm and 22.4 mm, and subtract. The zero of the ruler is then of no interest.

## What stays {#sec:val-what-stays}

The factor $c$ is still there in @eq:val-difference. No subtraction gets rid of it.

::: example ex:val-factor (A scale that shows 1 percent too much)
A scale has the factor 1.01 and a zero of 3 g. A bowl of 400 g stands on it, and you add 250 g of flour. The displays are
$$ \qty{1.01}{} \times \qty{400}{g} + \qty{3}{g} = \qty{407}{g}, \qquad \qty{1.01}{} \times \qty{650}{g} + \qty{3}{g} = \qty{659.5}{g}. $$
The difference is 252.5 g. The 3 g are gone. The flour is still 1 percent too heavy, because $1.01 \times \qty{250}{g} = \qty{252.5}{g}$.
:::

There is a way around the factor also, and it is not a subtraction. Often you do not need the mass itself but a share: how much of this salt is water? A laboratory weighs the salt before and after heating, and divides one mass by the other. Both have the factor $c$, and in the quotient it cancels. A scale that shows 1 percent too much gives the right share. So before you worry about a fault of your instrument, write down what you will do with the reading. Sums and differences, products and quotients let different faults through. @fig:val-what-stays follows the two faults of the scale in @ex:val-factor through all three steps.

::: figure fig:val-what-stays {fig=f3-01-what-stays width=1}
What is inside the numbers of @ex:val-factor. The difference loses the zero. For the last step, 100 g of the 250 g of flour are taken out again, and the display falls by 101 g. In the quotient the 1 percent is gone too. The two faults are drawn much larger than they are.
:::

| What you compute | A wrong zero $z$ | A wrong factor $c$ |
| ---------------------- | ------------------------ | ------------------------ |
| one display | stays | stays |
| a difference of two displays | is gone | stays |
| a quotient of two differences | is gone | is gone |

There is one condition in all this. The zero and the factor must be the same in both weighings.

## A zero that walks {#sec:val-a-zero-that-walks}

Are they the same? A balance warms up, a draught touches the pan, somebody opens a window. Then the zero moves while you work. This is called [drift]{.idx}. The number that you need is the zero at two different moments, and you can see neither of them while something lies on the pan.

You can watch for it. Take a second container that you never touch, a reference. Weigh it first, then do your two weighings, then weigh it again. It has not changed, so if its display has, the balance walked.

A guide of NIST, the measurement institute of the United States, has such an example [@possolo2015, example E1]. In the order of the weighings, the displays are:

| Weighing | 1 | 2 | 3 | 4 |
| ----------- | ----------- | ----------- | ----------- | ----------- |
| On the pan | reference | empty container | container with powder | reference again |
| Display, in g | 3.428 | 3.436 | 53.768 | 3.476 |

The numbers are made for the example. In one point they do not fit the text of the guide, which speaks of a weight of 25 g in the reference container. The way of thinking is what we want from them.

::: example ex:val-powder (How much powder is it?)
The difference of the two weighings in the middle is
$$ \qty{53.768}{g} - \qty{3.436}{g} = \qty{50.332}{g}. $$
The reference went up by $\qty{3.476}{g} - \qty{3.428}{g} = \qty{0.048}{g}$, from the first weighing to the last. What do we do with these 48 mg?

Only the part that came *between the second and the third weighing* is in our difference. How large is this part? Nobody saw it. @fig:val-three-drifts has three possible courses.

- The balance moved before the second weighing or after the third. Then nothing is in our difference, and the powder has 50.332 g.
- It moved steadily, and the weighings came at equal times. Then a third is in it, 16 mg, and the powder has 50.316 g.
- It moved only between the second and the third. Then all 48 mg are in it, and the powder has 50.284 g.

If the drift went only upwards, the mass is between 50.284 and 50.332 g. That is a range like the one behind a display, with $d = \qty{0.048}{g}$. So we take the middle and @eq:val-step:
$$ m = \qty{50.308}{g}, \qquad u = \frac{\qty{0.048}{g}}{\sqrt{12}} = \qty{0.014}{g}. $$
:::

::: figure fig:val-three-drifts {fig=f3-01-three-drifts width=1}
Three courses of the zero that all fit the two weighings of the reference. The violet arrow is the part of the drift that gets into the difference of weighings 2 and 3: nothing, a third, or all of it.
:::

The guide takes off the whole 48 mg and gives 50.284 g. The example is there to teach how uncertainties add, and for this it does no harm. For a real powder it would be the largest correction that is possible, and we see no reason for it in the four displays. Do not trust a number because it is printed in a good place, and this holds for our numbers too.

There is a second doubt in the example. The powder was not in the container that was weighed empty, but in another one of the same make. The guide says that such containers are alike to 0.005 g each. That is five times the last digit of the display, and with a single container it would not exist.

## A plan for a good difference {#sec:val-a-plan-for-a-difference}

Now turn it round. How do you weigh so that the zero does not matter?

- Weigh the container itself, empty and then with the powder in it.
- Do the two weighings soon after each other, so that the zero has little time to walk.
- Wait until the balance has been on for a while, and close its doors.
- Weigh the empty pan or a reference before and after. If the two displays agree, you can sleep well. If they do not, you know how large the trouble may be.

@fig:val-tare-and-drift shows why the time matters.

::: figure fig:val-tare-and-drift {fig=f3-01-tare-and-drift width=0.85}
A simulated display of an empty pan for ten minutes. The button "tare" is pressed at the start and again after six minutes. It removes the zero of that moment, and not what comes later.
:::

The button takes away only the zero of the moment when you press it. In @sec:the-order-of-the-work the order of the weighings takes away even a steady drift.

::: check chk:zero-and-difference
1. A scale shows 2 g with nothing on it, and an apple gives 152 g. What is the mass of the apple, if the factor is right? What would you do to be sure of the factor?
2. A crystal has a mass of 5.00 g before heating and 3.20 g after it, on a scale that shows 2 percent too much. What share of the crystal went away as water? Is it changed by the fault of the scale?
3. You measure the temperature of water before and after a reaction with the same thermometer. It reads 0.8 °C too high everywhere. Is the rise in temperature wrong?
4. A reference shows 12.004 g before and 12.004 g after your weighings. Are you sure that the zero did not move in between?
:::
