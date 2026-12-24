---
title: The Best Darkness
---

You have the right light, a narrow slit and a good blank. In the cell is your sample. How dark should it be? As dark as possible, so that there is much to measure? Or as clear as possible, so that much light arrives?

## Too clear and too dark {#sec:bee-valley}

Look at three samples in @fig:bee-too-clear. The instrument is the same each time, and its needle trembles a little, by the same half of a percent of the full light.

::: figure fig:bee-too-clear {fig=a1-10-too-clear-too-dark width=1}
Three samples, each with 10 percent less dye beside it, and an instrument whose light jitters by 0.5 percent of the full light. Left: both lights are close to 100, and the jitter hides the difference. Right: both are close to zero, and it hides it again. In the middle the two stand well apart.
:::

In the *clear* sample nearly all the light comes through. The 10 percent of dye that is missing changes the light from 89.1 to 90.2. That is a difference of one between two large numbers, and the jitter eats it.

In the *dark* sample nearly no light comes through. The missing 10 percent changes the light from 1.0 to 1.6. In a dark room each small mistake is a large part of what you see.

Between the two there must be a best place. You can find it without any theory. Take an instrument that is wrong by 0.5 in 100 parts of light, and let it look at one absorbance after the other.

::: example ex:bee-best-range (The price of half a percent)
*At $A = 1$.* The light is 10.0 percent. If the instrument says 9.5, we compute 1.022, and if it says 10.5, we get 0.979. So we are wrong by 0.022, and that is 2.2 percent of the amount.

*At $A = 0.05$.* The light is 89.1 percent. From 88.6 and 89.6 we compute 0.0525 and 0.0476. This is wrong by 0.0024 only. But 0.0024 is 4.9 percent of 0.05.

*At $A = 2$.* The light is 1.0 percent. From 1.5 and 0.5 we compute 1.82 and 2.30. For a small step the rule below gives 10.9 percent, and here the step is not small any more: the two sides are 9 and 15 percent away.

*At $A = 0.434$.* The light is 36.8 percent, the error is 0.0059, and this is 1.36 percent. No other place has a smaller one.
:::

Join the points, and you have a valley (@fig:bee-valley). Its floor is broad and flat. From $A = 0.2$ to $A = 0.8$ the price is below 1.8 percent, and from 0.1 to 1 below 2.8 percent. Outside, the walls are steep. Therefore the old rule: *keep the absorbance between 0.1 and 1.*

::: figure fig:bee-valley {fig=a1-10-best-darkness width=1}
The relative error of the concentration, for a light that is wrong by 0.5 percent of the full light. The lowest point is at $A = 0.434$. Below it the same for a better instrument, with 0.28 percent. The valley lies deeper and has its floor at the same place. Computed.
:::

The formula behind the curve is short. If the light has the error $\Delta T$, then for small errors

$$ \frac{\Delta c}{c} = \frac{\Delta A}{A} = \frac{\qty{0.434}{}\,\Delta T}{T \cdot A} . $$ {#eq:bee-valley}

Read the fraction as a sentence. The product $T \cdot A$ stands below. In a clear sample $A$ is small, and in a dark one $T$ is small. Both are fatal, and the best place is where their product is largest. @exr:bee-best-darkness finds it with a derivative.

## Where the best place is {#sec:bee-best-darkness}

You will read "the best absorbance is 0.434" in many books. Now you can see what stands behind it: an instrument whose error is *the same number of light* at each darkness. Such an error comes from a scale that somebody reads, or from electric noise in the detector. It was the main error of the old instruments, and it is so in a cheap photometer today.

In a good instrument, the noise in the light itself is larger. Light comes in single photons, and a counter that expects $N$ photons gets $N \pm \sqrt{N}$ of them. In the dark there are few photons, but also little noise. The valley moves to the right. Harvey gives 0.96 for its floor, with little change from 0.5 to 2 [@harveyac21spec].

There is a third error, and it is often the largest. You take the cell out and put it back. It stands a little askew, or there is a finger on it. This changes the light by the same *part* at each darkness, and so it makes the absorbance wrong by the same amount. It hurts the pale samples most, and a darker sample hides it [@harveyac21spec].

So the number 0.434 is not a law of nature. It is an answer to the question "which error does my instrument have?". The rule "between 0.1 and 1" keeps you out of trouble with all three. If your instrument has the second or the third error, the upper half of this range is the better one.

## Two ways out {#sec:bee-way-out}

A sample is much too dark: $A = 2.3$, and half a percent of light costs 19 percent of the result. What do you do?

::: figure fig:bee-thin-or-short {fig=a1-10-thin-it-or-shorten-it width=1}
Two ways out of the dark. Above, one part of the sample and four parts of water. Below, the same sample in a cell of 2 mm. Both have an absorbance of 0.46. Only the first way adds a step with a pipette.
:::

*Thin it.* One part of the sample and four parts of water make a fifth, and $A = 0.46$. This costs a pipette and a flask, about 0.2 percent. *Or shorten the way.* A cell of 2 mm gives the same 0.46 with nothing added. The law of @eq:bee-beer-lambert does not care which of its factors you make smaller. But the dye may care. Some dyes change when they are thinned (@sec:bee-bends), and for these the short cell is the honest way.

And a sample that is too clear, $A = 0.02$? The way can be longer as well. In a cell of 10 cm the absorbance is 0.20, and the price falls from 11 to 1.7 percent. If you cannot do this, you must bring the substance together: let the water go, or catch the dye on something. Chapter 7 does this with a filter and Volume A2 with other tools.

::: figure fig:bee-where {fig=a1-10-where-am-i width=1}
Four samples on the valley, with an error of 0.5 percent of the full light. A and D should not be measured as they are. B is at its best, and C is good.
:::

The habit of a good analyst is a small one. Look at the absorbance *before* you believe the concentration. A program shows the concentration with four digits at $A = 0.35$ and also at $A = 3.5$.

::: check chk:bee-what-to-do
@fig:bee-check-todo shows two samples on the scale.

1. The first one has $A = 2.3$ in a cell of 1 cm. You have water, a pipette of 5 mL, flasks of 25 and 50 mL, and a cell of 2 mm. Name two things that you can do.
2. The second one has $A = 0.02$. A friend says: "Thin it, then it is easier to see through." What do you say?
3. An instrument shows 0.434 for each sample that you put in. Do you believe it?
:::

::: figure fig:bee-check-todo {fig=a1-10-check-what-to-do width=1}
For the check. The broad bar is the range from 0.1 to 1.
:::
