---
title: Problems
---

One star is a first step. Two stars need two ideas, or numbers from a picture. Three stars can take an evening, and each of them has a hint in the answers. Take $R = 8.314$ J/(mol K) and 25 °C = 298.15 K. All sums are on paper: nothing has to be mixed, pressed or stretched.

## First steps

::: exercise exr:gib-signs {level=1 kind=context}
Four changes, each at 1 bar and written for one mole of the first substance:

1. Iron in a warm bag becomes rust: $\Delta H^\circ = -412.1$ kJ, $\Delta S^\circ = -137.5$ J/K.
2. The salt of a cold bag dissolves: $+25.7$ kJ, $+108.7$ J/K.
3. Hydrogen peroxide falls apart into water and oxygen: $-98.1$ kJ, $+62.9$ J/K.
4. Oxygen becomes ozone: $+142.7$ kJ for one mole of ozone, $-68.9$ J/K.

Which line of @fig:gib-problem-four-lines belongs to which change? Which of them can run at 25 °C? Which one can never run by itself at 1 bar, whatever the temperature is? How do lightning and lamps make ozone all the same?
:::

::: figure fig:gib-problem-four-lines {fig=p3-06-problem-four-lines width=1}
For @exr:gib-signs. Four lines of $\Delta G^\circ$ against the temperature, with their letters.
:::

::: exercise exr:gib-steam-at-two {level=1 kind=computation}
One mole of water becomes vapour of 1 bar. Take $\Delta H^\circ = 44.0$ kJ and $\Delta S^\circ = 118.9$ J/K for all temperatures. Compute $\Delta G^\circ$ at 25 °C and at 110 °C. At which temperature is it zero? The true answer is 99.6 °C. Where does the difference come from? And why does washing dry at 25 °C?
:::

::: exercise exr:gib-tangent-to-table {level=1 kind=data views=true}
@fig:gib-problem-tangent-to-table shows the energy $U$ of a small block of metal against its entropy $S$, with three tangents. Read the slope and the foot of each tangent. Make a table with the columns $T$, $U$, $S$ and $A$. Then test your readings with $A = U - TS$. Say in one sentence what the molecules of the block do on the way from the first point to the last.
:::

::: figure fig:gib-problem-tangent-to-table {fig=p3-06-problem-tangent-to-table width=1}
For @exr:gib-tangent-to-table. The entropy is counted from 200 K.
:::

## Two ideas at once

::: exercise exr:gib-kilogram {level=2 kind=computation}
A bus carries 1.00 kg of hydrogen, 496 mol. How much work can the best cell get from it at 25 °C, and how much heat would a fire give? A bus of 12 tonnes climbs a mountain. How high could the best cell lift it with this kilogram, if nothing else cost any work? A real cell in a real bus turns about half of the best work into motion. How high then?
:::

::: exercise exr:gib-steel-vessel {level=2 kind=derivation}
A reaction runs at constant temperature between ideal gases, liquids and solids. The amount of gas changes by $\Delta n$. Show that $\Delta G - \Delta A = \Delta n\,RT$, if the volume of the liquids and solids is left out. Compute $\Delta A^\circ$ for $\ce{H2 + 1/2 O2 -> H2O(l)}$ with $\Delta G^\circ = -237.1$ kJ, and for $\ce{C + 1/2 O2 -> CO}$ with $\Delta G^\circ = -137.2$ kJ. In which of the two is the most work of every kind larger than the most work beyond pushing the air? Say in words why.
:::

::: exercise exr:gib-cold-water {level=2 kind=data}
One mole of water has these volumes. At 1 bar: 18.01705 cm³ at 1 °C and 18.01587 cm³ at 3 °C. At 100 bar: 17.92842 cm³ at 1 °C and 17.92845 cm³ at 3 °C. Compute the change of its entropy at 2 °C from 1 to 100 bar, with sign. Compare with @fig:gib-water-below-four. At 100 bar the slope is nearly zero. What does this say about the temperature at which pressed water has its smallest volume?
:::

::: exercise exr:gib-from-enthalpy {level=2 kind=derivation}
Start from $\mathrm{d}H = T\,\mathrm{d}S + V\,\mathrm{d}p$ and derive a Maxwell relation. Say in words what stands on each side. Now water of 25 °C is pressed so quickly that no heat gets out. Show that its temperature changes by
$$ \left(\frac{\partial T}{\partial p}\right)_S = \frac{T}{C_p}\left(\frac{\partial V}{\partial T}\right)_p $$
and compute the change for 100 bar, with $4.7\times10^{-3}$ cm³/K and $C_p = 75.3$ J/K for one mole. What happens at 2 °C?
:::

::: exercise exr:gib-sugar-lamp {level=2 kind=estimation}
How long could a lamp of 5 W burn with one gram of glucose, if a perfect cell turned it into electric work? Guess first: seconds, minutes, hours or days? Take $\Delta G^\circ = -2883$ kJ/mol and 180 g/mol. How long does the lamp burn on a bicycle, if the muscle of the rider turns a quarter into work?
:::

::: exercise exr:gib-diamond {level=2 kind=computation}
At 25 °C and 1 bar one mole of graphite has a Gibbs energy that is lower by 2.90 kJ than that of diamond. Diamond has the volume 3.417 cm³ and graphite 5.312 cm³ for a mole [@handbookdiamond; @trucano1975]. At which pressure do both have the same $G$, if the volumes stay as they are? At which depth in the Earth is this pressure reached, with rock of 3300 kg/m³ above? The answer is a lower limit for real diamonds. Which other thing changes with the depth?
:::

::: exercise exr:gib-air-in-the-bottle {level=2 kind=context}
Bottles of water and juice always have some air under the cap. Take a rigid bottle with 1.000 L of water at 10 °C. In the sun it gets 40 °C, and one litre of water would then have the volume 1.0075 L if nothing held it back. Compute the pressure for two bottles: one with 20 mL of air of 1 bar above the water, and one that is full to the cap. For the full one take 5.7 bar for each kelvin, the value at 25 °C (@ex:gib-heated-shut-bottle). Why does the producer pay for the empty space?
:::

::: exercise exr:gib-pressed-ice {level=2 kind=computation}
@fig:gib-problem-pressed-ice shows the Gibbs energy of ice and of water at −1 °C against the pressure. At 1 bar the ice is lower by 22.0 J for a mole. The volumes are 19.65 cm³ for ice and 18.02 cm³ for water. At which pressure does the ice melt? An old story says that ice is slippery because a skate melts it by pressure. A person of 700 N stands on a blade that touches the ice with 3 cm². How far does this pressure lower the melting point? Judge the story for a day with −5 °C.
:::

::: figure fig:gib-problem-pressed-ice {fig=p3-06-problem-pressed-ice width=0.85}
For @exr:gib-pressed-ice. Both lines climb, and the line of the ice is steeper. The $G$ of water at 1 bar is set to zero.
:::

## An evening each

::: exercise exr:gib-cell-or-engine {level=3 kind=computation}
Hydrogen can give work in two ways: in the best cell at 25 °C, or in a fire that feeds the best engine between the flame and a river of 25 °C. Take $\Delta H = -285.8$ kJ and $\Delta S = -163.3$ J/K for one mole, the same at all temperatures.

1. How much work does each way give, when the engine gets all its heat at 1500 K?
2. At which temperature of the flame do both ways give the same? Compare it with $\Delta H/\Delta S$, and explain what this ratio means for the reaction.
3. Can the way over the fire ever win? What would hydrogen and oxygen do at such a temperature?
:::

::: exercise exr:gib-two-heat-capacities {level=3 kind=derivation}
The heat capacity at constant pressure is $T(\partial S/\partial T)_p$ and at constant volume $T(\partial S/\partial T)_V$. Show that
$$ C_p - C_V = \frac{TV\alpha_V^2}{\kappa_T}, $$
with $\alpha_V = \frac1V(\partial V/\partial T)_p$ and $\kappa_T = -\frac1V(\partial V/\partial p)_T$. Test it with an ideal gas. Then compute the difference for one mole of water at 25 °C, with $\alpha_V = 2.57\times10^{-4}$ K⁻¹ and $\kappa_T = 4.53\times10^{-10}$ Pa⁻¹, and compare with the table of NIST, 75.33 and 74.54 J/K. At which temperature are the two heat capacities of water equal?
:::

::: exercise exr:gib-ideal-band {level=3 kind=derivation}
For the ideal rubber the pull is $f = CT(\lambda - 1/\lambda^2)$, with $\lambda = L/L_0$. On a slow path $\mathrm{d}U = T\,\mathrm{d}S + f\,\mathrm{d}L$.

1. Derive a Maxwell relation from $A = U - TS$, and show that $(\partial S/\partial L)_T = -f/T$.
2. Show that the energy of the ideal rubber does not depend on its length at constant temperature. Which gas behaves like this?
3. A weight stretches it to $\lambda = 3$ at 20 °C. Compute $\lambda$ at 5 °C with the same weight.
4. Compare the lines of Joule for 7 and for 42 pounds in @fig:gib-metal-wire-is-other. At tiny pulls a real rubber gets *longer* when it is warmed. What does the model leave out?
:::

::: exercise exr:gib-heat-from-pressures {level=3 kind=data}
The vapour pressure of water is 6.11, 31.70, 123.5, 386.0 and 1014 mbar at 0, 25, 50, 75 and 100 °C [@iapws1992]. Compute $\Delta G^\circ/T$ for the change from water to vapour of 1 bar at the five temperatures. Find $\Delta H^\circ$ from the slope for the steps from 0 to 25 °C and from 75 to 100 °C. The two are not equal. Use the difference to find how much smaller the heat capacity of the vapour is than that of the liquid, and compare with 36 and 75 J/(mol K).
:::

::: exercise exr:gib-baker {level=3 kind=computation views=true}
A baker who bakes $n$ loaves a day has the costs $K(n) = 40 + 0.005\,n^2$ in coins. A loaf sells for the price $P$, and every loaf that she bakes is sold.

1. Draw $K$ against $n$ from 0 to 140 loaves. Draw the tangents with the slopes 0.8, 1.0 and 1.2, and read their feet.
2. Show that at the price $P$ she earns most when the slope of the curve is $P$. What does the foot of this tangent tell her?
3. Below which price should she close?
4. Make a table: which quantity here plays the part of $U$, of $S$, of $T$ and of $A$? What is the slope of the largest profit with the price? Compare with @eq:gib-slopes.
:::

::: exercise exr:gib-claim {level=3 kind=context}
A firm writes: "Our fuel cell turns 120 % of the heat of the fuel into electric work. It works at 25 °C and only needs fuel and air." A friend says: "More than 100 %, so it is a swindle." Judge both.

1. Could it be true for hydrogen? For methane? For carbon that becomes carbon monoxide?
2. Where would the extra 20 % come from? Compute them in kilojoules for one mole of carbon, and say what the wall of the cell would feel like.
3. Is the firm's cell a good way to use the carbon? Compare with carbon that burns all the way to carbon dioxide.
4. Which two numbers would you ask the firm for?
:::
