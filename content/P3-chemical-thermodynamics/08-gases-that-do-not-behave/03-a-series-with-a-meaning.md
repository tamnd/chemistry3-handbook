---
title: A Series with a Meaning
---

Forget the liquid for a while. Most gases that you meet are far from it: air in a tyre, natural gas in a pipe, nitrogen in a bottle. They are nearly ideal, and you would like to know how nearly.

## Five gases on one page {#sec:fug-five-gases}

@fig:fug-five-gases has $pV_\mathrm{m}/(RT)$ of five gases at 25 °C. An ideal gas would stay at 1 for ever.

::: figure fig:fug-five-gases {fig=p3-08-z-of-five-gases width=1}
The room of a gas compared with the ideal one, at 25 °C. On the left up to 100 bar, on the right up to 1000 bar. Carbon dioxide becomes liquid at 64 bar, where its line drops [@nistgas2026].
:::

On the right side of the picture all of them climb. Pressed hard enough, each gas needs more room than the law gives it, because molecules have a size. On the left each gas has its own temper. Helium and hydrogen climb from the first bar on. Methane sinks to 0.82 near 160 bar before it turns. Nitrogen can hardly decide.

But look at the beginning of the lines. They all leave from 1, and they leave *straight*. One number for each gas is enough there: the slope.

## The first slope {#sec:fug-first-slope}

::: definition def:fug-virial (Virial coefficients) {concept=virial-coefficient lean="none: the name of the numbers of a series; the model is physics"}
For a gas at a given temperature one can write
$$ \frac{pV_\mathrm{m}}{RT} = 1 + \frac{B}{V_\mathrm{m}} + \frac{C}{V_\mathrm{m}^2} + \dots $$ {#eq:fug-virial}
The numbers $B$, $C$ and so on are the second, third and further **virial coefficients**. They depend on the gas and on the temperature, and not on the pressure. $B$ has the unit of a molar volume.
:::

At low pressure the terms after $B$ are too small to see. There $1/V_\mathrm{m}$ is nearly $p/(RT)$, so
$$ \frac{pV_\mathrm{m}}{RT} \approx 1 + \frac{Bp}{RT}, \qquad V_\mathrm{m} \approx \frac{RT}{p} + B. $$ {#eq:fug-virial-p}
The second form is the one to keep. *A real gas at low pressure takes the ideal room plus $B$.* If $B$ is negative, the gas is a little smaller than the law says. And $B$ is not a fit to a guess, as $a$ and $b$ are. It is a slope that you can measure. @fig:fug-first-slope shows how.

::: figure fig:fug-first-slope {fig=p3-08-first-slope-is-b width=1}
The first 40 bar at 25 °C. The straight lines have the slope $B/(RT)$ at zero pressure. The points are measured values, smoothed. Carbon dioxide leaves its line first [@nistgas2026].
:::

At 25 °C $B$ is −123 cm³/mol for carbon dioxide, −4.7 for nitrogen, +11.8 for helium and +14.5 for hydrogen, and for ammonia it is −259 cm³/mol. Compare this with the 24,800 cm³ that one mole has at 1 bar. For nitrogen the law is wrong by one part in five thousand, and for ammonia by one part in a hundred.

What does van der Waals say about $B$?

::: derivation der:fug-b-of-waals (B from the size and the pull) {lean="none: the geometric series applied to a model equation; the model is physics"}
Multiply @eq:gas-van-der-waals by $V_\mathrm{m}/(RT)$:
$$ \frac{pV_\mathrm{m}}{RT} = \frac{V_\mathrm{m}}{V_\mathrm{m}-b} - \frac{a}{RTV_\mathrm{m}} = \frac{1}{1 - b/V_\mathrm{m}} - \frac{a}{RTV_\mathrm{m}}. $$
At low pressure $b/V_\mathrm{m}$ is small. For a small $x$ you have $1/(1-x) = 1 + x + x^2 + \dots$, because $(1-x)(1+x+x^2+\dots) = 1$. So
$$ \frac{pV_\mathrm{m}}{RT} = 1 + \left(b - \frac{a}{RT}\right)\frac{1}{V_\mathrm{m}} + \frac{b^2}{V_\mathrm{m}^2} + \dots $$
Compare with @eq:fug-virial, term by term:
$$ B = b - \frac{a}{RT}. $$ {#eq:fug-b-waals}

*What it says.* The size makes $B$ positive and the pull makes it negative. Heat makes the pull count less, because $T$ stands under $a$. So $B$ must grow with the temperature and change its sign once.

*A check.* For nitrogen at 300 K, $a = 1.368$ L² bar/mol² and $b = 38.6$ cm³/mol give $38.6 - 54.8 = -16$ cm³/mol. The measured value is −4.4. The sign is right, and the size is not.
:::

## What B knows about two molecules {#sec:fug-pair}

$B$ stands with $1/V_\mathrm{m}$. That is a hint. The chance that a molecule has *one* neighbour close by grows with the density. The chance for two neighbours grows with its square, and that belongs to $C$. So $B$ is what pairs do, and only pairs.

If you know the energy $E(r)$ of two molecules at the distance $r$, you can compute it:
$$ B = 2\pi N_\mathrm{A}\int_0^\infty \left(1 - \mathrm{e}^{-E(r)/(k_\mathrm{B}T)}\right) r^2\,\mathrm{d}r. $$ {#eq:fug-b-pair}
We take this from volume P6, where it is derived. But you can read it. Where two molecules push each other away, $E$ is large, the bracket is 1, and this piece of space adds to $B$. It is room that nobody can use. Where they pull each other, $E$ is negative, the bracket is below 0, and this piece takes something off. The colder it is, the more it takes. @fig:fug-pair has both sides of the story.

::: figure fig:fug-pair {fig=p3-08-pair-and-virial width=1 interactive=pair-and-virial}
On the left the energy of two nitrogen molecules, with the form of Lennard-Jones and two numbers that we fitted ($\varepsilon/k_\mathrm{B} = 97$ K, $\sigma = 0.372$ nm). On the right $B$: the curve from this energy with @eq:fug-b-pair, and measured values [@nistgas2026].
:::

Two numbers for the pair, and the line on the right goes through the points from 120 K to 1000 K, within 2 cm³/mol. You weigh and press a gas in steel, and you learn the depth of the valley between two molecules that nobody has ever seen meeting. Not bad for a slope.

## Hot and cold {#sec:fug-boyle}

@fig:fug-pull-push tells the same with balls. In the cold a pair that meets stays together for a moment, so there are fewer free hits on the wall. In the heat the molecules fly past each other, and only their size is left.

::: figure fig:fug-pull-push {fig=p3-08-pull-or-push width=1}
The same gas, cold and hot. Cold: some molecules stay in pairs for a while, the pull wins, and $B$ is negative. Hot: they bounce off, the size wins, and $B$ is positive. Not to scale: a gas at 1 bar is far thinner.
:::

Between the two there is a temperature at which the pull and the size cancel. There $B = 0$, and the gas looks ideal up to a good pressure. It is called the *Boyle temperature*.

::: example ex:fug-boyle (Where nitrogen looks ideal)
Set $B = 0$ in @eq:fug-b-waals. Then $b = a/(RT)$, so $T_\mathrm{B} = a/(Rb)$. With $a = \qty{1.368}{L^2 bar/mol^2}$ and $b = \qty{0.03862}{L/mol}$ for nitrogen
$$ \frac{a}{\const[4]{R} \times b} = \qty{426}{K}. $$
Measured is 325 K [@nistgas2026]. The equation makes the pull too strong, as you saw at 300 K.
:::

@fig:fug-boyle-table compares four gases.

::: figure fig:fug-boyle-table {fig=p3-08-boyle-temperatures width=0.95}
The temperature at which a gas looks ideal at low pressure, by van der Waals and measured. Room temperature is far above it for helium and far below it for carbon dioxide.
:::

Now @fig:fug-five-gases makes sense. At 25 °C helium and hydrogen are far above their Boyle temperature, so their lines climb from the start. Nitrogen is a little below it. Carbon dioxide is hundreds of degrees below. So "helium behaves better than carbon dioxide" is not a matter of character. It is hotter, in its own units.

## Through a narrow door {#sec:fug-throttle}

Here is something you can hear and feel. Let a gas flow from high pressure through a narrow valve, with nothing around that gives or takes heat. Most gases come out colder, and plants that make liquid air use this. Why colder? The gas does not lift a piston, and an ideal gas would come out as warm as before.

::: derivation der:fug-throttle (The throttle) {lean="none: an account of energy and a Maxwell relation; the model is physics"}
*Where is the border?* Around one mole of gas, on its way from before the valve to behind it.

*The account.* The gas behind it pushes this mole in and does the work $p_1V_1$ on it. The mole pushes the gas in front away and does the work $p_2V_2$. No heat crosses. So $U_2 - U_1 = p_1V_1 - p_2V_2$, and $U_2 + p_2V_2 = U_1 + p_1V_1$. *The enthalpy stays the same.*

*From $H$ to $T$.* $H$ depends on temperature and pressure:
$$ \mathrm{d}H = C_p\,\mathrm{d}T + \left(\frac{\partial H}{\partial p}\right)_T\mathrm{d}p = 0, \qquad\text{so}\qquad \left(\frac{\partial T}{\partial p}\right)_H = -\frac{1}{C_p}\left(\frac{\partial H}{\partial p}\right)_T. $$

*The slope of $H$.* From $\mathrm{d}H = T\,\mathrm{d}S + V_\mathrm{m}\,\mathrm{d}p$ at constant $T$, with $(\partial S/\partial p)_T = -(\partial V_\mathrm{m}/\partial T)_p$ from Chapter 6:
$$ \left(\frac{\partial H}{\partial p}\right)_T = V_\mathrm{m} - T\left(\frac{\partial V_\mathrm{m}}{\partial T}\right)_p. $$

*Put in the real gas.* At low pressure $V_\mathrm{m} = RT/p + B$, and its slope against $T$ is $R/p + \mathrm{d}B/\mathrm{d}T$. The ideal part $RT/p$ drops out:
$$ \left(\frac{\partial T}{\partial p}\right)_H = \frac{1}{C_p}\left(T\,\frac{\mathrm{d}B}{\mathrm{d}T} - B\right). $$ {#eq:fug-throttle}

*A check.* An ideal gas has $B = 0$ at all temperatures, and nothing happens. Nitrogen at 298 K has $B = -4.74$ cm³/mol, a slope of 0.196 cm³/(mol K) and $C_p = 29.17$ J/(mol K). The bracket is $58.4 + 4.7 = 63.1$ cm³/mol, and this is 6.31 J for each mole and each bar. Divided by $C_p$ it is 0.216 K/bar. The table has 0.215 [@nistgas2026].
:::

In words: when a cold gas gets thinner, the molecules must climb out of each other's pull. Nobody outside pays for this, so they pay with their speed. From 50 bar down to 1 bar nitrogen of room temperature loses about 10 K in this way.

@fig:fug-throttle has the size of the effect at all temperatures. For helium and hydrogen at 25 °C it has the other sign. They come out *warmer*, by 0.06 and 0.03 K for each bar.

::: figure fig:fug-throttle {fig=p3-08-cooling-by-a-throttle width=1}
By how much a gas cools behind a valve for each bar that it loses, near 1 bar. Below the zero line it gets warmer. The marked temperatures are those where the sign changes [@nistgas2026].
:::

If you want to make liquid hydrogen with a valve, you must first cool it below 200 K by other means. For helium you must go below 45 K.

::: check chk:fug-b
1. @fig:fug-check-sign has two gases at the same temperature and the same density. Which of them has a negative $B$?
2. At 100 °C the $B$ of a gas is zero. What sign has it at 50 °C?
3. $B$ of a gas is −50 cm³/mol. By how much is one mole at 1 bar smaller than an ideal gas? And at 2 bar?
4. The line of a gas goes up from the first bar on. Will this gas get colder or warmer behind a valve? What can you say for sure, and what only as a good guess?
:::

::: figure fig:fug-check-sign {fig=p3-08-check-sign-of-b width=0.9}
For @chk:fug-b. Two gases at the same temperature, caught at one moment.
:::

You can now say how much room a gas takes. But the last chapter did not ask for room. It asked for $\mu$, and there the pressure stands under a logarithm.
