---
title: A dip on platinum
---

So much for the pencil. Take question 3 from the last page to a real metal. The bottom of the dip, measured for many concentrations, must give a line with the slope one. Nothing in this slope can be fitted. Few theories can be tested so sharply.

For mercury it works. David Grahame measured the layer at drops of mercury in the forties, and his numbers give a slope close to one [@ojha2020]. Mercury is a liquid, so its skin is clean and smooth, and for a wide range of voltages nothing reacts at it. For platinum nobody had seen the dip at all until 2020. Then a group in Leiden made the acid thin enough.

## The whole curve {#sec:lay-whole-curve}

Kasinath Ojha, Katharina Doblhoff-Dier and Marc Koper used a single crystal, cut so that the atoms of its face stand like balls on a billiard table before the game. The face has 0.08 cm². It hangs in perchloric acid with 0.1 mmol/L. The voltage goes up and down at 10 mV/s, and the current is written down [@ojha2022]. The curves are open data [@ojha2022data].

::: figure fig:lay-loop-of-platinum {fig=p7-04-loop-of-platinum width=1}
One loop of a platinum crystal in 0.1 mmol/L of perchloric acid at 10 mV/s. Up is the current on the way up. At the left, hydrogen atoms leave the metal and come back. At the right, OH groups do so. In the narrow window between them, only the layer is filled. Data: Ojha, Doblhoff-Dier and Koper, CC BY 4.0. We took one value for every 5 mV.
:::

There are three regions (@fig:lay-loop-of-platinum). Below about 0.4 V, hydrogen atoms sit on the metal, and they come and go with the voltage. Above 0.6 V, water leaves OH groups on it. Both are reactions, with electrons that cross the border. In between lies the window for us. It is hardly wider than 0.2 V, and the current there is ten times smaller.

The voltage in this figure is measured against a hydrogen electrode *in the same acid*. Chapter 2 calls this another ruler (@sec:sit-rulers). In 0.1 mmol/L of acid its zero lies 237 mV below the usual one.

To get the capacitance, use @eq:lay-scan. On the way up the layer takes the current $+Cv$, and on the way down $-Cv$. A small leak has the same sign both times. So take half of the difference, and the leak is gone. At the lowest place this is 0.042 µA:
$$ C_\mathrm{d} = \frac{I}{vA} = \frac{0.042\times10^{-6}}{0.010\times0.08} = 52\times10^{-6}\ \mathrm{F/cm^2} = 52\ \text{µF/cm}^2. $$ {#eq:lay-measured}

Why so slow? This water conducts badly. In front of such a small face it has about 37,000 ohm. That is $RC = \qty{0.15}{s}$, and at 10 mV/s the layer is 1.5 mV late. At 1 V/s it would be 150 mV late, and the dip would be a blur.

## Six amounts of salt {#sec:lay-six-curves}

Now sodium perchlorate goes in, up to 5 mmol/L. The perchlorate ion was chosen because it does not stick to the metal. The dip fills (@fig:lay-dip-fills-with-salt).

::: figure fig:lay-dip-fills-with-salt {fig=p7-04-dip-fills-with-salt width=1}
The capacitance of the platinum face between 0.45 and 0.62 V, for six amounts of sodium perchlorate in 0.1 mmol/L of acid. The dip sits near 0.53 V. With 5 mmol/L it is gone, and a hump stands in its place. Data: Ojha, Doblhoff-Dier and Koper, CC BY 4.0. We took half of the difference of the two ways and divided by the speed and the area.
:::

The *place* of the dip tells you something that no voltmeter can. The cloud has its lowest capacitance where the wall has no charge.

::: definition def:lay-zero-charge (Potential of zero charge) {lean="none: a definition"}
The *potential of zero charge* of an electrode in a solution is the potential at which there is no charge on the metal, $\sigma = 0$. It belongs to the metal, its face and what sits on it.
:::

For this face it is 0.53 V against the hydrogen electrode in the same acid. That is $0.53 - 0.24 = \qty{0.29}{V}$ on the usual scale. The authors say 0.30 V. Three other methods had given 0.30 V before anybody saw the dip [@ojha2020]. So the place is right.

::: figure fig:lay-where-is-the-dip {fig=p7-04-where-is-the-dip width=1}
The dip with 0.1 mmol/L of added salt on two rulers. Below: the hydrogen electrode in the same acid. Above: the standard hydrogen electrode. Left of the dip the metal is negative and right of it positive.
:::

Look at what this means. The zero of a voltmeter is not the zero of the charge. At 0 V on the usual scale the platinum is already negative. On the same scale the gold face with the same pattern has its zero of charge near 0.51 V [@ojha2020]. Two metals at the same potential can carry charges of opposite sign. Chapter 2 warned you that the voltage at a single border has no meaning. The charge has one.

## And the size? {#sec:lay-and-the-size}

Here the theory fails. Compare the values at 0.53 V.

| Added salt, mmol/L | all ions, mmol/L | measured, µF/cm² | the cloud of points, µF/cm² | with 20 in a row, µF/cm² |
| --- | --- | --- | --- | --- |
| 0 | 0.1 | 54 | 2.3 | 2.0 |
| 0.1 | 0.2 | 61 | 3.2 | 2.8 |
| 0.3 | 0.4 | 79 | 4.6 | 3.7 |
| 0.5 | 0.6 | 97 | 5.6 | 4.4 |
| 1 | 1.1 | 112 | 7.6 | 5.5 |
| 5 | 5.1 | 139 | 16.3 | 9.0 |

The measured number in the first row is 23 times that of the cloud. Two capacitors in a row are always smaller than the smaller one. So no hard layer, whatever its size, can lift 2.3 to 54.

Perhaps something else runs beside the layer, a slow leak that goes with $v$ as the layer does? Then it would add the same amount in each row. Subtract 52 from all, so that the first row fits. The last row still has 87, and the cloud has 16. This does not save the theory either.

The plot of question 3 says it in one number. The points lie near a line, and its slope is 0.03. The theory asks for 1 (@fig:lay-measured-against-cloud).

::: figure fig:lay-measured-against-cloud {fig=p7-04-measured-against-cloud width=1}
One over the capacitance at 0.53 V against one over the capacitance of the cloud, both in cm²/µF. The six dots are measured. The steep line is the theory with a hard layer of 20 µF/cm². The flat line is the best line through the dots, and its slope is 0.03. Data as in the figure before.
:::

What is going on? The people who made the curves propose this. Something weak pulls ions of both signs to platinum. Then there are more ions near the metal than the cloud of points has, and they screen better. In addition, the water at the metal changes its order near this voltage, and moving charge inside the molecules adds to the current [@ojha2022]. Their model with both effects follows the curves. It also has numbers that are fitted, so it is *consistent with* the curves. Others warn that the coming and going of hydrogen and OH can shape such a valley [@schalenbach2025]. The question is open.

## Another salt {#sec:lay-another-salt}

If only the charges counted, all salts with single charges would do the same. With 0.3 mmol/L of four different salts the curves are close, and they are not equal (@fig:lay-four-salts-one-dip). With lithium the lowest place lies at 0.505 V, with sodium and potassium near 0.53, and with caesium near 0.56. The smooth cloud knows only charges. It cannot tell lithium from caesium.

::: figure fig:lay-four-salts-one-dip {fig=p7-04-four-salts-one-dip width=1}
The same platinum face with 0.3 mmol/L of four salts. The lowest place moves from lithium to caesium. The heights change by a few microfarads from one run to the next, so read the places and not the heights. Data: Ojha, Doblhoff-Dier and Koper, CC BY 4.0.
:::

::: figure fig:lay-what-the-dip-does-not-say {fig=p7-04-what-the-dip-does-not-say width=1}
What is measured here, what is computed from it, and what is still open.
:::

What do we keep? The place of a dip is a safe sign of zero charge, if no reaction is near. That the dip fills with salt shows that the ions of the water are the second plate. For mercury the sizes are right, too. For platinum they are not. The model of this chapter is the first word on the double layer and not the last. In the rest of this volume we need three things of it: the layer has some tens of microfarads for each square centimetre, it fills in the time $RC$, and in strong salt the volts lie close to the metal. All three survive the platinum.

::: check chk:a-dip-on-platinum
1. Why do we take half of the difference between the way up and the way down, and not the way up only?
2. At 0.30 V in @fig:lay-loop-of-platinum the current is ten times larger than at 0.53 V. Is the layer ten times better there?
3. Somebody finds that the area of the crystal was 0.16 cm² and not 0.08. Which of the three change: the place of the dip, the values in the table, the slope of 0.03?
4. At 0.45 V on the lower ruler, which sign does the charge of the metal have?
:::
