---
title: When a vapour burns
---

A candle burns, and the wax in it is a solid. But the flame stands over the wax and does not touch it. What burns there is a gas.

It is the same with every liquid that has a flame on its label. The liquid does not burn. The air over it does, if there is enough vapour in it, and that is a question of temperature.

## Too thin, too rich {#sec:lbl-too-thin-too-rich}

Think of a closed bottle, half full of ethanol. Molecules leave the liquid and others come back, until the air in the bottle holds as many as it can at this temperature. The part of the pressure that they make is the vapour pressure. At 20 °C it is 5.8 kPa for ethanol [@pubchem2026, compound 702]. Normal air has a pressure of 101.3 kPa. So of 100 molecules over the liquid, about 6 are ethanol.

::: figure fig:lbl-air-over-a-liquid {fig=f2-02-air-over-a-liquid width=1}
One hundred molecules from the air over ethanol, at two temperatures. Blue: ethanol. Grey: nitrogen, oxygen and the rest of the air. The molecules are drawn much too large, and only the count is right.
:::

@fig:lbl-air-over-a-liquid compares a cold day with a warm one. At 5 °C there are 2 of 100, and at 30 °C there are 10. The room is 25 degrees warmer and the air holds about five times as much. A vapour pressure does not grow in step with the temperature. It runs ahead of it.

Is 2 of 100 enough for a fire? A burning molecule has to warm its neighbours until they burn too. If the next one is too far away, the flame dies out. If there is too much vapour, there is too little oxygen, and it dies out as well.

::: definition def:lbl-flammable-range (Flammable range) {lean="none: a definition, with nothing to prove"}
The **flammable range** of a vapour lies between two percentages by volume in air. Below the *lower limit* the mixture is too thin and cannot carry a flame. Above the *upper limit* it has too much vapour and too little air.
:::

The limits come from experiments, and a data sheet has them in Section 9.

| Liquid | Vapour pressure at 20 °C | Share in the air over it | Lower limit | Upper limit |
| --- | --- | --- | --- | --- |
| diethyl ether | 58.6 kPa | 58 % | 1.9 % | 36 % |
| acetone | 24 kPa | 24 % | 2.5 % | 12.8 % |
| hexane | 17 kPa | 17 % | 1.1 % | 7.5 % |
| ethyl acetate | 10 kPa | 9.9 % | 2.2 % | 11.5 % |
| ethanol | 5.8 kPa | 5.7 % | 3.3 % | 19 % |
| acetic acid | 1.5 kPa | 1.5 % | 4.0 % | 19.9 % |

The pressures and the limits are from the database [@pubchem2026, compounds 3283, 180, 8058, 8857, 702 and 176], and the shares were computed for this table.

::: example ex:lbl-full-of-vapour (How far over the limit?)
A bottle of acetone stands in a room at 20 °C. By how many times is the air over the liquid above the lower limit?

The vapour pressure is 24 kPa, so the share is
$$ \frac{\qty{24}{kPa}}{\qty{101.3}{kPa}} = \qty{0.24}{} = 24\,\%. $$
The lower limit is 2.5 %. With the share before rounding, 23.7 %, this is $23.7 / 2.5 = 9.5$ times. For ethanol the share is 5.7 % and the limit 3.3 %, which is 1.7 times.

Now look at the upper limit. For acetone it is 12.8 %, and 24 % is more. So the air *inside* the closed bottle is too rich to burn. Is an open bottle safe, then? No. At the mouth the vapour meets fresh air. On its way from 24 % to nothing it has to pass through every percentage between 12.8 and 2.5, and there it can burn.
:::

## The temperature at which it starts {#sec:lbl-where-it-starts}

::: definition def:lbl-flash-point (Flash point) {lean="none: a definition, with nothing to prove"}
The **flash point** of a liquid is the lowest temperature at which the air over it holds enough vapour to catch fire from a flame.
:::

At the flash point a small flame runs over the liquid and may go out again at once. The liquid gives just enough vapour for one flash. A few degrees more, and the fire goes on.

So you compare two temperatures, that of the liquid and its flash point. If the liquid is warmer, a flame or a spark is enough. @fig:lbl-flash-points-on-a-scale has eight substances on one thermometer. Which of them would you not like to have near a candle?

::: figure fig:lbl-flash-points-on-a-scale {fig=f2-02-flash-points-on-a-scale width=1}
Eight flash points, closed cup, from the safety cards in the database [@pubchem2026], and a room at 20 °C. Everything to the left of the room line can catch fire in this room.
:::

Now you can answer the question from the beginning of this chapter. Acetone has a flash point of −18 °C. The room is 38 degrees warmer, so the vapour can catch fire from the flame. Undiluted acetic acid has 39 °C, and at 20 °C there is too little vapour over it. The answer was: only the acetone.

But watch the word "at 20 °C". On a hot plate, or on a dark table in the sun of a hot summer, the acid can get over its 39 °C, and then the answer is different. The flash point is a property of the liquid. Whether it burns is a property of the day.

Do not read the flash point as a promise, either. A cloth, a wick or a fine spray with the same liquid can burn in a room that is colder than the flash point. There is so little liquid in one place that the flame itself warms it up.

@fig:lbl-flash-and-room puts the liquid and the day into one picture.

::: figure fig:lbl-flash-and-room {fig=f2-02-flash-and-room width=1 interactive=flash-and-room}
How many times the air over five liquids is above its lower limit, for each temperature. At the height 1 the air is just rich enough. The lines were computed from the vapour pressure at 20 °C and the boiling point. The rings are the measured flash points, and the vertical line is the room.
:::

Where a line crosses the height 1, the air is just rich enough. There should be the flash point, and the rings do lie near the crossings. For acetone the line crosses about 5 degrees too low, and for hexane about 11 degrees. Real vapour near a real surface is not as evenly mixed as in this sum. Still, two numbers out of a table have told you nearly where the fire begins.

::: example ex:lbl-flash-from-pressure (The flash point of ethanol from its vapour pressure)
For ethanol a handbook gives 1.00 kPa at −7 °C and 10.0 kPa at 29.2 °C [@pubchem2026, compound 702]. The lower limit is 3.3 %. At which temperature is the air just rich enough?

The pressure that we need is 3.3 % of 101.3 kPa, which is 3.34 kPa. The logarithm of a vapour pressure is nearly a straight line if you draw it against $1/T$, with $T$ in kelvin. So take the two points and go along the line, as in @fig:lbl-ln-p-line.

| $T$ | $1/T$ | $\ln (p/\text{kPa})$ |
| --- | --- | --- |
| 266.15 K | 0.003757 K⁻¹ | 0 |
| 302.35 K | 0.003307 K⁻¹ | 2.303 |

The logarithm of 3.34 is 1.207. That is $1.207/2.303 = 0.524$ of the way from the first point to the second. The two values of $1/T$ are 0.000450 K⁻¹ apart, and we go the same part of that way:
$$ \frac{1}{T} = \qty{0.003757}{K^{-1}} - \qty{0.524}{} \cdot \qty{0.000450}{K^{-1}} = \qty{0.003521}{K^{-1}}, $$
so $T = \qty{284}{K}$, or about 11 °C.

The measured values lie between 12 °C and 14 °C. The sum comes out one to three degrees low. For a decision that is the safe side.
:::

::: figure fig:lbl-ln-p-line {fig=f2-02-ln-p-line width=0.85}
The line for ethanol. The two dots are the values of the handbook. The way to the flash point starts at the limit on the left axis.
:::

## The vapour travels {#sec:lbl-vapour-travels}

::: figure fig:lbl-three-views-vapour {fig=f2-02-three-views-vapour width=1}
Acetone in an open dish, in three views. The molecules are not drawn to scale. In the real liquid they are closer together, and in the real air they are much farther apart.
:::

On the bench you see nothing at all. The dish stands there, the liquid gets slowly less, and there is a smell. @fig:lbl-three-views-vapour shows what the eye misses: molecules leave the liquid all the time, and they do not stay over the dish.

Where do they go? A molecule of acetone has a molar mass of 58 g/mol, and air has 29 g/mol as a mean. So acetone vapour is twice as dense as air. The mixture over the liquid, with 24 % of vapour in it, is still about 1.2 times as dense as air. In a still room it sinks. It flows over the edge of the bench and along the floor, a little like water, and it can come to a place where there is a flame. Then the fire runs back all the way, through the vapour, to the open bottle. The safety card of acetone has a line for this: "distant ignition possible" [@pubchem2026, compound 180].

::: figure fig:lbl-vapour-runs-low {fig=f2-02-vapour-runs-low width=1}
Vapour that is denser than air, drawn in blue so that you can see it. In a real room it is invisible, and it would also mix with the air on its way.
:::

This is why a chemist with an open bottle looks at the whole room for something hot, and not only at the bench. It is also a good rule at home: nail polish remover with acetone in it is not opened in a room where a candle or a gas stove burns.

How much liquid does it take? Less than you might think.

::: example ex:lbl-one-millilitre (Why an empty can is not empty)
This is a sum on paper. A can of 5 L has been emptied, and 1.0 mL of acetone is still in it. All of it evaporates. What is the share of vapour in the can at 20 °C?

The density is 0.79 g/mL, so the mass is 0.79 g, and with 58.1 g/mol this is
$$ n = \frac{\qty{0.79}{g}}{\qty{58.1}{g/mol}} = \qty{0.0136}{mol}. $$
At 20 °C and normal pressure one mole of a gas fills 24.1 L. So the vapour fills $\qty{0.0136}{mol} \cdot \qty{24.1}{L/mol} = \qty{0.33}{L}$. In 5 L this is 0.33 of 5, or 6.5 %.

The range of acetone goes from 2.5 % to 12.8 %, and 6.5 % lies in the middle of it. So the "empty" can is filled with a mixture that burns. One millilitre is about twenty drops. A full can has much less room for such a mixture than an empty one.
:::

So an empty can keeps its label, and it is treated like a full one until somebody has dealt with it. How that is done belongs to Chapter 13.

## Seven weeks in 2014 {#sec:lbl-seven-weeks}

You may know videos in which a flame gets a colour from a salt. This series has a rule: it does not show how that is done with a burning liquid. Here is the reason.

::: figure fig:lbl-seven-weeks-in-2014 {fig=f2-02-seven-weeks-in-2014 width=1}
Three accidents with one liquid, from the report of the Chemical Safety Board of the United States [@csb2014].
:::

In the autumn of 2014 it went wrong three times in seven weeks in the United States: in a museum, in a school and at a meeting of scouts [@csb2014]. Each time a person showed a flame of methanol to an audience. Methanol is an alcohol with a flash point below the temperature of a room [@pubchem2026, compound 887]. Each time more liquid came out of a large bottle, close to something that already burned, and the fire ran back into the bottle. It reached the people in front, who had nothing between them and the table. Most of those who were hurt were young.

Look at it with this chapter in mind. Which of the facts were on the label? All that you need: the flame, the word "Danger", "Highly flammable liquid and vapour". The report asks for things that are not chemistry: no large bottle where a small amount is enough, training, a wall between the table and the audience, and somebody who thinks it through before. In Denver the teacher did not know that such a fire could happen, and nobody had told him or her. The label had said it. Nobody had turned it into a plan.

::: check chk:when-a-vapour-burns
1. The flash point of ethyl acetate is −4 °C. Can its vapour catch fire in a cold room at 5 °C? And that of ethanol, at 12 °C, in the same room?
2. In a closed bottle at 20 °C the air over hexane has 17 % of vapour. The upper limit is 7.5 %. A friend says: "Too rich to burn, so I can open it near the stove." What does he forget?
3. In @fig:lbl-flash-and-room, which liquid goes from "not enough" to "enough" between 30 °C and 45 °C?
4. A bottle stands open on a bench. The nearest flame is five metres away, on the floor of the next room, and the door is open. Why is this not far enough?
:::

The label tells you the kind of harm. The sheet has the numbers, and the last step is yours: to put the number beside your own room.
