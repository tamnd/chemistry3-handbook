---
title: Stirring folds
---

You take a spoon, turn it five times, and the tea is sweet. The spoon did in five seconds what the coin does in weeks. How?

## The spoon does not mix {#sec:stw-fold}

Put a drop of dark syrup into clear syrup and move a stick through it once. The drop does not disappear. It becomes a long band. Move the stick again, and the band is drawn out and laid back on itself. Now there are two thinner bands with clear syrup between them, then four, then eight (@fig:stw-spoon-folds).

::: figure fig:stw-spoon-folds {fig=t2-01-spoon-folds width=1}
A dark drop that is drawn out to twice its length and folded, five times. The dark area is the same in each picture. Only the way from dark to clear gets shorter.
:::

A spoon moves whole lumps of liquid. In each lump dark stays with dark, and clear stays with clear. No molecule of sugar has changed its neighbours because of the spoon. What has changed is the *distance* from a sweet place to one that is not sweet. The last bit is done by the coin, and for the coin a short way is a cheap way.

Each fold halves the way. So it makes the time of the clock four times shorter:
$$ t = \frac{(H/2^n)^2}{2D} = \frac{t_H}{4^n} $$ {#eq:stw-folds}
after $n$ folds of a depth $H$. This falls so fast that nobody needs many folds.

::: example ex:stw-folds (Ten folds)
A cup has the depth $H = \qty{0.080}{m}$, and the spoon folds it ten times. The layers are then
$$ \frac{\qty{0.080}{m}}{2^{10}} = \qty{7.8e-5}{m} $$
thick, about 0.08 mm, or as thin as a sheet of paper. The clock says
$$ \frac{(\qty{7.8e-5}{m})^2}{2\times\qty{5.2e-10}{m^2/s}} = \qty{5.9}{s} . $$
Two folds more, and it is 0.4 s.

*Look back.* From 71 days to 6 seconds is a factor of a million, $4^{10}$. The spoon paid for it with ten folds. No heater could do that.
:::

::: figure fig:stw-folds-and-time {fig=t2-01-folds-and-time width=1 interactive=stw-folds-and-time}
The thickness of a layer and its time after each fold of a cup of 8 cm with sugar. The axis of the time goes in powers of ten. On screen a slider counts the folds.
:::

A real spoon does not fold as neatly as a baker folds dough. It makes swirls, some places are folded twenty times and others three times, and a dead corner stays sweet. So a real mixing time is set by the places that are folded least. Chapter 5 has numbers for vessels with a stirrer.

## Flow against the coin {#sec:stw-peclet}

::: definition def:stw-advection (Transport by flow) {lean="none: a definition"}
When a moving fluid takes a substance along, we call this **transport by flow**. Many books say advection. All molecules go the same way with the speed $u$, and their steps left and right come on top.
:::

When does the flow win, and when does the coin? Compare two times for the same way $L$. The flow needs $L/u$. The coin needs $L^2/2D$. Divide the second by the first and leave out the 2, as everybody does.

::: definition def:stw-peclet (Péclet number) {lean="none: a definition"}
The pure number
$$ \mathrm{Pe} = \frac{uL}{D} $$ {#eq:stw-peclet}
says how much faster a flow with the speed $u$ carries something over the length $L$ than diffusion does. Far above 1 the flow wins. Far below 1 the coin wins.
:::

::: example ex:stw-peclet (The cup with a slow swirl)
The tea turns with only 1 cm/s. For the depth of the cup
$$ \mathrm{Pe} = \frac{\qty{0.010}{m/s}\times\qty{0.080}{m}}{\qty{5.2e-10}{m^2/s}} = \qty{1.5e6}{} . $$
The flow is a million times ahead.

*Look back.* Even a flow of a hundredth of a millimetre in a second would still be ahead by more than a thousand. That is why it is so hard to keep a glass of water still enough for our lab.
:::

::: figure fig:stw-flow-against-diffusion {fig=t2-01-flow-against-diffusion width=1}
Two times for each way: with a flow of 1 mm/s, and with nothing but the coin. Below the crossing at 1 µm the coin is faster. Above it the flow is. Sugar in water.
:::

@fig:stw-flow-against-diffusion shows the two times. The line of the coin is steeper, so the lines must cross. Where they cross the length is $2D/u$. For sugar and a flow of 1 mm/s this is one micrometre. So diffusion always wins on the smallest scale, whatever the flow does, and flow always wins on the large one. Every machine of this volume lives with both: *a flow for the long way, and diffusion for the last short one.*

## When stirring is worth nothing {#sec:stw-useless}

A spoon can only shorten a way through something that it can move. A grain of coffee with fine pores lies in the stream. Outside there is a storm. Inside the pores the water stands still, and the taste must walk out with the coin (@fig:stw-when-stirring-is-useless).

::: figure fig:stw-when-stirring-is-useless {fig=t2-01-when-stirring-is-useless width=1}
A grain with pores in a fast stream. Outside the flow carries everything. Inside only the coin works, and no spoon reaches it.
:::

::: example ex:stw-grain (The way out of a grain)
Say a grain has the radius 1.0 mm, and a molecule in its water walks like sugar. Then the way from the middle needs about
$$ \frac{(\qty{1.0e-3}{m})^2}{2\times\qty{5.2e-10}{m^2/s}} = \qty{960}{s} , $$
16 minutes. If you grind the grain ten times finer, it takes 10 s. If you stir ten times faster, it still takes 16 minutes.

*Look back.* The pores are crooked and part of the grain is solid, so the true time is longer. The advice does not change: grind, do not stir. We do not know how fast the taste of coffee walks, and we took sugar in its place.
:::

So ask two questions before you stir. *Which distance does the substance have to go? Can my spoon make this distance shorter?* If the answer to the second is no, stirring is worth nothing. The same holds for salt that goes into a piece of meat, for water that leaves wet wood, and for oxygen in a leaf. In Chapters 11 and 12 whole machines are built round grains that nobody can stir.

::: check chk:stirring-folds
1. A layer of 4 mm is folded three times. How thick are the layers, and how many times shorter is the time?
2. What does a spoon change: $D$, $L$, the coin, or the number of sugar molecules?
3. A bacterium of 1 µm swims with 10 µm/s to food that walks with $D = 5\times10^{-10}$ m²/s. What is $\mathrm{Pe}$? Does the swimming bring more food to its skin?
4. Name one thing in a kitchen where stirring helps and one where it does not.
:::
