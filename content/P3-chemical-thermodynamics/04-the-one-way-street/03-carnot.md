---
title: Carnot
---

## A question from 1824 {#sec:one-1824}

In 1824 a young French officer, Sadi Carnot (@fig:one-carnot-1824), published a small book on the motive power of fire. Steam engines drained mines and drove ships by then, and people built them better from year to year, by trying and, as his brother wrote later, almost by chance [@carnot1824, p. 31]. Carnot asked what trying cannot answer. Is there an end to it? And would another substance than steam do better, the vapour of alcohol or a gas [@carnot1824, p. 48-50]?

::: figure fig:one-carnot-1824 {fig=p3-04-carnot-1824 width=0.85}
Sadi Carnot at 17, in the uniform of his school. He called heat a substance that falls like water, and his answer was right all the same. Engraving after a painting by Louis-Léopold Boilly, 1813; public domain.
:::

His answer is a picture and a number. The picture: water does work when it falls through a mill, and heat does work when it "falls" from a hot body to a cold one [@carnot1824, p. 60-61]. Where all bodies are equally warm, there is no fall and no work, however much heat they hold. The number did not come from him, because he thought that all the heat arrives at the bottom, as the water does. A part of it is missing there. It has become work. Clausius and Thomson put this right around 1850, and we use their account.

## The engine with two baths {#sec:one-carnot-account}

::: definition def:one-heat-engine (Heat engine) {lean="none: a definition in words"}
A **heat engine** works in rounds. In each round it takes heat from a hot bath, gives a part of it to a cold bath, and does work with the rest. After a round everything inside is as before.
:::

@fig:one-engine-between-two-baths has the border. We keep the sign rule: $q_\mathrm{h}$ is the heat that the engine gets from the hot bath, $q_\mathrm{c}$ the heat that it gets from the cold bath, and $w$ the work that it gets. An engine that does its job has $q_\mathrm{h} > 0$ and the other two negative. After a round its energy is as before, so

$$ q_\mathrm{h} + q_\mathrm{c} + w = 0. $$ {#eq:one-round}

What we pay for is $q_\mathrm{h}$, and what we get for it is the work $-w$. Their ratio is the share of the heat that becomes work:

$$ \eta = \frac{-w}{q_\mathrm{h}} = 1 + \frac{q_\mathrm{c}}{q_\mathrm{h}}. $$ {#eq:one-share}

Because $q_\mathrm{c}$ is negative, the share is less than 1. It would be 1 only without heat to the cold bath, and the sentence of Kelvin forbids that.

::: figure fig:one-engine-between-two-baths {fig=p3-04-engine-between-two-baths width=0.85}
One round of an engine between a bath at 500 K and one at 300 K. The arrows are as broad as the amounts. This is the best engine that can work between these two.
:::

## The best round {#sec:one-carnot}

Which round gives the most? From @sec:one-sand you know what loses work: a piston that is not balanced, and heat over a gap. So we want a round without either. Heat goes in only while the gas is as hot as the hot bath, and out only while it is as cold as the cold one. In between, the gas has to change its temperature with no bath at all. There is one way to do that, the adiabat of Chapter 2: the gas in its sleeve expands and gets cold by its own work.

This makes four strokes, and @fig:one-four-strokes shows them.

1. The gas touches the hot bath and expands slowly from $V_1$ to $V_2$. It takes in heat.
2. In a sleeve it expands on from $V_2$ to $V_3$ and cools from $T_\mathrm{h}$ to $T_\mathrm{c}$.
3. It touches the cold bath and is pressed slowly from $V_3$ to $V_4$. It gives heat away.
4. In the sleeve it is pressed on from $V_4$ to $V_1$ and gets warm again, up to $T_\mathrm{h}$.

::: derivation der:one-carnot (The largest share)
Take $n$ moles of an ideal gas. In strokes 1 and 3 its temperature stays the same, so its energy stays the same too, and the heat is the work that it does (Chapter 2):
$$ q_\mathrm{h} = nRT_\mathrm{h}\ln\frac{V_2}{V_1}, \qquad q_\mathrm{c} = nRT_\mathrm{c}\ln\frac{V_4}{V_3}. $$
In strokes 2 and 4 no heat goes in or out, and $T V^{R/C_{V,\mathrm{m}}}$ keeps its value. Stroke 2 links $V_2$ with $V_3$, stroke 4 links $V_1$ with $V_4$:
$$ T_\mathrm{h} V_2^{R/C_{V,\mathrm{m}}} = T_\mathrm{c} V_3^{R/C_{V,\mathrm{m}}}, \qquad T_\mathrm{h} V_1^{R/C_{V,\mathrm{m}}} = T_\mathrm{c} V_4^{R/C_{V,\mathrm{m}}}. $$
Divide the first by the second. The temperatures drop out, and $V_2/V_1 = V_3/V_4$. So the two logarithms are equal except for the sign, and
$$ \frac{q_\mathrm{c}}{q_\mathrm{h}} = -\frac{T_\mathrm{c}}{T_\mathrm{h}}. $$ {#eq:one-heat-ratio}
With @eq:one-share the share is
$$ \eta_\mathrm{max} = 1 - \frac{T_\mathrm{c}}{T_\mathrm{h}}. $$ {#eq:one-carnot}
:::

::: lean der:one-carnot
**A computer checked this.** Lean checked @eq:one-heat-ratio and @eq:one-carnot from the four strokes of an ideal gas. Then it checked something larger, with the same things as given as in @sec:one-same-law. An engine that can run backward has the largest share of all engines between the same two baths. So all engines that can run backward have the same share, whatever is inside. For all other engines Lean proved only that their share is not larger. That friction makes it smaller is physics.
:::

::: figure fig:one-four-strokes {fig=p3-04-four-strokes width=1}
The four strokes of the round, with the state at the end of each. One mole of a gas with $C_{V,\mathrm{m}} = \frac52 R$, as in nitrogen, between 500 K and 300 K.
:::

The amount of gas is gone, and so are the volumes and the heat capacity. Only two temperatures are left, in kelvin.

@fig:one-carnot-square has a round in numbers. One mole takes $\const[4]{R}\times\qty{500}{K}\times\ln 2 = \qty{2882}{J}$ from the bath at 500 K, gives 1729 J to the bath at 300 K, and does 1153 J of work. That is 40 % of the heat, and $1 - 300/500$ is 40 % too. In the second plane, with $S$ in place of the pressure, the same round is a plain rectangle. @sec:one-round-trip says what this $S$ is.

::: example ex:one-largest-share (Two steam engines)
An old steam engine works with steam of 100 °C and cooling water of 20 °C. At best
$$ \eta_\mathrm{max} = 1 - \frac{\qty{293.15}{K}}{\qty{373.15}{K}} = \qty{0.214}{}. $$
Of 1000 J of heat at most 214 J become work, however well the engine is built. A modern power station heats its steam to 550 °C and has a river at 30 °C:
$$ \eta_\mathrm{max} = 1 - \frac{\qty{303.15}{K}}{\qty{823.15}{K}} = \qty{0.632}{}. $$
Do not put in degrees Celsius. $1 - 20/100$ would promise 80 %. And with ice water as the cold bath $1 - 0/100$ would promise everything, which the sentence of Kelvin forbids.
:::

::: figure fig:one-carnot-square {fig=p3-04-carnot-square width=1 interactive=carnot-square}
The same round in two planes. (a) Pressure against volume: the area inside is the work of a round, 1153 J. (b) Temperature against entropy: the round is a rectangle, and the area inside is the same 1153 J.
:::

@fig:one-share-of-work has the largest share for each temperature of the hot bath. The curve starts at zero, because without a gap there is no work, and it never reaches 1. It also says what makes a station better: hotter steam, not more of it.

## Why no engine is better {#sec:one-no-better}

We found the share for one round with one gas. Perhaps steam or a clever round does better? Suppose that somebody offers an engine that makes 50 J of work from 100 J at 500 K, with the cold bath at 300 K. The share of our round is 40 %.

::: figure fig:one-share-of-work {fig=p3-04-share-of-work width=0.85 interactive=share-of-work}
The largest share of heat that can become work, for a cold bath of 20 °C. The two points are the engines of the example. The second has a river of 30 °C, so it lies a little below the curve.
:::

Every step of our round is balanced, so it can run backward. Backward it takes heat from the *cold* bath and brings it to the hot one, and it needs work for that. Let the new engine drive it, as in @fig:one-better-than-carnot. We make our round so large that it needs 40 J of work, and it then gives 100 J to the hot bath and takes 60 J from the cold one. Now add up.

- The hot bath gives 100 J to the new engine and gets 100 J back.
- The new engine sends 50 J to the cold bath, and our round takes 60 J out of it. The cold bath loses 10 J.
- The new engine does 50 J of work, and our round needs 40 J. So 10 J of work are left over.

Heat from one bath became work, and nothing else happened. The sentence of Kelvin forbids it, so the offer is false. The numbers 50 and 40 do not matter: any share above that of our round leads to the same end. So no engine between two baths has a larger share than @eq:one-carnot. If the other engine has a reversible round too, the two can change roles: our round drives, and the other one runs backward. Then its share cannot be smaller than ours either. So all engines with a reversible round have the same share, with a gas or steam or alcohol inside. This was the answer to Carnot's second question. In his words, the motive power of heat "is independent of the agents employed to realize it" [@carnot1824, p. 68].

There is more in it than an answer for builders. If the ratio of the two heats is the same for every substance, it is a property of the two temperatures and of nothing else. So @eq:one-heat-ratio can serve as a thermometer that needs no substance. The kelvin rests on this, and the gas thermometer of Chapter 1 agrees with it, because the round above ran with a gas.

::: figure fig:one-better-than-carnot {fig=p3-04-better-than-carnot width=1}
An engine with a share of 50 %, if there were one, drives the best round backward. The hot bath ends as it began. Together the two take 10 J from the cold bath and turn all of it into work. This is the ship.
:::

## Real power stations {#sec:one-real-stations}

How near do people come? @fig:one-real-power-stations has eight stations [@esposito2010]. The best of them turns 40 % of the heat into work, and its limit is 60 %. Most of them reach between 55 and 71 % of what the law allows. Only Calder Hall stays far below, with 39 %.

This is the answer to the question from the start of the chapter. The coal station of the figure is West Thurrock. Of 1000 J of heat, 640 J went to the cold side. The law asks for $298/838$ of the heat, so 356 J have to go there, however good the engineers are. The other 284 J are the price of a station that has to deliver its work today.

::: figure fig:one-real-power-stations {fig=p3-04-real-power-stations width=1}
The share of heat that became work in eight power stations, and the largest share between their two temperatures. West Thurrock burned coal, and the other seven are nuclear. The numbers are observed values from a table of Esposito and others. We left out the rows without a name, and Larderello, where the heat comes out of the ground.
:::

## The engine that runs backward {#sec:one-heat-pump}

Run the best round backward and you have a fridge, or a heat pump. The two are one machine. A fridge is there to take heat from the cold side, and a heat pump to bring it to the warm side, into a house.

::: example ex:one-heat-pump (Heat for a house)
The air outside has 0 °C, and warm water of 35 °C flows under the floor of a house. How much heat can come into the house for each joule of work? The round runs backward, so all signs turn, but @eq:one-carnot still gives the ratio of work and heat on the warm side:
$$ \frac{-q_\mathrm{h}}{w} = \frac{T_\mathrm{h}}{T_\mathrm{h}-T_\mathrm{c}} = \frac{\qty{308.15}{K}}{\qty{35}{K}} = \qty{8.80}{}. $$
At best 1 J of work brings 8.80 J of heat into the house. Of these, 7.80 J come from the cold air outside. A real pump reaches less.
:::

@fig:one-heat-pump-account has the account. It looks like a gift, but no joule is made: the 7.80 J were outside before. An electric heater turns 1 J of work into 1 J of heat. That is allowed too, and the chance to fetch more heat from outside is lost. Thomson worked out such a pump for warming houses in 1852, on paper [@thomson1882, p. 515].

::: figure fig:one-heat-pump-account {fig=p3-04-heat-pump-account width=1}
The account of a perfect heat pump between 0 °C and 35 °C, and that of an electric heater, for one joule of work.
:::

::: check chk:one-carnot
@fig:one-check-engine has an engine between 600 K and 300 K. In one round it takes 1000 J from the hot bath and does 300 J of work.

1. How much heat goes to the cold bath?
2. What is the largest share between these baths, and how much work could a round do at best?
3. You may make the hot bath 50 K hotter or the cold bath 50 K colder. Which one helps more?
4. The inventor wants to save the cooling water and closes the pipe to the cold bath. What happens?
:::

::: figure fig:one-check-engine {fig=p3-04-check-engine width=0.85}
The engine of the check above. One amount is missing.
:::
