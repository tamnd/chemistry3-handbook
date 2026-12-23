---
title: Factors equal to one
---

Look up the gas constant $R$ in four books. The first has 8.314, the second 0.08314, the third 62.36 and the fourth 1.987. Which one has the right value?

After the last section you do not answer so fast. You ask for the units, and here they are:

| | number | unit |
| --- | ---: | --- |
| first book | 8.314 | J/(mol K) |
| second book | 0.08314 | L bar/(mol K) |
| third book | 62.36 | L Torr/(mol K) |
| fourth book | 1.987 | cal/(mol K) |

The torr is an old unit of pressure, with 760 Torr = 101,325 Pa, and the calorie is an old unit of energy, with $\qty{1}{cal} = \qty{4.184}{J}$ [@thompson2008, Appendix B.8]. If the four books agree, then there must be a way from the first row to each of the others. This section is about that way.

## A litre times a bar is an energy {#sec:uni-litre-bar}

The second row looks odd. The first row has a joule in it, and the second has a litre and a bar. What has a volume to do with an energy? @fig:uni-litre-bar has the answer.

::: figure fig:uni-litre-bar {fig=f1-01-litre-bar width=0.85}
A gas pushes a piston against the air, with a pressure of 1 bar. When it has made one litre of room, it has done a work of 100 J.
:::

Let the gas push the piston out. The piston has the area $A$ and moves by $h$. Pressure is force per area, so the force is $pA$. The work is force times way, $pA \times h$, and $A \times h$ is the new room $V$. So the work is $p \times V$, and a pressure times a volume *is* an energy.

How much is one litre times one bar? Put in what the two units stand for:
$$ \qty{1}{L} \times \qty{1}{bar} = 10^{-3}\,\mathrm{m^3} \times 10^{5}\,\mathrm{\frac{N}{m^2}} = 100\,\mathrm{N\,m} = \qty{100}{J}. $$ {#eq:uni-litre-bar}

## Multiply by one {#sec:uni-multiply-by-one}

100 J and 1 L bar are the same energy in two units. When you divide something by itself, you get one:
$$ \frac{\qty{1}{L} \times \qty{1}{bar}}{\qty{100}{J}} = 1. $$

And a multiplication by one changes nothing. That is the whole method. To change a unit, multiply by a factor that is equal to one, and choose the factor so that the old unit cancels. @sec:a-factor-with-units has the proof, and it asks which factors are exact and which are measured. @fig:uni-gas-constant-map has the four books again, with the factors that lead from one to the next.

::: derivation der:uni-gas-constant (Four values of the gas constant) {lean="none: arithmetic with units"}
Begin with the first book. The joule stands on top, so it must stand below in the factor:
$$ \qty{8.314}{}\,\frac{\mathrm{J}}{\mathrm{mol\,K}} \times \frac{1\,\mathrm{L\,bar}}{100\,\mathrm{J}} = \qty{0.08314}{}\,\frac{\mathrm{L\,bar}}{\mathrm{mol\,K}}. $$

From the bar to the torr. Both 101,325 Pa and 760 Torr are the same pressure, and a bar is 100,000 Pa:
$$ \qty{0.08314}{}\,\frac{\mathrm{L\,bar}}{\mathrm{mol\,K}} \times \frac{\qty{100000}{}\,\mathrm{Pa}}{1\,\mathrm{bar}} \times \frac{760\,\mathrm{Torr}}{\qty{101325}{}\,\mathrm{Pa}} = \qty{62.36}{}\,\frac{\mathrm{L\,Torr}}{\mathrm{mol\,K}}. $$

And from the joule to the calorie:
$$ \qty{8.314}{}\,\frac{\mathrm{J}}{\mathrm{mol\,K}} \times \frac{1\,\mathrm{cal}}{\qty{4.184}{}\,\mathrm{J}} = \qty{1.987}{}\,\frac{\mathrm{cal}}{\mathrm{mol\,K}}. $$
All four books are right. They have one quantity in four units.
:::

::: figure fig:uni-gas-constant-map {fig=f1-01-gas-constant-map width=1}
One gas constant in four units. Each arrow is a multiplication by one. The factor is written so that the unit at the start of the arrow cancels.
:::

Which of them do you take? The one whose units cancel in your sum. For a pressure in bar and a volume in litres it is the second. For an energy it is the first. In @sec:real-gases the pressure is in bar and the volume in litres, so the second one stands there without a word.

## Upside down {#sec:uni-upside-down}

A factor equal to one has a twin. If $a/b = 1$, then $b/a = 1$ too. So how do you know which way up it goes? No rule is needed, because the units decide. @fig:uni-upside-down has the same step with the factor both ways up. On the right the joule does not cancel. It stands there twice, and a gas constant in $\mathrm{J^2}$ per litre and bar is of no use to anybody. The result is not wrong, since it was multiplied by one. But you see at once that it is not what you were looking for.

::: figure fig:uni-upside-down {fig=f1-01-upside-down width=1}
The factor between joule and litre bar, both ways up. On the left the joule cancels. On the right it does not, and the unit of the result shows it before you touch the calculator.
:::

This is the main gain of the method. The calculator gives a number in both cases, 0.08314 and 831.4, and neither of them looks wrong. Only the units know.

## A long chain {#sec:uni-long-chain}

People who study the air count molecules in a cubic centimetre. People who study reactions in a flask count moles in a litre. The two groups measure the same thing, and they must be able to read each other's tables. @fig:uni-chain shows a way from one unit to the other.

::: example ex:uni-rate (A constant from the air)
*Nitric oxide and ozone react in the air,* $\ce{NO + O3 -> NO2 + O2}$*. At 298 K the rate constant is* $k = 1.8 \times 10^{-14}$ *cm³/(molecule s) [@atkinson2004, page 1574]. What is it in L/(mol s)?*

Two units have to go. The molecule stands below the line, and the mole must come to its place. Avogadro's constant says that $6.022 \times 10^{23}$ molecules are one mole. The cubic centimetre stands on top, and 1000 of them are one litre:
$$ k = \qty{1.8}{} \times 10^{-14}\,\frac{\mathrm{cm^3}}{\text{molecule}\ \mathrm{s}} \times \frac{\qty{6.022}{} \times 10^{23}\,\text{molecules}}{1\,\mathrm{mol}} \times \frac{1\,\mathrm{L}}{1000\,\mathrm{cm^3}} = \qty{1.1}{} \times 10^{7}\,\frac{\mathrm{L}}{\mathrm{mol\ s}}. $$

*Test:* The number has grown by a factor of $6 \times 10^{20}$. Is that possible? A mole is far more than a molecule, so a constant "per mole" must be far larger than one "per molecule". A litre is more than a cubic centimetre, and that makes the number a thousand times smaller. Both directions fit.
:::

::: figure fig:uni-chain {fig=f1-01-chain width=1 interactive=turn-the-factors}
The chain of @ex:uni-rate. Each unit that has done its work leaves in a pair, once on top and once below. What is left is the unit of the answer.
:::

You can build such a chain without knowing the subject. Write the unit that you have on the left and the unit that you want on the right, and look for factors between them. When each unwanted unit has left, stop. In @fig:uni-chain you can turn the factors over and see what remains.

## Three sorts of factor {#sec:uni-three-sorts}

Is every factor in a chain equal to one? Look at this:
$$ \qty{18}{mL} \times \frac{\qty{0.997}{g}}{\qty{1}{mL}} \times \frac{\qty{1}{mol}}{\qty{18.02}{g}} = \qty{1.0}{mol}. $$
The units cancel perfectly. But a millilitre is not 0.997 g, and a volume is never equal to a mass. These two factors hold for water, the first one at 25 °C [@iapws2011], and for nothing else. For oil the first one is wrong, although its units cancel in the same way.

So before you trust a chain, ask of each factor where it comes from.

| Sort | Example | It holds for |
| --- | --- | --- |
| the same quantity in two units | 100 J / 1 L bar | everything, always |
| a law of nature with its constant | $hc$ in $E = hc/\lambda$ | the case of the law |
| a property of a substance | 0.997 g / 1 mL | this substance, at this temperature |

The second sort is easy to overlook, because chemists use it so often. A page on light has the energy of light of 500 nm as 239 kJ/mol. But 500 nm is a length. No factor equal to one can turn a length into an energy. The law of Planck does it, and @fig:uni-energy-ladder has the result for all colours.

::: example ex:uni-green-light (A mole of green light)
*Light of 500 nm is green. Which energy do its photons carry, for a mole of them?*

The law is $E = hc/\lambda$ for one photon (@sec:light-comes-in-packets). With $h = 6.626 \times 10^{-34}$ J s and $c = 2.998 \times 10^{8}$ m/s:
$$ \frac{hc}{\lambda} \times N_\mathrm{A} = \frac{\qty{6.626}{} \times 10^{-34}\,\mathrm{J\,s} \times \qty{2.998}{} \times 10^{8}\,\mathrm{m/s}}{500 \times 10^{-9}\,\mathrm{m}} \times \frac{\qty{6.022}{} \times 10^{23}}{1\,\mathrm{mol}} = \qty{2.39}{} \times 10^{5}\,\mathrm{\frac{J}{mol}}. $$
That is 239 kJ/mol. The metres cancel, and so do the seconds. The factor "nano" was put in as $10^{-9}$, because the speed of light has a metre and not a nanometre.

*Test:* To break one mole of bonds between chlorine atoms takes 243 kJ (@sec:breaking-costs-making-pays). So green light is near this size, and blue light goes above it. A size of 239 J/mol or of 239,000 kJ/mol would fit nothing that light does.
:::

::: figure fig:uni-energy-ladder {fig=f1-01-energy-ladder width=1 interactive=energy-in-four-units}
One energy on four scales. Three of them grow together: kilojoules per mole, electronvolts per molecule and waves per centimetre. The wavelength runs the other way, because it stands below the line in the law.
:::

Spectra use waves per centimetre, the *wavenumber* $\tilde\nu = 1/\lambda$. One electronvolt for each molecule is 96.485 kJ/mol, or 8065.5 waves per centimetre. You will not need the four numbers by heart. You need to know that the first two scales differ by a factor equal to one, and that the last two need the law of Planck.

::: check chk:factors-equal-to-one
1. A pressure is 2.50 bar. Change it to torr with one factor that is equal to one.
2. A speed is 340 m/s. Write the chain that changes it to km/h, and strike the units.
3. Somebody changes 5.0 kJ to calories and gets 21 kcal. Which way up did the factor stand, and what is the right result?
4. Which of these factors are equal to one: 1000 g / 1 kg, 44.01 g / 1 mol for $\ce{CO2}$, 60 s / 1 min, 1.2 g / 1 mL for a salt solution?
:::
