---
title: The Slope of a Line
---

In 1849 James Thomson claimed something that nobody had seen. Ice under pressure must melt below 0 °C, he said, and he took this from Carnot's theory of engines [@clausius1867, page 79]. His brother William, later Lord Kelvin, tested it. At 8.1 atm the ice melted at −0.059 °C, and at 16.8 atm at −0.129 °C [@findlay1904, pages 25 and 26].

You will foresee both numbers now, with two properties of ice: a heat and a volume.

## Walk along the border {#sec:ice-clapeyron}

Stand on the line between two phases. There $\mu_\alpha = \mu_\beta$. Take a small step $\mathrm{d}T$ to the right. How far up must you go to be on the line again?

::: derivation der:ice-clapeyron (The equation of Clapeyron)
*Step 1. Both ends of the step are on the line.* At the start $\mu_\alpha = \mu_\beta$. At the end $\mu_\alpha + \mathrm{d}\mu_\alpha = \mu_\beta + \mathrm{d}\mu_\beta$. Take the first equation from the second:
$$ \mathrm{d}\mu_\alpha = \mathrm{d}\mu_\beta. $$

*Step 2. Each side has its two slopes.* For one mole of a pure substance $\mathrm{d}\mu = -S_\mathrm{m}\,\mathrm{d}T + V_\mathrm{m}\,\mathrm{d}p$. This is the equation of $G$ from Chapter 6 for one mole. So
$$ -S_\alpha\,\mathrm{d}T + V_\alpha\,\mathrm{d}p = -S_\beta\,\mathrm{d}T + V_\beta\,\mathrm{d}p. $$

*Step 3. Sort.* All terms with $\mathrm{d}p$ go to the left and all terms with $\mathrm{d}T$ to the right:
$$ (V_\beta - V_\alpha)\,\mathrm{d}p = (S_\beta - S_\alpha)\,\mathrm{d}T. $$
With $\Delta S = S_\beta - S_\alpha$ and $\Delta V = V_\beta - V_\alpha$ for one mole, the slope of the line is
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{\Delta S}{\Delta V}. $$ {#eq:ice-clapeyron-s}

*Step 4. An entropy is hard to measure, a heat is easy.* On the line both phases have the same $G_\mathrm{m} = H_\mathrm{m} - TS_\mathrm{m}$. So $\Delta H - T\,\Delta S = 0$, and $\Delta S = \Delta H/T$. This gives
$$ \boxed{\frac{\mathrm{d}p}{\mathrm{d}T} = \frac{\Delta H}{T\,\Delta V}} $$ {#eq:ice-clapeyron}

*But wait.* In step 3 we may divide by $\Delta V$ only if it is not zero. If two phases had the same volume, pressure would not move their crossing at all, and the line would stand upright.

*Three checks.* The units: J/mol divided by K and by m³/mol is J/m³ for each kelvin, and J/m³ is Pa. The names: if you swap $\alpha$ and $\beta$, both $\Delta H$ and $\Delta V$ change their sign, and the slope stays. Thomson's ice: you will see in a moment.
:::

::: lean der:ice-clapeyron
**A computer checked this.** Lean checked @eq:ice-clapeyron-s and @eq:ice-clapeyron for any two phases with different volumes. Three things went in. The two potentials are $H_\mathrm{m} - TS_\mathrm{m}$ and have the slopes $-S_\mathrm{m}$ and $V_\mathrm{m}$, they are equal along the whole border near the point, and the border has a slope there. For ice and water the slope is a matter of measured numbers.
:::

This is the **Clapeyron equation**. Look at what is not in it. There is no gas law, no molecule, and no word on what kind of phases they are. It holds for ice and water, for water and steam, and for graphite and diamond. It holds exactly.

Now the ice. Melting takes $\Delta H = 6010$ J/mol. The volume goes from 19.65 to 18.02 cm³ for a mole, so $\Delta V = -1.634$ cm³/mol. The slope is
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{\qty{6010}{J/mol}}{\qty{273.15}{K} \times (\qty{-1.634e-6}{m^3/mol})} = \qty{-13.5}{MPa/K}. $$ {#eq:ice-minus-13}

You need 13.5 MPa, or 133 atm, to lower the melting point by a single kelvin. Turned round, 1 atm lowers it by 0.0075 K. For 8.1 atm that is 0.061 K, and for 16.8 atm it is 0.126 K. William Thomson read 0.059 and 0.129. The international formula for the melting line of today starts with a slope of −13.46 MPa/K [@iapwsmelting2011]. @fig:ice-slope-moves puts this border beside three others.

::: figure fig:ice-slope-moves {fig=p3-09-line-slope width=1 interactive=p3-line-slope}
Four borders and their slopes. The sign of $\Delta V$ decides whether the line leans right or left. A small $\Delta V$ makes it steep. In the moving figure you choose $\Delta S$ and $\Delta V$ and see the line turn.
:::

## Which way does it lean? {#sec:ice-which-way}

$\Delta H$ of melting is positive. So the sign of the slope is the sign of $\Delta V$. Most substances take more room when they melt. Their line leans to the right, and pressure *raises* the melting point. That is the answer to the question of the opening. Pressure helps ice to melt, and it keeps wax solid.

Ice is the odd one, and you can see why. In ice each molecule of water holds four others at fixed angles, and the net that they make has wide holes (@fig:ice-roomy). When ice melts, the net loses its order, and some molecules come to lie where the holes were. So water has a smaller volume.

::: figure fig:ice-roomy {fig=p3-09-ice-is-roomy width=0.9}
The net of ice, seen along the channels. Each oxygen atom has four neighbours. You see three of them. The fourth stands exactly in front of the atom or behind it. The holes run through the whole crystal. The same number of molecules takes 8 percent less room as a liquid.
:::

@fig:ice-lean has nine changes from the book of Findlay, and seven of them lean to the right. One atmosphere moves the melting point of an organic solid by about 0.03 K, as a mean, and that of camphor by 0.13 K. Ice is the only melting line here that leans to the left. But look at ammonium nitrate. It changes from one *solid* form to another near 86 °C, and this line leans to the left too [@findlay1904, pages 26 to 68].

::: figure fig:ice-lean {fig=p3-09-most-lines-lean-right width=1}
How far 1 atm moves the temperature of a change, for nine cases. To the right: pressure keeps the first phase. To the left: pressure helps the change. Data: [@findlay1904].
:::

## A skate and a glacier {#sec:ice-skate}

An old story says that a skate glides because its weight melts the ice under it. Does it?

::: example ex:ice-skate (Does the weight of a skater melt the ice?)
*Inside the border:* the ice under the blade. *Across it:* the push of the blade, and heat from around.

A skater of 75 kg stands on one blade. About 8.0 cm² of the blade touch the ice.

- *The pressure.* The weight is $75 \times 9.81 = 736$ N, so $p = 736/(8.0 \times 10^{-4}) = 9.2 \times 10^5$ Pa, or 0.92 MPa.
- *The shift.* With the slope of @eq:ice-minus-13 the melting point goes down by $0.92/13.5 = 0.068$ K.
- *What the ice would need.* Let the ice of the rink have −5 °C. The melting line reaches −5 °C at 60 MPa [@iapwsmelting2011]. This is the weight of 65 such skaters on one blade.

So the weight is not the reason (@fig:ice-skate-account). It would do for ice of −0.05 °C, and no rink is run that warm.
:::

::: figure fig:ice-skate-account {fig=p3-09-skate-account width=1}
The pressure that is there and the pressure that is needed, for ice of −5 °C. Both bars have the same scale.
:::

What else can it be? A blade that moves rubs, and rubbing gives heat. That part is work of the kind that you met in Chapter 2. The thermodynamics of this section cannot tell you how much water it makes. It can only throw out the wrong story, and it does that with one division.

Now more weight. Under a glacier the ice carries all the ice above it. A height $h$ presses with $\rho g h$. For 2000 m of ice with 917 kg/m³ that is 18.0 MPa, so the ice at the bottom melts at −1.3 °C. The rock below gives a little heat all the time. So water can stand under thick ice at a temperature where a puddle in the village is frozen hard (@fig:ice-glacier).

::: figure fig:ice-glacier {fig=p3-09-glacier-foot width=1}
Two kilometres of ice, not to scale. At the foot the pressure is 18 MPa and the melting point −1.3 °C.
:::

You could ask how far a straight line can be trusted. The slope itself changes, for ice and water are pressed together a little and $\Delta H$ is not constant. The straight line says 135 MPa for −10 °C. Measured is 110 MPa [@iapwsmelting2011]. For one or two degrees use the slope; for ten take the curve.

::: check chk:ice-slope
@fig:ice-check-slope has the melting lines of three invented substances.

1. Which of them takes more room as a solid than as a liquid?
2. All three take the same heat for melting. Which one changes its volume most?
3. A block of substance R stands at the place marked with a cross. Is it solid or liquid?
4. A fourth substance has exactly the same volume as a solid and as a liquid. How does its line run?
:::

::: figure fig:ice-check-slope {fig=p3-09-check-slope width=0.85}
For @chk:ice-slope. Left of each line the substance is solid.
:::

Between a solid and a liquid the volume hardly changes, so the lines are steep. Steam is another matter. A mole of water takes 18.8 cm³ at 100 °C, and a mole of steam 30 litres. What does so large a $\Delta V$ do to the slope?
