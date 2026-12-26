---
title: The still film
---

A glass is half full of water. Over the water lies a layer of air, and the wall of the glass keeps the wind of the room away from it. At the bottom of this layer the air is full of vapour. At the top the room takes all vapour away. What happens between the two?

## Nothing stays, so the line is straight {#sec:mfx-straight-line}

At first the air in the glass is as dry as the room. Vapour climbs into it, and the profile grows from below. How long does this last? The clock of @sec:stw-clock gives it. For 5 cm of air it needs $L^2/2D = 0.05^2/(2\times2.4\times10^{-5}) = 52$ s. After a few minutes nothing changes any more. This is a [[steady-state|steady state]], and it stays for days, since the water sinks by less than a millimetre in a day.

Now cut a thin slice out of the air (@fig:mfx-film-straight-line). Nothing stays in it. So the same flux goes in at the bottom and out at the top. This holds for *each* slice, and so the flux is the same at every height. But by Fick's law the flux is $D$ times the slope. The same flux and the same $D$ give the same slope everywhere. A line with one slope is straight.

::: figure fig:mfx-film-straight-line {fig=t2-04-film-straight-line width=1}
Vapour over water in a glass, 5 cm below the rim, in a room with half of the possible moisture. The concentration falls on a straight line. The arrows of the flux have one length at every height. Computed.
:::

::: definition def:mfx-still-film (Still film) {lean="none: a definition"}
A **still film** is a layer of a fluid in which nothing flows, and which is so thin that its profile is always steady. It has a thickness $\delta$ and two sides with fixed concentrations. It holds nothing back for itself. *What goes in on one side comes out on the other.*
:::

::: derivation der:mfx-film (The flux through a film) {lean="none: a balance over a slice and one law of nature"}
1. The profile is steady, so a slice between two heights keeps its amount. The flux in is the flux out.
2. So $J$ does not depend on the height. With $J = -D\,\mathrm{d}c/\mathrm{d}x$ the slope is $-J/D$ everywhere.
3. The line falls from $c_1$ to $c_2$ over the length $\delta$. Its slope is $-(c_1 - c_2)/\delta$.
4. Put the two together:
$$ J = \frac{D\,(c_1 - c_2)}{\delta} = \frac{c_1 - c_2}{\delta/D} . $$ {#eq:mfx-film}
:::

Read the last form as you read a wall in @sec:cdc-resistance. Above the line stands the difference that drives. Below it stands a *resistance*, $\delta/D$. It has the unit s/m. A film of air of 1 mm has $10^{-3}/(2.4\times10^{-5}) = 42$ s/m for water vapour. Two films in a row have the sum of both.

::: figure fig:mfx-half-the-film {fig=t2-04-half-the-film width=1}
Half the film, twice the flux. The two sides have the same concentrations, and only the way between them has changed.
:::

Three things follow, and all three are worth a second look.

- *Half the film gives twice the flux* (@fig:mfx-half-the-film). The way is half as long, so the slope is twice as steep. The square of the clock does not appear here. The clock tells how long the *first* molecules need, and a film that has been there for a while has them all along its way.
- *Only the difference counts.* Damp air on one side and still damper air on the other give the same flux as dry and a little damp, if the difference is the same.
- *A film does not care who comes.* Oxygen, vapour and perfume can cross it at the same time, each down its own slope.

## Two levels, one factor {#sec:mfx-two-levels}

Now the glasses of the prediction (@fig:mfx-glass-with-two-levels).

::: figure fig:mfx-glass-with-two-levels {fig=t2-04-glass-with-two-levels width=1}
The two glasses. In one the vapour has 1 cm to walk, in the other 5 cm. The room takes the vapour away at the rim.
:::

::: example ex:mfx-glass (How much does a glass lose in a day?)
Water stands 5 cm below the rim. Room and water have 20 °C, and the relative humidity is 50 percent. How far does the level sink in a day?

*The two sides.* At the water the air is full: $c_1 = 0.960$ mol/m³. At the rim it is the air of the room: $c_2 = 0.480$ mol/m³.

*The flux.*
$$ J = \frac{\qty{2.4e-5}{m^2/s}\times\qty{0.480}{mol/m^3}}{\qty{0.05}{m}} = \qty{2.30e-4}{mol/(m^2 s)} . $$

*In a day.* Times 86,400 s and 0.0180 kg/mol, this makes 0.36 kg for each square metre. A layer of 0.36 mm of water has this mass.

*The other levels.* The flux goes with one over the depth:

| Depth below the rim | 1 cm | 2 cm | 5 cm | 8 cm |
| ------------------- | ---: | ---: | ---: | ---: |
| level sinks in a day | 1.8 mm | 0.9 mm | 0.36 mm | 0.22 mm |
| loss in a day with an opening of 35 cm² | 6.3 g | 3.1 g | 1.3 g | 0.8 g |

*Look back.* The first glass loses five times as much as the second, since its film is a fifth as thick. So the third answer of the prediction was right. The factor would be twenty-five if the clock ruled here, and it would be one if only the area counted.
:::

Did you say "the same", because both have the same surface? It is the most natural answer. The surface sends the same number of molecules away in both glasses. But it gets nearly all of them back, and the deep glass gets back a few more.

> **The water sinks, and we call it steady?** The level falls by 0.36 mm in a day. The profile needs about a minute to fit itself to a new level. So at each moment the profile is the one that belongs to the level of this moment. One calls such a film *nearly steady*. A drop in Section 4.4 will use the same trick.

::: figure fig:mfx-check-steady {fig=t2-04-check-steady width=1}
For the check questions. Four profiles in a film without reactions. Only some of them can stay as they are.
:::

## A film that you can hold {#sec:mfx-plastic-wrap}

Nobody has to be a gas to be a film. A sheet of plastic, the skin of a fruit, a coat of paint and a contact lens are films too. Molecules dissolve on one side, walk through the solid, and leave on the other (@fig:mfx-plastic-wrap).

::: figure fig:mfx-plastic-wrap {fig=t2-04-plastic-wrap width=1}
Water vapour through a thin plastic sheet. The sheet has less vapour in it than the air, and its molecules walk slowly. So a sheet of 0.01 mm holds back more than metres of still air.
:::

In a sheet the walk is far slower than in air. Take a sheet of 0.01 mm. Say that $D$ in it is $1\times10^{-12}$ m²/s, and that its wet side takes up 5 mol/m³ of water. These are our own round numbers. Then with a dry far side
$$ J = \frac{10^{-12}\times5}{10^{-5}} = \qty{5e-7}{mol/(m^2 s)} . $$
How thick would a layer of still air have to be to do the same? From @eq:mfx-film it is $2.4\times10^{-5}\times0.96/(5\times10^{-7}) = 46$ m. That is why an apple in a sheet stays fresh, and why it still dries in the end.

For the sheet we said how much water it takes up, and it was not the concentration in the air. Between air and sheet the concentration *jumps*. Section 4.5 is about such jumps.

::: check chk:the-still-film
1. Which of the four profiles of @fig:mfx-check-steady can be steady in a film without reactions? What happens to the others?
2. The room has 20 °C, and the relative humidity rises from 50 to 75 percent. What happens to the loss of the glass?
3. A film of 2 mm and one of 3 mm lie on top of each other, both of air. By which factor is the flux smaller than through the first one?
4. Why is the loss of the two glasses not in the ratio 1 to 25, although the time to cross a layer goes with the square?
:::
