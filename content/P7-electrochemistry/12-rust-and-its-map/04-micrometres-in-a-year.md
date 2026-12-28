---
title: Micrometres in a year
---

"This steel corrodes with two microamperes on a square centimetre." Would you walk over a bridge made of it? Nobody can feel a microampere. So we turn it into a length.

## From current to thickness {#sec:pou-current-to-thickness}

Each two electrons that leave the iron stand for one atom that has left. Count the electrons of a year, and you have the atoms of a year. Their volume over the area is the thickness that is gone.

::: derivation der:pou-loss (Thickness from a current) {lean="none: a count of electrons with the density of the metal"}
A metal with the molar mass $M$ and the density $\rho$ dissolves with the current density $j_\mathrm{corr}$, and each atom gives $z$ electrons.

*Step 1. The amount.* By @eq:cor-faraday, one square metre loses $j_\mathrm{corr}t/(zF)$ moles in the time $t$.

*Step 2. The volume.* One mole has the volume $M/\rho$. We assume that the loss is the same everywhere on the metal.

*Step 3. The thickness.*
$$ d = \frac{j_\mathrm{corr}\,M\,t}{z\,F\,\rho}. $$ {#eq:pou-loss}
:::

::: example ex:pou-year (One microampere for a year)
How much iron does 1 µA/cm² take in one year, and how much zinc?

*Units.* 1 µA/cm² is 0.0100 A/m². A year has $3.156\times10^{7}$ s.

*Iron,* with 55.85 g/mol and 7870 kg/m³:
$$ d = \frac{\qty{0.0100}{} \times \qty{0.05585}{} \times \qty{3.156}{}\times10^{7}}{2 \times \qty{96485}{} \times 7870} = \qty{1.16e-5}{m} = \qty{11.6}{}\ \text{µm}. $$

*Zinc,* with 65.38 g/mol and 7130 kg/m³: 15.0 µm.

*Check.* The still water of @ex:pou-where-they-cross let 21.6 µA/cm² through. That makes $21.6 \times 11.6 = 251$ µm, the quarter of a millimetre of Volume P2.
:::

::: figure fig:pou-current-to-thickness {fig=p7-12-current-to-thickness width=1}
One microampere on each square centimetre of iron. In a second it takes a few million million atoms, in a day 32 nm, and in a year 11.6 µm, about a sixth of the width of a hair. The hair has 70 µm here, and real hairs differ.
:::

So keep one number: a microampere on a square centimetre is about twelve micrometres of iron in a year. For most metals of daily life the answer lies between 10 and 25.

The bridge with 2 µA/cm² loses 23 µm in a year. In forty years that is about a millimetre. You may walk over it. Somebody should measure it now and then.

## Who sets the pace? {#sec:pou-oxygen-sets-the-pace}

In @fig:pou-two-lines-cross the iron line met the oxygen line on the level part, the ceiling. This is the usual case for iron in water that is neither strong acid nor poor in salt. Then the loss is the amount of oxygen that arrives, and nothing else.

::: figure fig:pou-oxygen-sets-the-pace {fig=p7-12-oxygen-sets-the-pace width=1}
Three crossings. In still water the oxygen line has a low ceiling. Moving water makes the layer thinner and lifts the ceiling, here ten times. In acid the hydrogen ions take electrons, too, and near this crossing they have no ceiling. The lines are invented, only the ceiling of still water is computed.
:::

Look at what this means. A cheap steel and a better one, both without a skin, lose the same in the same still water. Old rust on the metal is a second layer that oxygen must cross, so it lowers the ceiling. Moving water makes the layer thinner. If the layer gets ten times thinner, the loss grows ten times, and the potential rises by only 118 mV.

Chapter 9 has the same sum with a layer of half a millimetre and finds twice the loss. Nobody knows the layer in a pond to a factor of two. So a computed loss is an order of size.

In acid the picture changes. Hydrogen ions are small and fast and there are many of them. Then the crossing lies on two sloping lines, and now the metal matters: another steel has another line. With the invented numbers of the figure, at pH 2, the crossing gives 86 µA/cm², or 1.0 mm in a year. @exr:pou-acid-crossing has the steps.

## A scale of losses {#sec:pou-scale-of-losses}

::: figure fig:pou-rates-side-by-side {fig=p7-12-rates-side-by-side width=1}
Loss of metal in a year, on a scale where each step is a factor of ten. Bars with a full colour are ranges that somebody weighed. Open bars are computed in this chapter from a current. The two ends of the pipes' bar belong to different times in the soil. Values from [@galvanizers2026; @aga2021; @schwerdtfeger1971].
:::

The scale has nearly four powers of ten between the skin of a stainless steel and an iron nail in our invented acid. The pipes of the opening lie in the middle, from 1.8 µm in a year at Sardis, in the mean of seven years, to 65 µm at Berwick, in the mean of the first two. The steel of a city street lies in the same range, though it is wet for only a part of the time.

Where does gold stand? We looked for a measured value and did not find one that we could open and check. So gold is not in the figure.

Which loss is small? That depends on the wall. A water tank of 5 mm may lose 1 mm in its life. A tin with a wall of 0.2 mm may not. And all this holds for a metal that goes evenly. A pit is a different danger. The same report has a steel pile that was pulled out of the ground after twelve years. Its current stood for an even loss of 17 µm in a year, so for 0.2 mm in all. But the workers counted 34 pits with depths from 1.3 to 2.6 mm [@schwerdtfeger1971]. The even loss tells you about the strength of a wall. It does not tell you when it leaks.

## Weigh it or measure it? {#sec:pou-weigh-or-measure}

::: figure fig:pou-weigh-or-measure {fig=p7-12-weigh-or-measure width=1}
Two ways to the same number. The balance is right about the past. The current is a guess about today.
:::

Weighing is the judge. You clean the metal, weigh it, let it lie, clean it again, and weigh it again. But a thin loss needs much patience. A clip that loses 0.25 mm in a year loses 5 µm in a week, about ten milligrams. And the metal must come out of the ground.

The push with a small current needs a minute, and the metal stays where it is. You can come back every month. It has its own weak points. You need the slopes of the lines, or you guess them. You get the rate of today and not the sum of the years. And you must know the area that rusts.

At the Mississippi both were done on the same pipes, and so one can test the other. That is the reason why we use this old report. In @lab:pou-pipe-in-the-soil you do the test yourself.

::: figure fig:pou-check-thickness {fig=p7-12-check-thickness width=0.9}
For the check below. Four walls with their current densities.
:::

::: check chk:micrometres-in-a-year
1. Which walls of @fig:pou-check-thickness lose less than a tenth of their thickness in ten years?
2. A nail in still water loses 0.25 mm in a year. You put in a nail of a steel that gives ten times the current at each potential. What is its loss now?
3. Copper can leave as $\ce{Cu+}$ or as $\ce{Cu^2+}$. For the same current, in which case does the metal lose more?
4. In a closed heating system the same water goes round for years and the iron hardly rusts. What is missing in it, and where did it go?
:::

You can stop the oxygen with paint, and you can slow it down with still water. Some metals need neither. They stand in the rain with a loss of less than a micrometre in a year, and nobody has painted them.
