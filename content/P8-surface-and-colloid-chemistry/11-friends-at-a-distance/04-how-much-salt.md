---
title: How Much Salt?
---

The charge of the grains is there, and the hill is there. You have a spoon of salt. How much of it opens the door?

## The hill melts {#sec:dlv-hill-melts}

Salt does nothing to the pull. It shortens the reach of the push. So the push at the place of the hill gets smaller, the pull stays, and the hill sinks and moves inward.

::: example ex:dlv-hill (Five salts for the model grain)
How high is the hill between two grains with $r = 100$ nm, $A_\mathrm{H} = 10^{-20}$ J and 30 mV, in table salt with 1, 10, 50, 100 and 200 mmol/L?

There is no short formula for the top of the hill. Compute @eq:dlv-sum for many gaps, and take the largest value.

| Salt in mmol/L | Debye length | Top at the gap | Height |
| ---: | ---: | ---: | ---: |
| 1 | 9.6 nm | 1.6 nm | $64\,k_\mathrm{B}T$ |
| 10 | 3.0 nm | 1.0 nm | $45\,k_\mathrm{B}T$ |
| 50 | 1.4 nm | 0.7 nm | $25\,k_\mathrm{B}T$ |
| 100 | 0.96 nm | 0.7 nm | $15\,k_\mathrm{B}T$ |
| 200 | 0.68 nm | 0.6 nm | $3.6\,k_\mathrm{B}T$ |

At 300 mmol/L no hill is left.

*Look at the steps.* From 1 to 10 mmol/L the hill loses a third, and it is still so high that no grain gets over it. From 100 to 200 mmol/L it loses three quarters. The water stays brown for a long time while you add salt, and then it clears almost at once.
:::

::: figure fig:dlv-hill-melts {fig=p8-11-hill-melts width=1}
The energy of two model grains in six salt waters. The pull is the same in all of them. Computed.
:::

::: figure fig:dlv-tubes {fig=p8-11-tubes-in-a-row width=1}
What one would see after a day in six tubes with the same grains and more and more salt. Between two neighbours the picture turns over. A drawing for our model grain, with invented heights of the mud.
:::

::: figure fig:dlv-three-views {fig=p8-11-three-views-forces width=1}
Little salt and much salt, in three views. What one sees in the glass, what the grains and their clouds do, and the curve of the energy.
:::

## The corner {#sec:dlv-corner}

People have looked for this turn for more than a hundred years, with tubes in a row as in @fig:dlv-tubes. In a works for drinking water it is done to this day (@sec:tap-why-not).

::: definition def:dlv-ccc (Critical coagulation concentration) {lean="none: a definition"}
The **critical coagulation concentration** $c_\mathrm{c}$ of a salt for given grains is the lowest concentration at which every meeting of two grains makes them stick.
:::

For the theory this is the salt at which the top of the hill just touches the zero line. Then two things hold at one gap: the energy is zero, and the curve is level there. The first one says that push and pull are equally large. The second one says that their slopes are equal. The slope of the push is the push divided by $\lambda_\mathrm{D}$, and the slope of the pull is the pull divided by $h$. Both can be true only if
$$ h = \lambda_\mathrm{D} . $$ {#eq:dlv-corner-gap}
What a neat result: at the corner the top of the hill stands exactly one Debye length away. Put it into the first condition, and the Debye length of the corner follows,
$$ \lambda_\mathrm{c} = \frac{\mathrm{e}\,A_\mathrm{H}}{24\pi\,\varepsilon_\mathrm{r}\varepsilon_0\,\varphi_*^2} . $$ {#eq:dlv-corner}
Here $\mathrm{e}$ is the number 2.718. For the model grain this is 0.61 nm, and @eq:dlv-fade turns it into 0.25 mol/L. The radius has dropped out. Small and large grains of one stuff have the same corner.

Do you see how touchy this is? The salt goes with $1/\lambda_\mathrm{c}^2$, so with the *fourth* power of the potential. A potential that is 20 percent higher needs twice as much salt.

::: example ex:dlv-latex (Ten waters and one corner)
Marco Galli and his colleagues looked at the clumping of plastic balls with a plus charge in ten salt waters. In each one they measured how much slower the balls clump than at the fastest [@galli2020data].

| Salt in mol/L | 0.050 | 0.10 | 0.20 | 0.35 |
| --- | ---: | ---: | ---: | ---: |
| Times slower | 21,500 | 362 | 1.6 | 0.88 |

Where is the corner? Between 0.05 and 0.10 mol/L the number falls by a factor of 60. From 0.20 to 0.35 it hardly changes any more, and all values from there on are near 1. A value of 0.88 is 1 with the error of the measurement. The corner lies at about 0.2 mol/L.

*And the theory?* The authors measured the mobility of the balls, made zeta potentials of it, and put them into the theory. The file of their figure has the corner at 0.20 mol/L, and the text of the article says 0.225. In @lab:dlv-latex you find it with your own ruler.
:::

::: figure fig:dlv-latex-corner {fig=p8-11-latex-corner width=1}
How much slower than the fastest the plastic balls clump, against the salt. Both axes go in steps of ten. Two lines meet in a corner. Measured, data from [@galli2020data].
:::

That looks like a triumph. Look a second time. To get such a fit the authors had to use a Hamaker constant of 2 to $3\times10^{-21}$ J, while the best theory says $9\times10^{-21}$ J for this stuff. They think that the balls are rough [@galli2020]. With this one change they computed the corner for grains and salts of many kinds. On average the result was 38 percent off. For a force between things that nobody can see this is good. For a promise to a waterworks it is not good enough, and so the tubes stay in use.

## Back to the river {#sec:dlv-back-to-the-river}

A soft river has about 1 mmol/L of salt, and the sea has about 700 mmol/L (@ex:dlv-reach). Most corners for salts with single charges lie between 10 and 200 mmol/L [@overbeek1980]. So the mud does not need the full sea. In a mixture with one part of sea water and a few parts of river water the hill is gone.

This agrees with what people found in real mud. Two common clays, illite and kaolinite, clump best with 9 to 13 grams of salt in a kilogram of water, and a third one, montmorillonite, with 20 to 24 grams [@deng2022]. The sea has 35. The authors of this review also give a warning. River mud wears a coat of brown matter, threads and living slime, and then the sum of pull and push cannot always be applied.

So this chapter has told you a true part of the story of the photograph, and only a part. Salt takes the hill away. The tide and the wind bring the grains together, slime ties them, and the wide and slow water lets the flakes fall.

::: check chk:dlv-salt (Check yourself)
1. Someone says: "With twice the salt the water clears twice as fast." Is this right far below the corner? And far above it?
2. The balls of @ex:dlv-latex sit in 0.35 mol/L. Someone adds more salt, up to 1 mol/L. What happens to the speed of the clumping?
3. Two powders of the same stuff have the same zeta potential. One is ten times finer. Which one needs more salt to reach the corner, by @eq:dlv-corner?
:::
