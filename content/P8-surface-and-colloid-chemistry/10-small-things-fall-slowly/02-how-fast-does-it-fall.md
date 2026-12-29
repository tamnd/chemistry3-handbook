---
title: How Fast Does It Fall?
---

A grain in water feels the pull of the Earth like every other stone. So it falls. The question is only: how fast? For a pebble you do not need this chapter. For a grain of clay the answer is the first half of the story of Faraday's bottle.

## The square of the size {#sec:stl-square-of-the-size}

You know the three forces from the volume on transport (@sec:vsc-three-forces). The weight pulls down, the lift of the water pushes up, and the drag holds back a grain that moves.

::: figure fig:stl-forces {fig=p8-10-three-forces width=1}
A large grain and a grain of half its width, both at their steady speed. The arrows of the forces are drawn to one scale, and the dashed arrows of the speeds to another. Each force on the small grain is an eighth of the force on the large one.
:::

::: law law:stl-stokes (A small grain falls with the square of its size) {lean="none: a sum of forces with a drag law from a source"}
A ball of the diameter $d$ and the density $\rho_\mathrm{p}$ falls through a liquid with the density $\rho$ and the viscosity $\eta$ at the steady speed
$$ u = \frac{(\rho_\mathrm{p} - \rho)\,g\,d^2}{18\,\eta} . $$ {#eq:stl-stokes}
It holds for one ball far from walls and other balls, and for a slow flow. When $u$ is negative, the piece rises.
:::

We take it from @eq:vsc-settling, where it was derived. Weight less lift goes with the volume, so with $d^3$. The drag goes with $d$. One power of the three is eaten up by the drag, and two are left.

::: example ex:stl-fall (Ten centimetres for four grains of quartz)
Quartz has 2650 kg/m³. Water at 25 °C has 997 kg/m³ and 0.890 mPa s [@iapws2011]. How long do grains of 10 µm, 1 µm, 100 nm and 10 nm need for 10 cm?

*The first one.*
$$ u = \frac{1653 \times \qty{9.81}{} \times (\qty{1.0}{}\times10^{-5})^2}{18 \times \qty{8.90}{}\times10^{-4}}\ \mathrm{m/s} = \qty{1.01}{}\times10^{-4}\ \mathrm{m/s} . $$
That is a tenth of a millimetre in a second, and $0.10/(1.01\times10^{-4}) = 990$ s for the way, or 16 minutes.

*The others.* No new sum is needed. Ten times smaller means a hundred times slower.

| Diameter | Speed | Time for 10 cm |
| --- | --- | --- |
| 10 µm | 0.10 mm/s | 16 min |
| 1 µm | 1.0 µm/s | 27 h |
| 100 nm | 10 nm/s | 114 days |
| 10 nm | 0.10 nm/s | 31 years |

*Look back.* Did you guess four months in the prediction? The size went down by a hundred, and the time went up by ten thousand. The last line has a strange speed: in one second the grain falls by the width of a single atom. Can this be a fall at all, when everything around it shakes? Keep the question for the next section.
:::

::: figure fig:stl-time-to-fall {fig=p8-10-time-to-fall width=1 interactive=stl-time-to-fall}
The time for 10 cm of water against the size of the grain, for quartz and for gold. The formula knows nothing of the shaking of the water, and in the shaded part it promises too much. Computed. On the web page you can choose the size and the stuff.
:::

Gold is heavier, so its line lies lower. A grain of gold of 10 nm falls 0.1 mm in a day and 3.5 cm in a year. Faraday's bottles have stood for 170 years. If only @eq:stl-stokes were at work, not one grain of this size would be off the floor.

## A size from a clock {#sec:stl-clock}

Turn the law around. If you know how far a grain fell in which time, then you know its size:
$$ d = \sqrt{\frac{18\,\eta\,h}{(\rho_\mathrm{p}-\rho)\,g\,t}} . $$ {#eq:stl-clock}

This is an old and cheap way to size a powder that nobody can sieve. One stirs the powder into water, waits, and looks how far down the water has cleared. Faraday thought of it as well. No microscope showed him his gold, so he wanted to judge the pieces "by the time occupied in their descent through the fluid" [@faraday1857]. But some of his liquids let nothing down in any time that he had.

::: example ex:stl-clock (Starch in a tall glass)
Starch is stirred into water at 20 °C. After 15 minutes the upper edge of the white has gone down by 6 cm. How large are the grains at this edge? Take 1500 kg/m³ for the starch, 998 kg/m³ and 1.00 mPa s for the water.

$$ d = \sqrt{\frac{18 \times \qty{1.00}{}\times10^{-3} \times \qty{0.060}{}}{502 \times \qty{9.81}{} \times 900}}\ \mathrm{m} = \qty{1.6}{}\times10^{-5}\ \mathrm{m} . $$
That is 16 µm.

*Look back.* With the light of a laser, half of a maize starch was found below 15.5 µm and half above [@domenelopez2019]. The order is right. But what is "the edge"? The large grains left it long ago, and the fine ones are still above it as a thin haze. The clock gives a size for a line that your eye draws.
:::

You can do this with a cup and a phone in @lab:stl-starch-and-milk.

## Pull harder {#sec:stl-pull-harder}

Nobody wants to wait four months for a grain of 100 nm. The size is given, and the viscosity as well. But the $g$ in the formula can be made larger. A tube that runs in a circle presses everything outward, as you feel in a car in a bend. In a machine that presses with 1000 $g$ the 114 days shrink to 2.7 hours.

::: figure fig:stl-spin {fig=p8-10-spin-it width=1}
The same grain at rest and in a turning tube. The arrow outward is a thousand times as long as the weight, so the picture shows only a stub of it.
:::

Perrin sorted his grains in this way, for months (@sec:perrin-counts). And a hospital does it every day with blood.

::: figure fig:stl-check-cream {fig=p8-10-check-cream width=1}
A glass of raw milk after one night: drops of fat, balls of casein and molecules of milk sugar. The sizes of the pieces are not to one scale.
:::

::: check chk:stl-cream (Check yourself)
1. In raw milk the cream gathers at the top (@fig:stl-check-cream). Which sign has $u$ for a drop of fat, and why?
2. A ball of casein is heavier than water and about 0.1 µm wide. Why do you not find a layer of casein on the floor in the morning?
3. Milk sugar is heavier than water, too. Could you apply @eq:stl-stokes to one molecule of it? What would go wrong?
4. A factory presses the drops of fat through a fine gap, and they come out ten times smaller. How many times slower does the cream rise?
:::
