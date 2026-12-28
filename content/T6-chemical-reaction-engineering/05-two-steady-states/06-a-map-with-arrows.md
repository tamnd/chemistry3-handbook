---
title: A map with arrows
---

So far a tank was a point on the axis of the temperature. But a tank at 340 K can be full of A or full of B. Does it matter?

## Two numbers for one tank {#sec:hys-two-numbers}

A tank that is not at rest has two numbers, $T$ and $X$, and they need not fit together. After a pause it may be warm and full of fresh feed. So we give each tank a place on a map: the temperature to the right, the conversion upwards. It is the map of Chapter 4.

Now each point gets an arrow. In one second the feed pulls the tank towards the point of the feed, $T_0$ and $X = 0$. In the same second the reaction pushes it up and to the right:
$$ \frac{\mathrm{d}X}{\mathrm{d}t} = k\,(1 - X) - \frac{X}{\tau}, \qquad \frac{\mathrm{d}T}{\mathrm{d}t} = \Delta T_\mathrm{ad}\,k\,(1 - X) - \frac{T - T_0}{\tau} . $$ {#eq:hys-arrows}

::: figure fig:hys-plane-of-t-and-x {fig=t6-05-plane-of-t-and-x width=1}
The map of our tank with a feed of 300 K. Each arrow says where the tank goes next. All arrows have the same length, and only their direction counts. The three points are the three steady states.
:::

Such a map is called a [phase portrait]{.idx}. (*Phase* is an old word for a state here. No ice or steam is meant.) You read it like a map of winds (@fig:hys-plane-of-t-and-x). Drop a leaf anywhere and follow the arrows. The road of the leaf is the future of the tank.

## All roads run to the line {#sec:hys-all-roads}

Two things meet the eye. All arrows lead to the slanted line, and there they turn left or right. The line is an old friend.

::: derivation der:hys-roads-to-the-line (Why the roads run to the adiabatic line) {lean="none: one linear equation with an exponential"}
Take from the second equation of @eq:hys-arrows the first one, multiplied by $\Delta T_\mathrm{ad}$. The reaction drops out, because it stands in both. Write $u = T - T_0 - X\,\Delta T_\mathrm{ad}$. Then
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = -\frac{u}{\tau}, \qquad\text{so}\qquad u(t) = u(0)\,\mathrm{e}^{-t/\tau} . $$
The number $u$ says how many degrees the tank is away from the adiabatic line. It fades with the space time, whatever the reaction does.
:::

After three space times only 5 percent of the distance are left. So the past fades. But before it has faded, it may have decided on which side of the ridge the tank arrives.

## Which start ends where {#sec:hys-where-a-start-ends}

::: figure fig:hys-watersheds {fig=t6-05-watersheds width=1 interactive=hys-put-a-start}
The map in two colours. From each point of the blue land the tank ends cold, from each point of the red land hot. The border runs through the middle state. Four roads are drawn, and the ring marks where each one starts.
:::

Colour each point by its end, and the map falls into two lands (@fig:hys-watersheds). Rain on a mountain does the same: a few steps decide to which sea a drop goes. The border is the ridge, and the middle state sits on it.

::: example ex:hys-where-a-start-ends (Five degrees of a start)
*The question.* A tank is full of fresh feed with $X = 0$. Its content has been warmed to 335 K. The pump starts, with a feed of 300 K. Where does it end? And from 340 K?

*From 335 K.* The computer follows @eq:hys-arrows. The tank first keeps its temperature nearly, since the reaction makes almost what the stream takes. After four minutes the stream has won. The end is 301.4 K.

*From 340 K.* The reaction has a small lead, and the lead grows. After little more than a minute the tank is at its highest, 439 K. Then it comes *down* to 418.7 K.

*The border.* For $X = 0$ it lies at 337.0 K.

*Look back.* The second road goes above the hot state. A tank full of fresh A has more to burn than the steady tank ever holds. This is why the first minutes of a vessel are not like its other days. In a real vessel they are the ones to fear, and Chapter 6 is about them.
:::

Now look at the border. It leans to the right. A tank with *more* conversion must be *warmer* to end hot. At 350 K and $X = 0$ it ends hot. At 350 K and $X = 0.7$ it ends cold. The product in the tank is burnt wood. It is warm, but it gives no more heat, and until fresh A has come in, the tank has cooled down.

So a thermometer does not tell you where a start ends. You need the stock of A, too.

::: check chk:hys-map
1. In the moving form of @fig:hys-watersheds put a start at 360 K and $X = 0.95$. Where does it end? Guess before you look.
2. Two roads in the map never cross. Why can they not?
3. The feed is warmed to 312 K. What happens to the blue land?
:::

## When the wall helps {#sec:hys-when-the-wall-helps}

Now give the tank a cooled wall with the temperature $T_\mathrm{w}$. For each kelvin of difference the wall takes $w$ times as much heat as the stream takes for each kelvin. So
$$ \text{heat removed} = (T - T_0) + w\,(T - T_\mathrm{w}) . $$ {#eq:hys-wall}
Both parts are straight, and so is their sum. It has the slope $1 + w$. An exchanger made the line flatter. A cooled wall makes it steeper.

::: figure fig:hys-cooling-turned {fig=t6-05-cooling-turned width=1 interactive=hys-cooling-turned}
Feed and wall have 310 K. Without cooling, and with $w = 0.5$, there are three states. With $w = 1$ only the cold one is left.
:::

With $w = 1$ the line of @fig:hys-cooling-turned meets the S only once. The tank has lost its hot state, and it cannot jump any more, whatever its past was. That is one way to be safe from two states. Its price is the conversion: the state that is left does nearly nothing. To keep a warm tank *and* only one state, one must also warm the feed or the wall. Then the line is steep and lies far to the right, and it crosses the S in the middle.

## A state that turns in a ring {#sec:hys-a-ring}

There is a last surprise, and @rem:hys-slope-is-not-all has announced it. Take a stronger mixture, with a rise of 150 K, and a slower flow, with $\tau = \qty{200}{s}$. Feed and wall have 320 K, and $w = 2$. Now the line crosses the S once, at 361.2 K. There the S has the slope 1.6, and the line has 3. The slope test is passed with ease.

::: figure fig:hys-swinging-tank {fig=t6-05-swinging-tank width=1}
A tank with a cooled wall that finds no rest. On the left its road on the map, on the right its temperature. The square is the steady state that it never reaches.
:::

And yet the tank does not settle (@fig:hys-swinging-tank). It swings between 350 and 379 K, once in eight minutes, for ever. When it is hot, it eats its stock of A and starves. When it has starved, it cools, and the stock grows again. The steady state sits in the middle of the ring, and every small push leads away from it.

Volume P4 has the same picture for a flask that changes its colour like a clock (@sec:osc-all-ways). There two substances chase each other. Here it is a substance and the heat. In Chapter 2 somebody asked why a tank with a good pump could go up and down for ever. This is one answer.

So our list is complete for a tank with this one reaction, whose speed grows with A. Such a tank can have one state or three for one feed. The outer ones can last, and the middle one cannot. And with a cooled wall it may have no state that lasts at all, only a ring.
