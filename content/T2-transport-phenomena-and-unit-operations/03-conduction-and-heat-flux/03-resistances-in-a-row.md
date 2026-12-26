---
title: Resistances in a row
---

No wall is made of one thing. A window is air, glass, gas, glass and air again. An oven door is steel, wool and steel. Heat has to go through all of them, one after the other.

## What a layer does to hold back {#sec:cdc-resistance}

Write @eq:cdc-slab the other way round. How large a fall of temperature does it take to send the flux $J_q$ through the layer? The answer is $J_q\,d/\lambda$. The number $d/\lambda$ belongs to the layer and not to the weather.

::: definition def:cdc-thermal-resistance (Thermal resistance) {lean="none: a definition"}
The **thermal resistance** $R_\mathrm{th}$ of one square metre of a layer is the fall of temperature for each unit of flux:
$$ R_\mathrm{th} = \frac{\Delta T}{J_q} , \qquad R_\mathrm{th} = \frac{d}{\lambda}\ \text{ for a flat layer} . $$ {#eq:cdc-resistance}
Its unit is m² K/W.
:::

Whoever knows Ohm's law has seen this before. The fall of temperature plays the part of the voltage, and the flux plays the part of the current. The thick layer of a bad conductor has a large resistance.

The air at a wall counts as a layer as well. Next to each surface there is air that hardly moves, and heat must get through it. Measured numbers for air at a wall in a house are about 8 W/(m² K) inside and 25 W/(m² K) outside, where the wind blows. That makes the resistances $1/8 = 0.125$ and $1/25 = 0.040$ m² K/W. Tables for builders use nearly the same two values, 0.13 and 0.04 [@wikipediatransmittance2026]. Radiation from wall to wall is already in these numbers. Chapter 5 says where they come from.

## They add {#sec:cdc-series}

Now put three layers in a row. In the steady state the same flux goes through each of them. Each one takes its own fall of temperature, large or small. The falls together make up the whole fall.

::: theorem thm:cdc-series (Layers in a row) {lean="none: a sum of falls in a model of flat layers"}
When the same steady flux goes through flat layers that touch each other, the resistances add:
$$ J_q = \frac{T_\mathrm{hot} - T_\mathrm{cold}}{R_1 + R_2 + R_3 + \dots} . $$ {#eq:cdc-series}
Each layer takes the share $R_i/(R_1 + R_2 + \dots)$ of the whole fall.
:::

::: proof
The fall over the layer $i$ is $J_qR_i$, with the same $J_q$ in each layer, because nothing gets warmer. The falls add to $T_\mathrm{hot} - T_\mathrm{cold} = J_q(R_1 + R_2 + \dots)$. Divide by the sum to get the flux. Then the fall $J_qR_i$ has the share that is written above.
:::

::: figure fig:cdc-row-of-resistances {fig=t2-03-row-of-resistances width=1}
A wall as a row of resistances. The length of each box is its resistance. The same red stream goes through all of them, and each box takes its own part of the fall.
:::

The second sentence of the theorem is the useful one. Lay the resistances on a line, with lengths to scale. Then the temperature falls evenly along this line from the hot end to the cold end. You can read off the temperature at each boundary with a ruler (@fig:cdc-row-of-resistances).

::: figure fig:cdc-staircase {fig=t2-03-cdc-staircase width=1 interactive=cdc-staircase}
The temperature in a brick wall with wool outside. In each layer it falls along a straight line. It falls steeply where the material leads heat badly. On screen two sliders change the thickness of the brick and of the wool. Computed.
:::

This gives the staircase in @fig:cdc-staircase. Look at the wool. It is not the thickest layer, and nearly the whole fall is in it. *The largest resistance decides, and all others only help a little.*

## The window of the first page {#sec:cdc-window}

::: example ex:cdc-window (One pane, two panes)
Inside it is 20 °C and outside 0 °C. A pane has 4 mm of glass with $\lambda = 1.0$ W/(m K). A gap between two panes has about the resistance 0.18 m² K/W. This is a rounded value for a wide gap with air in it. How much goes through one pane, and how much through two?

*One pane.* The resistances are 0.125 for the air inside, 0.004 for the glass and 0.040 for the air outside. The sum is 0.169 m² K/W, and
$$ J_q = \frac{\qty{20}{K}}{\qty{0.169}{m^2.K/W}} = \qty{118}{W/m^2} . $$

*Two panes.* Now add the gap and the second glass: $0.169 + 0.18 + 0.004 = 0.353$ m² K/W. The flux is
$$ J_q = \frac{\qty{20}{K}}{\qty{0.353}{m^2.K/W}} = \qty{57}{W/m^2} . $$

*Look back.* The answer to the question of the first page is 60 W/m², and the gap of air halved the loss. Now look at the glass. Of the 20 degrees it takes $0.004/0.169 = 2.4\,\%$, half a degree. If you made the pane twice as thick, you would save 2 % of the loss. The glass keeps the wind and the rain out. The air keeps the heat in.
:::

::: figure fig:cdc-one-pane-two-panes {fig=t2-03-one-pane-two-panes width=1}
The temperature through one pane and through two. The fall in the glass is too small to see. The inner face has 5 °C with one pane and 13 °C with two. Computed.
:::

::: figure fig:cdc-where-the-window-holds {fig=t2-03-where-the-window-holds width=1}
Who holds the heat back? The bars show the share of each layer in the whole resistance. Computed.
:::

There is a gain that you feel before the bill comes. The inner face of the single pane has $20 - 118\times0.125 = 5$ °C. With two panes it is 13 °C. This is why it feels cold near an old window, although no wind comes in. The body gives heat to the cold glass by radiation.

## A wall and its coat {#sec:cdc-wall}

::: example ex:cdc-wall (Brick with wool)
A wall of 25 cm of brick stands between 20 °C and 0 °C. What does it lose, and what does it lose with 10 cm of mineral wool on the outside?

*Brick only.* The brick has $0.25/0.7 = 0.357$ m² K/W. With the air on both sides the sum is 0.522 m² K/W, and the flux is $20/0.522 = 38$ W/m².

*With wool.* The wool has $0.10/0.04 = 2.5$ m² K/W. The sum is 3.02 m² K/W, and the flux is 6.6 W/m².

*Look back.* Ten centimetres of wool do seven times as much as 25 cm of brick. The next 10 cm bring the loss from 6.6 to 3.6 W/m². So the first coat saves 32 W/m² and the second one only 3.
:::

Does it matter on which side the wool sits? For the flux it does not, because a sum does not care about the order. For the wall it matters a great deal. Look at the place where brick and wool touch (@fig:cdc-wet-wall).

::: figure fig:cdc-wet-wall {fig=t2-03-wet-wall width=1}
The same two layers in two orders. With the wool inside, the boundary has 3 °C, and this is below the dew point of the air in the room. With the wool outside, all of the brick is warm. Computed for steady heat.
:::

With the wool outside, the boundary has 17 °C. With the wool inside it has 2.6 °C. The air in the room has 20 °C and holds 60 % of the vapour that it could hold. It begins to drop its water at 12 °C (@def:vap-dew-point). If this air gets through the wool, water collects at the cold brick, where nobody sees it, and mould can grow there. So people build the coat on the outside, or they put a tight sheet on the warm side.

## The oven door {#sec:cdc-oven}

::: example ex:cdc-oven (How thick must the wool be?)
In an oven it is 200 °C, and in the kitchen it is 20 °C. The wool is hot, and its conductivity is then about 0.05 W/(m K). The air on the outside gives $1/10 = 0.10$ m² K/W. The inner face has nearly the temperature of the oven. The two sheets of steel have no resistance worth counting. How warm does the outside get, if the wool is 5 cm thick?

The wool has $0.05/0.05 = 1.0$ m² K/W. So
$$ J_q = \frac{\qty{180}{K}}{\qty{1.10}{m^2.K/W}} = \qty{164}{W/m^2} , $$
and the outer face has $20 + 164\times0.10 = 36$ °C.

| Wool | Flux in W/m² | Outer face |
| ---: | ---: | ---: |
| 2 cm | 360 | 56 °C |
| 5 cm | 164 | 36 °C |
| 10 cm | 86 | 29 °C |
| 20 cm | 44 | 24 °C |

*Look back.* This answers the first question of the chapter. Two or three fingers of wool are enough for a face that a hand can bear. A door with a window in it is a harder task, and it gets hotter.
:::

::: figure fig:cdc-oven-wall-cut {fig=t2-03-oven-wall-cut width=1}
A cut through the wall of the oven, with 2, 5 and 10 cm of wool. Nearly the whole fall is in the wool. The dashed line marks 45 °C. Computed.
:::

Steel leads heat 300 times better than hot wool. So the two sheets need no line in the sum. But a steel *screw* that goes through the wool from sheet to sheet is another matter. It lies beside the wool and not behind it. Heat takes the easy way, and the outer end of this screw is hot. Builders call such a place a heat bridge. Exercise @exr:cdc-side-by-side has one.

::: figure fig:cdc-check-largest-resistance {fig=t2-03-check-largest-resistance width=1}
Three walls. The length of each box is its resistance in m² K/W. The numbers are invented.
:::

::: check chk:resistances-in-a-row
1. Look at @fig:cdc-check-largest-resistance. For each wall, say which layer you would change first to save heat.
2. A wall has the resistances 0.1, 0.6 and 0.3 m² K/W in a row, and 30 K between the two sides. How large is the flux? How does the fall divide?
3. Somebody makes the panes of a double window from thin plastic in place of glass, with the same gap. Does the loss change much?
:::
