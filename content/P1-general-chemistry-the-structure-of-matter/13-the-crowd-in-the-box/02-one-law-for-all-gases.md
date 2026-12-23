---
title: One law for all gases
---

An adult blows up a balloon, ties it and puts it into the freezer. An hour later it is smaller and a little soft. On the table it fills out again. The knot was closed all the time, so no air came or went.

By how much did it shrink? Say a number before you read on. The freezer has −18 °C and the kitchen 22 °C. A half, a third, a tenth?

## Four gases, one number

Warm things grow. A steel rail grows a little, and the alcohol in a thermometer grows more. Each material has its own number, and you must look it up. What about gases?

In 1802 Joseph Louis Gay-Lussac shut dry gases into a glass flask, at the pressure of the room. He took them from melting ice to boiling water and measured how far they stretched. You would expect a list, one number for each gas.

::: experiment xp:gas-stretch (From ice to boiling water)
Gay-Lussac started with 100 parts of gas in melting ice. In boiling water he found, as the mean of several runs, 137.50 parts of air, 137.52 of hydrogen, 137.48 of oxygen and 137.49 of nitrogen [@randall1902, pp. 43 to 44]. Carbon dioxide kept step with air in a second apparatus. Forty years later Henri Victor Regnault measured again with more care. He found 136.71 for air, 136.61 for hydrogen and 137.10 for carbon dioxide [@randall1902, p. 147].
:::

The list has one number. Four gases that have nothing to do with each other stretch alike. All of Gay-Lussac's values were too high by the same small amount, so there was a fault in his way of measuring. But the surprise stayed. In Regnault's numbers the gases differ, and only a little. Keep that little difference in mind. It is the subject of the last section.

Now walk the line backward. Take 100 mL of air at 0 °C. In 100 degrees it grows by 36.71 mL, so each degree adds 0.3671 mL. If you cool it, each degree takes 0.3671 mL away. After how many degrees is nothing left?

$$ \frac{100}{\qty{0.3671}{}} = \qty{272.4}{}. $$

At 272.4 degrees below zero the line reaches the volume zero. Start with half as much air, or with more, and you arrive at the same place, as @fig:gas-to-absolute-zero shows. With Regnault's number for hydrogen it is 273.1 degrees.

::: figure fig:gas-to-absolute-zero {fig=p1-13-to-absolute-zero width=1}
Three amounts of air at the pressure of the room. The points use the stretch that Regnault measured for air [@randall1902, p. 147]. The dashed lines are only drawn on. No gas follows them to the end.
:::

Does the air vanish there? No. Long before, at about −196 °C, nitrogen turns into a liquid [@webbook2026], and then the line does not hold any more. Molecules have a size, and they do not go away. The line says something else: there is a floor, and all gases point at the same one. A scale that starts at the floor should make their law simple.

::: definition def:gas-temperature (Thermodynamic temperature) {lean="none: a definition, with nothing to prove"}
The **thermodynamic temperature** $T$ counts from absolute zero, which is −273.15 °C. Its unit is the kelvin, and one kelvin is as large a step as one degree Celsius. So you add 273.15 to the number on the Celsius scale. Melting ice has \qty{273.15}{K}, and a room at 25 °C has \qty{298.15}{K}.
:::

On this scale each line of the figure goes through zero. At a fixed pressure the volume of a gas is proportional to $T$. Twice the kelvins, twice the room.

::: pitfall pit:gas-celsius (Twice as warm?)
Is 20 °C twice as warm as 10 °C? The number is twice as large, but only because Celsius set his zero at melting ice. A gas that goes from 10 °C to 20 °C goes from 283 K to 293 K. It grows by 3.5 percent, and not by 100. In each law of this chapter $T$ is in kelvin.
:::

Now you can settle the balloon.

::: example ex:gas-balloon (The balloon in the freezer)
The skin of a soft balloon presses little, so the air in it keeps nearly the pressure of the room. The volume then goes with $T$. With $T_1 = \qty{295.15}{K}$ and $T_2 = \qty{255.15}{K}$ the ratio of the volumes is
$$ \frac{V_2}{V_1} = \frac{T_2}{T_1} = \qty{0.864}{}. $$
The balloon loses 14 percent of its volume. Its width goes with the cube root of the volume, and $\sqrt[3]{0.864} = 0.952$. A balloon of 25 cm shrinks to 23.8 cm.
:::

Were you far off? @fig:gas-balloon-in-the-cold has the two sizes side by side. The difference is about the width of a finger. If you try it, do it with an adult, and read the safety box of @lab:sha-balloons first. A piece of a balloon can choke a child, and some people are allergic to latex. Those balloons are no larger than 15 cm across, so yours loses only 7 mm. Put a tape around it, because the eye misses the change. You may find a bit more, since the damp of your breath turns to water and ice in the cold.

::: figure fig:gas-balloon-in-the-cold {fig=p1-13-balloon-in-the-cold width=0.8}
The same balloon at the table and fresh from the freezer, to one scale. Calculated for dry air.
:::

## The law does not ask who is in the box

One measurement is still open. How does the volume depend on how much gas there is? The first part is no surprise. Two equal balloons hold twice the air of one. So at a fixed pressure and temperature $V$ is proportional to the amount $n$.

The second part is a surprise. Take one mole of each gas at 25 °C and 1 bar, and compare the volumes [@webbook2026]:

| Gas | Mass of one mole | Volume of one mole |
| --- | --- | --- |
| hydrogen, $\ce{H2}$ | 2.016 g | 24.80 L |
| helium, $\ce{He}$ | 4.003 g | 24.80 L |
| nitrogen, $\ce{N2}$ | 28.01 g | 24.79 L |
| oxygen, $\ce{O2}$ | 32.00 g | 24.77 L |
| carbon dioxide, $\ce{CO2}$ | 44.01 g | 24.67 L |

From the first row to the last the mass grows 22 times. The volume changes by half a percent. So if you know the pressure, the temperature and the volume of a gas, you know how many molecules it has, and you need not know which ones. @fig:gas-same-box-other-gas shows this for one litre.

::: figure fig:gas-same-box-other-gas {fig=p1-13-same-box-other-gas width=1}
One litre of each gas at 25 °C and 1 bar. The boxes have the same number of molecules to about half a percent, and each presses on its walls with 1 bar. Only the masses differ. Counted from the volume of one mole [@webbook2026].
:::

Does this sit well with you? A molecule of carbon dioxide has 11 times the mass of a helium atom. You would think that it hits the wall harder. Something must make up for it. We leave this open on purpose, for the next two sections.

::: derivation der:gas-one-law (Three measurements become one law) {lean="none: three proportions joined, with no step to prove"}
Start with an amount $n_0$ of a gas, at the pressure $p_0$ and the temperature $T_0$. It has the volume $V_0$. Go in three steps to any other state.

1. Press at the fixed temperature $T_0$, until the pressure is $p$. By Boyle's law the volume is now $V_0\,\frac{p_0}{p}$.
2. Warm at the fixed pressure $p$, from $T_0$ to $T$. The volume grows by the factor $\frac{T}{T_0}$.
3. Change the amount from $n_0$ to $n$ at the fixed $p$ and $T$. The volume grows by the factor $\frac{n}{n_0}$.

Together this is
$$ V = V_0 \cdot \frac{p_0}{p} \cdot \frac{T}{T_0} \cdot \frac{n}{n_0}, \qquad\text{so}\qquad pV = n\,\frac{p_0V_0}{n_0T_0}\,T. $$ {#eq:gas-one-law}
The fraction $\frac{p_0V_0}{n_0T_0}$ holds only numbers of the start. One mole of each gas has the same volume at the same $p_0$ and $T_0$, so all gases share one fraction. It gets a letter of its own, $R$.
:::

Put the row of nitrogen into the fraction, with $n_0 = \qty{1}{mol}$. One bar is 100 kPa, and $100 \times 24.79 / 298.15$ is about 8.3. The unit is the joule, for each mole and each kelvin. Why joules? One pascal is a newton on a square metre. Times a cubic metre, that is a newton metre, a joule. A kilopascal times a litre is a joule as well, which is handy.

::: law law:gas-ideal (The ideal gas law) {evidence=xp:gas-stretch lean="none: an empirical law"}
For an amount $n$ of a gas at the thermodynamic temperature $T$,
$$ pV = nRT, $$ {#eq:gas-ideal}
with the gas constant $R = \const[4]{R}$. The same law for $N$ molecules is
$$ pV = N k_\mathrm{B} T, $$ {#eq:gas-ideal-count}
with the Boltzmann constant $k_\mathrm{B} = R/N_\mathrm{A} = \const[4]{k_B}$.
:::

A gas that would follow this law at each pressure and each temperature is an **ideal gas**. No gas does. But at room conditions the air is off by less than one part in a thousand, and carbon dioxide by about five. The law is a good servant, as long as the pressure is low and the gas is far from turning liquid.

Four quantities, one equation: know three, and you have the fourth. @fig:gas-four-handles turns one handle at a time. Boyle's law is the first change, and the balloon in the freezer is the second one run backward. The last change is new. When a gas gets hot under a fixed lid, the pressure must rise. This is why a spray can must never go into a fire, and why nobody heats a closed vessel at home.

::: figure fig:gas-four-handles {fig=p1-13-four-handles width=1}
One start and four changes. Under each cylinder stand the four quantities, with a colour on those that changed. In each state $pV/(nT)$ has the same value. The molecules are not to scale.
:::

::: example ex:gas-breath (How many molecules are in a breath?)
A quiet breath has about $V = \qty{0.5}{L}$. In the lungs the gas has $T = \qty{310.15}{K}$, which is 37 °C, and the pressure is that of the air at the sea, $p = \const[4]{atm}$. By @eq:gas-ideal-count
$$ N = \frac{pV}{\const[7]{k_B} \times T} = \qty{1.18e22}{}. $$
We did not ask how much of it is oxygen, or carbon dioxide, or water vapour. The law counts them all.
:::

## Weigh a gas, find its molecule

The law does not see the mass of a molecule. A balance does. Use both, and you can weigh a molecule. In a gas of the amount $n$ the mass is $m = nM$, with the molar mass $M$. From @eq:gas-ideal we have $n/V = p/(RT)$. So the density is

$$ \rho = \frac{m}{V} = \frac{nM}{V} = \frac{pM}{RT}. $$ {#eq:gas-density}

At a given pressure and temperature the density goes with $M$ and with nothing else. In @fig:gas-density-of-gases you can see what floats in air and what sinks.

::: figure fig:gas-density-of-gases {fig=p1-13-density-of-gases width=0.95}
The density of eight gases at 25 °C and 1 bar, calculated with @eq:gas-density. Gases left of the dashed line rise in air.
:::

::: example ex:gas-molar-mass (A flask of an unknown gas)
A flask of $V = \qty{0.500}{L}$ is filled at $p = \const[4]{p_std}$ and $T = \qty{298.15}{K}$. The gas in it has the mass $m = \qty{0.888}{g}$. Its molar mass is
$$ M = \frac{m \times \const[4]{R} \times T}{pV} = \qty{44.0}{g/mol}. $$
Carbon dioxide has 44.01 g/mol, and that fits. But propane, $\ce{C3H8}$, has 44.10, and laughing gas, $\ce{N2O}$, has 44.01. The law gives you the mass of the molecule, and not its name.
:::

If carbon dioxide sinks in air, why is it not all at the floor of your room? Because gases mix. The molecules fly in all directions, and any small wind stirs them. Once mixed, they do not sort themselves out again. Only where the gas streams out quickly and the air stands still, as in a wine cellar, does it collect at the bottom. There it is a danger to life.

## Each gas as if the others were gone

Air is a mixture. Can one $n$ stand for a mixture? The law only counts molecules, so the amounts add up: $n = n_1 + n_2 + \dots$, and

$$ p = \frac{n_1RT}{V} + \frac{n_2RT}{V} + \dots = p_1 + p_2 + \dots $$ {#eq:gas-partial}

Each term is the pressure that this gas would have if it had the whole box for itself. It is called the *partial pressure* of the gas. @fig:gas-partial-pressures takes air apart in this way.

::: figure fig:gas-partial-pressures {fig=p1-13-partial-pressures width=1}
One box of dry air, and its three main gases, each by itself in the same box. Of 100 particles, 78 are nitrogen, 21 are oxygen and one is argon [@noaa1976, Table 3]. Carbon dioxide is too rare for this picture. All boxes have the same temperature.
:::

Your blood takes up oxygen by its partial pressure. On a mountain 5500 m high, the air still has 21 percent of oxygen. But its whole pressure is only 50.5 kPa in the mean [@noaa1976, Table I], half of that at the sea. So the partial pressure of the oxygen falls from 21.2 kPa to 10.6 kPa. You gasp, though the air has the same mixture. Each breath brings half as many oxygen molecules, if your lungs are as warm as before. In @fig:gas-air-on-a-mountain you can count them.

::: figure fig:gas-air-on-a-mountain {fig=p1-13-air-on-a-mountain width=0.8}
Two equal boxes of dry air at one temperature. The mixture is the same, and on the mountain there is half as much of it. Argon is left out. The pressures are from [@noaa1976, Tables 3 and I].
:::

So we have a law with four quantities, and it holds for all gases alike. That is a success, and it should bother you. Why does a gas not care which molecules it has? What does a molecule *do*, so that a hotter gas presses harder? The law is silent about it. For an answer you have to look at one molecule and one wall.

::: check chk:one-law-for-all-gases
1. A gas has 27 °C. You want to double its volume at the same pressure. To which temperature must you heat it: 54 °C, 327 °C or 600 °C?
2. A tyre has a pressure of 500 kPa at 20 °C. In winter it cools to −10 °C. Its volume hardly changes. What is the pressure now?
3. One box holds 1 g of hydrogen, and another box of the same size holds 1 g of oxygen, both at the same temperature. In which box is the pressure higher, and how many times?
4. The air in a room has 100 kPa. How large is the partial pressure of the nitrogen in it?
:::
