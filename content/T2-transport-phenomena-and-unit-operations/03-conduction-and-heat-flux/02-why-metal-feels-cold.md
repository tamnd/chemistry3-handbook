---
title: Why metal feels cold
---

Your hand has about 33 °C on its surface [@dolo2018]. The spoon has 20 °C. In the moment when they touch, the skin and the steel must agree on one temperature at the place where they meet. Which one?

## Two bodies meet {#sec:cdc-touch}

Heat goes from the skin into the steel. The skin gets colder near the surface, and the steel gets warmer there. After a second the change has gone in by some distance on both sides (@fig:cdc-hand-meets-steel). This distance is the way of a clock like the one in Chapter 1: it grows with the *root* of the time. We come to that clock in @sec:cdc-clock.

::: figure fig:cdc-hand-meets-steel {fig=t2-03-hand-meets-steel width=1}
Skin on the left and steel on the right, 0.1 s, 1 s and 5 s after they touch. The change goes deeper with time. The temperature at the boundary stays the same. Computed.
:::

What goes out of the skin goes into the steel. So the flux is the same on both sides of the boundary. A side can carry much flux if it leads heat well, and also if it can take up much heat without getting warm. Both together make one number.

::: model mod:cdc-touch (Two bodies that touch) {lean="none: a model of heat in two thick bodies"}
Two thick bodies with the temperatures $T_1$ and $T_2$ touch at the time zero, with no gap between them. Then the boundary has at once the temperature
$$ T_\mathrm{b} = \frac{e_1T_1 + e_2T_2}{e_1 + e_2} , \qquad e = \sqrt{\lambda\rho c_p} , $$ {#eq:cdc-touch}
and it keeps this temperature as long as both bodies are thick compared with the way of the clock.
:::

The number $e$ says how strongly a body holds on to its own temperature when it is touched. The boundary is a mean of the two temperatures, and the body with the larger $e$ has the larger say.

::: derivation der:cdc-touch (Where the root comes from)
After the time $t$ the change has gone into a body by a distance $\delta$. In the layer $\delta$ the temperature changed by about half of $\Delta T$, the step from the body to the boundary. So the body took up the heat $\tfrac12\rho c_p\delta\,\Delta T$ for each square metre.

Fourier's law says how fast this heat came in: the flux is about $\lambda\Delta T/\delta$. In the time $t$ this makes $\lambda\Delta T\,t/\delta$, apart from a pure number. Set the two equal. Then $\delta^2$ is some number times $\lambda t/(\rho c_p)$, and the flux is
$$ J_q \approx \lambda\,\frac{\Delta T}{\delta} \approx \sqrt{\frac{\lambda\rho c_p}{t}}\;\Delta T . $$
Both sides have the same time $t$ and the same pure number. So the same flux on both sides means $e_1(T_1 - T_\mathrm{b}) = e_2(T_\mathrm{b} - T_2)$, and this is @eq:cdc-touch. The time has dropped out. That is why the boundary keeps its temperature.
:::

::: example ex:cdc-touch (A hand on five materials)
The skin has 33 °C, and all things have 20 °C. Take $e = 1.0$ for skin, 24 for aluminium, 8.0 for stainless steel, 1.6 for water, 0.52 for wood and 0.07 for wool, in kJ/(m² K s^½) [@wikipediathermaleffusivity2026]. For steel:
$$ T_\mathrm{b} = \frac{1.0\times\qty{33}{\degreeCelsius} + 8.0\times\qty{20}{\degreeCelsius}}{1.0 + 8.0} = \qty{21.4}{\degreeCelsius} . $$

| Thing of 20 °C | $e$ | Boundary |
| --- | ---: | ---: |
| aluminium | 24 | 20.5 °C |
| stainless steel | 8.0 | 21.4 °C |
| water | 1.6 | 25 °C |
| wood | 0.52 | 28.5 °C |
| wool cloth | 0.07 | 32.1 °C |

*Look back.* The steel takes the skin down by nearly 12 degrees, the wood by less than 5, and the wool by one. This is what you call cold, neutral and warm. The skin is the thing whose temperature changes, and your nerves sit in the skin.
:::

::: figure fig:cdc-boundary-temperature {fig=t2-03-boundary-temperature width=1}
The boundary for skin of 33 °C on things of 20 °C. All six things have the same temperature. The dashed line is the skin before the touch. Computed.
:::

So the hand is a meter for the *flux*, or for the change of the skin that the flux makes. It is a good meter. But it answers another question than the thermometer does.

In one school a learner held one thumb on a knife and the other one on a piece of wood for two minutes. After that a thermal camera showed 29 °C for the thumb from the metal and 32 °C for the thumb from the wood [@dolo2018]. The model is for thick things, and a knife is thin. Still the order is right.

## When all things are hot {#sec:cdc-sauna}

Now turn the case round. In a sauna the air, the wooden bench and the nails in the bench all have about 80 °C. You can sit on the wood. Why must no nail stand out of it?

::: figure fig:cdc-metal-in-a-sauna {fig=t2-03-metal-in-a-sauna width=1}
Wood and steel, both at 80 °C. The model puts the boundary of skin and wood at 49 °C and that of skin and steel at 75 °C. This is why the nails in such a bench lie deep in the wood. Nobody tests this with a hand.
:::

The same formula gives 49 °C for the wood and 75 °C for the steel (@fig:cdc-metal-in-a-sauna). Steel burns the skin at once. Wood of 80 °C gives its surface heat away, gets no new heat from the inside for a while, and cools down under you. The metal is not hotter. It gives faster.

The model has limits, and it is good to know them. A thin foil is not thick. It takes the temperature of the skin after a moment, whatever its $e$ is. Rough things touch only at a few points, and the air in between holds the heat back. And the model counts only the first seconds. After that the blood brings new heat to the skin.

::: check chk:why-metal-feels-cold
1. Floor tiles have $e = 1.5$ kJ/(m² K s^½), a carpet has 0.1. Both have 20 °C, and your foot has 30 °C. Compute both boundaries.
2. At which temperature of the room does steel feel neither cold nor warm?
3. A thermometer lies on the steel spoon, and another one on the wooden spoon. A friend expects a lower reading on the steel. What do you say in one sentence?
:::
