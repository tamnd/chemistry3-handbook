---
title: Light that Lost Its Way
---

## Why black is not black {#sec:grt-lost-light}

Put a cup of red water into the light and look at the spectrum. The green and the blue are gone. In their place is a dark band. Take a picture and read the dark band with your program. The number there is small, but it is not zero.

Why not? Maybe the water still lets a little green through. But make the water twice as red, and twice again. The number sinks for a while, and then it stands still. Something arrives there that the water cannot stop. It was never green.

::: figure fig:grt-lost {fig=a3-04-where-stray-light-comes-from width=1}
Five ways in which light reaches the wrong place. 1: under the lid. 2: round the cup. 3: from the wall inside the box. 4: from dust and scratches on the film. 5: from the edges of the slit. The broken lines are light that lost its way.
:::

You know this from A1 as *stray light* (@def:bee-stray-light): light that is counted at a place where it does not belong. @fig:grt-lost shows its ways. Some of it comes in under the lid. Some goes round the cup and not through it. Some hits the wall of the box, and white cardboard throws it back into the camera. And no film is perfect: each scratch and each grain of dust sends a little light in all directions.

Let the share $s$ of the full light always arrive, no matter what stands in the way. Then an absorbance $A$ is read as

$$ A_\text{read} = -\log_{10}\!\left((1-s)\,10^{-A} + s\right) . $$ {#eq:grt-stray}

::: example ex:grt-one-percent (What one percent does)
An instrument has 1 percent of stray light. What does it show for a true absorbance of 1, 2 and 3?

*For 1* the light is $0.99 \times 0.100 + 0.01 = 0.109$, and the reading is 0.963.

*For 2* it is $0.99 \times 0.0100 + 0.01 = 0.0199$, and the reading is 1.70.

*For 3* the reading is 1.96.

*For ever more colour* the first part goes to zero. The light stays at 0.01, and the reading at 2.00.

*Is it sensible?* From 2 to 3 the true light falls to a tenth, and the reading moves by a quarter. The instrument has become nearly blind, and it still prints three digits.
:::

::: figure fig:grt-roof {fig=a3-04-roof-of-the-absorbance width=1}
The absorbance that an instrument shows against the true one, for three shares of stray light. Each curve leaves the straight line early and ends under a roof. Computed from @eq:grt-stray.
:::

| Stray light | $A=0.5$ | $A=1$ | $A=1.5$ | $A=2$ | $A=3$ | Roof |
| --- | --: | --: | --: | --: | --: | --: |
| 0.1 percent | 0.499 | 0.996 | 1.487 | 1.959 | 2.70 | 3.0 |
| 1 percent | 0.491 | 0.963 | 1.384 | 1.701 | 1.96 | 2.0 |
| 5 percent | 0.455 | 0.839 | 1.097 | 1.225 | 1.29 | 1.3 |

The roof is at $-\log_{10} s$, and you know its height as soon as you know $s$. More important is the space below it. With 5 percent, as in a box with a bad lid, an absorbance of 1 already reads 0.84. The calibration line bends, and it always bends downward.

What helps? Darkness. Paint the inside of the box black, or line it with black paper. Tape every gap. Put a frame of black card around the cup, so that light must go through the water. Keep your fingers off the film. None of this costs money, and it does more for a dark band than any camera.

## Two colours in one place {#sec:grt-second-order}

There is a kind of wrong light that no black paint stops. It comes from the grating itself, and it follows the rule exactly.

Look at the rule again: $d\sin\theta = m\lambda$. A direction does not fix a wavelength. It fixes the product $m\lambda$. A red of 700 nm in the first order has the product 700. So has light of 350 nm in the second order. They leave the grating in the same direction and land on the same place.

::: example ex:grt-second-order (The guest in the second order)
A machine reads from 400 to 1,000 nm with a grating of 500 lines in a millimetre. It is set to 800 nm. Which other light arrives there, and what can be done?

*The guest.* In the second order $2\lambda = 800$ nm, so $\lambda = 400$ nm. In the third it would be 267 nm. Both leave at the angle with $\sin\theta = 800/2000 = 0.4$, which is 23.6°.

*What can be done.* The two have the same direction but not the same colour. So a filter parts them: a piece of orange glass that lets 800 nm through and stops 400 nm (@fig:grt-second-order).

*Is it sensible?* In your own box the second order begins at 131 mm, where violet light of 400 nm stands. Your scale ends at 130 mm. For the eye, which sees from 400 to 700 nm, the first order is clean.
:::

::: figure fig:grt-second-order {fig=a3-04-second-order-on-first width=1}
Above: blue light of 400 nm in the second order lies on infrared light of 800 nm in the first. Below: an orange filter before the grating takes the blue light away, and one kind of light is left. The directions are computed for a spacing of 2,000 nm.
:::

A machine that goes past 700 nm has such filters inside, on a little wheel. When it runs through a spectrum you can hear a click. It has put the next filter into the light. If the filter is missing or old, the machine shows a band where the substance has none.

::: check chk:grt-guest
A machine without a filter is set to 760 nm. The lamp sends out light from 350 nm on. Which other wavelength arrives? The sample takes away all light below 450 nm. Does the reading at 760 nm change through this?
:::

## Find your own stray light {#sec:grt-find-stray}

How do you find the share $s$ of an instrument? Ask it to measure something that is black for one colour and clear for the others. Then all that arrives at this colour is stray light.

::: figure fig:grt-dark-cup {fig=a3-04-test-with-a-dark-cup width=1}
The test. On the left a cup of clear water: the light at one place of the scale is called 100 percent. On the right a cup with so much red food colour that no green can come through. What the place still shows is stray light. A model with 2 percent.
:::

In your box a strong red food colour does this for the green (@fig:grt-dark-cup). Read the place where the band is darkest, turn the value into a share of the light, and divide it by the same place in the picture of clear water. If you get 0.02, then the box has 2 percent of stray light there, and it never shows more than 1.7.

How do you know that the cup is dark enough? By the test of the first section: add more colour. If the number does not change any more, the colour has done all that it can.

Do not try it with a black card before the slit. Then *no* light comes in, not the red either, and it is the red that gets lost on the way and lands in the green. With the card you find only what comes under the lid. That is worth knowing, too. If you do both tests, you know which part comes from the lid and which from the film and the walls.

::: check chk:grt-dark-or-stray
@fig:grt-check-dark shows the light that two cups let through. In one of them the band has a flat floor. Which one, and what does the floor tell you? How would you find the true absorbance of this cup?
:::

::: figure fig:grt-check-dark {fig=a3-04-check-dark-or-stray width=1}
For @chk:grt-dark-or-stray. Both cups were measured with the same model instrument.
:::
