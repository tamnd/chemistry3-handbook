---
title: The Vapour Line
---

Put water into a bottle, pump out all the air and close it. The water does not fill the empty space, and the space does not stay empty. Molecules leave the water until as many come back as go out. Then the pressure stands still. At 25 °C it is 0.0317 bar, in a small bottle as in a large one, with a spoon of water as with a litre.

This pressure is the **vapour pressure** $p^*$ of water: the pressure of the vapour that is in balance with its liquid. The star says that the substance is pure. It depends on the temperature and on nothing else, because @eq:ice-equal gives one pressure for each temperature (@fig:ice-vapour-line).

::: figure fig:ice-vapour-line {fig=p3-09-vapour-line-of-water width=1}
The vapour pressure of water from 0 to 150 °C. Above the line you find liquid, below it vapour, and on it both. Where the line reaches the pressure of the air, water boils. Data: [@nistvapour2026].
:::

## What boiling is {#sec:ice-boiling}

Water in an open pan loses molecules at every temperature. That is evaporation, and it happens at the surface. Boiling is a different thing: bubbles grow in the *inside* of the liquid. What does a bubble need to live?

It has only vapour in it, and this vapour pushes from inside with $p^*$. From outside push the air and a little water above it. If $p^*$ is smaller than the pressure outside, the bubble is squeezed flat before it can grow. If $p^*$ is as large, it grows and climbs up.

So **water boils where its vapour pressure is equal to the pressure outside.** There is no 100 in this sentence. At 1 atm the line reaches the pressure of the air at 100 °C. That is a fact about our air as much as about water.

@fig:ice-flask-cold has a scene that looks wrong at first. Cold makes the water boil. The cold water takes away the pressure and not the heat of the liquid, and the pressure outside a bubble is half of the story.

::: figure fig:ice-flask-cold {fig=p3-09-boil-by-cold width=1}
A demonstration for a trained person behind a screen, and not for you: a closed flask can break inward, and one that is heated while it is closed can burst. Water boiled in the open flask until the steam had pushed the air out. The flask was taken from the heat first, and closed after that. Cold water on its top turns the steam there into liquid, the pressure falls, and the water boils again.
:::

## From a slope to a formula {#sec:ice-cc}

The equation of Clapeyron gives the slope of the vapour line at one place. We need the whole line. For that, two things are missing. How does the volume of the steam change along the line, and how does the heat?

::: derivation der:ice-clausius-clapeyron (The equation of Clausius and Clapeyron) {assume="ideal-gas"}
Start from $\mathrm{d}p/\mathrm{d}T = \Delta H/(T\,\Delta V)$, with $\Delta_\mathrm{vap}H$ for the heat that turns one mole of liquid into vapour.

*Step 1. Forget the liquid.* $\Delta V = V_\mathrm{gas} - V_\mathrm{liquid}$. For water at 100 °C this is 30,117 cm³ minus 19 cm³. We leave out the second one, and that is an error of 0.06 percent.

*Step 2. The vapour is nearly an ideal gas.* Then $V_\mathrm{gas} = RT/p$ (@eq:gas-ideal), and
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{\Delta_\mathrm{vap}H}{T} \cdot \frac{p}{RT} = \frac{p\,\Delta_\mathrm{vap}H}{RT^2}. $$

*Step 3. Bring $p$ to the left.* $\mathrm{d}p/p$ is $\mathrm{d}\ln p$, so
$$ \frac{\mathrm{d}\ln p}{\mathrm{d}T} = \frac{\Delta_\mathrm{vap}H}{RT^2}. $$ {#eq:ice-cc-slope}

*Step 4. Take $\Delta_\mathrm{vap}H$ as constant and add up.* The integral of $1/T^2$ from $T_1$ to $T_2$ is $1/T_1 - 1/T_2$. This gives
$$ \boxed{\ln\frac{p_2}{p_1} = -\frac{\Delta_\mathrm{vap}H}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)} $$ {#eq:ice-cc}

*But wait.* We made three assumptions, and none of them is exactly true. The liquid has a volume, steam is not ideal, and the heat gets smaller when it is hotter. @sec:ice-not-straight looks at what they cost.

*Three checks.* The units: J/mol divided by J/(mol K) and by K is a pure number. The direction: if $T_2 > T_1$, the bracket is negative and $\ln(p_2/p_1)$ is positive, so the pressure grows with the temperature. A number: from 100 to 120 °C the formula gives a factor of 1.95, and the table has 1.96.
:::

::: lean der:ice-clausius-clapeyron
**A computer checked this.** Lean checked step 4: from the slope of the line to @eq:ice-cc, for any two temperatures above zero. The three assumptions went in with that slope. They are a liquid without volume, an ideal gas and a constant heat. What each of them costs, no proof can say.
:::

A plot of $\ln p$ against $1/T$ is a straight line, and its slope is $-\Delta_\mathrm{vap}H/R$. In F1 you used this line on trust (@eq:lgs-vapour). Now you know where it comes from. @fig:ice-one-over-t has three liquids. A steep line belongs to a liquid whose molecules hold each other well.

::: figure fig:ice-one-over-t {fig=p3-09-straight-in-one-over-t width=1}
The logarithm of the vapour pressure against $1/T$, for water, ethanol and ammonia. Warm is on the left. All three are nearly straight. Where a line crosses the dashed one, the liquid boils at 1 atm. Data: [@nistvapour2026; @nistphase2026].
:::

The equation carries two names. Clapeyron had the slope in 1834, but with an unknown function of the temperature in it. Clausius found in 1850 that this function is the absolute temperature. He also put in the gas law and a constant heat, and he warned in the same place that the result cannot be strictly correct [@clausius1867, pages 48 to 52].

## Everest and the pressure cooker {#sec:ice-boil-anywhere}

::: example ex:ice-everest (Boiling on the top of Everest)
*Inside the border:* water and its vapour in a bubble. *Across it:* heat from the stove, and the push of the thin air.

The barometer on the summit showed 253 torr [@west1999]. That is 0.337 bar, or 0.333 atm. We know one point of the line, 1.013 bar at 373.12 K, and the heat, 40.65 kJ/mol.

- *Solve @eq:ice-cc for the temperature.*
$$ \frac{1}{T_2} = \frac{1}{T_1} - \frac{R}{\Delta_\mathrm{vap}H}\ln\frac{p_2}{p_1} $$
- *Put in the numbers.* $\ln(0.337/1.013) = -1.10$. So
$$ \frac{1}{T_2} = \frac{1}{\qty{373.12}{K}} + \frac{\qty{8.314}{J/(mol K)} \times \qty{1.10}{}}{\qty{40650}{J/mol}} = \qty{2.905e-3}{1/K}. $$
- *The answer.* $T_2 = 344.2$ K, or 71.1 °C.

The table of water reaches 0.337 bar at 71.8 °C [@nistvapour2026]. So the water on Everest boils at 72 °C, and our half page says 71. It is wrong by 0.7 K, since the heat is not constant between 72 and 100 °C.
:::

Why do the potatoes stay hard? They cook by a chemical change, and in Chapter 6 of P2 you saw that such a change slows down when it gets colder. At 72 °C it is slow, and a stove cannot make the water hotter while it boils. @fig:ice-height goes from the sea to the summit.

::: figure fig:ice-height {fig=p3-09-boil-at-height width=1 interactive=p3-boil-at-height}
The pressure of the air and the boiling point of water against the height. The pressure is a formula for high mountains [@west1999], the boiling point follows from the table. In the moving figure you choose a height and look into the pot.
:::

::: example ex:ice-pressure-pot (Inside a pressure cooker)
*Inside the border:* the water and the steam in the closed pot. *Across it:* heat from the stove.

A pressure cooker lets steam out when the pressure inside is 2.0 bar. How hot is the water?

The start is again 1.013 bar at 373.12 K. $\ln(2.0/1.013) = 0.680$, so
$$ \frac{1}{T_2} = \frac{1}{\qty{373.12}{}} - \frac{\qty{8.314}{} \times \qty{0.680}{}}{\qty{40650}{}} = \qty{2.541e-3}{1/K}, $$
and $T_2 = 393.5$ K, or 120.4 °C. The table has 120.2 °C. @fig:ice-pot has this pot.
:::

::: figure fig:ice-pot {fig=p3-09-pressure-pot width=0.9}
A pressure cooker, cut open. The valve holds the steam back until 2.0 bar. Then the pressure stays, and so does the temperature, 120 °C.
:::

Twenty kelvins more, and food is ready in a fraction of the time. The pot in the drawing is a vessel under pressure with a tested valve. A lid that is tied to a normal pot is not such a vessel, and it can fly off.

::: example ex:ice-syringe (Lukewarm water in a syringe)
*Inside the border:* 5 mL of water in a syringe with a closed tip. *Across it:* the pull on the piston.

The water has 50 °C. At which pressure does it boil, and how hard must you pull?

- *The pressure.* The table has 0.124 bar at 50 °C. From 25 °C with 44.0 kJ/mol @eq:ice-cc gives 0.125 bar.
- *The pull.* Outside the air pushes on the piston with 1.00 bar and inside the vapour with 0.12 bar. The difference, 0.88 bar, is yours to hold.
- *The force.* A piston with a radius of 1.0 cm has 3.14 cm². So $F = 0.88 \times 10^5 \times 3.14 \times 10^{-4} = 28$ N, the weight of 2.8 kg.

You can hold that with one arm. @sec:ice-lab-question is the lab.
:::

## Dew, laundry and the rest of the air {#sec:ice-dew}

In a room the vapour is not under its own pressure. Air is there too, and it adds 1 bar on the water. Does that change $p^*$? Only by a hair: @exr:ice-hundred-bar shows that 100 bar of gas raise it by 8 percent, so 1 bar raises it by less than a tenth of a percent. So the part of the pressure that comes from water, $p_\mathrm{w}$, can be compared with the same line as before.

The *relative humidity* is $p_\mathrm{w}/p^*$ (@def:vap-relative-humidity). If it is less than 1, water evaporates and the laundry dries, at 20 °C as well as at 100. If it is 1, there is balance. When the air gets colder, $p_\mathrm{w}$ stays and $p^*$ falls. The temperature at which they meet is the *dew point* (@fig:ice-dew; Volume T1 works with it in @def:vap-dew-point). Below it water falls out, as dew, as fog, or on a cold bottle.

::: figure fig:ice-dew {fig=p3-09-drying-air width=1}
The dew point as a walk to the left. Air of 25 °C with 60 percent humidity has 0.0190 bar of water. It keeps this value while it cools, until it meets the line at 16.7 °C.
:::

## How straight is it? {#sec:ice-not-straight}

The heat of vaporization falls when it gets hotter: 45.05 kJ/mol at 0 °C, 40.65 at 100 °C, 34.8 at 202 °C and only 6.3 at 372 °C. At the critical point, 374 °C and 221 bar, it is zero. There liquid and vapour have become the same, and Chapter 8 showed how. So a constant heat looks like a bad idea. Why does the line in @fig:ice-one-over-t not bend much more?

Go back to step 1 and leave nothing out. With the true volumes the slope of $\ln p$ against $1/T$ is
$$ \frac{\mathrm{d}\ln p}{\mathrm{d}(1/T)} = -\frac{\Delta_\mathrm{vap}H}{R\,Z}, \qquad Z = \frac{p\,(V_\mathrm{gas} - V_\mathrm{liquid})}{RT}. $$ {#eq:ice-true-slope}
The number $Z$ is 1 for our simple picture. In truth it falls too, for a dense vapour takes less room than an ideal gas. At 202 °C it is 0.90, and at 372 °C it is 0.15 (@fig:ice-not-quite).

::: figure fig:ice-not-quite {fig=p3-09-not-quite-straight width=1}
The heat of vaporization and the number $Z$ both fall to zero at the critical point. Their quotient, which gives the slope, stays between 38 and 45 kJ/mol. Computed from [@nistvapour2026].
:::

The heat falls and $Z$ falls, and the line needs only the quotient. It goes from 45.1 down to 38.4 and back up to 41.5 kJ/mol. Two errors, and they nearly undo each other. So the straight line is much better than the reasons that we gave for it. Keep this in mind when a formula fits: a good fit does not say that each step was right.

::: check chk:ice-boiling
@fig:ice-check-boiling has the vapour lines of three liquids A, B and C.

1. Which of them boils at the lowest temperature at 1 bar?
2. At which pressure does B boil at 60 °C?
3. All three are in closed bottles at 40 °C, with some liquid left. In which bottle is the pressure highest?
4. You double the amount of liquid A in its bottle, and some space is left above it. What happens to the pressure?
:::

::: figure fig:ice-check-boiling {fig=p3-09-check-boiling width=0.85}
For @chk:ice-boiling. Three liquids, invented.
:::

We have two lines now, one for melting and one for boiling. Both are borders between two countries. What does the whole map look like, and what is the law for its corners?
