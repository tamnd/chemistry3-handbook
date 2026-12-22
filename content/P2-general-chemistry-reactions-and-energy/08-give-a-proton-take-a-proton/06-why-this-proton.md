---
title: Why this proton
---

Ethanoic acid has four hydrogen atoms. Three sit on a carbon atom and one sits on an oxygen atom, and only the one on oxygen leaves. Ethanol, the alcohol in wine, has a hydrogen atom on oxygen too. Its $\ce{O-H}$ group looks the same on paper. Yet a drop of alcohol in water does nothing to a strip of pH paper. So it is not enough to ask where the proton sits (@fig:pro-which-hydrogen). What else should you ask?

::: figure fig:pro-which-hydrogen {fig=p2-08-which-hydrogen width=1}
Ethanoic acid and ethanol, drawn flat. The marked hydrogen atom sits on an oxygen atom in both of them.
:::

## Look at what stays behind {#sec:pro-stays-behind}

A proton leaves with no electrons. Both electrons of its bond stay, and a negative charge stays with them. So look at the base that is left, and ask whether the charge has a good place there. If it has, the proton goes easily. If not, the molecule holds on to its proton.

The first thing that counts is the atom. Oxygen has a higher [[electronegativity>]] than carbon, so a negative charge has a lower energy on oxygen. That is why the three protons on carbon stay where they are.

Now ethanol. When its proton goes, the charge sits on oxygen as well. You can measure the cost without any water in the way. In the gas phase it takes \qty{1587}{kJ/mol} to pull that proton off ethanol [@nistwebbook2026a], and \qty{1457}{kJ/mol} for ethanoic acid [@nistwebbook2026]. Something in the ethanoate ion saves \qty{130}{kJ/mol}. What does ethanoate have that ethoxide does not?

It has a second oxygen atom. @fig:pro-spread-charge shows what this does.

::: figure fig:pro-spread-charge {fig=p2-08-spread-charge width=1}
The minus charge after the proton has left. In ethoxide one oxygen atom has it, the dark cloud. For ethanoate you need two drawings, and the charge lies on both oxygen atoms, the pale clouds. The clouds mark the place and are not a calculation.
:::

You can draw two Lewis structures for ethanoate, with the minus on one oxygen atom or on the other. Neither is the ion. This is [[resonance>]]: the ion is one thing, and the two drawings describe it together. Its two oxygen atoms are alike, and each carries the same part of the charge. In ethoxide one oxygen atom has to carry nearly all of it.

A charge that is spread has a lower energy than the same charge in one place, because the electrons that make it push each other away. The water sees this too. The $\mathrm{p}K_\mathrm{a}$ of ethanol is 15.9 [@pubchem2026]. Against 4.76 this is a factor of $10^{11.1}$, more than a hundred billion. In a glass of wine the proton of the alcohol does not count.

Is the spreading the whole story? No. The second oxygen atom also pulls electrons toward itself, and this makes the acid stronger too. How much each of the two does has been argued about for decades. One study with calculations gives the spreading less than half of the gain in the gas, and about two thirds in water [@exner2001].

## A pull from the side {#sec:pro-pull}

Can you make ethanoic acid stronger and keep its acid group as it is? Yes. Put a chlorine atom in place of a hydrogen atom at the other end. @fig:pro-chloro-ethanoic shows what one, two and three of them do.

::: figure fig:pro-chloro-ethanoic {fig=p2-08-chloro-ethanoic width=1}
Four acids with the same acid group. The number under each says how many times larger its acid constant is than that of ethanoic acid. The values are from the dataset of IUPAC [@iupac2026], where 1.35 and 0.51 are given as approximate.
:::

Chlorine is more electronegative than hydrogen. It pulls electrons toward itself through the carbon atoms, and it takes a little of the charge off the two oxygen atoms. This is again a charge that is spread, now over a larger piece of the molecule. Three chlorine atoms pull more than one.

The pull fades fast with distance. Take propanoic acid, $\ce{CH3CH2COOH}$, with $\mathrm{p}K_\mathrm{a}$ 4.88. With a chlorine atom on the carbon atom beside the acid group it has 2.89. Move the chlorine atom one carbon further out, and the value is back at 4.08 [@iupac2026].

## The bond has a vote {#sec:pro-halogens}

So far one rule did all the work: the better the charge sits, the stronger the acid. Try it on the four acids $\ce{HF}$, $\ce{HCl}$, $\ce{HBr}$ and $\ce{HI}$. Fluorine is the most electronegative element of all. It should hold the charge best, and $\ce{HF}$ should be the strongest of the four.

It is the weakest. Hydrofluoric acid has $\mathrm{p}K_\mathrm{a}$ 3.16, so it is a weak acid, and the other three are strong.

**Weak does not mean harmless.** The word says only that a part of the molecules gives its proton. Hydrofluoric acid goes through the skin and takes calcium out of the blood, and the pain can come hours late [@ukhsa2024]. The burn can be small and still kill: one person died after pure hydrogen fluoride had touched 2.5 percent of the skin [@pubchem2026]. Only trained people work with it. In some countries a rust remover for the home may contain it [@ukhsa2024]. Such a bottle stays in the shop.

@fig:pro-down-the-halogens has the numbers of the four acids.

::: figure fig:pro-down-the-halogens {fig=p2-08-down-the-halogens width=1}
Four acids. (a) The energy that breaks the bond into two atoms. (b) The Gibbs energy that is released when the acid, as a gas, goes into water and gives its proton there. Computed from a table of CODATA [@cox1989], at 25 °C and 1 bar.
:::

The rule did not lie. It left something out. Before the charge can sit anywhere, the bond must break, and the bond of $\ce{HF}$ is almost twice as strong as that of $\ce{HI}$.

::: example ex:pro-hf-hi (Who wins, the bond or the charge?)
Go from $\ce{HX(g)}$ to the ions in water in two stages. Break the bond into two atoms first. Then let the $\ce{X}$ atom take the electron of the $\ce{H}$ atom, and put both ions into water.

The first stage costs \qty{571}{kJ/mol} for $\ce{HF}$ and \qty{298}{kJ/mol} for $\ce{HI}$. This is \qty{272}{kJ/mol} more for $\ce{HF}$, before rounding. In the second stage only $\ce{X}$ differs. The enthalpy goes from that of the atom to that of the ion in water:

- from $\ce{F(g)}$ to $\ce{F-(aq)}$: $-335.35 - 79.38 = -414.73$, in kJ/mol,
- from $\ce{I(g)}$ to $\ce{I-(aq)}$: $-56.78 - 106.76 = -163.54$, in kJ/mol.

So fluorine gets \qty{251}{kJ/mol} back. The charge does sit best on fluoride, but the atom has little to do with it. It takes the electron with 328 and iodine with \qty{295}{kJ/mol} [@nistwebbook2026c; @nistwebbook2026d], only 33 apart. The other 218 come from the water, which can get closer to the small fluoride ion. Now compare: 272 is more than 251, and the bond wins by \qty{21}{kJ/mol}.

In @fig:pro-down-the-halogens (b) the two acids are 47 apart. The other 26 is entropy, $T\Delta S$ from Chapter 4. The small fluoride ion ties down more water around itself than iodide does.
:::

The figure starts from the gas, and there $\ce{HF}$ still comes out ahead by 6. Why is it then weak in water? Because its whole molecule is at home there as well. Water holds $\ce{HF}$ by hydrogen bonds, and it has to let go of it before the molecule can split. From this start the step costs \qty{18}{kJ/mol}, and that is the $\mathrm{p}K_\mathrm{a}$ of 3.16.

It is a close vote, and it is good to know which side wins where. Along a row of the periodic table the bonds are not so different, and the charge decides. Water at 14.00 is a weaker acid than $\ce{HF}$ at 3.16, and methane gives no proton to water at all. Down a column the bond gets weak fast, and the bond decides.

## One acid, two protons {#sec:pro-two-steps}

Carbon dioxide has no hydrogen atom. How can it be an acid? It borrows the proton from the water that it joins:
$$ \ce{CO2(aq) + 2H2O(l) <=> H3O+(aq) + HCO3-(aq)}, \qquad \mathrm{p}K_\mathrm{a1} = \qty{6.37}{}. $$
On the way some of it is [carbonic acid]{.idx}, $\ce{H2CO3}$. Most of the dissolved gas stays $\ce{CO2}$, and the constant counts both together. The ion that is made has one more proton to give:
$$ \ce{HCO3-(aq) + H2O(l) <=> H3O+(aq) + CO3^2-(aq)}, \qquad \mathrm{p}K_\mathrm{a2} = \qty{10.33}{}. $$
@fig:pro-carbonic-two-steps shows the two as a stair.

::: figure fig:pro-carbonic-two-steps {fig=p2-08-carbonic-two-steps width=0.95}
The two protons of carbon dioxide in water. The height of each step is its $\mathrm{p}K_\mathrm{a}$. The proton in colour is the one that leaves in the second step.
:::

The second step is four units higher, a factor of nine thousand. The first proton leaves a neutral molecule. The second one has to leave an ion that is negative already, and opposite charges hold on to each other. Phosphoric acid shows the same three times, with 2.15, 7.21 and 12.34. Each proton goes about a hundred thousand times less readily than the one before.

Which of the three is in the glass at a given pH? Turn the constant around:
$$ \frac{[\ce{HCO3-}]}{[\ce{CO2}]} = \frac{K_\mathrm{a1}}{h}. $$ {#eq:pro-share}
At pH 6.37, $h$ equals $K_\mathrm{a1}$ and there is as much of one as of the other. One step up, and hydrogencarbonate is ten times as much. One step down, and it is a tenth. The second pair does the same around 10.33. @fig:pro-carbonate-fractions puts both together.

::: figure fig:pro-carbonate-fractions {fig=p2-08-carbonate-fractions width=1}
Who has the carbon? The shares of the three forms at 25 °C, computed from the two constants. In the middle, at pH 8.35, 98 percent is hydrogencarbonate.
:::

Read the graph from right to left, and you see what happens to a spoon of washing soda in a glass when vinegar comes in slowly. Carbonate takes a proton first, and at pH 9 little of it is left. Then hydrogencarbonate takes one, and carbon dioxide fizzes out. The cook who starts with baking soda starts in the middle.

## The pH of rain {#sec:pro-rain}

A drop of rain falls through a kilometre of air. Air is nitrogen, oxygen and argon, and none of these touches the pH. But of about 2,350 molecules of dry air one is $\ce{CO2}$, or 425 in a million [@lan2026]. Is that enough to matter?

::: example ex:pro-rain (Clean rain is not neutral)
First, how much $\ce{CO2}$ goes into the drop? The gas and the water have an equilibrium too, $\ce{CO2(g) <=> CO2(aq)}$. The Gibbs energies of formation of the two are $-394.36$ and \qty{-385.98}{kJ/mol} [@wagman1968], so before rounding $\Delta_\mathrm{r}G^\circ = \qty{8.374}{kJ/mol}$ and $K = \mathrm{e}^{-8374/(8.314 \times 298.15)} = 0.0341$. At 1 bar of air the pressure of $\ce{CO2}$ is $4.25\times10^{-4}$ bar, and
$$ [\ce{CO2}] = \qty{0.0341}{} \times \qty{4.25e-4}{} = \qty{1.45e-5}{} $$
in mol/L.

Now the acid. In the drop the only minus charge that counts is hydrogencarbonate, so $[\ce{HCO3-}] = h$. Put this into @eq:pro-share, with $K_\mathrm{a1} = 10^{-6.37} = 4.27\times10^{-7}$:
$$ h^2 = K_\mathrm{a1}\,[\ce{CO2}], \qquad h = \sqrt{\qty{4.27e-7}{} \times \qty{1.45e-5}{}} = \qty{2.49e-6}{}. $$
The pH is 5.60. This looks like the short formula, but here it is not a short cut. When some of the $\ce{CO2}$ splits, the air sends more into the drop, so $[\ce{CO2}]$ stays as it is. And the hydroxide, $4\times10^{-9}$, can be left out.
:::

So the cleanest rain is at 5.6, and it has 25 times the oxonium of pure water. The Environmental Protection Agency of the United States gives the same number for normal rain [@epa2026]. It calls rain acid when more than carbon dioxide is in it. Fuel with sulfur in it, and hot engines, put sulfur dioxide and nitrogen oxides into the air. They end as sulfuric and nitric acid, and the rain comes down at 4.2 to 4.4. @fig:pro-rain shows where this lies.

::: figure fig:pro-rain {fig=p2-08-rain width=1}
Rain and its carbon dioxide. Left, one molecule in about 2,350 of dry air. The middle shows what it becomes in a drop. Right, the pH of normal rain computed in @ex:pro-rain, and the range that the EPA gives for acid rain [@epa2026].
:::

::: check chk:why-this-proton
1. Lactic acid of sour milk is $\ce{CH3CH(OH)COOH}$, with six hydrogen atoms. Which one leaves first, and why not the one of the other $\ce{O-H}$ group?
2. Hydrogen sulfide, $\ce{H2S}$, stands under water in the periodic table. Which of the two is the stronger acid? Say which rule you use.
3. Which share of the dissolved carbon dioxide is hydrogencarbonate in clean rain at pH 5.60?
4. How many times more oxonium has rain at pH 4.3 than clean rain?
:::

In a drop of rain one acid and its base are together, $\ce{CO2}$ and $\ce{HCO3-}$, but there is little of each. Put much of both into one glass. A little strong acid comes in, and the base takes it. A little strong base comes in, and the acid takes that. What does the pH do? Hardly anything. Your blood depends on this, and Chapter 9 is about it.
