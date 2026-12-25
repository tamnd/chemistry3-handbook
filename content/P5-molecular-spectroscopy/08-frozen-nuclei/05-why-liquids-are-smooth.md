---
title: Why Liquids Are Smooth
---

Most spectra of the visible and the ultraviolet are made of substances in a liquid. They have no combs. They have hills. Do the molecules in a liquid not shake?

## A crowd that pushes {#sec:fcp-crowd}

They do shake, and the weights of their bands are nearly the same. What changes is the sharpness. In a thin vapour a molecule is by itself most of the time, and all molecules have the same levels. In a liquid each molecule has about ten neighbours that touch it (@fig:fcp-crowd). They push and pull, and each molecule has them in another order. So each molecule has its levels in a slightly other place, and a moment later in another one again.

::: figure fig:fcp-crowd {fig=p5-08-crowd-of-neighbours width=1}
The same molecule in a thin vapour and in a liquid. A picture and not a computation. In the liquid each molecule has another crowd around it.
:::

The upper state feels the neighbours in another way than the lower one, because its electrons stand further out. So the energy of the jump is different from molecule to molecule. The instrument sees all of them at once, and each band becomes broad. Chapter 10 asks how broad a line is and why. Here we need only the result: in a liquid a band of this kind is often some hundred cm⁻¹ wide.

## When do the bands melt? {#sec:fcp-bands-melt}

Take a row with equal steps and let the bands get wider (@fig:fcp-melt). As long as the width is half a step, one sees each band. When the width is as large as the step, only small waves are left, 6 percent up and down. At one and a half steps the waves are less than one part in a thousand. Nobody can see them, and the row is one smooth hill.

::: figure fig:fcp-melt {fig=p5-08-bands-melt width=1}
One row with a mean of three steps. The bands have the width of 0.2, 0.5, 1 and 1.5 steps, measured at half of their height. Computed for a model.
:::

The steps of iodine are between 95 and 31 cm⁻¹. A width of some hundred cm⁻¹ is far beyond them. So the comb of iodine cannot be seen in a solution at room temperature. Another molecule may keep its row. If the steps are 1,000 cm⁻¹ or more, the bands are often still there in a liquid, a little rounded.

@fig:fcp-gas-liquid shows iodine both ways. One curve is the measured vapour. The other one is *computed*: it is the row of this chapter with bands that are 400 cm⁻¹ wide. It is not a measurement in a liquid.

::: figure fig:fcp-gas-liquid {fig=p5-08-iodine-in-gas-and-liquid width=1}
The measured vapour, and a smooth curve that was computed for wide bands from the two valleys. One factor was chosen to bring both to the same height. No measured solution is in this picture.
:::

## What a hill still says {#sec:fcp-what-a-hill-says}

Much is lost in a hill. The steps of the upper valley are gone, and so is the end of the ladder with the energy of the bond. But three things are still there.

*The place of the top.* It is where the arrow lands, for the middle of the cloud.

*The area.* It is the strength of the jump, as before. The sum of all weights is one, no matter how broad they are (@law:fcp-sum-is-one).

*The width.* This is the surprise. A smooth hill still tells how much the bond changed. Look at @fig:fcp-straight-up once more, and draw not one arrow but many, one for each place in the cloud. On the left side of the cloud the arrows are long, because the wall is high there. On the right side they are short. So the wall turns the *width of the cloud* into a *width in energy*. If the wall goes up by $g$ for each picometre, then the hill has the standard deviation
$$ \sigma_{\tilde\nu} = g\,\sigma. $$ {#eq:fcp-wall}
A steep wall makes a broad hill. For two equal springs the slope at the old rest length is $g = k_\mathrm{f}\,\Delta R$, and with @eq:fcp-mean the width is one step times $\sqrt{\bar v}$. A longer way to the new valley makes a broader hill (@fig:fcp-shape).

::: figure fig:fcp-shape {fig=p5-08-shape-tells-the-shift width=1}
The width of a smooth band at half of its height, against the change of the bond. Computed for two equal springs with a step of 200 cm⁻¹ and with a step of 1,500 cm⁻¹. The clouds have a $\sigma$ of 3.5 pm and of 4 pm.
:::

For iodine the wall at 267 pm goes up by 236 cm⁻¹ for each picometre. With $\sigma = 3.53$ pm the standard deviation is 830 cm⁻¹, and the width at half height is 2.355 times as much, about 1,960 cm⁻¹. This would be the hill of cold molecules. The hot ones have a wider cloud. With them the computed hill at 295 K is 2,700 cm⁻¹ wide. The measured vapour, smoothed by a computer until its bands are gone, gives 2,800.

## How good is our picture? {#sec:fcp-how-good}

Let us test the arrow with a number. *At which wavelength does iodine take the most light?* The measured answer is 533.0 nm.

*First try.* Take two curves with a simple formula, and draw the arrow from the middle of the cloud. It says 519 nm. That is 14 nm away, more than the pencil allows.

*Second try.* The simple formula is not good so high on the wall. Compute the upper curve from all levels that were measured. Now the arrow says 527 nm.

*Third try.* One arrow is not the spectrum. Compute all weights, for the cold and the hot molecules, give each band its edge and its foot, and add up. The highest tooth of the computed comb stands at 533.0 nm.

So the question was not a good one for an arrow. An arrow points to the middle of the hill, and the highest *tooth* need not stand there. Between 505 and 575 nm the computed comb follows the measured one, with one factor for the height and with a typical error of 9 percent.

Two things stay open. If one smooths both curves, the tops of the hills are 3 nm apart. We took the strength $\mu$ of the jump as the same for all distances, and this may be the reason. And at 470 nm the measured vapour takes 1.7 times as much light as our row can. There and at the red end other jumps of iodine add a smooth part of their own [@tellinghuisen2011].

::: pitfall pit:fcp-arrow-is-a-guess (The arrow and the top)
The arrow goes straight up, so one takes the vertical distance of the two curves for the top of the band. It is a good first guess. For the highest tooth of iodine it misses by 6 to 14 nm. Say which curve you used, and say that it is a guess.
:::

## The colour of iodine {#sec:fcp-colour}

Iodine takes green and some of the yellow and blue. What is left is a mixture of red and violet-blue, and we call it violet. In an oily liquid the solution is violet as well. The jump is the same, only the comb is gone. In alcohol or in water the solution is brown. There the iodine molecule holds on to a neighbour, and the pair takes light in another place [@wikipediaiodine2026]. So the colour of a solution tells if the liquid only stands around the molecule or has made a bond with it. Chapter 9 asks why things are coloured, for many more substances than one.

::: check chk:fcp-liquid
1. A row has steps of 1,300 cm⁻¹, and in a solution each band is 700 cm⁻¹ wide. Do you see the bands?
2. Two dyes have smooth hills of the same height. One is 1,500 cm⁻¹ wide, the other 5,000 cm⁻¹. In which one did the bonds change more?
3. Which of these numbers can you get from a smooth hill: the first step of the upper valley, the strength of the jump, the energy of the bond?
:::
