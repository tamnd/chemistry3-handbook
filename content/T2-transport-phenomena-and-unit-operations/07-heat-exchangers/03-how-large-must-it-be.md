---
title: How large must it be?
---

The heat through a wall is $U$ times the area times the step. But the step changes along the wall. Which step do you put into the formula?

## A mean for a step that dies {#sec:hxr-log}

Try the middle first. In one exchanger the step is 70 K at one end and 10 K at the other. The middle of the two numbers is 40 K. Is this a fair mean?

Look at @fig:hxr-why-a-log. The step does not fall along a straight line. It falls fast where it is large, because there much heat goes over. It falls slowly where it is small. So most of the wall has a small step, and the fair mean is less than 40 K.

::: figure fig:hxr-why-a-log {fig=t2-07-why-a-log width=1}
A step that falls from 70 to 10 K along a wall. Each equal piece of wall takes away the same share of what is left. The middle of the two ends, 40 K, is too high. The fair mean is 30.8 K. Computed.
:::

::: theorem thm:hxr-log-mean (The mean of the step) {lean="none: a theorem on a model of a machine, with a proof in words and a line of calculus"}
Two streams flow along the two sides of a wall with the area $A$, in the same direction or against each other. Let $U$ and the two heat capacities be the same everywhere, and let no heat go to the room. Let $\Delta T_1$ and $\Delta T_2$ be the steps at the two ends. Then
$$ \dot Q = U A\,\Delta T_\text{lm}, \qquad \Delta T_\text{lm} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)} . $$ {#eq:hxr-log-mean}
If $\Delta T_1 = \Delta T_2$, then the mean is this same step.
:::

::: proof
Walk along the wall from end 1, and count the heat $q$ that has gone over so far. Each stream changes its temperature in proportion to $q$. So the step also changes in proportion to $q$, and it goes from $\Delta T_1$ to $\Delta T_2$ while $q$ goes from 0 to $\dot Q$. For a small piece of wall $\mathrm dA$ this says
$$ \mathrm d(\Delta T) = \frac{\Delta T_2 - \Delta T_1}{\dot Q}\,\mathrm dq, \qquad \mathrm dq = U\,\Delta T\,\mathrm dA . $$
Put the second into the first. The change of the step is then a fixed number times the step itself:
$$ \frac{\mathrm d(\Delta T)}{\Delta T} = \frac{\Delta T_2 - \Delta T_1}{\dot Q}\,U\,\mathrm dA . $$
Such a quantity changes by the same share in each equal piece of wall. Add all the pieces. On the left you get $\ln(\Delta T_2/\Delta T_1)$, and on the right $(\Delta T_2-\Delta T_1)UA/\dot Q$. Solve for $\dot Q$, and you have the formula.
:::

The number $\Delta T_\text{lm}$ is the **logarithmic mean difference**. It lies below the middle of the two ends, and above the smaller one. If the two ends differ by less than a factor of two, the middle is wrong by less than 4 % (@fig:hxr-three-means). So for a quick guess you may use the middle there. If one end is near zero, the middle is badly wrong.

::: figure fig:hxr-three-means {fig=t2-07-three-means width=1}
Three ways to take a mean of two steps. One end stays at 40 K, and the other one goes down. The logarithmic mean lies between the middle and the geometric mean. Computed.
:::

::: example ex:hxr-two-directions (One duty, two directions)
A plant wants to cool 1.0 kg/s of water from 90 to 50 °C with 2.0 kg/s of water of 20 °C. The wall has $U = 1500$ W/(m² K). How large must it be in co-flow, and how large in counter-flow?

*The heat.* The hot water gives $\dot Q = 1.0\times4.18\times40 = 167$ kW.

*The fourth temperature.* The cold stream is twice as large, so it warms by half as much, by 20 K. It leaves with 40 °C.

*Counter-flow.* At one end 90 meets 40 °C, and the step is 50 K. At the other end 50 meets 20 °C, and the step is 30 K. The mean is $(50-30)/\ln(50/30) = 39.2$ K. The area is $167\,000/(1500\times39.2) = 2.85$ m².

*Co-flow.* At one end 90 meets 20 °C, so 70 K. At the other end 50 meets 40 °C, so 10 K. The mean is $(70-10)/\ln7 = 30.8$ K. The area is 3.62 m².

*Look back.* The same heat, the same streams and the same wall, but co-flow needs 27 % more of it. If the plant wanted 38 °C for the hot water, co-flow could not do it with any area. Counter-flow could.
:::

## The area under a curve {#sec:hxr-area}

There is a second way to see the area. It also works when $U$ is not the same everywhere, and we use it for whole plants in @sec:hxr-pinch.

To pass one more kilowatt you need a piece of wall, and this piece is $1/(U\Delta T)$. Where the step is small, the piece is large. Draw $1/(U\Delta T)$ against the heat that has gone over. The area under this curve is the area of the wall (@fig:hxr-area-under-a-chance).

::: figure fig:hxr-area-under-a-chance {fig=t2-07-area-under-a-chance width=1}
Each kilowatt needs its strip of wall, and the strip is wide where the step is small. The surface under the curve is the surface of the exchanger. Here is the co-flow case of @ex:hxr-two-directions.
:::

The last kilowatts in the figure need the most wall. In a real exchanger you can see it. The end where the two temperatures come close is the end where most of the steel stands.

## Transfer units {#sec:hxr-units}

With the logarithmic mean you find the area from four temperatures. Often the question is the other way round. The exchanger is there, and you want the temperatures at its exits. Then two of the four are missing, and the mean cannot be formed.

So ask in another way. How much wall does a stream have for its size?

::: definition def:hxr-transfer-unit (Transfer unit) {lean="none: a definition"}
An exchanger has the area $A$ and the overall coefficient $U$. Let $C_\text{min}$ be the smaller of the two products $\dot mc_p$. The number of its **transfer units** is
$$ N_\text{tu} = \frac{UA}{C_\text{min}} . $$ {#eq:hxr-transfer-unit}
It has no unit.
:::

The number tells a story. Take a piece of wall with one transfer unit. The heat through it is $UA$ times the step, and this is $C_\text{min}$ times the step. So the smaller stream changes by as much as the step is. *One transfer unit is the piece of wall in which a stream moves by one step.* Nine units move it by nine steps.

The second number says how far the exchanger got. The largest thing that can happen is that the smaller stream goes all the way to the entrance temperature of the other one. The *effectiveness* $E$ is the share of this way that it goes.

::: theorem thm:hxr-effectiveness (From units to the exits) {lean="none: a theorem on a model of a machine, with a proof in the text"}
Under the conditions of @thm:hxr-log-mean let $r = C_\text{min}/C_\text{max}$, and write $N$ for $N_\text{tu}$. Then in counter-flow
$$ E = \frac{1-e^{-N(1-r)}}{1-r\,e^{-N(1-r)}} \quad\text{for } r<1, \qquad E = \frac{N}{1+N} \quad\text{for } r=1, $$ {#eq:hxr-effectiveness}
and in co-flow
$$ E = \frac{1-e^{-N(1+r)}}{1+r} . $$ {#eq:hxr-effectiveness-co}
:::

::: proof
Let $D$ be the difference between the two entrance temperatures. The smaller stream moves by $ED$, and the larger one by $rED$.

*Equal streams in counter-flow.* The step is the same everywhere, call it $s$. The cold stream gains $N$ steps, and at its exit one step is missing up to the hot entrance. So $D = Ns + s$, and the share is $E = Ns/(Ns+s)$.

*Unequal streams in counter-flow.* At the end where the smaller stream enters, the other stream has moved by $rED$, and the step is $D-rED$. At the other end it is $D-ED$. In the proof of @thm:hxr-log-mean the logarithm of the ratio of the steps is $UA(\Delta T_1-\Delta T_2)/\dot Q$. Here this is $UA\,(1-r)ED/(C_\text{min}ED) = N(1-r)$. So $(1-rE)/(1-E) = e^{N(1-r)}$. Solve for $E$.

*Co-flow.* The step begins at $D$ and ends at $D-ED-rED$. The same logarithm gives $1-(1+r)E = e^{-N(1+r)}$.
:::

::: figure fig:hxr-effectiveness-curves {fig=t2-07-effectiveness-curves width=1}
The share $E$ against the number of transfer units, for equal streams and for streams of the ratio 1 to 2. In counter-flow the curves climb to 1. In co-flow they stop at $1/(1+r)$. Computed.
:::

For equal streams the formula is short enough for the head. One unit gives a half, three units give three quarters, and nine give nine tenths (@fig:hxr-effectiveness-curves). Now we can finish the question of the first page. The water of 20 °C gets to 40 °C with one unit, to 50 °C with three, to 56 °C with nine, and to 58 °C with 19.

::: example ex:hxr-units (The plates of the dairy)
How large is the exchanger of @ex:hxr-dairy that gives 90 % back, if $U = 5000$ W/(m² K)? And what happens if the cold stream is twice as large, with the same plates?

*The size.* From $E = N/(1+N) = 0.90$ you get $N = 9$. So $A = NC/U = 9\times3900/5000 = 7.0$ m². This is as much as the four sides of a large wardrobe, folded into a pack of plates.

*A larger cold stream.* Now $C_\text{min} = 3.9$ kW/K is the hot milk, and $r = 0.5$. We keep $U$, though in truth it would rise a little. Then $N$ stays 9, and $e^{-4.5} = 0.0111$. So $E = (1-0.0111)/(1-0.0056) = 0.994$. The hot milk cools from 74 to 4.4 °C. The cold milk takes the same heat with twice the amount, so it gets to 38.8 °C only.

*Look back.* The smaller stream goes nearly the whole way, and the larger one cannot. If you want to cool something well, give it a large cold stream. If you want to win back heat at a high temperature, the two streams should be equal.
:::

## The price of the last kelvin {#sec:hxr-last-kelvin}

Turn the short formula round: $N = E/(1-E)$. To get 80 % back takes 4 units, 90 % takes 9, and 95 % takes 19. For 97 % it is 32. In the dairy these are 3.1, 7.0, 14.8 and 25 m² of plates (@fig:hxr-price-of-the-last-kelvin).

::: figure fig:hxr-price-of-the-last-kelvin {fig=t2-07-price-of-the-last-kelvin width=1}
The area of the plates in the dairy against the step that is left. Each time the step is halved, the area doubles, and a little is added in the other direction. Computed for 5000 W/(m² K).
:::

So the last percent costs more than the first eighty. There is a point where a further square metre costs more than the heat that it saves. Its place depends on the price of steel and the price of heat, and one of the problems finds it. In dairies it lies near 94 to 95 % [@tetrapakheat2026]. In a small ventilation unit for a flat it lies lower. A measured one is in @sec:hxr-lab-steps.

::: figure fig:hxr-check-units {fig=t2-07-check-units width=1}
The curve for equal streams in counter-flow and the one for co-flow. Four exchangers are marked with letters.
:::

::: check chk:how-large-must-it-be
1. Look at @fig:hxr-check-units. Which of the exchangers A, B, C and D runs in co-flow? How many units has the exchanger that gives 75 %?
2. The step is 20 K at one end and 5 K at the other. What is the logarithmic mean? By how many percent is the middle of the two too high?
3. An exchanger for equal streams gives 80 % back. Somebody doubles its area. Which share comes back now?
:::
