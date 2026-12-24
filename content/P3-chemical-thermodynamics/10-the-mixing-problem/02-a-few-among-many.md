---
title: A few among many
---

Around 1802 William Henry in Manchester pressed gases into water. He had a strong glass vessel, a column of mercury and patience for at least fifty experiments. With one extra atmosphere the water took up twice as much of a gas as before, and with two extra atmospheres three times as much [@henry1803]. Then he let the pressure go. He writes that the water, which had been charged with gas under three atmospheres, "effervesced violently", and that some time passed before all the additional gas was out. He had opened the first bottle of this chapter.

His result is a straight line, like Raoult's. But his line does not point at the vapour pressure of the pure substance. Let us find out where it points, with the chloroform that disobeyed in @sec:mix-first-test.

## The rare end of the table {#sec:mix-rare-end}

Zawidzki also has mixtures with little chloroform in much acetone. These are the first three of them, at 35.17 °C, as means of two runs [@zawidzki1900, Table 39]:

| $x$ of chloroform | $p$ of chloroform, mmHg | $p/x$, mmHg | Raoult's law would give $p$ |
| --- | --- | --- | --- |
| 0.0595 | 9.3 | 156 | 17.4 |
| 0.1217 | 20.1 | 165 | 35.7 |
| 0.1835 | 31.8 | 173 | 53.8 |

The pressure is only a little more than half of what Raoult's law gives. But look at the third column. The pressure divided by the mole fraction is not 293, and it is nearly the same number three times. The fewer chloroform molecules there are, the less it changes. So at the rare end the pressure is again proportional to the mole fraction, with another factor. @fig:mix-henry-line shows the new line.

::: figure fig:mix-henry-line {fig=p3-10-henry-line width=1}
Chloroform in much acetone at 35.17 °C. The dots are measured [@zawidzki1900]. Raoult's line, drawn to 293 mmHg for pure chloroform, passes far above them. The dots leave zero along another line, the one that would reach 148 mmHg at $x = 1$.
:::

What do the molecules do? @fig:mix-solute-among-strangers shows a chloroform molecule that is rare. All its neighbours are acetone. A second one far away sees only acetone too. Each of them leaves the liquid with the same chance as the other. So twice as many molecules give twice the pressure. This is the straight line. The factor is not the pressure of pure chloroform, because nowhere in this liquid does a chloroform molecule have the neighbours that it has in pure chloroform.

::: figure fig:mix-solute-among-strangers {fig=p3-10-solute-among-strangers width=1}
A rare molecule has only strangers around it. Twice as many of them make twice the pressure, as long as they do not meet each other. In the crowded picture on the right they do meet, and the line ends there.
:::

::: law law:mix-henry (Henry's law) {evidence=lab:mix-zawidzki lean="none: a law of nature that holds in a limit; the evidence is the table of 1900 and the experiments of Henry"}
When B is rare in a liquid, its pressure over the liquid is proportional to its mole fraction:
$$ p_\mathrm{B} = K_\mathrm{H}\,x_\mathrm{B} \qquad (x_\mathrm{B} \to 0). $$ {#eq:mix-henry}
This is **Henry's law**. The constant of Henry, $K_\mathrm{H}$, is a pressure. It depends on B, on the solvent and on the temperature.
:::

If the strangers hold B harder than B holds itself, $K_\mathrm{H}$ is smaller than $p_\mathrm{B}^*$. If they hold it less, it is larger. In an ideal solution they hold alike, both constants are equal, and the two laws are one.

::: example ex:mix-henry-constant (Where does the line point?)
Henry's law holds in the limit of no chloroform. So take $K = p/x$ for two rare mixtures and go on to zero with a straight line. At $x_1 = 0.0595$ it is $K_1 = \qty{9.3}{mmHg}/x_1 = \qty{156.3}{mmHg}$, and at $x_2 = 0.1217$ it is $K_2 = \qty{20.1}{mmHg}/x_2 = \qty{165.2}{mmHg}$. The slope is
$$ s = \frac{K_2 - K_1}{x_2 - x_1} = \qty{142}{mmHg}, $$
and at zero the line has the value
$$ K_\mathrm{H} = K_1 - s\,x_1 = \qty{148}{mmHg}. $$

*How sure is it?* An error of 0.1 mmHg in the first pressure moves the first value by 1.7 mmHg, and the result by 3. The third row of the table gives almost the same line, with 148.3. We shall use 148 mmHg and trust it to about 5. Pure chloroform has 293.1. In acetone it behaves like a substance with half the vapour pressure.
:::

## When one obeys, the other must {#sec:mix-one-gives-other}

In the same glass acetone was the crowd, and @sec:mix-first-test found Raoult's law for the crowd. Chloroform was rare and obeyed Henry. Is it chance that both laws hold in the same place? It is not. The law of Gibbs and Duhem couples the two.

::: derivation der:mix-raoult-gives-henry (From Raoult for A to Henry for B)
We know that A obeys Raoult's law from $x_\mathrm{A} = 1$ down to some smaller value. We want $p_\mathrm{B}$ in the same range.

*Step 1. Write the law of Gibbs and Duhem for a small change of the composition,* at constant temperature and pressure:
$$ x_\mathrm{A}\,\mathrm{d}\mu_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\mu_\mathrm{B} = 0. $$

*Step 2. Put in the pressures.* By @eq:mix-mu-from-pressure each $\mu$ is a constant plus $RT\ln p$, so $\mathrm{d}\mu = RT\,\mathrm{d}\ln p$. Divide by $RT$:
$$ x_\mathrm{A}\,\mathrm{d}\ln p_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\ln p_\mathrm{B} = 0. $$ {#eq:mix-duhem-pressures}

*Step 3. Use Raoult's law for A.* From $p_\mathrm{A} = x_\mathrm{A}\,p_\mathrm{A}^*$ follows $\ln p_\mathrm{A} = \ln x_\mathrm{A} + \ln p_\mathrm{A}^*$, and the last term is constant. So $\mathrm{d}\ln p_\mathrm{A} = \mathrm{d}x_\mathrm{A}/x_\mathrm{A}$, and the first term of step 2 is only $\mathrm{d}x_\mathrm{A}$.

*Step 4. Change to B.* The two fractions add up to 1, so $\mathrm{d}x_\mathrm{A} = -\mathrm{d}x_\mathrm{B}$. Step 2 becomes
$$ x_\mathrm{B}\,\mathrm{d}\ln p_\mathrm{B} = \mathrm{d}x_\mathrm{B}, \qquad \mathrm{d}\ln p_\mathrm{B} = \frac{\mathrm{d}x_\mathrm{B}}{x_\mathrm{B}} = \mathrm{d}\ln x_\mathrm{B}. $$

*Step 5. Integrate.* Two logarithms with equal steps differ by a constant. Call this constant $\ln K_\mathrm{H}$. Then $\ln p_\mathrm{B} = \ln x_\mathrm{B} + \ln K_\mathrm{H}$, and so
$$ p_\mathrm{B} = K_\mathrm{H}\,x_\mathrm{B}. $$

Why is the constant not always $p_\mathrm{B}^*$? We could find it only at $x_\mathrm{B} = 1$, where B is pure. Our range does not reach so far. If A obeys Raoult's law everywhere, the range reaches pure B. Then the constant is $p_\mathrm{B}^*$, and B obeys Raoult too. One ideal partner makes the other one ideal.
:::

::: lean der:mix-raoult-gives-henry
**A computer checked this.** Lean checked the steps for each range that starts at pure A, however short it is. It found one constant for the whole range. It also checked the last remark: if the range reaches pure B and the pressure does not jump there, the constant is $p_\mathrm{B}^*$. The law of Gibbs and Duhem went in as it is, together with a vapour that is an ideal gas.
:::

Step 1 needs a constant pressure, and the total pressure over the liquid changes a little with the composition. The error is as small as the one in @der:mix-raoult-to-mu, and for the same reason.

## Gas in water {#sec:mix-gas-in-water}

Most uses of Henry's law are about gases. Oxygen at 25 °C is far above its critical temperature, so there is no liquid oxygen to compare with and no $p_\mathrm{B}^*$. Raoult's law has nothing to say here. Henry's law does not need the pure liquid. It needs one measured constant.

Tables print this constant in many forms. The WebBook of NIST has $k$, the amount that dissolves in 1 kg of water when the pressure of the gas is 1 bar [@linstrom2026]. For a thin solution in water the two constants belong together: 1 kg of water is 55.51 mol, so

$$ x_\mathrm{B} \approx \frac{k\,p_\mathrm{B}}{\qty{55.51}{mol/kg}}, \qquad K_\mathrm{H} \approx \frac{\qty{55.51}{mol/kg}}{k}. $$ {#eq:mix-two-constants}

Other tables write the law with a concentration, $c_\mathrm{B} = k_c\,p_\mathrm{B}$, in mol/L. In cool water 1 L has about 1 kg, so $k_c$ is nearly the same number as $k$.

$K_\mathrm{H}$ is large when $k$ is small. Look which one a table has before you compute, or you will get the wrong gas into the water.

| Gas | $k$ at 25 °C, mol/(kg bar) | $K_\mathrm{H}$ at 25 °C, bar | $k$ at 5 °C, mol/(kg bar) |
| --- | --- | --- | --- |
| nitrogen | 0.00065 | 85,000 | 0.00089 |
| oxygen | 0.0013 | 43,000 | 0.0020 |
| carbon dioxide | 0.035 | 1600 | 0.062 |

The table of NIST lists several measured values for each gas, and they differ by up to about 10 %. We took one of them for each. The values at 5 °C are computed from the change with temperature that the same table gives.

Two things stand in this table. Carbon dioxide goes into water 27 times as well as oxygen. That is why a drink is filled with it. And each gas goes *better into cold water*. At 5 °C water takes 1.5 times as much oxygen as at 25 °C (@fig:mix-gas-in-water). A molecule that goes from the gas into the water gives energy away, because water molecules hold it a little. So heat drives it out again, as heat drives the vapour out of a liquid.

::: figure fig:mix-gas-in-water {fig=p3-10-gas-in-water width=1}
How much gas 1 kg of water takes at a pressure of 1 bar of that gas, from the constants in the WebBook [@linstrom2026]. Each line falls when the water gets warmer. The upper scale is for carbon dioxide only.
:::

::: example ex:mix-oxygen-in-water (Oxygen for a fish)
Fresh water stands under air at a pressure of 1 atm and 25 °C. How much oxygen is in it?

Dry air has 20.95 % oxygen. Over water a part of the pressure is water vapour, $p_\mathrm{w} = \qty{3.17}{kPa}$. So the pressure of the oxygen is
$$ p_\mathrm{B} = \qty{0.2095}{}\,(\const[4]{atm} - p_\mathrm{w}) = \qty{20.6}{kPa}. $$
With $k = \qty{0.0013}{mol/(kg bar)}$ the water holds
$$ b = k\,p_\mathrm{B} = \qty{2.67e-4}{mol/kg}, $$
and with $M = \qty{32.00}{g/mol}$ this is $b\,M = \qty{8.6}{mg/kg}$.

*Compare.* The formula of the Geological Survey of the United States, which rests on many measurements, gives 8.26 mg/L at 25 °C and 12.77 mg/L at 5 °C [@usgs2011]. A litre of water at 25 °C weighs 0.997 kg, so ours is 8.5 mg/L. We are 3 % too high, less than the values in the table of NIST are from each other.
:::

@fig:mix-fish-in-warm-water draws this formula from 0 to 35 °C.

::: figure fig:mix-fish-in-warm-water {fig=p3-10-fish-in-warm-water width=1}
The most oxygen that fresh water holds under air at 1 atm, from the formula of [@usgs2011]. In summer it is two thirds of the winter value. A real river can have less, because living things use oxygen, or for some hours more, because plants make it in the light.
:::

::: misconception mis:mix-warm-holds-more (Warm water holds more gas)
*"Sugar dissolves better in hot water, so gas does too. And you see it: when water gets warm, bubbles come."*

The bubbles say the opposite. They sit on the wall of the pot at 50 °C, long before the water boils. The air that was dissolved in the cold water has no place in the warm water and comes *out*. @fig:mix-misconception-gas-hides-in-warm counts it for one pot, and in @lab:mix-fizzy your scale shows it. Sugar and oxygen go opposite ways, and there is no one rule for all that dissolves.
:::

::: figure fig:mix-misconception-gas-hides-in-warm {fig=p3-10-misconception-gas-hides-in-warm width=1}
One pot, two temperatures. At 20 °C the water can hold 9.1 mg of oxygen in a litre. At 35 °C it can hold 6.9 mg, and what is left over comes out as bubbles. Computed with the formula of [@usgs2011].
:::

## The bottle again {#sec:mix-bottle-account}

Now you can answer the question of the first page. In the closed bottle there is carbon dioxide in the space under the cap. Its pressure is in balance with the gas in the water: the chemical potential of $\ce{CO2}$ is the same above and below the surface. So nothing changes, for months.

The cap comes off. The gas above the water goes into the room, where carbon dioxide has a pressure of only about 0.0004 bar. The water is the same as before, and so is the $\mu$ of $\ce{CO2}$ in it. But the $\mu$ of $\ce{CO2}$ *above* the water has fallen. A substance moves when its $\mu$ is different in two places, and now it is (@fig:mix-bottle-account). What changed is not the liquid. It is the other side of the balance.

::: example ex:mix-bottle (How much gas is in the bottle?)
Say that the gas under the cap has a pressure of 3.0 bar at 25 °C. A soft drink has 3 to 5 bar under its cap [@kuntzleman2021], and we take the low end. In 1 kg of water there is
$$ b = \qty{0.035}{mol/(kg bar)} \times \qty{3.0}{bar} = \qty{0.105}{mol/kg}, $$
and with $M = \qty{44.01}{g/mol}$ this is $b\,M = \qty{4.6}{g/kg}$. When the water has come into balance with the air of the room, there is
$$ b_2 = \qty{0.035}{mol/(kg bar)} \times \qty{4e-4}{bar} = \qty{1.4e-5}{mol/kg} $$
left, less than one thousandth of a gram. So more than 99.9 % of the gas goes. This takes hours.
:::

::: figure fig:mix-bottle-account {fig=p3-10-bottle-account width=1}
The account of the bottle, closed and open. The water is charged for 3 bar, and the room offers 0.0004 bar.
:::

Why do bubbles come, and why does the gas not leave quietly through the surface? In a bubble inside the water the pressure is at least that of the air, 1 bar. The water is charged for 3 bar. So a bubble of pure carbon dioxide at a little more than 1 bar is a better place for the gas than the water, and the bubble grows. With the cap on, the pressure in a bubble would have to be 3 bar or more, and the bubble gains nothing. A new bubble needs a start, a tiny pocket of gas in a scratch or a fibre. In beer it must have a radius of about 0.7 µm before it can grow [@ligerbelair2021]. This is why the bubbles come in strings from the same points of the wall.

You can also call the bubbles without a drop of new gas. Pull on the water: when the pressure above it falls, even water that has stood open for an hour gives bubbles again. We only describe this and do not ask you to do it, because the usual way uses a closed syringe, and a closed vessel is no place for water that makes gas.

::: check chk:a-few-among-many
1. In @fig:mix-check-henry, which gas has the larger $k$, and which one has the larger $K_\mathrm{H}$?
2. A closed bottle stands in the sun and gets warm. The amount of gas in it does not change. What happens to the pressure under the cap, and why?
3. In a thin solution the solvent obeys Raoult's law. A student writes: "So the solute obeys Raoult's law too, by Gibbs and Duhem." Which step of @der:mix-raoult-gives-henry did the student read too fast?
:::

::: figure fig:mix-check-henry {fig=p3-10-check-henry width=0.8}
For the questions. The amount of two gases R and S in 1 kg of water at 25 °C against the pressure of each gas.
:::
