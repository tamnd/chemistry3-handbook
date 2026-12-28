---
title: Hold back or lead away
---

"We need a material for heat." With this sentence nobody can start. Should the heat stay out, get away, or wait? Each of the three wants another solid.

## Hold it back {#sec:xpn-hold-back}

In the turbine of an aircraft the gas is hotter than the metal of the blades can stand. The blade is hollow, and cool air runs through it. On its outside sits a thin coat of a ceramic, often zirconia with some yttria. NASA worked on such coats from the 1940s on [@miller2009].

::: figure fig:xpn-coat {fig=m3-10-coat-of-a-blade width=1}
A wall between hot gas and cool air. The slope of the temperature is steep in the coat and gentle in the metal. The thicknesses are not to one scale.
:::

How much does the coat do? A sprayed coat has about 1.0 W/(m K) when it is new. A dense piece of the same ceramic has 2.0 to 2.3 [@zhu2001]. The difference is made by many flat pores, and each pore is a wall for heat. Take a coat of 0.25 mm and a flow of $\qty{1.0e6}{W/m^2}$, both chosen by us. The drop is
$$ \Delta T = \frac{J_q\,d}{\lambda_\mathrm{th}} = \frac{10^{6} \times \qty{0.25e-3}{}}{\qty{1.0}{}} = \qty{250}{K} . $$
The metal below is colder by this much, behind a coat that is not thicker than three sheets of paper.

But the coat gets old. After twenty hours in the heat of the test the same report gives 1.4 W/(m K). Pores had closed. Now the drop is only 179 K. And there is a second trouble, one that you know from @sec:xpn-tied. The coat and the metal do not grow alike, and with each flight the coat is pulled and pushed. So the coat has to do three jobs: hold heat back, grow like the metal, and not change with time. Nobody would find it by looking only for the lowest conductivity.

## Lead it away {#sec:xpn-lead-away}

The base of a chip is the opposite job, and @ex:xpn-chip did its first half. Now write down the whole job. The four lines are those of Chapter 1.

| | Base under a chip |
| --- | --- |
| Function | Lead 10 W away from 1 cm² and keep the current in. |
| Limit | No current through the base. At most 5 K of drop. A growth of less than 10 millionths for each kelvin, because silicon has 2.3. |
| Aim | The lowest cost, as soon as the limits are kept. |
| What is free | The solid, and the thickness between 0.5 and 2 mm. |

The numbers of the limits are chosen. Go through Table G in @sec:xpn-what-stops with them. Copper and aluminium conduct a current, so they are out. Acrylic glass drops far too much. Alumina passes with 3.0 K and 4.6 millionths. Aluminium nitride has the smaller drop, and our table has no value for its growth. So we cannot say yet that it passes. With this *aim* alumina wins, because it is the common one. Change the 10 W into 100 W, and alumina drops 30 K. Then it is out, and the other one is left, if its growth keeps the limit.

So the job decided, and not the solid. One number in the limit changed, and the first choice was gone.

## Let it wait {#sec:xpn-wait}

Sometimes heat comes at noon and is needed at night. A store can be a warm solid, and then @sec:xpn-gram-or-litre says how much it holds. But there is a trick. When a solid *melts*, it takes up heat and does not get warmer.

::: figure fig:xpn-store {fig=m3-10-store-that-melts width=1}
Heat taken up by one gram, against the temperature, for a wax and for water. The wax is octadecane, and we draw only its melting and 2 J/(g K) before and after, a chosen value.
:::

Octadecane is a wax with 18 carbon atoms in each molecule. It melts at 28 °C and takes up 242 J/g there [@webbookoctadecane2026]. Water that is warmed by 20 K takes up 84 J/g. So a gram of the wax holds three times as much, and in a much smaller range of temperature. Ice at 0 °C takes even more, 334 J/g [@osborne1939], but nobody wants a room of 0 °C.

The wax has a weak side too, and it is the number that this chapter began with. It leads heat badly. The heat must get into the middle of the store, through wax that has already melted. So such a store is made of small beads or has sheets of metal in it. Again one solid does not do the whole job.

## Four lines before each choice {#sec:xpn-four-lines}

Look back at the handle of the opening. Now you can write its lines as well.

| | Handle of a pan |
| --- | --- |
| Function | Carry a pan of 2 kg and keep the heat from the hand. |
| Limit | Below 43 °C where the hand holds it. It stands 180 °C at its root, and it stands water. |
| Aim | The lightest one. |
| What is free | The solid, the length up to 20 cm, and the shape of the cross-section. |

Wood keeps the heat best, but a root of 180 °C makes it brown, and water makes it swell. Stainless steel stands both, and 12 cm from the pan it gets cold enough. So the decision that prevented the burn was not one solid. It was a line of text with a number in it: *below 43 °C where the hand holds it*. Somebody wrote it down before anybody thought of steel.

::: check chk:xpn-lines
1. Which of the three jobs, hold back, lead away or wait, does a potholder have? And the bottom of a pan?
2. The table for the chip names a limit of 5 K. How thick may a base of alumina be for 10 W on 1 cm²?
3. A house wants a store that takes up heat at 28 °C. The heat of 10 MJ has to go in. How many kilograms of octadecane are needed?
4. Somebody writes "Aim: a material with a low thermal conductivity". Why is this not an aim?
:::
