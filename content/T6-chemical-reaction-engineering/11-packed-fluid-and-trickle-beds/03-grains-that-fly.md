---
title: Grains that fly
---

A gas goes upwards through a bed of fine grains. You turn up the flow, slowly. For a while nothing moves. What happens when the push of the gas gets as large as the weight of the bed?

## The point where it lifts {#sec:bds-it-lifts}

You know it from Volume T2: the bed gets a little higher, the grains let go of each other, and from then on the bed behaves like a liquid. You can pour it. A duck of plastic would float on it, and a ball of steel would sink (@sec:pum-like-a-liquid). It is a *fluidized bed* (@def:pum-fluidized-bed). The loss of pressure stays as it is, because it can carry the weight and no more:
$$ \frac{\Delta p}{L} = (1-\varepsilon)(\rho_\mathrm{p} - \rho)\,g . $$ {#eq:bds-weight}

::: figure fig:bds-lift {fig=t6-11-lift width=1}
Three beds and one gas. Each line climbs until the loss of pressure is as large as the weight, and then stays there. Fine grains fly in a breath of gas.
:::

::: example ex:bds-when-it-lifts (How little gas is enough?)
*The question.* Grains of 1,500 kg/m³ lie loosely in air, with $\varepsilon = 0.42$. At which speed do they lift when they are 0.1 mm wide? And with 1 mm?

*The weight.* $0.58\times1499\times9.81 = \qty{8.5}{kPa}$ for each metre of bed.

*Fine grains.* With 0.1 mm only the first term of Ergun counts. It is $150\times0.58^2/0.42^3\times1.8\times10^{-5}/(10^{-4})^2 = 1.23\times10^{6}$ Pa for each metre and each m/s. So $u = 8500/(1.23\times10^{6}) = \qty{6.9}{mm/s}$.

*Coarse grains.* With 1 mm both terms count. The quadratic equation gives 0.44 m/s, a breeze.

*Look back.* A hundred times the speed would have been the answer from the first term by itself, because the square of the width is a hundred times larger. The second term cuts it down to 64. One published fit of measured beds lifts the two grains later, by a third to a half [@pappagallo2025]. So trust the power of ten, and not the digits.
:::

The grains of a flying bed are as fine as this for a good reason. They need little gas to fly. And with 0.1 mm the modulus of our grain is 0.53, so 87 percent of it works. Even the pressure is no trouble, because it cannot get higher than the weight. The 1 mm grains of our first example lose 12.5 kPa in each metre where they lie. The finest dust that flies loses 8.5. *Letting go ends the dilemma of size.*

## One temperature {#sec:bds-one-temperature}

The second gift is heat. In a bed at rest a hot grain can only pass its heat to its neighbours and to the gas. In a flying bed the hot grain itself travels. Soon it is somewhere else, among cooler ones. Billions of travelling grains even out the temperature as no stirrer could.

How much is it worth? A group computed the same catalyst in both kinds of bed, with the wall at 300 °C. It makes methane from carbon monoxide and hydrogen, and it slowly dies by coke [@pappagallo2025]. In the bed at rest the hottest place came close to 600 °C. In the flying bed the temperature was the same everywhere.

::: figure fig:bds-even-temperature {fig=t6-11-even-temperature width=1}
The same catalyst at rest and flying, as a published model has it. The bed at rest has a place that is far too hot, and it dies five times sooner.
:::

The heat makes the coke, and the coke covers the metal. So the grains at rest had lost most of their work after 45 to 50 hours, and the flying ones after about 250 (@fig:bds-even-temperature). There was a second reason. A flying grain visits places with much hydrogen again and again, and there a part of the coke comes off.

This is a computation, not a measurement. It tells what the balances and the rates of the authors lead to.

## Bubbles {#sec:bds-bubbles}

So why does not everybody fly? Look at the bed from the side.

::: figure fig:bds-bubbles-in-sand {fig=t6-11-bubbles-in-sand width=1}
A flying bed with bubbles. Most of the gas goes through the grains, and A becomes B there. The gas in the bubbles meets no grain. The shares are invented.
:::

The bed needs only a little gas to float. All gas above that gathers in bubbles, like the steam in thick soup. They grow, they rise, and they burst at the top. There are no grains in them. *What travels in a bubble has not been in the reactor at all.*

Let a share $\beta$ of the gas go up in bubbles and exchange nothing. The rest goes through the grains and reaches the conversion $X_\mathrm{e}$. Then what is left at the top is
$$ 1 - X = \beta + (1-\beta)(1-X_\mathrm{e}) . $$ {#eq:bds-bubbles}
In @fig:bds-bubbles-in-sand we have $\beta = 0.30$ and $X_\mathrm{e} = 0.95$. So $1-X = 0.30 + 0.70\times0.05 = 0.335$. A third of A comes out as it went in, and nine tenths of this third was never near a grain. You may add catalyst as you like: beyond 70 percent this bed will not go.

In truth a bubble does pass some of its gas on to the grains around it. A good model has two streams with an exchange between them, and the published one does this, too. The rule stays: *a flying bed is a stirred tank for the grains and for the heat, but not for the gas.*

## A circle through a fire {#sec:bds-circle}

And now to the plant whose grains see a fire every four minutes. In a refinery the long molecules of heavy oil are broken into short ones, for petrol. This is called *cracking*, and it leaves coke on the grains. How long can a grain work before it is black? *Seconds* [@argyle2015].

::: figure fig:bds-seconds-and-years {fig=t6-11-seconds-and-years width=1}
How long catalysts live. The axis goes from a second to thirty years, and in the middle there is nearly nothing.
:::

No one can open a vessel every few seconds to change the filling. But grains that fly can go out through a pipe, and others can come in. So the plant has two vessels (@fig:bds-two-vessels-one-circle).

::: figure fig:bds-two-vessels-one-circle {fig=t6-11-two-vessels-one-circle width=1}
A circle for grains, not to scale. On the left they work and get dark. On the right the coke burns off, and its heat goes back with the grains.
:::

In the first one, a tall pipe, vapour of oil blows the grains upwards. The cracking is done in the 2 to 4 seconds of the flight. At the top the grains fall out of the vapour. They slide into the second vessel, and there air burns the coke at about 715 °C. Clean and hot they run back to the foot of the pipe.

The best part is the heat. Cracking swallows heat. The coke gives it when it burns, and the grains carry it over. *The waste of one vessel heats the other.*

How fast is the circle? A plant of a common size holds about 150 tonnes of grains, and some 55,900 tonnes of them pass through the pipe in a day [@wikipediafcc2026]. So each grain makes $55\,900/150 = 373$ rounds in a day, one in 3.9 minutes. The first large plant of this kind ran in Baton Rouge from 1942 on, for 21 years (@sec:pum-baton-rouge).

## The bill {#sec:bds-the-bill}

What do you pay for flying? Grains that hit each other and the walls are rubbed into dust. The dust leaves with the gas, and somebody has to catch it and to buy new grains. The walls wear thin at the bends. The vessel must be larger, for the bed grows when it floats. If the blower stops, the bed falls together, and with it goes the even temperature [@wikipediafluidizedreactor2026].

And the curve of the residence time gets worse. A grain may leave the bed after a second or after an hour, like water from a stirred tank.

::: figure fig:bds-check-lose-by-flying {fig=t6-11-check-lose-by-flying width=1}
Six cards about flying beds, for the check questions.
:::

::: check chk:bds-grains-that-fly
1. Sort the cards of @fig:bds-check-lose-by-flying into gains and losses.
2. The bed of the figure with bubbles gets twice as high. $X_\mathrm{e}$ rises from 0.95 to 0.9975. How much of A is left?
3. A flying bed loses 8.5 kPa for each metre. You double the flow of the gas. What does the bed lose?
4. Why would a cracker with grains at rest need a dozen vessels and a clock?
:::
