---
title: Ions and walls
---

Your nerve cells keep sodium out. The water around them has about ten times as much sodium in each litre as the water inside. Sodium leaks in, and it has to be brought back out, all day, against the slope. What does it cost to carry one mole of it out?

With @eq:pot-solute we can price the difference of concentration. But an ion has a charge, and there is a voltage across the wall of a cell. A charge that crosses a voltage does electric work, also when the concentrations are equal. Our price has to include it.

## One more term {#sec:pot-ions}

::: derivation der:pot-electrochemical (The price of an ion) {lean="none: electric work added to the step between two rooms"}
Two rooms with watery solutions are separated by a wall, at one temperature and one pressure. The electric potential on the left is $\varphi_\mathrm{left}$ and on the right $\varphi_\mathrm{right}$. A door lets the ion B pass. Its charge number is $z$, so $z = +1$ for the sodium ion and $z = -1$ for the chloride ion.

A small amount $\mathrm{d}n$ of the ion goes from left to right. One mole of elementary charges is the Faraday constant, $F = \qty{96485}{C/mol}$, so the charge that crosses is $zF\,\mathrm{d}n$. A charge that moves from one potential to another changes its electric energy by the charge times the difference of the potentials. This part is
$$ zF\,(\varphi_\mathrm{right} - \varphi_\mathrm{left})\,\mathrm{d}n. $$
The part without the voltage is @eq:pot-two-rooms, $(\mu_\mathrm{right} - \mu_\mathrm{left})\,\mathrm{d}n$. Add them, and sort by the two rooms:
$$ \mathrm{d}G = \bigl[(\mu_\mathrm{right} + zF\varphi_\mathrm{right}) - (\mu_\mathrm{left} + zF\varphi_\mathrm{left})\bigr]\,\mathrm{d}n. $$
Each bracket belongs to one room. Give it a letter of its own:
$$ \tilde\mu = \mu + zF\varphi. $$ {#eq:pot-electrochemical}
The rest is as in @der:pot-downhill. The sum of both energies can only fall in a step that happens by itself, so the ion goes to the room with the lower $\tilde\mu$, and it stops when both are equal.
:::

$\tilde\mu$ is called the *electrochemical potential*. For a substance with no charge, $z = 0$, it is $\mu$ again. Two watery solutions have the same start $\mu^\circ$ for the ion, so the start drops out of the difference. With @eq:pot-solute we get for an ion that goes from "in" to "out"
$$ \Delta\tilde\mu = RT\ln\frac{c_\mathrm{out}}{c_\mathrm{in}} + zF\,(\varphi_\mathrm{out} - \varphi_\mathrm{in}). $$ {#eq:pot-ion-crossing}

How large is the second term? For one volt it is $\qty{96485}{C/mol} \times \qty{1}{V} = \qty{96.5}{kJ/mol}$, and that is as much as a strong reaction. A cell has less than a tenth of a volt. For 0.1 V it is 9.65 kJ/mol, and this number is worth keeping (@fig:pot-volt-and-kilojoule).

::: figure fig:pot-volt-and-kilojoule {fig=p3-07-volt-and-kilojoule width=1}
From a voltage to an energy, for one mole of ions with the charge numbers 1 and 2. The band marks the voltages that are common across the wall of a cell.
:::

::: example ex:pot-sodium (Sodium goes out)
Take a cell with 12 mmol/L of sodium inside and 145 mmol/L outside, at 37 °C, and let the inside be 70 mV lower than the outside. These are round numbers. The lists of measured values give about 10 mmol/L inside and 100 to 200 mmol/L in blood plasma, and for the voltage about 100 mV [@bionumbersions2026; @bionumbersvoltage2026]. The system is both waters with the wall, and one mole of sodium ions crosses the wall from in to out. What does it cost?

At 37 °C, $RT = \qty{2.579}{kJ/mol}$. The ratio first:
$$ RT\ln\frac{145}{12} = \qty{2.579}{} \times \qty{2.492}{} = \qty{6.4}{kJ/mol}. $$
Then the voltage. The outside is higher by 0.070 V, and $z = +1$:
$$ zF\,(\varphi_\mathrm{out} - \varphi_\mathrm{in}) = \qty{96485}{C/mol} \times \qty{0.070}{V} = \qty{6.8}{kJ/mol}. $$
Together $\Delta\tilde\mu = \qty{+13.2}{kJ/mol}$. The sum is positive, so sodium does not go out by itself. It comes in by itself, and each mole that goes out needs at least 13.2 kJ from somewhere.

*Second way.* Turn the ratio into a voltage: $\qty{6430}{J/mol}/(\qty{96485}{C/mol}) = \qty{67}{mV}$. The two pushes together are $67 + 70 = \qty{137}{mV}$, and $0.137 \times 96.5 = \qty{13.2}{kJ/mol}$.
:::

@fig:pot-two-terms puts the two parts side by side.

::: figure fig:pot-two-terms {fig=p3-07-two-terms width=1}
The two parts of the price for one mole of sodium ions on the way out of a cell, at 37 °C. The concentration and the voltage add nearly the same.
:::

The two halves have nearly the same size. An account with only the concentrations would miss one half of the bill. Your cells do pay it. A protein in the wall, the sodium pump (@fig:pot-nerve-wall), carries sodium out and is driven by a reaction that goes down by more. Chapter 14 has this coupling and its numbers. No law is broken: one thing climbs, because another one falls further.

::: figure fig:pot-nerve-wall {fig=p3-07-nerve-wall width=1}
The wall of a nerve cell with sodium and potassium ions on its two sides, a drawing with too few particles and sizes that are not to scale. Both ions leak through their own doors, and the pump carries both back.
:::

## Where the ion rests {#sec:pot-balance-voltage}

Slide the voltage in @fig:pot-wall-with-ions. At one value the two levels are equal, and the ion has no reason to go either way, although the concentrations differ. Set $\Delta\tilde\mu = 0$ in @eq:pot-ion-crossing and solve for the voltage:
$$ \varphi_\mathrm{in} - \varphi_\mathrm{out} = \frac{RT}{zF}\ln\frac{c_\mathrm{out}}{c_\mathrm{in}}. $$ {#eq:pot-balance-voltage}

::: figure fig:pot-wall-with-ions {fig=p3-07-wall-with-ions width=1 interactive=wall-with-ions}
The electrochemical potential of an ion with one positive charge on the two sides of a wall at 37 °C. The step has two parts, one from the ratio of the concentrations and one from the voltage. At the balance voltage they cancel.
:::

You know this equation. Volume P2 derived it from the other end, for a battery with two different concentrations, and called it the law of Nernst (@law:ele-nernst). It is one law in two suits. In a cell of a battery the electrons go around through a wire, and here the ion itself goes through a door.

At 37 °C the factor before the logarithm gives 61.5 mV for each factor of ten. So a ratio of 10 can hold against 61.5 mV, and a ratio of 100 against 123 mV. Take potassium, with 100 mmol/L inside and 4 mmol/L outside:
$$ \varphi_\mathrm{in} - \varphi_\mathrm{out} = \qty{26.7}{mV} \times \ln\frac{4}{100} = \qty{-86}{mV}. $$
This is near the voltage of many cells, and so potassium is usually close to its balance [@bionumbersions2026]. For sodium with 12 and 145 the balance is at +67 mV, on the other side of zero. This is why sodium rushes in when its doors open. A nerve signal begins with that, and the volumes on the living cell tell the story.

One thing must be said about the word "concentration" here. @eq:pot-solute was derived for thin solutions, and with ions "thin" means far below 0.1 mol/L. Blood is not thin in this sense. We get away with it because the two sides are salty to about the same degree, so the errors of both are alike and mostly cancel in the ratio. Chapter 11 shows how large they are.

## The same trick for a hill {#sec:pot-hill}

A voltage is one kind of slope outside the chemistry. Height is another. One mole of a gas with the molar mass $M$ needs the work $Mgh$ to climb to the height $h$. So on a mountain the quantity that has to be equal everywhere is
$$ \mu + Mgh. $$ {#eq:pot-hill}
Let $p_0$ be the pressure of the gas at the bottom and $p$ at the height $h$, at one temperature. In balance
$$ \mu^\circ + RT\ln\frac{p_0}{p^\circ} = \mu^\circ + RT\ln\frac{p}{p^\circ} + Mgh. $$
The starts cancel, and the two logarithms join:
$$ p = p_0\,\mathrm{e}^{-Mgh/(RT)}. $$ {#eq:pot-barometric}
The air gets thinner as you climb. "From much to little" would send the air up from the valley. It stays, because what it would gain in $\mu$ it would pay in height (@fig:pot-gas-on-a-hill).

::: figure fig:pot-gas-on-a-hill {fig=p3-07-gas-on-a-hill width=1}
Air at 15 °C in balance, against the height. The chemical potential falls, the energy of the height rises, and the sum is the same everywhere.
:::

Test it with a number. For air $M = \qty{28.96}{g/mol}$. At a height of 1000 m the term $Mgh$ is $0.02896 \times 9.81 \times 1000 = \qty{284}{J/mol}$. With 15 °C the exponent is $284/2396 = 0.1185$, and the pressure is $\mathrm{e}^{-0.1185} = 0.888$ of the pressure below. The standard atmosphere, a model fitted to a mean day, has 0.887 there [@noaa1976]. It lets the air get colder with the height, and over one kilometre this changes little. Over ten kilometres our formula would be far off, because the air is not at one temperature and it is not in balance.

So the recipe is general. Look for each way in which a mole can hold energy, write one term for it, and ask where the sum is equal.

::: check chk:ions-and-walls
1. Potassium is 100 mmol/L inside a cell and 4 mmol/L outside, and the inside is 70 mV lower than the outside. The levels in @fig:pot-check-potassium show the two parts. Which way does potassium go by itself?
2. A wall has a voltage of 60 mV across it, and a sugar without charge has the same concentration on both sides. What is $\Delta\tilde\mu$ for the sugar?
3. Chloride has the charge number −1. The inside of a cell is 70 mV lower than the outside. Does the voltage by itself push chloride in or out?
4. The calcium ion has $z = 2$. What does the voltage part become for 70 mV?
:::

::: figure fig:pot-check-potassium {fig=p3-07-check-potassium width=0.85}
For question 1. The two parts of $\Delta\tilde\mu$ for one mole of potassium ions on the way out at 37 °C, one from the ratio and one from the voltage. The sum is left for you.
:::
