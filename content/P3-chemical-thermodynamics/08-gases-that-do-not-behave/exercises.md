---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. A pencil and a pocket calculator are enough for all of them. No problem asks you to press a gas. The vessels are sums on paper.

These values serve for the whole page. $R = 0.083145$ L bar/(mol K) = 8.3145 J/(mol K). $RT$ is 24.79 L bar/mol at 298.15 K, 26.61 at 320 K and 60.13 at 723.15 K.

| Gas | $T_\mathrm{c}$, K | $p_\mathrm{c}$, bar | $\omega$ |
| --- | --- | --- | --- |
| Hydrogen | 33.1 | 13.0 | −0.219 |
| Nitrogen | 126.2 | 34.0 | 0.037 |
| Methane | 190.6 | 46.0 | 0.011 |
| Carbon dioxide | 304.1 | 73.8 | 0.224 |
| Ammonia | 405.6 | 113.6 | 0.256 |
| Water | 647.1 | 220.6 | 0.344 |

## First steps

::: exercise exr:fug-four-points {level=1 kind=context views=true}
Find each state of carbon dioxide on @fig:fug-map and say what is in the tube: gas, liquid, both, or a fluid with no name. Then draw four small tubes with 12 dots each that show it.

1. 13.1 °C and 40 bar.
2. 13.1 °C and 48.6 bar, with 0.15 L for one mole.
3. 21.5 °C and 100 bar.
4. 40 °C and 100 bar.
:::

::: exercise exr:fug-phi-from-b {level=1 kind=computation}
At 298 K $B$ is −4.74 cm³/mol for nitrogen, +14.53 for hydrogen and −258.5 for ammonia. Compute $\phi$ and $f$:

1. nitrogen at 50 bar;
2. hydrogen at 100 bar;
3. ammonia at 5 bar.

Ammonia boils at 10 bar at this temperature. Why should you not use the short formula much higher than 5 bar?
:::

::: exercise exr:fug-reduced {level=1 kind=computation}
A reactor has 450 °C and 200 bar. Find $T/T_\mathrm{c}$ and $p/p_\mathrm{c}$ for ammonia and for nitrogen. Read $\phi$ of ammonia from @fig:fug-phi-map. The measured volumes give 0.944. Is the map good enough here, and why does it miss in this direction?
:::

## Two ideas

::: exercise exr:fug-three-eighths {level=2 kind=derivation}
Somebody gives you $T_\mathrm{c}$ and $p_\mathrm{c}$ of a gas.

1. Turn @eq:fug-critical round and show that $b = RT_\mathrm{c}/(8p_\mathrm{c})$ and $a = 27R^2T_\mathrm{c}^2/(64p_\mathrm{c})$.
2. Put them into @eq:gas-van-der-waals with $V_\mathrm{m} = 3bv$, and arrive at @eq:fug-reduced.
3. Compute $a$ and $b$ of methane.
:::

::: exercise exr:fug-steel-bottle {level=2 kind=computation}
A sum on paper. A vessel of 10.0 L holds 1.000 kg of methane at 25 °C. Which pressure do you get from the ideal gas, from van der Waals ($a = 2.303$ L² bar/mol², $b = 0.04306$ L/mol) and from Peng and Robinson ($a = 2.029$, $b = 0.02680$ at this temperature)? The tables have 128 bar. How large would the relative errors be?
:::

::: exercise exr:fug-b-from-slopes {level=2 kind=data}
@fig:fug-problem-z has $pV_\mathrm{m}/(RT)$ of nitrogen up to 20 bar at five temperatures.

1. Read each line at 20 bar and compute $B$.
2. Plot $B$ against the temperature and find the Boyle temperature.
3. Why is a plot against $1/T$ closer to a straight line? Look at @eq:fug-b-waals.
:::

::: figure fig:fug-problem-z {fig=p3-08-problem-z-to-b width=0.9}
For @exr:fug-b-from-slopes. Nitrogen at low pressure [@nistgas2026].
:::

::: exercise exr:fug-how-close {level=2 kind=estimation}
How far apart are the molecules of nitrogen at 25 °C, on average, at 1 bar and at 100 bar? The molar volume at 100 bar is 0.249 L/mol. Give each molecule a small cube of its own and take the edge. Compare with $\sigma = 0.37$ nm from @fig:fug-pair. At 100 bar @eq:fug-virial-p gives 0.981 for $pV_\mathrm{m}/(RT)$, and the tables have 1.004. Which meetings of molecules does the short formula leave out?
:::

::: exercise exr:fug-one-more-condition {level=2 kind=derivation}
An equation of state gives a pressure for each volume. Liquid and gas side by side must have the same $T$ and the same $p$.

1. Count: how many numbers are unknown at a given $T$, if you ask for $V_\mathrm{l}$, $V_\mathrm{g}$ and $p_\mathrm{s}$? How many equations do you have from the equation of state?
2. Which equation is missing, and where does it come from?
3. In a level at 0.62 in @fig:fug-equal-areas both ends have the same pressure. Why does this tube not stay as it is?
:::

::: exercise exr:fug-two-paths {level=2 kind=computation}
*Two paths.* Find $\phi$ of carbon dioxide at 320 K and 50 bar in two ways and compare.

- *Path A:* the short formula with $B = -104.5$ cm³/mol.
- *Path B:* the area. $pV_\mathrm{m}/(RT)$ is 0.9598 at 10 bar, 0.9174 at 20, 0.8723 at 30, 0.8239 at 40 and 0.7714 at 50 bar. The function under the integral starts at $B/(RT)$. Take the mean of the two ends for each strip.

Which path would you trust, and what does the other one leave out?
:::

::: exercise exr:fug-z-to-phi {level=2 kind=data views=true}
One mole of nitrogen at 723 K has these values:

| $p$, bar | 50 | 100 | 150 | 200 | 250 | 300 | 350 | 400 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $pV_\mathrm{m}/(RT)$ | 1.0208 | 1.0423 | 1.0643 | 1.0868 | 1.1096 | 1.1328 | 1.1562 | 1.1799 |

1. Turn the table into a graph of the function under the integral of @eq:fug-phi, with its start at $B/(RT)$ for $B = 25.0$ cm³/mol.
2. Turn the graph into a table of $\phi$ at 100, 200, 300 and 400 bar.
3. Say in one sentence what the shape of the graph tells you about nitrogen at this temperature.
:::

## Three stars

::: exercise exr:fug-five-percent {level=3 kind=computation}
In a poorer reactor the gas has only 5.0 % ammonia at 450 °C and 100 bar. The rest is one part of nitrogen to three parts of hydrogen. Take the $B_{ij}$ of @ex:fug-mixture. Compute $\phi$ of ammonia. Then let the share of ammonia go to zero. Which pairs are left, and does ammonia become ideal?
:::

::: exercise exr:fug-name-the-gas {level=3 kind=data views=true}
@fig:fug-problem-gas has the map of a gas without its name.

1. Read $T_\mathrm{c}$ and $p_\mathrm{c}$. Which gas of the table at the top is it?
2. Read $V_\mathrm{c}$ and compute $pV_\mathrm{m}/(RT)$ at the critical point. The map was drawn with one of the two equations of this chapter. Which one?
3. Turn the line at 380 K into words, as a story of a tube that is pressed from the right to the left.
:::

::: figure fig:fug-problem-gas {fig=p3-08-problem-unknown-gas width=1}
For @exr:fug-name-the-gas. Computed lines of a gas, with the dome.
:::

::: exercise exr:fug-judge-two-equations {level=3 kind=data}
*Judge.* A friend has @fig:fug-problem-two. He says: "At 0.10 L/mol van der Waals gives 101.7 bar, and measured is 101.6. Peng and Robinson give 103.7. So the old equation is the better one."

1. Are his numbers right?
2. Read both equations at 0.08, 0.12, 0.15 and 0.20 L/mol and make a table of the errors.
3. Write him an answer of three sentences. When is one good point no proof?
:::

::: figure fig:fug-problem-two {fig=p3-08-problem-two-equations width=0.95}
For @exr:fug-judge-two-equations. Carbon dioxide at 48.1 °C: measured values as points [@nistgas2026] and two equations.
:::

::: exercise exr:fug-lever-in-the-tube {level=3 kind=data}
Take the table of Andrews in @fig:fug-andrews-table.

1. Use the volumes at the two corners, 220.3 and 38.5, and compute which share is liquid at each reading between them.
2. *Where is the border?* Draw it around the carbon dioxide. On the whole flat piece the gauge shows about 48.6 bar, and the molar volume falls from 0.293 to 0.0526 L. How much work crosses the border, and in which direction?
3. Heat crosses too. The pressure of boiling rises by 1.18 bar for each kelvin near 13 °C. Find the heat with the equation of Clapeyron, which Chapter 9 derives, $\mathrm{d}p/\mathrm{d}T = \Delta H/(T\,\Delta V)$. In which direction does it go, and what takes it away in his apparatus?
4. By how much does $U$ of one mole change?
:::

::: exercise exr:fug-coffee {level=3 kind=context}
Some factories take the caffeine out of coffee with carbon dioxide above its critical point [@herzyk2024]. No organic solvent stays behind in the coffee, and it keeps its aroma, but the plant is costly [@bawornruttanaboonya2025]. At 47 °C carbon dioxide has these densities:

| $p$, bar | 10 | 50 | 60 | 80 | 90 | 100 |
| --- | --- | --- | --- | --- | --- | --- |
| density, g/L | 17 | 107 | 139 | 232 | 314 | 448 |

1. How many times denser is the gas at 100 bar than at 10 bar? What would an ideal gas do?
2. A dense fluid can dissolve much, and a thin one little. How can the factory get the caffeine back without boiling anything away? Use the table.
3. Liquid carbon dioxide would be dense too. Name one thing that is easier above the critical temperature. Think of a border.
4. What makes the plant costly? Name two reasons that you can take from this chapter.
:::
