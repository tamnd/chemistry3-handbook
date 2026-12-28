---
title: Beds with cooling between
---

One thing we have kept quiet about. The reaction gives heat, 46 kJ for each mole. Where does it go? Into the gas. And this changes the shape of the whole tower.

## The gas heats itself {#sec:hab-beds}

::: example ex:hab-self-heating (Ten percent and a hundred degrees) {assume="constant-Cp"}
*The question.* The gas enters a bed of catalyst at 400 °C with 3 percent of ammonia and leaves it with 10 percent. Nothing cools it. How hot does it get?
$$ \ce{1/2 N2(g) + 3/2 H2(g) <=> NH3(g)} $$

*The heat.* At 400 °C the reaction gives 52.5 kJ/mol, more than the 46.1 at 25 °C, because $\Delta C_p^\circ$ is negative. The number follows the heat capacities up to this temperature [@nistheats2026].

*What it must warm.* One mole of the gas takes up about 30 J for each degree. Say that a small amount $\mathrm dy$ of ammonia is made in 1 mol of gas. Then $52{,}500\,\mathrm dy$ joule come out, and the gas gets warmer by
$$ \frac{\qty{52500}{} \times \qty{0.01}{}}{30} \approx \qty{17}{K} $$
for each percent of ammonia. A program that counts how the heat, the heat capacity and the number of moles change gives 16.8 K at the start and 15 K near 10 percent.

*The sum.* Seven steps of about 16 K are 112 K. The gas leaves with 512 °C.

*Look back.* That is a lot. At 400 °C and 200 bar 34 percent would be possible. At 512 °C it is only 14. The gas has run towards its own wall.
:::

::: figure fig:hab-one-bed {fig=t4-04-one-bed-too-hot width=1}
One long bed. The gas climbs along the red line, and where the red line meets the blue one, it is at rest.
:::

@fig:hab-one-bed shows what this means. The gas walks to the right and upwards, because more ammonia means more heat. The blue line is the most that is possible, and it falls. The two meet at 535 °C and 11.5 percent. There the gas is at rest. You may make the bed ten times as long, and nothing more happens.

What now? Start colder? At 350 °C the red line would end at 12.8 percent, and the catalyst is too slow down there. No, there is a better way. *Stop before the wall, cool the gas, and let it run again.*

::: figure fig:hab-converter {fig=t4-04-converter-cut-open width=1}
A converter with three beds, cut open. The gas passes the beds from top to bottom and is cooled between them.
:::

::: figure fig:hab-stairs {fig=t4-04-staircase-of-ammonia width=1}
The same gas in the picture of temperature and ammonia. Each bed goes up to the right, and each cooling goes back to the left.
:::

In @fig:hab-converter the first bed ends at 523 °C and 10.7 percent. The gas gives heat away and enters the second bed with 430 °C. There it climbs to 14.6 percent, and in the third bed to 18.2. Three short beds give 18 percent where one long bed gives 11.5. In @fig:hab-stairs this looks like a staircase. The rule for our model is simple: each bed ends 20 degrees before the wall.

The cooling wastes nothing. In many converters the hot gas between the beds boils water, and the plant uses the steam. In others cold fresh gas is mixed in. The first tower with such cold shots ran in 1942 [@appl1997].

## The line of the best temperature {#sec:hab-best}

Where should the staircase run? As near as possible to the wall? No, for near the wall the reaction is slow: it goes back almost as fast as it goes forward. Far away on the left it is slow as well, because it is cold. In between there is a best place, for each share of ammonia another one.

::: definition def:hab-best-line (Line of the best temperature) {lean="none: a definition, with nothing to prove"}
The **line of the best temperature** joins, for each composition of the gas, the temperature at which the reaction is fastest.
:::

::: derivation der:hab-best-temperature (Between too cold and too far)
Think of one step forward with the hill $E_\mathrm f$ and one step back with the hill $E_\mathrm b$. The gas has a fixed composition. Its net speed is
$$ r = r_\mathrm f - r_\mathrm b = A\,\mathrm e^{-E_\mathrm f/RT} - B\,\mathrm e^{-E_\mathrm b/RT} , $$
where $A$ and $B$ hold the pressures and do not depend on $T$. The reaction gives heat, so the hill for the way back is higher: $E_\mathrm b > E_\mathrm f$.

*At equilibrium* both parts are the same. This happens at the temperature $T_\mathrm{eq}$, and so
$$ \frac{B}{A} = \mathrm e^{(E_\mathrm b - E_\mathrm f)/RT_\mathrm{eq}} . $$

*At the best temperature* the slope of $r$ against $T$ is zero. The slope of $\mathrm e^{-E/RT}$ is $\mathrm e^{-E/RT}\,E/(RT^2)$, so
$$ A\,E_\mathrm f\,\mathrm e^{-E_\mathrm f/RT} = B\,E_\mathrm b\,\mathrm e^{-E_\mathrm b/RT} , \qquad \frac{B}{A} = \frac{E_\mathrm f}{E_\mathrm b}\,\mathrm e^{(E_\mathrm b - E_\mathrm f)/RT_\mathrm{best}} . $$

Set the two equal, take the logarithm and solve for $T_\mathrm{best}$:
$$ T_\mathrm{best} = \frac{T_\mathrm{eq}}{1 + \dfrac{R\,T_\mathrm{eq}}{E_\mathrm b - E_\mathrm f}\,\ln\dfrac{E_\mathrm b}{E_\mathrm f}} . $$ {#eq:hab-best}
Both logarithm and difference are positive, so $T_\mathrm{best}$ is always *below* $T_\mathrm{eq}$.
:::

How far below? Take 100 kJ/mol for the way there and 150 for the way back, our round numbers. At 15 percent of ammonia and 200 bar the wall is at 504 °C, or 777 K. Then
$$ T_\mathrm{best} = \frac{777}{1 + \dfrac{\qty{8.314}{} \times 777}{\qty{50000}{}}\ln \qty{1.5}{}} = \frac{777}{\qty{1.052}{}} = \qty{738}{K} = \qty{465}{\degree C} . $$
That is about 40 degrees before the wall. An engineer of the firm gives 30 to 50 degrees for real iron [@appl1997]. The dashed line in @fig:hab-stairs is drawn with @eq:hab-best, and the staircase goes to and fro around it. A staircase with many tiny steps would follow the line itself. But each step costs a cooler, so three or four must do.

You will meet the same staircase again with sulfur trioxide in Chapter 6 (@sec:cnt-beds-and-coolers). There it comes even closer to the end.

## A fire that must not go out {#sec:hab-lit}

The hot gas that leaves the converter warms the cold gas that comes in. This was in Haber's plan already [@haber1920], and it means that a large converter needs no fire. It keeps itself warm.

It also means something odd.

::: figure fig:hab-lit {fig=t4-04-heat-that-feeds-itself width=1}
The heat that is made and the heat that leaves, against the temperature. Where the lines cross, both are the same. The picture is an idea without numbers.
:::

In @fig:hab-lit the two lines cross three times. In "lit" the converter runs hot. In "out" it is cold and does nothing, although the same gas flows through it. The place in the middle is an edge: a little warmer, and it climbs to "lit"; a little colder, and it slides down to "out". A candle burns or it does not, and nobody has seen one that stays half lit. Something of this kind has kept engineers busy: much of the work on how stable such a converter is goes back to an incident in Germany in 1989 [@cheema2018].

## Energy, then and now {#sec:hab-energy}

What does a tonne of ammonia cost in energy? First the smallest number that is possible. If methane gives the hydrogen and air gives the nitrogen, all of it can be written in one line:
$$ \ce{7 CH4 + 10 H2O + 8 N2 + 2 O2 -> 16 NH3 + 7 CO2} . $$ {#eq:hab-whole}

::: figure fig:hab-one-tonne {fig=t4-04-one-tonne-of-ammonia width=1}
One tonne of ammonia. The box holds what the equation asks for. Beside it stands what a good plant takes.
:::

::: example ex:hab-energy (From the equation to the plant)
*The question.* How much methane does a tonne of ammonia need at least, and how much does a good plant take?

*The moles.* 1 t of ammonia is $10^6/17.03 = 58{,}720$ mol. Each needs $7/16$ of a methane: 25,690 mol, or 0.41 t.

*The energy.* Methane gives 802 kJ/mol when it burns to steam (@def:enr-heating-value). So this is 20.6 GJ.

*The carbon dioxide.* As many moles as methane, $25{,}690 \times 44.01$ g = 1.13 t.

*The plant.* A good plant of 1991 with 1800 t in a day took 28 GJ for each tonne [@appl1997]. If all of it is methane, $28/20.6 \times 1.13 = 1.54$ t of carbon dioxide come out, 1.13 from the equation and 0.41 from the fire (@sec:rfm-two-carbons).

*What stays in it.* Ammonia burns too, and a tonne of it gives 18.6 GJ.

*Look back.* A plant at 28 GJ takes a third more than the equation. Few machines come so near to their own limit.
:::

::: figure fig:hab-hundred-years {fig=t4-04-hundred-years-of-energy width=1}
Energy for a tonne, from single published numbers. Where a source gives a range or a span of years, the dot stands in the middle.
:::

A hundred years ago the hydrogen came from coke and steam, and a tonne took 95 to 100 GJ [@rouwenhorst2022]. In 1940 a large plant with coke took 88 GJ, and 1800 people worked in it for 800 t in a day. In 1991 a plant with natural gas took 28 GJ, and 100 people made 1800 t [@appl1997]. The best plants of our time take 26 [@rouwenhorst2022].

Look at the floor in @fig:hab-hundred-years. The brown line came down fast, and now it creeps, for there is not much left between 26 and 20.6. *Nobody will ever make ammonia from methane with 15 GJ, however clever he is.* Whoever wants to go lower with the carbon dioxide has to change the source of the hydrogen, and that is a new plant, with a floor of its own.

And the 2.7 GJ of heat from the synthesis itself? It is no waste. It warms the gas that comes in, and what is left can make steam. The 28 GJ would be a larger number without it.

::: check chk:hab-beds
1. A gas with 5 percent of ammonia enters a bed at 420 °C. Each percent more brings 16 K. How hot is it at 11 percent?
2. Why does a longer bed not help in @fig:hab-one-bed?
3. The wall is at 552 °C for 10 percent of ammonia. Compute the best temperature with @eq:hab-best and the two hills from the text.
4. What does the methane of the equation give, what does a good plant take, and what is in the ammonia? Put the three numbers in order.
:::
