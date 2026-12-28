---
title: Problems
---

You need $F = \qty{96485}{C/mol}$ and $RT/F = \qty{25.7}{mV}$ at 25 °C. One mmol/L is one mol/m³. "Our partner" is the one of @sec:duk-asks: one electron, 1 mmol/L, $D = \qty{7e-10}{m^2/s}$, and a fast crossing. All solutions here are solutions on paper.

## Short ones {#sec:duk-short-ones}

::: exercise exr:duk-other-speed {level=1 kind=computation}
The first peak of our partner is 0.225 mA/cm² at 0.10 V/s. How high is it at 0.40 V/s and at 0.025 V/s? At which speed is it 1.0 mA/cm²?
:::

::: exercise exr:duk-middle-and-z {level=1 kind=computation}
A fast couple with two dissolved forms has its peaks at 0.261 V and 0.232 V at 25 °C. What are its half-wave potential and its number of electrons?
:::

::: exercise exr:duk-clock-in-the-axis {level=1 kind=computation}
A scan goes from 0 to 0.60 V and back with 0.020 V/s. How long does it take? At which two times is the potential 0.50 V? What has the metal done between these two times, if the couple has its middle at 0.35 V?
:::

::: exercise exr:duk-small-filling {level=1 kind=computation}
A metal of 0.050 cm² has a double layer of 25 µF/cm². It is scanned with 0.20 V/s in a liquid without a partner. How large is the current on the way there, and how large on the way back? How far apart are the two lines? What becomes of this distance at 0.40 V/s?
:::

## Two ideas in each {#sec:duk-two-ideas}

::: exercise exr:duk-film-on-the-metal {level=2 kind=derivation}
Molecules sit in a film on the metal, $\Gamma$ moles on each square metre. Nothing has to walk. The crossing is fast, so the part $s$ of @eq:duk-share has reacted at each moment. (a) The current density is $zF\Gamma\,\mathrm{d}s/\mathrm{d}t$. Show that its highest value is $z^2F^2\Gamma v/(4RT)$. (b) Where is the peak on the axis, and where is the peak of the way back? (c) How high is it for $\Gamma = 1.0\times10^{-10}$ mol/cm², $z = 1$ and 0.10 V/s? (d) Two invented couples have these peaks:

| scan speed, V/s | 0.10 | 0.20 | 0.40 |
| ------ | ------ | ------ | ------ |
| couple A, µA | 10 | 20 | 40 |
| couple B, µA | 10 | 14 | 20 |

Which one sits in a film?
:::

::: exercise exr:duk-where-are-the-volts {level=2 kind=computation}
**Where are the volts?** A disc of 0.50 cm² is scanned at 0.10 V/s in our partner with 0.10 mol/L of potassium chloride. The liquid has 1.28 S/m [@shreiner2004]. The tip of the reference electrode is 1.0 cm away. Treat the liquid between them as a straight column with the area of the disc. (a) How large is its resistance? (b) How many millivolts does it take at the first peak, and how many at the second, where the current density is −0.155 mA/cm²? (c) What distance of the peaks do you expect? (d) What becomes of the loss at the first peak, if the tip comes to 1.0 mm? If the salt is ten times less? If the scan is ten times faster?
:::

::: exercise exr:duk-two-couples {level=2 kind=estimation}
A glass holds two fast couples with one electron each, both in the reduced form, with the same concentration and the same $D$. Their middles are at 0.10 V and 0.35 V. The scan starts at −0.20 V. (a) Where are the two first peaks? (b) The tail of the first couple has 0.39 of its peak when the second peak comes. How high is the second peak from zero, compared with the first? (c) A friend reads both peaks from zero and says: "The second substance has 39 percent more." Which line should he draw? (d) Sketch the way there.
:::

::: exercise exr:duk-few-partners {level=2 kind=estimation}
The double layer has 20 µF/cm², and it does not change with the potential. (a) At which scan speed is the filling current as large as the first peak of our partner? (b) Do the same for 0.10 and 0.010 mmol/L. (c) You want to find a trace of a substance. Do you scan fast or slowly? What speaks for the other choice?
:::

::: exercise exr:duk-which-part-is-slow {level=2 kind=computation}
**Which part is slow?** A couple with $D = \qty{7e-10}{m^2/s}$ has a crossing with $k = 0.0020$ cm/s. (a) Compute $\Lambda$ of @eq:duk-race at 0.020, 0.20 and 2.0 V/s. (b) Estimate the distance of the peaks at the slowest speed from the table in @sec:duk-slow. (c) A friend scans at 2.0 V/s only, finds nearly 290 mV and says that there are two different substances. Which test do you suggest? (d) How slow would the scan have to be for a distance of 62 mV? Why would you not do this in a glass that stands on a table?
:::

::: exercise exr:duk-curve-to-profile {level=2 kind=data views=true}
Use @fig:duk-five-points-five-profiles. (a) At which of the five points is the slope at the metal zero? How large is the current there? (b) At points 2 and 3 the tangents reach the full concentration at 23 µm and 64 µm. The partner at the metal is 25 percent and almost 0. Compute both current densities with @eq:duk-lack-over-length. (c) Point 5 has more partner at the metal than 30 µm farther out. In which direction does the partner walk at the metal, and which sign has the current? (d) Draw the profile of the *product* at point 3. (e) Say in one sentence what a mouse at the metal would notice between points 3 and 5, and what a mouse at 80 µm would notice.
:::

::: exercise exr:duk-warm {level=2 kind=computation}
(a) Compute $RT/F$ at 5, 25 and 35 °C. (b) How far apart are the peaks of a fast couple with one electron at these temperatures? (c) From 5 to 35 °C a diffusion coefficient in water grows about 2.3 times. By which factor does the first peak grow? (d) You measure 59 mV and not 57. Is a warm room a good excuse?
:::

## Longer ones {#sec:duk-longer-ones}

::: exercise exr:duk-pencil {level=3 kind=computation}
Compute a duck with a pencil. Use the boxes of Chapter 9 (@sec:way-one-rule). One step of time is one step of potential, 25.7 mV. Number the steps by $x = zF(E - E_{1/2})/RT = -4, -3, \ldots, 7$. Box 0 is the metal. The potential sets it to
$$ c_0 = \frac{1}{1 + \mathrm{e}^{x}}: \quad \qty{0.982}{};\ \qty{0.953}{};\ \qty{0.881}{};\ \qty{0.731}{};\ \qty{0.500}{};\ \qty{0.269}{};\ \qty{0.119}{};\ \qty{0.047}{};\ \qty{0.018}{};\ \qty{0.007}{};\ \qty{0.002}{};\ \qty{0.001}{}. $$
All other boxes begin with 1. In each step do three things. Set box 0 to its new value. Write down the current $\chi = (c_1 - c_0)/\sqrt2$. Then replace each box from 1 on by the mean of its two neighbours, all at once. (a) Why $\sqrt2$? (b) Do all twelve steps. Where is the largest $\chi$, and how large is it? (c) Compare with 0.446 at $x = 1.11$. Why is your peak too low? (d) Where in the table do you see the tail?
:::

::: exercise exr:duk-ball {level=3 kind=derivation}
A tiny ball with the radius $r_0$ stands in still liquid. Its current after a step was @eq:way-sphere. (a) In a scan, one step of potential takes $\tau = RT/(zFv)$. Compare the way $\sqrt{D\tau}$ with $r_0$. When has the layer enough time to become steady at each potential? (b) Compute $\sqrt{D\tau}$ for our partner at 0.010, 0.10, 1.0 and 10 V/s. (c) In the steady case, how does $j$ depend on the potential? Is there a peak? How does the way back run? (d) At which speed is $\sqrt{D\tau}$ equal to the radius of a ball of 5 µm? What will the curve look like far above this speed? (e) Compare the curve in (c) with that of a turning disc in @fig:duk-no-peak-when-stirred. What do both have in common?
:::

::: exercise exr:duk-second-peak-is-a-copy {level=3 kind=derivation}
Show that the second peak is a copy of the first one. Count the potential as $x$, and let the scan turn at $x = X$, far past the middle. (a) Show from @eq:duk-share that $1 - s(x) = s(-x)$. (b) Let $u$ be the time after the turn in steps of $\tau$. Then $x = X - u$. Show that the lack at the metal after the turn is $1 - s(-X + u)$. (c) The second law of Fick is linear, so you may add solutions. Write the current after the turn as the current of a metal that is held at the turn, minus the current of a *new* scan that starts at $-X$. (d) So from which line must you measure the second peak, and how high is it then? Test it with the numbers +70 and −155 µA/cm² of @sec:duk-which-line. (e) The current of the held metal still falls. Into which direction does this push the second peak? Is the distance larger or smaller than 57.0 mV?
:::

::: exercise exr:duk-product-disappears {level=3 kind=data}
The cobalt couple with 20 mmol/L of bromobutane, from the data of @sec:duk-cobalt [@sheng2024data]. The turn lies 289 mV past the middle.

| scan speed, V/s | 0.030 | 0.040 | 0.060 | 0.10 |
| ------ | ------ | ------ | ------ | ------ |
| first peak, µA | −7.17 | −8.23 | −10.01 | −12.93 |
| second peak, µA | 0.331 | 0.495 | 0.927 | 2.08 |

Without bromobutane the second peak is 0.70 times the first at each speed. (a) Compute the ratio of the peaks. (b) Estimate the time from the middle on the way there to the middle on the way back, for each speed. (c) Suppose that the product disappears with one rate constant $k$, so that the part $\mathrm{e}^{-kt}$ is left. Find $k$ from each speed. (d) Is it one constant? Name two things that the simple estimate leaves out. (e) What ratio do you expect at 1.0 V/s with $k = 0.3$ per second? Why is it not wise to scan at 1000 V/s?
:::
