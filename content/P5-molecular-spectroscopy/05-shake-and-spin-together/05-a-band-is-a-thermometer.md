---
title: A Band Is a Thermometer
---

The places of the teeth belong to the molecule. The heights belong to the crowd, and the crowd knows how warm it is. So the same picture that gave you the length of a bond also gives you the temperature of a gas, from far away and without touching it.

## Warm hills {#sec:hcl-warm-hills}

Think of a gas in a closed space, so that the number of molecules stays the same. Now it is not at 298 K but at 1000 K. What did you predict?

The hills *sink*, and they *move apart*. In the cold tube the strongest line of the R branch is R(2), and the one of the P branch is P(3). In the hot tube they are R(5) and P(5). The two tops were 123 cm⁻¹ apart, and now they are 222. The same molecules are spread over more rungs, so each single rung holds fewer of them. The tallest tooth is only half as high as before. No tooth has moved from its place.

::: figure fig:hcl-warm {fig=p5-05-warm-the-band width=1 interactive=warm-the-band}
The band of hydrogen chloride at two temperatures, with the same number of molecules. Calculated from the constants of @sec:hcl-all-pairs. The faint bands of molecules that shake already before the photon comes are left out.
:::

And the far teeth, which were nearly nothing at 298 K, have grown. R(8) had a tenth of the height of the strongest line, and now it has four fifths. They are the best thermometer. A tooth near the middle changes little, and a tooth far out changes by powers of ten.

There is a quick way for a band whose teeth you cannot see one by one. The crowd is largest near $J + \tfrac12 = \sqrt{kT/2hc\tilde B}$, and a line that starts there stands about $2\tilde B(J+\tfrac12)$ away from the middle. So the distance of the two tops is about
$$ \Delta\tilde\nu_\text{tops} = \sqrt{8\tilde B\,\frac{kT}{hc}}. $$ {#eq:hcl-tops}
Here $kT/hc$ is the heat as a wavenumber, 207 cm⁻¹ at 298 K and 695 at 1000 K. With $\tilde B$ = 10.44 the formula gives 132 and 241 cm⁻¹. It is some percent too large, but it needs no single tooth. Four times the temperature is twice the distance.

## From areas to a temperature {#sec:hcl-area}

A better way uses single teeth. The strength of a line of the R branch is a product of three things: how many molecules are in $J$, which share of them goes to R, and how much a photon of this colour is worth.
$$ A_\mathrm{R}(J) \propto \underbrace{(2J+1)\,\mathrm{e}^{-hc\tilde F(J)/kT}}_\text{crowd} \times \underbrace{\frac{J+1}{2J+1}}_\text{share} \times\ \tilde\nu . $$
The $2J + 1$ cancels. Bring $J+1$ and $\tilde\nu$ to the other side and take the logarithm:
$$ \ln\frac{A_\mathrm{R}(J)}{(J+1)\,\tilde\nu} = \text{constant} - \frac{hc}{kT}\,\tilde F(J). $$ {#eq:hcl-boltzmann-plot}
Plot the left side against the height of the lower rung. If the gas has one temperature, the points lie on a straight line that falls, and its slope is $-hc/kT$. The constant $hc/k$ is 1.4388 K cm. For the P branch, put $J$ in the place of $J+1$.

::: figure fig:hcl-line-temperature {fig=p5-05-line-gives-the-temperature width=1}
Five areas of the R branch, each divided by $J+1$ and by its place, as logarithms against the height of the lower rung. The steeper the line, the colder the gas. Points for a tube at 373 K, calculated; the dashed line shows where they would lie at 298 K.
:::

::: example ex:hcl-warm-tube (How warm is the tube?)
Somebody gives you four areas of a band of hydrogen chloride and not the temperature: R(0) 39.7, R(2) 94.9, R(4) 91.2 and R(6) 53.4, in the same unit. (We calculated them, so there is a right answer.) The lower rungs have the heights 0, 62.6, 208.6 and 437.6 cm⁻¹. How warm is the gas?

A guess first. In a room the strongest line is R(2), and R(4) has 0.83 of its height. Here R(4) is nearly as strong as R(2). So the tube is warmer than a room.

The sum, with the first and the last one. Divide by $J+1$: 39.7 and 7.63. Divide by the places 2906 and 3014, and only their ratio counts: the last one becomes $7.63 \times 2906/3014 = 7.36$. Then
$$ \ln\frac{\qty{39.7}{}}{\qty{7.36}{}} = \qty{1.685}{} = \frac{\qty{1.4388}{} \times \qty{437.6}{}}{T}, \qquad T = 374\ \mathrm{K}. $$

*What this means:* it is about 100 °C. The right answer is 373 K. If you had forgotten the places, you would have found 382 K. If you had taken the bare areas without $J+1$, the logarithm would even have the wrong sign, and the temperature would be negative. The directions are not a small correction.
:::

How sure is such a temperature? Suppose each area is wrong by 3 percent. Then the logarithm of the ratio is wrong by about 0.04, and 0.04 of 1.685 is 2.5 percent of $T$, or 9 K. With a line farther out the lever is longer and the error smaller, as long as the line is strong enough to be measured. It is the same lesson as with the length: *go far out*.

## The height lies {#sec:hcl-height-lies}

Why areas, and not heights? A height is easier to read.

A line of a thin gas is narrow, often only a hundredth of a wavenumber wide or less. Many machines cannot see so finely. Such a machine takes a mean over a window, say of 0.5 or 1 cm⁻¹. A deep and narrow gap becomes a shallow and wide one (@fig:hcl-height-lies). Its height is smaller, ten times or a hundred times. But what is lost in height is won in width, and the *area* stays the same.

::: figure fig:hcl-height-lies {fig=p5-05-height-lies-area-does-not width=1}
One line, seen by two machines. Its own width is 0.1 cm⁻¹. The coarse machine has a window of 1 cm⁻¹ and shows a tenth of the height. The two areas are equal. Calculated.
:::

If all lines have the same width, all heights shrink by the same factor, and ratios of heights are still right. But the widths are not always the same, and Chapter 10 tells why.

There is a second trap, and against it no area helps. A line that has eaten nearly all light of its colour cannot grow any more. Double the gas, and the strong tooth stays as it is while the weak ones double. A temperature from such teeth is too high, because the strong lines near the top look too weak. This is why we do not read a temperature from the record of 1960: its strongest lines are nearly full. A chemist who wants a temperature takes *less* gas.

::: check chk:hcl-hotter
@fig:hcl-check-hotter shows two bands of carbon monoxide, G and H. (Carbon monoxide is a poison that nobody can see or smell. Here it is only a drawing.) A coarse machine has seen them, so the teeth have run together.

1. Which gas is hotter?
2. How many times as hot is it, if you use the distance of the tops?
3. Has the bond of the hotter gas another length? How would you see it?
:::

::: figure fig:hcl-check-hotter {fig=p5-05-check-hotter width=1}
For @chk:hcl-hotter. Two calculated bands, drawn as a machine with a window of 8 cm⁻¹ would show them. Each one is scaled to the same height.
:::
