---
title: A length in three tables
---

**A lab on paper.** You need this page, a calculator, a sheet of squared paper and about 45 minutes. In @sec:the-units-check-the-equation the unit of $D$ gave us a time. Now it gives you a length. You do not know yet what the length is, and that is why this is a lab.

## Guess first {#sec:uni-lab-guess}

In warm water two things change. The molecules get away faster, so $D$ grows. And the water flows more easily, so its *viscosity* $\eta$ falls. The viscosity says how thick a liquid is: 0.89 mPa s for water at 25 °C, much more for honey. Its unit is the pascal second.

1. From 0 to 100 °C $D$ grows by a factor of 7.6. By which factor will $\eta$ fall: about 2, about 6 or about 50?
2. Can you make a length from $D$, $\eta$ and the energy $k_\mathrm{B}T$ of the random motion? None of the three is a length. If it works, how long will it be: like an atom, like a bacterium, or like a hair?

::: lab lab:uni-hidden-length (A length from three tables) {kind=data data=water-diffusion}

**The numbers.** $D$ was measured by one group from 0 to 100 °C [@dietrich2018]. The viscosity comes from an equation for water at normal pressure [@iapws2011]. The constant is $k_\mathrm{B} = 1.3806 \times 10^{-23}$ J/K.

| $t/\text{°C}$ | 0 | 10 | 25 | 40 | 60 | 80 | 100 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $D/(10^{-9}\,\mathrm{m^2/s})$ | 1.130 | 1.536 | 2.296 | 3.240 | 4.772 | 6.582 | 8.623 |
| $\eta/(\mathrm{mPa\,s})$ | 1.792 | 1.306 | 0.890 | 0.653 | 0.466 | 0.354 | 0.282 |

**Your work.**

1. **Three units.** Write the units of $k_\mathrm{B}T$, $\eta$ and $D$ with kg, m and s. A joule is $\mathrm{kg\,m^2/s^2}$, and a pascal is $\mathrm{kg/(m\,s^2)}$.
2. **The powers.** Look for powers $a$, $b$ and $c$ so that $(k_\mathrm{B}T)^a\,\eta^b\,D^c$ is a length. You get one equation for kg, one for m and one for s, as in @fig:uni-match-powers. How many solutions are there?
3. **The length.** Compute it at 25 °C. Take care of the kelvins and of the powers of ten in the heads.
4. **All seven columns.** Compute the length for the others. Plot it against $t$, with an axis that begins at zero.
5. **The number in front.** Einstein's theory for a small ball in a liquid says $D = k_\mathrm{B}T/(6\pi\eta r)$ when the liquid sticks to the ball. When it slips along the ball, $4\pi$ stands in place of $6\pi$ [@aitken2021]. Which two radii do you get at 25 °C? Compare them with ice, where the centres of two neighbours are 2.76 Å apart (@sec:axes-that-lean).
6. **A test in the cold.** Very clean water can stay liquid far below 0 °C. At −19.15 °C its viscosity is 4.18 mPa s. Use your length, and predict $D$. Do it before you read on.

:::

Stop here until you have a number for step 6.

## Compare {#sec:uni-lab-compare}

**Three units.** $k_\mathrm{B}T$ has $\mathrm{kg\,m^2/s^2}$, $\eta$ has $\mathrm{kg/(m\,s)}$ and $D$ has $\mathrm{m^2/s}$.

**The powers.** The kilogram gives $a + b = 0$. The second gives $-2a - b - c = 0$, and the metre $2a - b + 2c = 1$. The first two make $b = c = -a$. Then the third says $2a + a - 2a = 1$, so $a = 1$. There is one solution and no other:
$$ \ell = \frac{k_\mathrm{B}T}{\eta\,D}. $$ {#eq:uni-hidden-length}

**The length.** At 25 °C
$$ \ell = \frac{1.3806\times10^{-23}\,\mathrm{J/K} \times 298.15\,\mathrm{K}}{0.890\times10^{-3}\,\mathrm{Pa\,s} \times 2.296\times10^{-9}\,\mathrm{m^2/s}} = 2.01\times10^{-9}\,\mathrm{m}. $$
That is two nanometres, as long as seven molecules of water in a row. No microscope was used for it. One group measured how fast molecules get away, others measured how easily water flows, and nobody measured a length of this size.

**All seven columns.** The results are 1.86, 1.95, 2.01, 2.04, 2.07, 2.09 and 2.12 nm. Look at @fig:uni-up-and-down. $D$ grows by a factor of 7.6, $\eta$ falls by a factor of 6.4, and the length changes by 14 percent.

::: figure fig:uni-up-and-down {fig=f1-01-up-and-down width=1 interactive=up-and-down}
Three quantities for water, each divided by its value at 0 °C. One goes up, one goes down, and the length made from both stays nearly where it was.
:::

The units did not promise this. They said: *if* nothing but $k_\mathrm{B}T$, $\eta$ and $D$ plays a part, then it must be this fraction. That the fraction stays nearly the same is a result of the measurements. So over this range one thing holds both quantities: what makes water thin also lets its molecules go. The slow rise of 14 percent is real too, for the numbers are good to about one percent. It is the part that we left out.

**The number in front.** With $6\pi$ the radius is 0.107 nm, and with $4\pi$ it is 0.160 nm. Half the distance between neighbours in ice is 0.138 nm, and this lies between the two (@fig:uni-ball-sizes). Another group measured $D$ from 4 to 60 °C, used $4\pi$, and found 0.142 nm [@aitken2021]. The theory was made for a ball that is large beside the molecules of the liquid. Here the ball *is* one of them. That the size comes out so well is more than we could expect.

::: figure fig:uni-ball-sizes {fig=f1-01-ball-sizes width=1}
Two neighbours in ice, and the two balls that the theory gives for a molecule in water at 25 °C, all on one scale.
:::

**A test in the cold.** With $\ell = 2.0$ nm you get
$$ D = \frac{1.3806\times10^{-23} \times 254.0}{4.18\times10^{-3} \times 2.0\times10^{-9}}\,\frac{\mathrm{m^2}}{\mathrm{s}} = 0.42\times10^{-9}\,\frac{\mathrm{m^2}}{\mathrm{s}}. $$
A group measured 0.438 in this unit, with an uncertainty of 5 percent [@dietrich2018]. If you took 1.9 nm, you got 0.44. A length that you found between 0 and 100 °C works 19 degrees below the end of your table. In @fig:uni-hidden-length are all twenty values. Near 0 °C the two groups do not agree well: 1.13 for $D$ at 0 °C, and 1.05 a third of a degree above it. This is more than the errors that they give. When you see such a step, do not explain it with chemistry before you have asked how each group measured.

::: figure fig:uni-hidden-length {fig=f1-01-hidden-length width=1}
The length $k_\mathrm{B}T/(\eta D)$ for water, from two groups. The points below 0 °C are for water that is still liquid. The bars show the uncertainty of 5 percent of the second group.
:::

## What the lab cannot say

It cannot tell you what the length *is*. We called it a radius because a theory told us so, and the theory has a number in front that the units do not see. It also does not say that the rule goes on for ever. A group that put hot water under high pressure found that the product $\eta D$ did not stay the same at one temperature [@aitken2021]. A measurement can show this, and the units cannot.

What it can do is this. When you meet three quantities and have no theory, ask which length, time or energy they make. It costs five minutes, and it tells you the size at which you have to look.
