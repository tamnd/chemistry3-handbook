---
title: The step that turns back
---

Sulfur dioxide has sat beside the oxygen of the air since there were volcanoes, and it hardly takes any. Heat it, and at some point it does. Heat it more, and the trioxide falls apart again. Is there a temperature at which both are good?

## How far can it go? {#sec:cnt-how-far}

$$ \ce{SO2 + 1/2 O2 <=> SO3} \qquad \Delta H^\circ = \qty{-98.9}{kJ/mol} $$ {#eq:cnt-middle-step}

One and a half moles of gas become one. So the entropy falls, by 94.0 J/K for each mole. A reaction that gives heat and loses entropy runs when it is cold, and it turns when it is hot (@sec:why-turning-point). The two parts are equal at
$$ T_1 = \frac{\Delta H^\circ}{\Delta S^\circ} = \frac{\qty{98890}{J}}{\qty{94.0}{J/K}} = \qty{1052}{K}, $$ {#eq:cnt-turning}
or 779 °C. Above it the equilibrium constant is below 1. This takes the two numbers as if they did not change on the way from 25 °C. With the heat capacities of the gases at 25 °C we get 756 °C, and this is no great change.

But we do not ask for $K = 1$. We ask for nearly everything. Let $x$ be the *conversion*, the share of the sulfur dioxide that has become trioxide. Then the equilibrium says
$$ K = \frac{x}{1-x}\cdot\frac{1}{\sqrt{p_{\ce{O2}}/p^\circ}} . $$ {#eq:cnt-equilibrium}

::: figure fig:cnt-share-against-temperature {fig=t4-06-share-against-temperature width=1}
How far the step can go, for a gas with 10 percent of sulfur dioxide and 11 percent of oxygen. The curves were computed from tables of heats and entropies, for gases that are ideal.
:::

@fig:cnt-share-against-temperature is the map of this chapter. At 400 °C the step can go to 99 percent. At 500 °C it is 93, at 600 °C 70, and at 700 °C only 38 percent. *Below the curve the gas can still go on. Above it, it would have to go back.*

::: example ex:cnt-read-the-map (What does the constant say at 500 °C?)
At 500 °C the constant is $K = 50$. Try $x = 0.93$ for the gas of @fig:cnt-share-against-temperature.

*Oxygen that is left.* From 100 moles of gas, 9.3 moles of dioxide have used 4.65 moles of oxygen. There are 6.35 left in 95.35 moles, and at 1 bar $p_{\ce{O2}} = 0.067$ bar.

*Put it in.* $\dfrac{0.93}{0.07}\cdot\dfrac{1}{\sqrt{0.067}} = 13.3\times3.87 = 51$. This is close enough to 50, so 93 percent was right.

*Look back.* At equilibrium one molecule in 14 is still dioxide. The factor $1/\sqrt{p}$ is why more oxygen helps, and why it helps only a little.
:::

## Can we push it? {#sec:cnt-can-we-push}

Three things could move the curve. The first is pressure. At 10 bar the step reaches 98 percent at 500 °C in place of 93. Ammonia lives by this. Here most of the gas is nitrogen that only runs along, and all of it would have to be pressed together. The gain is small, because the step is good already, and so the plants run it at 1 to 2 times the pressure of the air [@wikipediacontactprocess2026]. The second is the mixture.

::: figure fig:cnt-move-the-gas {fig=t4-06-move-the-gas width=1 interactive=cnt-move-the-gas}
Three gases with air and different amounts of sulfur dioxide. The gas with less dioxide has more oxygen for each molecule, so it goes further. On screen you move the two shares and read the conversion at one temperature. This is a computed model.
:::

@fig:cnt-move-the-gas shows how little it does. Half the dioxide moves the share at 600 °C from 70 to 76 percent. And a thin gas needs larger pipes and a larger tower for the same acid.

So the third thing is the temperature, and it moves the share more than both others. Why not run at 200 °C, where the map says 100 percent?

## Too cold is as bad as too hot {#sec:cnt-too-cold}

The map says how far. It says nothing on how fast. Two gases at 200 °C could go all the way, and they would need years for it.

::: figure fig:cnt-melt-on-a-grain {fig=t4-06-melt-on-a-grain width=1}
From the bed to the place of the reaction. The grain is full of pores, and a thin film of melt covers their walls. The gases dissolve in the film, meet the vanadium there and leave as trioxide. The drawing is not to scale.
:::

And the catalyst has a floor of its own. It looks like a dry grain, but it works as a liquid (@fig:cnt-melt-on-a-grain). The vanadium oxide is dissolved in melted sulfates of alkali metals, a thin film on the wall of the pores [@wikipediavanadiumoxide2026]. Below about 420 °C the vanadium changes to a form with the oxidation number +4 and the catalyst stops. Above about 620 °C it begins to break down. So the window is narrow, *about 420 to 620 °C*, and both walls belong to the catalyst.

::: figure fig:cnt-why-not-200 {fig=t4-06-why-not-200 width=1}
How far and how fast in one picture. The falling curve was computed. The rising one is a model with an activation energy that we made up, 90 kJ/mol, to show the shape. The grey parts are the temperatures at which the catalyst does not work.
:::

Look at @fig:cnt-why-not-200. At 200 °C the model is more than a thousand times slower than at 420 °C. At 600 °C it is fast, but it stops at 70 percent. *A plant would like to start hot, where the work goes fast, and to end cold, where it goes far.* Can one gas do both?

::: check chk:the-step-that-turns-back
1. A gas at 500 °C has a conversion of 80 percent. Can it still go on? And at 600 °C?
2. Somebody finds a catalyst that works at 350 °C. What would it change in the map, and what in the plant?
3. A catalyst makes the way to the trioxide a million times faster. Why does it not move the curve?
:::
