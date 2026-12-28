---
title: Stirring costs
---

Small bubbles have much surface. Then why not make them as small as you can? Because someone has to pay for it, and because not everything in a tank likes it.

## Power goes in, surface comes out {#sec:bub-power}

Cutting bubbles is work. New skin has to be pulled open, and most of the work does not even go there. It goes into eddies and ends as heat. So a stirrer must turn with much power to cut the gas a little finer.

How much a stirrer brings has been measured many times. A common fit for pure water is
$$ k_\mathrm{m}a = 0.026\left(\frac PV\right)^{0.4}u_\mathrm{g}^{0.5} , $$ {#eq:bub-power}
with the power $P/V$ in watts for each cubic metre, the speed $u_\mathrm{g}$ in m/s of the gas through the empty tank, and $k_\mathrm{m}a$ in 1/s [@uyar2024]. It holds from 500 to 10,000 W/m³, and it can be wrong by 20 to 40 percent. Look at the exponent of the power. It is 0.4, far below 1.

::: figure fig:bub-power-and-surface {fig=t6-12-power-and-surface width=1}
The fit for a stirred tank with pure water, with a gas speed of 0.010 m/s. The curve bends. Each further step up costs more than the one before.
:::

Compute it for $u_\mathrm{g}$ = 0.010 m/s. The last two columns are for an empty bulk and air at 25 °C.

| power, W/m³ | $k_\mathrm{m}a$, 1/s | oxygen in an hour, g/m³ | oxygen for 1 kWh |
| ---: | ---: | ---: | ---: |
| 1000 | 0.041 | 1230 | 1.2 kg |
| 4000 | 0.072 | 2140 | 0.54 kg |
| 9000 | 0.099 | 2960 | 0.33 kg |

Four times the power brings 1.7 times the oxygen. For *twice* the oxygen you need $2^{1/0.4}$ = 5.7 times the power. The stirrer is the wrong tool for the last step, and it is a dear one. The exponent of the gas speed is 0.5, so four times the gas brings twice the oxygen. But then most of the oxygen leaves at the top again.

The cheap way is often the gas itself. With air of double pressure, $c_\mathrm{s}$ doubles and the surface stays as it is. A compressor has to pay for that, too.

And above Ha = 3 it is a waste to thin the film. By @eq:bub-fast the film does not count there. Only what the stirrer does for the *surface* is of use.

## Salt, soap and the coming together {#sec:bub-coalescence}

Bubbles that a stirrer has cut do not stay small. Two of them meet, the water between them runs out, the last skin tears, and they are one. This is called *coalescence*. In pure water it goes fast. Salt in the water hinders it: the last film between two bubbles then runs out more slowly [@li2025c]. You can see this at the sea. In fresh water a bubble is gone in the blink of an eye, and on a salt wave the foam stays. So in salt water the bubbles of a tank stay smaller, and the same stirrer gives more surface. So a $k_\mathrm{m}a$ from pure water need not hold for your liquid.

Soap has two faces. It keeps bubbles apart as well, so $a$ goes up. But it sits in the skin and makes it stiff [@li2025c]. The water can no longer slide along, the film gets thicker, and $k_\mathrm{m}$ goes down. What the product does, only a measurement can say.

## Tender guests {#sec:bub-tender-cells}

Some tanks have living cells in them, and they need oxygen. A cell of an animal has no hard wall. People long believed that a stirrer would tear it, and so these tanks are stirred gently. A study with cells of insects and of a hamster found something else [@strobl2021]. They stood a far stronger stirring than expected. What did harm them were bubbles. When a bubble bursts at the surface, the skin snaps back within a tiny moment, and cells that hang on it go with it (@fig:bub-tender-cells). So the stirrer could go faster, if the air came in gently and no foam arose.

::: figure fig:bub-tender-cells {fig=t6-12-tender-cells width=1}
Cells hang on a bubble and ride up with it. At the surface the skin tears, and they are pulled along. A drawing, far from true scale.
:::

So the smallest bubbles are not the best ones here, and neither is the strongest stirrer. One has to find the least that keeps the guests alive. Chapter 13 takes this up, and Volume T18 builds on it. *A tank is not good because it takes up much oxygen. It is good when it takes up enough and does no harm.*

::: check chk:stirring-costs
1. A tank gets 32 times the power, all else the same. How many times larger is $k_\mathrm{m}a$ by @eq:bub-power?
2. Why can the same stirrer give more surface in salt water than in pure water?
3. A reaction runs at Ha = 10. A thinner film is offered for sale. Would you buy it?
:::
