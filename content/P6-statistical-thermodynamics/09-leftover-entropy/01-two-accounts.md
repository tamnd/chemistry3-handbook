---
title: Two accounts
---

An accountant who finds two sums that do not agree goes through the lines. We do the same.

## The account from the heats {#sec:lef-heats}

Entropy that enters with heat is the heat divided by the temperature. For ice that gets warmer it is the area under $C_p/T$. For a jump it is the heat of the jump divided by its temperature (@eq:low-area). The way from ice near 0 K to steam at 25 °C has five lines.

::: example ex:lef-account-from-heats (From ice to steam)
1. *The ice gets warm.* The area under $C_p/T$ from 0 to 273.15 K is 37.95 J/(K mol) [@iapws2009].
2. *The ice melts.* This takes 6007 J/mol (@ex:why-ice):
$$ \frac{\qty{6007}{J/mol}}{\qty{273.15}{K}} = \qty{21.99}{J/(K mol)}. $$
3. *The water gets warm*, up to 25 °C, with the heat capacity from [@wagman1968]:
$$ \qty{75.29}{J/(K mol)}\times\ln\frac{\qty{298.15}{K}}{\qty{273.15}{K}} = \qty{6.59}{J/(K mol)}. $$
4. *The water becomes steam.* At 25 °C this takes 44.01 kJ/mol [@wagman1968]:
$$ \frac{\qty{44010}{J/mol}}{\qty{298.15}{K}} = \qty{147.61}{J/(K mol)}. $$
5. *The steam is pressed together.* Above water at 25 °C steam has a pressure of only 3.170 kPa [@iapws1992], and our account is for 100 kPa. Less room means fewer ways (@law:thr-expansion):
$$ \qty{8.3145}{J/(K mol)}\times\ln\frac{\qty{3.170}{kPa}}{\qty{100}{kPa}} = \qty{-28.70}{J/(K mol)}. $$

The sum is $37.95 + 21.99 + 6.59 + 147.61 - 28.70 = 185.44$ J/(K mol).

*Look back.* The change of ice into water is only 22. The change of water into steam is seven times as large. A gas has far more ways than anything that stands close together.
:::

::: figure fig:lef-stairs {fig=p6-09-stairs-of-water width=1}
The entropy that heat has brought into one mole of water, on the way from 0 K to steam at 25 °C. The first line is a curve, the others are jumps. The account *begins* with zero at 0 K, because a heater knows only what it has brought in.
:::

Look at the lower left corner of @fig:lef-stairs. The account begins there with zero, and nobody measured this zero. It is an assumption. Keep it in mind.

## The account from the molecule {#sec:lef-molecule}

The other account needs no heater. You did it in Chapter 5, with a [[partition-function|partition function]] for each kind of motion. It took only the mass of the molecule and the constants of its spectrum.

::: example ex:lef-account-from-the-molecule (From the spectrum to steam)
The molecules of steam fly, turn and shake (@ex:stp-water). At 25 °C and 1 bar:
$$ \qty{144.91}{} + \qty{43.77}{} + \qty{0.03}{} = \qty{188.71}{} $$
in J/(K mol). The gap to the first account is
$$ \qty{188.71}{J/(K mol)} - \qty{185.44}{J/(K mol)} = \qty{3.27}{J/(K mol)}. $$

*Look back.* The gap is less than 2 % of the sum. You could shrug your shoulders. But the uncertainty of the account from the heats is about 0.2 J/(K mol) [@feistel2006, section 4.2]. So the gap is more than fifteen times as large as the doubt.
:::

::: figure fig:lef-from-spectrum {fig=p6-09-steam-from-its-spectrum width=1}
The entropy of steam at 25 °C and 1 bar in its three parts. The gap to the account from the heats is drawn below at the same scale.
:::

Tables that take more care with the stretched molecule have 188.83 [@janaf1998]. With this number the gap is 3.39. We say "3.3 or 3.4" for both. In 1974 a new measurement of the heat of ice gave $3.4 \pm 0.2$ [@feistel2006, section 3].

## Which line could hide it? {#sec:lef-which-line}

Now be hard on the accounts. Suppose that only one line is wrong, and that this closes the gap. How wrong must it be?

::: figure fig:lef-which-line {fig=p6-09-which-line-could-hide-it width=1}
By how many percent each measured number must be off, if it closes by itself the gap of 3.27 J/(K mol). For the pressure the number is the change of the pressure itself.
:::

@fig:lef-which-line gives the answers. The heat capacities of ice would all have to be 9 % too low. The heat of melting would have to be 15 % too low, and the heat capacity of water 50 %. The pressure of the steam would have to be 4.70 kPa and not 3.17. Such faults do not hide for ninety years.

One line needs only 2.2 %. It is the heat that turns water into steam, 44.01 kJ/mol. Is it safe? You can find it without a heater, from the way in which the pressure over the water grows (@eq:ice-cc). In the lab of this chapter you do this and get 44.07, which is 0.1 % away (@lab:lef-two-roads-to-steam). A heater and a pressure gauge do not make the same mistake.

::: figure fig:lef-line-by-line {fig=p6-09-line-by-line width=1}
The lines of the first account: what was measured, with what, and what the line gives in J/(K mol).
:::

And the second account? It has the mass of the molecule, three constants of turning and three of shaking. Two collections of spectra agree on the three constants of turning to 0.1 % [@cccbdb2022; @jplwater2026], and this moves the entropy by less than 0.01 J/(K mol). For nitrogen and oxygen the same count agrees with the heats (@sec:stp-oxygen-spin). So the count is not the suspect.

There is one entry left that nobody has looked at. It is the zero at the start of @fig:lef-line-by-line.

::: check chk:lef-close-the-gap
1. A friend says: "Perhaps they measured the heat of melting badly." What heat of melting would close the gap? Use @fig:lef-check-gap.
2. Two laboratories find 6010 and 6002 J/mol. By how much do their accounts of steam differ?
3. Suppose the ice had entropy 3.3 J/(K mol) at 0 K. Would a heater notice it?
:::

::: figure fig:lef-check-gap {fig=p6-09-check-close-the-gap width=1}
For @chk:lef-close-the-gap. The account with the line for the melting left open.
:::
