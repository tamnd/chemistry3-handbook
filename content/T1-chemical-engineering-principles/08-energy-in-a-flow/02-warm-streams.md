---
title: Warm streams
---

How much energy is in a litre of warm water? The question sounds harmless. Try to answer it before you read on. In what state would the water have to be so that you could say "now there is nothing in it any more"? As ice? At absolute zero? Taken apart into atoms?

## A zero of your own choice {#sec:enf-own-zero}

There is no good answer, and you do not need one. In @eq:enf-flow only *differences* of $h$ do any work. So you may choose one state yourself and say: here it is zero.

::: definition def:enf-specific-enthalpy (Specific enthalpy) {lean="none: it names a measured quantity and a chosen zero"}
The **specific enthalpy** $h$ is the enthalpy of one kilogram, counted from a state that somebody has chosen as zero. In this volume $h$ is zero for liquid water at 0.01 °C. The unit is kJ/kg.
:::

It is the same with the height of a mountain. Is the summit 3143 m high, or 1500 m? That depends on whether you count from the sea or from the village. The way *up* from the village is the same for both. What would go wrong if one person counted from the sea and the other one from the village, in one and the same sum? That is the only trap, and it is a real one: two tables can have two zeros. Before you take numbers from two books, look for the state at which each of them has zero.

::: figure fig:enf-the-zero-does-not-matter {fig=t1-08-the-zero-does-not-matter width=1 interactive=enf-the-zero-does-not-matter}
The enthalpy of water with two zeros, one at 0 °C and one at 25 °C. The lines lie apart, but the step from 40 to 60 °C has the same height in both. In the moving version you slide the zero up and down.
:::

Why does the zero cancel? Suppose that you add 1000 kJ to each kilogram in your table. A steady box takes in as many kilograms as it gives out. So both sums in @eq:enf-flow grow by the same amount, and the difference stays (@fig:enf-the-zero-does-not-matter). You see what this rests on: on the *first* book. If the kilograms do not close, the choice of the zero changes the answer, and the kilojoules are nonsense.

With more than one substance each substance may have its own zero, as long as it goes out as the same substance. In Chapter 9, where substances change into others, we must be more careful.

## Heat that you can feel {#sec:enf-sensible}

::: definition def:enf-sensible-heat (Sensible heat) {lean="none: it names a kind of heat"}
Heat that changes the temperature of a substance, while it stays solid, liquid or gas, is called **sensible heat**. For a stream with the heat capacity $c_p$ it is
$$ \dot Q = \dot m\,c_p\,(T_2 - T_1) . $$ {#eq:enf-sensible}
:::

"Sensible" comes from the senses: a thermometer or a hand can notice it. In the next section you meet heat that no thermometer notices.

For liquid water between 0 and 100 °C the heat capacity hardly changes. So with our zero you can find $h$ in your head: 4.18 times the temperature in degrees Celsius. At 60 °C that gives 250.8 kJ/kg, and the table says 251.2.

::: example ex:enf-shower (What a shower takes)
*The question.* 8 kg of water run through a shower in one minute. They come from the street with 12 °C and leave with 38 °C. How strong is the heater?

*Draw, line, basis.* The line goes round the heater. One stream goes in, one goes out. The basis is one minute.

*First book.* 8 kg in, 8 kg out.

*Second book.* There is no shaft. The heat is
$$ Q = \qty{8}{kg} \times \qty{4.18}{kJ/(kg.K)} \times \qty{26}{K} = \qty{869}{kJ} , $$
and all that in 60 seconds: $869/60 = 14.5$ kW.

*Look back.* A strong kettle has 2.2 kW. The shower takes as much as six or seven kettles that run at the same time. And where are the 14.5 kW after that? In the drain (@fig:enf-shower-as-a-box).
:::

::: figure fig:enf-shower-as-a-box {fig=t1-08-shower-as-a-box width=1}
The shower as a box. The water leaves warm, and it takes nearly all of the energy into the drain. Beside it stand the kettles with the same power.
:::

## Two streams become one {#sec:enf-mixing}

Now two streams run into one box and leave it together. This is a tap with a handle for warm and a handle for cold. No heat comes in, no shaft turns. What does the account say?
$$ \dot m_1 h_1 + \dot m_2 h_2 = (\dot m_1 + \dot m_2)\,h_3 . $$ {#eq:enf-mix}

So $h_3$ is the mean of $h_1$ and $h_2$, and the stream with more kilograms has more to say. If both streams are liquid water, you can divide by $c_p$ and write the temperatures instead.

::: example ex:enf-tap (How far do you open the hot tap?)
*The question.* The hot water has 60 °C and the cold water 10 °C. You want 38 °C. Which share of the water has to come from the hot side?

*Unknown* is one number, the share $x$ of the hot stream. The first book is closed already: $x$ from one side and $1 - x$ from the other.

*Second book,* divided by $c_p$:
$$ 60\,x + 10\,(1 - x) = 38 , \qquad x = \frac{38 - 10}{60 - 10} = \qty{0.56}{} . $$

*Check* with the heat that changes hands. 0.56 kg of hot water cool by 22 K, which gives $0.56 \times 22 = 12.3$ units. 0.44 kg of cold water get warmer by 28 K, which takes $0.44 \times 28 = 12.3$ units. It agrees.

*Answer.* 56 percent. For 8 kg in a minute these are 4.5 kg of hot and 3.5 kg of cold water.
:::

::: figure fig:enf-mix-two-streams {fig=t1-08-mix-two-streams width=1}
The two streams are two points, and each mixture lies on the straight line between them. With 56 percent of hot water you are a little nearer to the hot end.
:::

@fig:enf-mix-two-streams shows the same thing without a sum. Draw the cold stream as a point at the left end and the hot stream as a point at the right end. Each mixture lies on the line between them, and how far it lies to the right is the share of the hot stream. Can a mixture lie *above* the hot point? No. Two streams can never make a third one that is hotter than both of them, unless something else happens in the box.

::: figure fig:enf-tap-slider {fig=t1-08-tap-slider width=1 interactive=enf-tap-slider}
Two handles and what comes out. If you open only the hot one a little further, two things change at the same time: there is more water, and it is warmer. In the moving version you turn both.
:::

Why is it so hard to set an old shower with two handles? Because each handle changes both books (@fig:enf-tap-slider). You turn the hot one to get warmer water, and you get more water as well. You turn the cold one back to have less, and the water gets hotter. A modern mixer has one handle for the first book and another one for the second.

::: figure fig:enf-check-mixture {fig=t1-08-check-mixture width=1}
Check question. 100 kg/h of water of 80 °C and 300 kg/h of water of 20 °C flow together. Which of the points A, B and C is the mixture?
:::

::: check chk:enf-warm-streams
1. Answer the question of @fig:enf-check-mixture, first with your eye and then with a sum.
2. In one book liquid water at 0 °C has $h = 0$, in another one it has $h = 0$ at 25 °C. What is $h$ of water of 60 °C in the second book? What is the difference between 60 and 40 °C in each of them?
3. Somebody mixes 1 kg of water of 80 °C with 1 kg of *ice* of 0 °C and expects 40 °C. Which word of this section is not fulfilled?
4. The heater of the shower gets a bill for 14.5 kW. Where could you put a second box so that a part of it comes back?
:::
