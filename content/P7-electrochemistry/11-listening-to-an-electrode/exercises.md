---
title: Problems
---

You need $RT/F = \qty{25.69}{mV}$ at 25 °C and $\omega = 2\pi\nu$. If nothing else is said, a layer has 20 µF/cm², both partners give or take one electron, and $D = 7\times10^{-10}$ m²/s. The walk has $\sigma_\mathrm{w} = 142$ ohm cm² $\text{s}^{-1/2}$ when both partners have 1.0 mmol/L. All work here is on paper.

## Short ones {#sec:imp-short-ones}

::: exercise exr:imp-a-point {level=1 kind=computation}
A wave of 4.0 mV and 50 Hz goes to an electrode. The current has a height of 0.20 mA/cm², and its top comes 2.0 ms before the top of the voltage. Compute the length and the angle, and then $Z'$ and $-Z''$.
:::

::: exercise exr:imp-layer-from-top {level=1 kind=computation}
An arc is a half circle from 6.0 to 146 ohm cm², with its top at 57 Hz. How large is the layer? Is it a sensible size for a smooth metal?
:::

::: exercise exr:imp-current-from-width {level=1 kind=computation}
Take the arc of @exr:imp-layer-from-top. How large is the exchange current density? The electrode has 2.0 cm². How wide is the arc in ohm, and how large is the exchange current?
:::

::: exercise exr:imp-tip-of-the-reference {level=1 kind=computation}
The tip of a reference electrode stands 1.0 mm in front of a flat metal, in a liquid with 1.28 S/m. Where does the half circle begin? You pull the tip back to 2.0 mm. What happens to the left end, to the width and to the frequency of the top?
:::

## Two ideas in each {#sec:imp-two-ideas}

::: exercise exr:imp-ten-times {level=2 kind=computation}
Take the electrode of @ex:imp-way-decides. Now both partners get ten times the concentration. Chapter 7 says that $j_0$ then also gets ten times as large, when both grow together. Sketch the old and the new spectrum on one axis. Where is the new top? At which frequency does the walk now weigh as much as the step? Then do it again for a better metal, which has ten times the $j_0$ at the *old* concentration.
:::

::: exercise exr:imp-a-bad-clip {level=2 kind=context}
A clip holds the wire at the electrode, and it is rusty. The rust has 10 ohm for the area of 1.0 cm², and it acts like a small capacitor of 1.0 µF beside this resistance. What does the clip add to the spectrum, and at which frequency? Somebody takes the new arc for a fast second step. Name two tests with which you can show that it is the clip.
:::

::: exercise exr:imp-two-that-melt {level=2 kind=computation}
Two steps lie in a row. Each has 10 ohm cm² with a layer beside it. The first layer has 20 µF/cm². The second has five times as much, and in a second electrode a hundred times as much. Compute for both electrodes the frequencies of the two tops, and $-Z''$ at the frequency in the middle, $\nu = \sqrt{\nu_1\nu_2}$. Which spectrum shows two arcs, and which one shows a single flat one? How high would one half circle of 20 ohm cm² be?
:::

::: exercise exr:imp-one-hour {level=2 kind=estimation}
An instrument begins at 1 Hz and goes down. It takes five points for each factor of ten and waits for three full swings at each point. How long does it need down to 0.01 Hz? And down to 0.001 Hz? How far down do you come in one hour? What part of the hour goes into the last point?
:::

::: exercise exr:imp-two-clocks {level=2 kind=computation views=true}
The same electrode, two instruments. $R_\mathrm{s} = 5.0$ and $R_\mathrm{ct} = 25.7$ ohm cm². The first instrument sends waves. The second switches on a steady current of 0.10 mA/cm² and watches the voltage. Show that the voltage jumps, and that it then climbs like $1-\mathrm{e}^{-t/\tau}$. Compute the jump, the climb and $\tau$. Compare $\tau$ with the frequency at the top. Which number do you read in each picture for the liquid, the step and the layer?
:::

::: exercise exr:imp-the-crowd {level=2 kind=data}
In the set of 54 cells the crossing has the mean 13.81 mohm with a standard deviation of 0.17 mohm. The top of the arc has the mean height 1.44 mohm with a standard deviation of 0.12 mohm. Cell 12 has 13.97 and 1.68 mohm. Cell 52 has 13.99 and 1.22 mohm. By how many standard deviations does each number differ from its mean? Which of the two numbers separates the cells better? Another person measures cell 52 again with other clips, which add 0.3 mohm. Which number would you trust to know the cell again?
:::

::: exercise exr:imp-which-part-is-slow {level=2 kind=computation}
**Which part is slow?** Three electrodes stand in liquids with $R_\mathrm{s} = 5.0$ ohm cm².

| | $R_\mathrm{ct}$, ohm cm² | $\sigma_\mathrm{w}$, ohm cm² $\text{s}^{-1/2}$ |
| --- | --- | --- |
| P | 25.7 | 142 |
| Q | 2.57 | 142 |
| X | 257 | 14.2 |

Compute the length of $1/(\omega C_\mathrm{d})$ and the level part of $Z_\mathrm{w}$ at 10,000 Hz, 1 Hz and 0.01 Hz. Say for each electrode and each frequency which part hinders the current the most. Which electrode needs a stirrer, and which one a catalyst?
:::

## Longer ones {#sec:imp-longer-ones}

::: exercise exr:imp-is-it-a-circle {level=3 kind=derivation}
Show that all points of @eq:imp-shadows lie on one circle. Where is its middle, and what is its radius? Then find the frequency with the largest *angle* of the arrow $Z$, and show that it lies above the frequency of the top.
:::

::: exercise exr:imp-thin-layer {level=3 kind=derivation}
Now stir. At the distance $\delta$ from the metal the concentration is held fixed. Use the rule of the walk from @der:imp-why-an-eighth with a swing that is zero at $x = \delta$, and show that
$$ Z_\delta = \sigma_\mathrm{w}\,\frac{1-\mathrm{i}}{\sqrt\omega}\,\tanh\left(\delta\sqrt{\frac{\mathrm{i}\omega}{D}}\right). $$
What is left of it for fast waves, and what for the frequency zero? Compute the last value for $\delta = \qty{20}{µm}$, with both partners at 1.0 mmol/L. Compare it with $RT/(Fj_\text{lim})$, where $j_\text{lim} = FDc/\delta$ is the largest current that the walk can bring.
:::

::: exercise exr:imp-two-equal-circuits {level=3 kind=derivation}
Circuit A is $R_\mathrm{s}$ in a row with the pair $R_\mathrm{ct}$ beside $C$. Circuit B is a resistor $R_\mathrm{a}$, and beside it a row of $R_\mathrm{b}$ and $C_\mathrm{b}$. Choose $R_\mathrm{a}$, $R_\mathrm{b}$ and $C_\mathrm{b}$ so that both have the same $Z$ at each frequency. Compute them for 5.0 and 25.7 ohm cm² and 20 µF/cm². What does this do to the sentence "the fit found a layer of 20 µF/cm²"?
:::

::: exercise exr:imp-a-cell-that-drifts {level=3 kind=estimation}
You take a point at 0.01 Hz with a wave of 5.0 mV. The potential of rest drifts meanwhile, in a straight line by 1.0 mV in each swing. The instrument multiplies the reading by a sine of the frequency of the wave and takes twice the mean over one swing. Which wave does it find in the drift? How large is the error, in percent of 5.0 mV, and in which direction does it push the point? From which frequency on is the error below one percent, if the drift keeps its speed?
:::
