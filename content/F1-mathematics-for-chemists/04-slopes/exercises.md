---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, a ruler and a calculator with $\mathrm{e}^x$ and $\ln$. Guess the sign of each slope before you compute it.

## First steps

::: exercise exr:slo-four-curves {level=1 kind=data}
@fig:slo-prob-curves shows four concentrations. Put them in order by height at 1 minute, and then by the size of their rate at 1 minute. Do the same for 8 minutes. Which substance is highest both times, and is it ever the fastest?
:::

::: figure fig:slo-prob-curves {fig=f1-04-prob-curves width=0.85}
For @exr:slo-four-curves. Four concentrations against the time. The curves are made up.
:::

::: exercise exr:slo-six-units {level=1 kind=computation}
You plot the first quantity upward and the second one to the right. Give the unit of the slope. Where you can, say in words what the slope tells.

1. the mass of a sample in grams against its amount in moles;
2. the absorbance, a pure number, against the concentration in mol/L;
3. the pressure of the air in bar against the height in kilometres;
4. the logarithm of a rate constant against the temperature in kelvin;
5. the amount of a gas in moles against its volume in litres;
6. the slope of a concentration, in mol/L per second, against the time in seconds.
:::

::: exercise exr:slo-sketch {level=1 kind=data views=true}
@fig:slo-prob-sketch shows a concentration over six hours. Draw a second pair of axes below it, with the same time axis. Draw the slope there, with numbers. At which times is there no slope? What does the slope do there?

The two graphs are one view. Now give another one. The dissolved substance is blue. What does somebody see in the beaker during the six hours, who has no instrument and no graph?
:::

::: figure fig:slo-prob-sketch {fig=f1-04-prob-sketch width=0.85}
For @exr:slo-sketch. A concentration that rises, falls and stays at zero. The numbers are made up.
:::

::: exercise exr:slo-which-tangent {level=1 kind=context}
Somebody has learned: "A tangent is a line that meets the curve in one point only." Look at the four lines through P in @fig:slo-prob-which-tangent. Which of them are tangents at P? For which of the four does the sentence give the wrong answer? Write a better sentence.
:::

::: figure fig:slo-prob-which-tangent {fig=f1-04-prob-which-tangent width=1}
For @exr:slo-which-tangent. Four lines through a point P of a curve.
:::

::: exercise exr:slo-squeeze {level=1 kind=computation}
One mole of an ideal gas stands at 298.15 K and 10 bar. What is its volume, and what is the slope of the volume against the pressure there? Use the slope to say how much the gas shrinks when the pressure rises by 0.5 bar. Then compute the change exactly. Why is the exact change smaller?
:::

::: exercise exr:slo-two-mays {level=1 kind=data}
These are the readings of $\ce{CO2}$ on Mauna Loa in five Mays [@scripps2026].

| May of | 2005 | 2010 | 2015 | 2020 | 2025 |
| --- | --- | --- | --- | --- | --- |
| $\ce{CO2}$, ppm | 382.05 | 393.16 | 404.51 | 416.58 | 429.66 |

Compute the four mean slopes. What do they do from one to the next? In September 2025 the reading was 424.11 ppm. A newspaper takes May 2020 and September 2025 and writes that the growth has slowed down to 1.4 ppm per year. Check the number. What is wrong with the sentence?
:::

::: exercise exr:slo-rate-falls {level=1 kind=context views=true}
Three sentences from laboratory books. For each one give the sign of the slope and the sign of the second derivative, and sketch a piece of the curve.

1. "The product still forms, but more and more slowly."
2. "The temperature falls, and it falls faster every minute."
3. "The absorbance has stopped rising and begins to fall."
:::

## Two ideas at once

::: exercise exr:slo-80 {level=2 kind=computation}
A reaction has the activation energy 80 kJ/mol. By how many percent does its rate constant grow for one kelvin at 25 °C, and at 100 °C? Use @eq:slo-arrhenius. Now take a step of ten kelvin from each of the two temperatures. Compute the factor from the slope of $\ln k$, and then from the law itself. Where does "ten degrees more, twice as fast" fit better?
:::

::: exercise exr:slo-inverse-square {level=2 kind=derivation}
Find the slope of $1/x^2$ from the beginning, as we did for $x^2$ and $1/V$: write the mean slope over a step $\Delta x$, bring the two fractions together, divide, and let the step shrink. Compare with @eq:slo-power. Then test your result with a calculator at $x = 2$ and $\Delta x = 0.01$.
:::

::: exercise exr:slo-c-over-t {level=2 kind=data}
A substance reacts by $c = c_0\,\mathrm{e}^{-kt}$ with $k = 0.050$ per minute.

| Time, min | 0 | 10 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- | --- |
| Concentration, mmol/L | 100.0 | 60.7 | 36.8 | 22.3 | 13.5 |

A friend computes the rate at 20 minutes as $36.8/20 = 1.84$ mmol/L per minute. Compute the true rate from the formula. Is your friend right? Try the same at 10 and at 30 minutes. Then say why it worked at 20 minutes, and only there.
:::

::: exercise exr:slo-match {level=2 kind=data views=true}
In @fig:slo-prob-match the upper row has three concentrations, and the lower row has their slopes in another order. Which slope belongs to which curve? Give one reason for each pair. Then leave the graphs, and write one sentence for each pair about the dissolved particles: do they become more or fewer in a drop of the solution, and when does this go fastest?
:::

::: figure fig:slo-prob-match {fig=f1-04-prob-match width=1}
For @exr:slo-match. Above: three concentrations against the time. Below: their slopes, mixed. The dashed lines are the zero of the slope. Computed curves.
:::

::: exercise exr:slo-three-absorbances {level=2 kind=data}
A coloured solution has the absorbance 0.701 at 400 nm, 0.748 at 410 nm and 0.722 at 420 nm. At which wavelength is the top, if a parabola fits near it? How high is it there? Each reading can be off by 0.002. Raise the first by this much and lower the last by as much. How far does the top move? Is it fair to print the result as 411.438 nm?
:::

::: exercise exr:slo-cold-lake {level=2 kind=estimation}
A lake is 10 m deep and has a temperature of 8 °C everywhere. The cold air takes 100 joules in each second from each square metre. This number is assumed. How long does it take until the whole lake is at 4 °C? After that only the top cools. How long does it take until a layer of 10 cm goes from 4 °C to 0 °C? A kilogram of water needs 4.2 kJ for a kelvin. What does the comparison say about small ponds and large lakes? This is a sum on paper. It does not tell when ice can carry anybody.
:::

::: exercise exr:slo-best-gap {level=2 kind=computation}
You want the slope of the sugar curve of 1850 at 60 minutes from two readings, $h$ minutes before and $h$ minutes after. The noise gives the error $\sqrt{2}\,\sigma/(2h)$ with $\sigma = 0.1$ degrees. For a curve $D\,\mathrm{e}^{-kt}$ the bend gives an error of nearly $D\,k^3h^2/6$, where $D$ is the distance from the end at 60 minutes, here 54.3 degrees, and $k = 0.0031$ per minute. Compute both errors for $h$ = 15, 30, 45, 60 and 90 minutes. Add them as squares and take the root. Which $h$ is best? The text took 15. Was that good?
:::

## Longer ones

::: exercise exr:slo-why-peak {level=3 kind=derivation}
A strong acid is titrated with a strong base. Call $d$ what the acid is ahead of the base: $d = [\ce{H^+}] - [\ce{OH^-}]$. The drops change $d$ evenly. The water keeps $[\ce{H^+}][\ce{OH^-}] = K_\mathrm{w}$, with $1.0 \times 10^{-14}$ for concentrations in mol/L.

1. Find $[\ce{H^+}]$ from $d$, and then the slope of the pH against $d$.
2. For which $d$ is the slope largest in size? How large is it?
3. In a flask with 25 mL of acid, both solutions have 0.100 mol/L. How much does $d$ change for each millilitre at the equivalence point? How large is the slope of the pH there, per millilitre?
4. How many millilitres wide is the peak at half its height? A drop has about 0.05 mL. What does a meter show of the peak?
:::

::: exercise exr:slo-warm-room {level=3 kind=data}
Test the idea that the warm room made Wilhelmy's reaction faster around noon. The temperatures of his table are 15.5 °C at 15 minutes, 18 °C at 330, 16 °C at 390, 15 °C at 510 and 14.5 °C at 630.

| Time, min | 15 | 105 | 270 | 390 | 510 | 630 |
| --- | --- | --- | --- | --- | --- | --- |
| Angle, ° | 43.75 | 28.25 | 8.25 | −1.75 | −7.00 | −10.00 |

1. Compute the relative rate over 15 to 105, 270 to 390 and 510 to 630 minutes, from the logarithm of the distance to $-18.54$ degrees.
2. How large is the error of each of them, for 0.1 degrees in each reading?
3. Do the three values follow the temperature? Which activation energy would the first and the second value give, if the first belongs to 15.5 °C and the second to 17.5 °C?
4. Wilhelmy gives $-17.98$ degrees as the end for his warmest hour and $-18.89$ for the last one. Use these for the second and the third interval. What happens to the activation energy between them, and how far do you trust it?
:::

::: exercise exr:slo-two-decays {level=3 kind=derivation}
A vial holds two kinds of nuclei that decay side by side, $N = N_1 + N_2$, with the constants $k_1$ and $k_2$. Show that the relative rate $-\mathrm{d}\ln N/\mathrm{d}t$ is a mean of $k_1$ and $k_2$ in which each kind counts with its share. Show that this mean can only fall with time. What does the graph of $\ln N$ look like, and how can you read both constants from it?
:::

::: exercise exr:slo-when-does-it-show {level=3 kind=data}
The table has the highest and the lowest monthly value of $\ce{CO2}$ on Mauna Loa for eight years, in ppm [@scripps2026].

| Year | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Highest | 411.94 | 414.90 | 416.58 | 419.42 | 420.90 | 424.12 | 427.17 | 429.66 |
| Lowest | 405.46 | 408.61 | 410.71 | 413.36 | 415.38 | 417.38 | 421.60 | 424.11 |

You may look at the air only once in a year, in a month that somebody else picks. How many years must pass before the later value is surely larger than the earlier one? First estimate it from the size of the season and the growth of a year. Then check it with the table. What does your answer teach about a trend that is measured for a short time?
:::
