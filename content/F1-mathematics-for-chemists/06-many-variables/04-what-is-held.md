---
title: What is held
---

Two cylinders stand side by side. In each is one mole of argon at 1 bar and 25 °C. In the first the piston is locked with two pins, and in the second it can move. An electric heater warms both gases by 10 K. The first heater needs 124.7 J for it. The second one needs 207.9 J, as @fig:var-held-volume-pressure says.

::: figure fig:var-held-volume-pressure {fig=f1-06-held-volume-pressure width=0.8}
The same gas and the same ten kelvin, with another heat. The dashed line is the place of the piston before. It has moved by a thirtieth of its height, and the picture shows more.
:::

It is the same gas, and at the end it is equally warm. Has the second heater lost about 83 J? "How much heat does argon need for one kelvin?" is a question like the one about the bottle. It has no answer until you say what is held.

## Two heat capacities {#sec:var-two-capacities}

Take the locked piston first. The gas does no work, so all the heat stays inside and raises the internal energy $U$. The heat for each kelvin is the slope of $U$ with the volume held.

With the free piston the gas also does work. For this case P2 has built the enthalpy $H = U + pV$ (@def:hea-enthalpy). At constant pressure its change is the heat, so the heat for each kelvin is the slope of $H$ with the pressure held.

::: definition def:var-heat-capacities (Two heat capacities) {lean="none: a definition, with nothing to prove"}
The [heat capacity at constant volume]{.idx} and the [heat capacity at constant pressure]{.idx} are
$$ C_V = \left(\frac{\partial U}{\partial T}\right)_V, \qquad C_p = \left(\frac{\partial H}{\partial T}\right)_p. $$ {#eq:var-heat-capacities}
Their unit is the joule per kelvin.
:::

The letter is a part of the name here. How far are the two apart? For an ideal gas we can work it out with the total change.

::: derivation der:var-heat-capacities (The two heat capacities of an ideal gas) {lean="none: the content is step 2, which is physics, and the rest is one slope of the gas law"}
1. The total change of the internal energy, with $T$ and $V$ as the inputs, is
$$ \mathrm{d}U = \left(\frac{\partial U}{\partial T}\right)_V \mathrm{d}T + \left(\frac{\partial U}{\partial V}\right)_T \mathrm{d}V. $$
2. The particles of an ideal gas do not pull on each other. Their energy does not depend on how far apart they are, so the second slope is zero. What is left is $\mathrm{d}U = C_V\,\mathrm{d}T$, on every way.
3. The heat pays for this and for the work, so in a small step it is $C_V\,\mathrm{d}T + p\,\mathrm{d}V$.
4. Now hold the pressure and divide by $\mathrm{d}T$. The quotient $\mathrm{d}V/\mathrm{d}T$ on this way is a slope with $p$ held:
$$ C_p = C_V + p\left(\frac{\partial V}{\partial T}\right)_p. $$
5. From $V = nRT/p$ this slope is $nR/p$. The pressure cancels:
$$ C_p - C_V = nR. $$ {#eq:var-cp-cv}
:::

Whatever the ideal gas is, and whatever its pressure, one mole needs 8.31 J more for each kelvin if it may push a piston. These joules are not lost. They have lifted the piston and pushed back the air above it.

::: example ex:var-heating (Ten kelvin for one mole of argon)
An atom of argon can store energy only by flying faster. Then the kinetic theory of gases, which P3 derives, gives $U = \frac{3}{2}nRT$, and so $C_V = \frac{3}{2}nR$.

*Piston locked.* $\frac{3}{2} \times \qty{8.314}{J/K} \times \qty{10}{K} = \qty{124.7}{J}$.

*Piston free.* The volume grows by $nR\,\Delta T/p = \qty{0.831}{L}$, and at 1 bar this costs \qty{83.1}{J}. Together with the first part it is \qty{207.9}{J}, as in @fig:var-energy-shares.
:::

::: figure fig:var-energy-shares {fig=f1-06-energy-shares width=0.8}
Where the heat goes. The first part is the same in both cylinders, for the gas gets equally warm in both.
:::

Real argon agrees. The tables give 12.48 J/K at constant volume and 20.83 J/K at constant pressure, for one mole at 25 °C and 1 bar [@nistfluid2026]. The difference is 8.35, a little more than @eq:var-cp-cv says. The rest shows that the atoms of argon do pull on each other, but weakly.

With water you can forget the letter more easily. One mole of water has 74.54 J/K at constant volume and 75.33 J/K at constant pressure [@nistfluid2026]. This is a difference of one percent, for water hardly grows. Hardly any of it is work on the air. It goes into the molecules, which pull on each other and are now a little farther apart. In water the second slope of step 1 is not zero. But one percent is little, and that is why nobody in a kitchen asks what was held. With argon it is two thirds of $C_V$.

## From one letter to another {#sec:var-bridge}

Step 4 has more in it than gases. It is a bridge from a slope with one thing held to a slope with another thing held. Take any quantity $f$ that depends on $T$ and $V$, write its total change, and divide by $\mathrm{d}T$ on a way with $p$ held:

$$ \left(\frac{\partial f}{\partial T}\right)_p = \left(\frac{\partial f}{\partial T}\right)_V + \left(\frac{\partial f}{\partial V}\right)_T \left(\frac{\partial V}{\partial T}\right)_p. $$ {#eq:var-bridge}

Read it as a hiker would. If you go one kelvin forward at constant pressure, the volume moves as well. So you do not climb only the slope that lies straight ahead. You also climb sideways, and how far you go sideways is the last slope.

Is it right? Put the pressure itself in for $f$. On the left stands the change of the pressure while the pressure is held, and this must be zero. On the right stand three numbers that we know from @sec:a-surface-and-its-cuts:
$$ \qty{4.157}{mbar/K} + (\qty{-62.36}{mbar/L}) \times \qty{0.06667}{L/K} = 0. $$
@fig:var-slope-directions has these two directions on the surface. One climbs, and the other keeps its height, because what you gain ahead you lose sideways. They start at the same point, and in both the temperature rises.

::: figure fig:var-slope-directions {fig=f1-06-slope-directions width=0.65}
One state and two directions. Red-brown: the volume is held, and the pressure climbs by 4.16 mbar for each kelvin. Violet: the pressure is held, so its slope is 0.
:::

## Which letter is yours? {#sec:var-which-held}

You never choose the letter at a desk. Your vessel chooses it. A thick wall holds the volume. The open air holds the pressure. A large bath holds the temperature, if you go slowly enough. @fig:var-which-held goes through some experiments.

::: figure fig:var-which-held {fig=f1-06-which-held width=1}
Five experiments. Cover the last two columns and find out what each vessel holds.
:::

Most of chemistry is done in open vessels, so most tables hold the pressure. When you take a number from a table for a closed vessel, look at the letter first. For a liquid the error is often small. For a gas, @eq:var-cp-cv says how large it is.

::: check chk:what-is-held
1. A heater gives 100 J to one mole of argon. How much warmer does it get with a locked piston, and with a free one?
2. For nitrogen the tables have $C_p = \qty{29.2}{J/K}$ for one mole at 25 °C and 1 bar [@nistfluid2026]. Find $C_V$. Why is it larger than that of argon?
3. Is $C_p - C_V$ for two moles of gas at 5 bar larger than for two moles at 1 bar?
4. Write the bridge from $\left(\frac{\partial f}{\partial p}\right)_T$ to $\left(\frac{\partial f}{\partial p}\right)_V$, with $f$ depending on $p$ and $T$.
5. A closed steel bottle of argon stands in a hot shed. Which slope tells you what its pressure does? What is held?
:::

So far we have climbed surfaces and compared their slopes. But often you do not want to climb at all. You look for the lowest point, and you cannot see the surface from above.
