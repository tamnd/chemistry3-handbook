---
title: A gas in a pipe
---

A fan blows air through a heater. In front of it a meter shows 500 m³ in an hour, and the air has 15 °C. Behind it the air has 75 °C, and a second meter of the same kind shows 604 m³ in an hour. Has somebody opened a window in the pipe?

Nobody has. The same molecules go past both meters (@fig:vap-gas-pipe-two-states). Behind the heater they are hot, and a hot gas needs more room at the same pressure. The meter counts litres, and it knows nothing about molecules.

::: figure fig:vap-gas-pipe-two-states {fig=t1-06-gas-pipe-two-states width=1}
Two pieces of one pipe, before and behind a heater. In the time of one second the same twelve molecules pass both marks. The hot ones fill a longer piece of the pipe.
:::

So for a gas there is a flow that changes on the way, the volume, and one that stays, the amount. We need a bridge between the two.

::: theorem thm:vap-gas-flow (The flow of a gas) {lean="none: it is the law of the ideal gas divided by the time, and the text shows the step"}
A gas with the pressure $p$ and the temperature $T$ in kelvin passes a place with the volume flow $\dot V$. Then its molar flow $\dot n$ follows from
$$ p\,\dot V = Z\,\dot n\,R\,T . $$ {#eq:vap-gas-flow}
For a thin gas $Z = 1$. The gas constant is $R = \qty{8.314}{J/(mol K)}$, and the pressure is the whole one, counted from an empty space.
:::

*Where it comes from.* In the time $t$ the amount $n$ passes, and it fills the volume $V$. For a thin gas $pV = nRT$ (@eq:gas-ideal). Divide both sides by $t$. On the left stands $V/t$, which is $\dot V$, and on the right $n/t$, which is $\dot n$. The number $Z$ waits until @sec:vap-meet-z. Until then it is 1, and you need not write it.

Test it with the two meters. Both have about 1.00 bar, which is 100,000 Pa.
$$ \text{cold: } \frac{\qty{100000}{} \times 500}{\qty{8.314}{} \times \qty{288.15}{}} = \qty{20900}{mol/h}, \qquad \text{hot: } \frac{\qty{100000}{} \times 604}{\qty{8.314}{} \times \qty{348.15}{}} = \qty{20900}{mol/h} . $$
The amounts agree. No window is open.

## From one weather to another {#sec:vap-two-states}

Often you want no moles at all. You have the litres at one place, and you want them at another. Write @eq:vap-gas-flow for both places and divide one by the other. The amount and $R$ fall out:
$$ \dot V_2 = \dot V_1 \cdot \frac{T_2}{T_1} \cdot \frac{p_1}{p_2} . $$ {#eq:vap-two-states}

You need not learn this by heart. Ask twice: *does it make the gas larger or smaller?* Hotter makes it larger, so the larger temperature stands on top. More pressure makes it smaller, so the larger pressure stands below.

::: example ex:vap-compressed-air (Air for a workshop)
*The question.* A compressor takes in 100 m³ of air in an hour, at 20 °C and 1.00 bar. It gives this air to a pipe with 8.00 bar and 35 °C. How large is the flow in the pipe?

*Look at the pressure first.* It becomes 8.00 times as large, so the gas needs an eighth of the room: 12.5 m³/h.

*Then the temperature.* From 293.15 to 308.15 K it grows by a factor of 1.051:
$$ \dot V_2 = \qty{100}{m^3/h} \times \frac{\qty{308.15}{}}{\qty{293.15}{}} \times \frac{\qty{1.00}{}}{\qty{8.00}{}} = \qty{13.1}{m^3/h} . $$

*Look back.* The pressure does most of the work, and 15 degrees change 5 percent. With degrees Celsius in place of kelvin the factor would have been $35/20 = 1.75$. That is how a wrong sum looks: a small step in temperature, a large step in volume.
:::

With the molar mass $M$ you also get the *density* of the gas, the mass in one cubic metre:
$$ \rho = \frac{p\,M}{Z\,R\,T} . $$ {#eq:vap-density}
Dry air of 20 °C at 101.3 kPa has $101{,}300 \times 0.02897/(8.314 \times 293.15) = 1.20$ kg in a cubic metre. At 200 °C it has 0.75. That is why hot air rises, and why a chimney pulls.

## A gauge begins at the air {#sec:vap-gauge}

You read the pressure of a bicycle tyre, and the needle stands at 0. Is there nothing in the tyre? It is full of air, and this air has 1 bar, as much as the air outside. Most gauges show only what is *more* than the air. To come to the whole pressure, which the law needs, add the pressure of the air:
$$ p = p_\text{gauge} + p_\text{air} . $$

A tyre at "2.5 bar" has 3.5 bar inside. In the workshop of @ex:vap-compressed-air the needle shows 7.0 bar for the 8.00 of the sum. Who forgets this gets $100/7 = 14$ in place of $100/8 = 12.5$. At a high pressure the slip is small. Near 1 bar it is a disaster: at a needle of 0.5 bar the sum is wrong by a factor of three.

## The normal litre {#sec:vap-normal-litre}

If the litres of a gas depend on its weather, how can anybody sell gas by the litre? People agree on a weather. A *normal* cubic metre is the amount of gas that would fill 1 m³ at an agreed temperature and an agreed pressure. The gas in the pipe may have any other state. So a normal cubic metre is a volume only by name. It is an *amount*, like a dozen.

There is a trap. Not everybody has agreed on the same weather (@fig:vap-normal-litre).

::: figure fig:vap-normal-litre {fig=t1-06-normal-litre width=1}
Three agreements, and the volume of one mole in each. The weather belongs to the word "normal" as the unit belongs to a number. The agreements are listed in [@wikipediastp2026].
:::

A chemist takes 0 °C and 1.000 bar, and then one mole has 22.71 L. Many tables and data sheets take 0 °C and 1.01325 bar, with 22.41 L. For natural gas an international standard takes 15 °C and 1.01325 bar, with 23.64 L [@wikipediastp2026]. Between the second and the third lie 5.5 percent. For one bottle nobody cares. For the gas of a town, 5 percent of the bill is a lot of money, so a contract says at once which weather it means.

::: figure fig:vap-check-which-pipe {fig=t1-06-check-which-pipe width=1}
For question 1 below. Three pipes of the same width, and the gas in each moves with the same speed.
:::

::: check chk:vap-gas-in-a-pipe
1. In which pipe of @fig:vap-check-which-pipe do most moles pass in a second? In which the fewest?
2. A gas is heated from 27 °C to 327 °C at the same pressure. By which factor does its volume flow grow?
3. The gauge of a gas bottle shows 199 bar. What do you put into @eq:vap-gas-flow?
4. A meter shows 40 normal cubic metres in an hour, at 0 °C and 1.000 bar. How many moles is that in an hour?
:::
