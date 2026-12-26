---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Begin each problem with two lines along the wall, drawn by hand. If nothing else is said, water has 4.18 kJ/(kg K), stainless steel has 16 W/(m K), scale has 2.2 W/(m K), and no heat goes to the room. The text says which numbers are invented.

## First steps

::: exercise exr:hxr-two-drawings {level=1 kind=computation views=true}
Hot water cools from 80 to 50 °C. Cold water warms from 10 to 30 °C.

- *(a)* Draw the two temperatures along the wall for co-flow and for counter-flow.
- *(b)* Write the steps at the two ends into both drawings.
- *(c)* Which stream is the larger one?
- *(d)* Now the cold water must reach 55 °C, and the hot water still leaves with 50 °C. In which of the two drawings is this impossible? Show the place.
:::

::: exercise exr:hxr-three-films {level=1 kind=computation}
A steel wall of 2 mm has 3000 W/(m² K) on one side and 1500 on the other.

- *(a)* Compute the three resistances and $U$.
- *(b)* Which share of the whole resistance has the largest one?
- *(c)* You may double one of the two coefficients. Which one, and what is $U$ then?
- *(d)* How large is the flux of the first wall at a place with a step of 25 K?
:::

::: exercise exr:hxr-car-radiator {level=1 kind=computation}
The radiator of a car must get rid of 40 kW. The water comes in with 90 °C and leaves with 80 °C. The air comes in with 25 °C and leaves with 45 °C. For the area on the side of the air, $U$ is 50 W/(m² K). The numbers are invented. Treat the radiator as counter-flow.

- *(a)* Compute the logarithmic mean of the step, and compare it with the middle.
- *(b)* How large is the area?
- *(c)* How many kilograms of air go through in each second? Air has 1.0 kJ/(kg K).
- *(d)* The bare tubes have 1.5 m² on the outside. How does the maker get the rest?
:::

::: exercise exr:hxr-thirty-and-thirty {level=1 kind=derivation}
Both ends of an exchanger have a step of 30 K.

- *(a)* Put the numbers into @eq:hxr-log-mean. What goes wrong?
- *(b)* Compute the mean for 30 and 29 K, and for 30 and 27 K. Compare with the middle.
- *(c)* What must the mean for 30 and 30 K be? Give a reason with a drawing.
- *(d)* When do both ends of a counter-flow exchanger have the same step?
:::

::: exercise exr:hxr-cold-foot {level=1 kind=computation}
In each second 0.5 g of blood goes down the leg of a bird, and the same amount comes back. The body has 39 °C, and the blood leaves the foot with 1 °C. Blood has about 3.8 J/(g K). The flow and the temperatures are invented.

- *(a)* How much heat does the bird lose in each second if nothing is exchanged in the leg?
- *(b)* The vessels in the leg have nine transfer units. With which temperature does the blood come back to the body, and with which does it enter the foot?
- *(c)* How much heat does the bird lose now?
- *(d)* On a warm day the bird wants to get rid of heat. What could its body do with the blood?
:::

## Two ideas at once

::: exercise exr:hxr-where-the-fins {level=2 kind=context}
Say for each wall on which side fins help, and why. The coefficients are round numbers in W/(m² K).

- *(a)* Oil with 150 flows inside a tube, and water with 3000 outside.
- *(b)* Steam turns to water on the outside of a tube, with 8000. Inside flows air with 40.
- *(c)* Water flows on both sides, with 4000 and 4500.
- *(d)* A chip in a computer lies on a block of metal, and a fan blows over the block.
- *(e)* Somebody makes the fins twice as long and gains hardly anything. What has he forgotten?
:::

::: exercise exr:hxr-half-the-flow {level=2 kind=computation}
An exchanger in counter-flow has 4 transfer units. Two equal streams of water enter with 60 and 20 °C, each with 2.0 kg/s.

- *(a)* Find the two temperatures at the exits, and the heat in kW.
- *(b)* Both flows are cut to a half. Assume first that $U$ stays the same. Find the new temperature of the cold water and the new heat.
- *(c)* In truth the slower water has a thicker film, and $U$ falls by 40 %. Do (b) again.
- *(d)* Mark the three points on the curve of @fig:hxr-effectiveness-curves. Why did the heat not fall to a half?
:::

::: exercise exr:hxr-scale-in-a-year {level=2 kind=data}
Somebody has measured $U$ of an exchanger for a year without cleaning it. The numbers are invented.

| Month | 0 | 3 | 6 | 9 | 12 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $U$ in W/(m² K) | 1800 | 1560 | 1370 | 1230 | 1110 |

- *(a)* Compute the resistance of the layer for each month.
- *(b)* Does the layer grow evenly? Plot what gives a straight line.
- *(c)* How thick is it after a year, if it is scale?
- *(d)* After how many months will $U$ be a half of its first value?
- *(e)* Why does the plot of $U$ itself suggest that things get better with time?
:::

::: exercise exr:hxr-shower {level=2 kind=context}
In a shower 8 kg of water run in each minute. They have 38 °C at the head and 33 °C in the drain. The cold water comes with 10 °C. An exchanger under the floor lets the drain water warm the cold water on its way to the heater. The numbers are round values of our own.

- *(a)* The exchanger has 1.5 transfer units. How warm does the cold water get?
- *(b)* Which part of the heat for the shower is saved?
- *(c)* How many kWh are saved in a shower of 6 minutes, and in a year with two showers a day?
- *(d)* Estimate the area for $U = 500$ W/(m² K).
- *(e)* Why does the same thing not work for a bath tub?
:::

::: exercise exr:hxr-three-streams {level=2 kind=computation}
A plant has three streams.

| Stream | From in °C | To in °C | $C$ in kW/K |
| --- | ---: | ---: | ---: |
| hot | 150 | 50 | 2 |
| cold 1 | 20 | 120 | 1 |
| cold 2 | 70 | 130 | 2 |

- *(a)* How much heat and how much cold does the plant buy without an exchanger?
- *(b)* Find the least heat and the least cold for a smallest step of 10 K, with a table like the one in @ex:hxr-four-streams.
- *(c)* Where is the pinch?
- *(d)* Do it again for 20 K. By how much do both bills grow, and why by the same amount?
:::

::: exercise exr:hxr-odd-pair {level=2 kind=computation views=true}
@fig:hxr-problem-odd-exchanger shows two drawings of the same exchanger in counter-flow. The four temperatures at the ends are right in both.

- *(a)* Where along the wall does the most heat go over in each square metre? Use the step.
- *(b)* What does this say about the slope of the two lines?
- *(c)* Which of the two drawings is wrong?
- *(d)* Which stream is the larger one, and by what factor?
- *(e)* How many transfer units has the exchanger?
:::

::: figure fig:hxr-problem-odd-exchanger {fig=t2-07-problem-odd-exchanger width=1}
Two drawings of one exchanger. The hot stream cools from 90 to 50 °C, and the cold one warms from 15 to 75 °C. One of the drawings cannot be right.
:::

## A long way

::: exercise exr:hxr-mean-by-hand {level=3 kind=derivation}
Derive the logarithmic mean for counter-flow with all signs. Let $x$ run from the hot end of the wall to the cold end.

- *(a)* Write down how the hot and the cold temperature change over a small piece of wall $\mathrm dA$.
- *(b)* Subtract, and get an equation that holds only the step.
- *(c)* Solve it, and use the account of the heat to remove both $C$.
- *(d)* Compare the logarithmic mean of 40 and 10 K with their middle and with their geometric mean $\sqrt{40\times10}$ K.
- *(e)* Which line of the proof fails if $U$ changes along the wall?
:::

::: exercise exr:hxr-never-worse {level=3 kind=derivation}
Show that counter-flow is never worse than co-flow, for equal streams and the same number $N$ of transfer units.

- *(a)* Write down both shares $E$ for $r = 1$.
- *(b)* Show that the claim is the same as $e^{-2N} \ge \dfrac{1-N}{1+N}$.
- *(c)* Prove it for $N \ge 1$.
- *(d)* Prove it for $N < 1$. Use $\ln\dfrac{1+N}{1-N} = 2\left(N + \dfrac{N^3}3 + \dfrac{N^5}5 + \dots\right)$.
- *(e)* For which exchangers does the direction hardly matter? Compute both shares for $N = 0.1$.
:::

::: exercise exr:hxr-best-step {level=3 kind=computation}
The dairy of @ex:hxr-dairy runs for 6000 hours in a year. A kWh of heat costs 0.06 €. Each transfer unit of plates costs 250 € a year, with everything that belongs to it. The prices are invented.

- *(a)* What does the heat cost in a year without an exchanger? Call it $b$.
- *(b)* Show that the whole cost with $N$ units is $aN + b/(1+N)$.
- *(c)* Show that it is smallest at $N = \sqrt{b/a} - 1$. A square helps, as in @der:hxr-clean.
- *(d)* Compute the best $N$, the share $E$ and the cost. Compare with 9 and with 32 units.
- *(e)* The price of heat becomes four times as high. What happens to the step?
:::

::: exercise exr:hxr-one-too-few {level=3 kind=computation}
The plant of @fig:hxr-network-of-three has three exchangers. The owner wants to buy only two of them.

- *(a)* He leaves out the one between H2 and C1. How much heat and how much cold must he buy now?
- *(b)* He leaves out the one between H1 and C1 instead. What does he buy then?
- *(c)* How large is the exchanger between H2 and C1, if $U = 500$ W/(m² K)?
- *(d)* A MWh of heat costs 50 € and a MWh of cold costs 10 €. The plant runs for 8000 hours in a year. The exchanger costs 20,000 €. After what time has it paid for itself? The prices are invented.
- *(e)* Why can no clever plan with the same smallest step do better than 35 kW?
:::

::: exercise exr:hxr-ninety-seven {level=3 kind=context}
*Can it be true?* We wrote this sentence for the book: "Our fan box gives your flat fresh air and hands back 97 % of the heat."

- *(a)* How many transfer units does it need with equal streams?
- *(b)* Compare with the measured box of @lab:hxr-real-steps at 80 and at 150 m³/h. How much more wall is that?
- *(c)* The seller let the used stream be larger than the fresh one, by a quarter. The box has nine units. Which share did he measure?
- *(d)* What does it mean for the flat when more air is taken out than comes in through the box?
- *(e)* Write a sentence for the seller that is true and still sells.
:::

::: exercise exr:hxr-u-on-the-way {level=3 kind=data}
Cold oil is thick. It is warmed from 20 to 80 °C by water that cools from 100 to 70 °C in counter-flow. The oil has $C = 2.0$ kW/K. As it gets warm it flows more easily, and $U$ grows. The numbers are invented.

| Oil in °C | 20 | 35 | 50 | 65 | 80 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $U$ in W/(m² K) | 100 | 160 | 230 | 300 | 360 |

- *(a)* How much heat goes over? Compute the step at the five places.
- *(b)* Compute $1/(U\Delta T)$ at the five places, and plot it against the heat.
- *(c)* Find the area of the exchanger from the area under this curve.
- *(d)* Compare with the logarithmic mean and the $U$ in the middle of the way.
- *(e)* At which end stands the most wall? Would the direction of the water change this?
:::
