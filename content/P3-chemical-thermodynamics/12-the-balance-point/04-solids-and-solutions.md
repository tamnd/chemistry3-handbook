---
title: Solids and solutions
---

Somebody leaves blue crystals of copper sulfate in an open dish. In a damp cellar they stay blue for years. In a heated room in winter they slowly get a pale crust. No water drips from them, and nobody heats them. How do the crystals know how dry the air is?

Copper sulfate harms the eyes, is harmful when swallowed, and must not go down the sink. So these crystals belong in a closed, labelled jar in a school laboratory, and here they are on paper.

They stand in balance with water vapour, and the constant of that balance contains solids and a gas together. So we must know what a solid counts in $K$.

## What counts as one {#sec:ext-solids}

The rule for $K$ came from $\mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln a_\mathrm{B}$. If a substance has the price $\mu^\circ_\mathrm{B}$ whatever happens around it, then $RT\ln a_\mathrm{B}$ is zero, and $a_\mathrm{B}$ is 1. A factor of 1 does not show in a product.

When is that so? A pure solid or a pure liquid at 1 bar *is* in its standard state. A crumb of it has the same $\mu$ as a mountain, because $\mu$ is a price for one mole. If the pressure is not 1 bar, the price moves by $V_\mathrm{m}\,\Delta p$. For water that is 1.8 J/mol for each bar, which is less than a thousandth of $RT$. So near normal pressure we put 1 for it and do not think of it again.

@fig:ext-what-counts-one puts eight cases on one axis.

::: figure fig:ext-what-counts-one {fig=p3-12-what-counts-one width=1}
The activity of eight things. Three of them are not 1, and two are near it.
:::

The water in a thin solution is not pure, but nearly. In a solution with 0.1 mol/L of sugar, 998 of 1000 particles are water, and its activity is 0.998. In sea water it is about 0.98. That is still near enough for most sums. In honey it is not, and Chapter 10 has to take over. The copper in a coin of bronze is not pure copper. It is a mixture, although it is solid, and it does not count as 1.

A solid leaves the formula, but it does not leave the vessel. It must be *there*. If the last crumb has gone, its equation has no left side any more, and the balance is off.

## Oxygen over an oxide {#sec:ext-oxide}

Copper turns dark in air when it is hot. It takes up oxygen, and first a red oxide forms, $\ce{Cu2O}$. Can one turn this around, so that the oxide gives its oxygen back?

::: example ex:ext-copper-oxide (How much oxygen stands over a red oxide?)
The system is $\ce{Cu2O}$ and copper in a closed vessel at 1000 K, with nothing else in it. The solid gives off oxygen until there is balance. What is the pressure of the oxygen?

Write the reaction and its constant. Both solids are pure and count as 1:
$$ \ce{2Cu2O(s) <=> 4Cu(s) + O2(g)}, \qquad K = \frac{p(\ce{O2})}{p^\circ}. $$
<!-- chb:allow N007 the value at 1000 K is from the tables named in the line before -->
The tables give −95.5 kJ/mol for the formation of $\ce{Cu2O}$ at 1000 K [@robie1995]. The reaction undoes it twice, so $\Delta G^\circ = \qty{+191.0}{kJ/mol}$, and
<!-- chb:allow N007 the value at 1000 K is from the tables named in the line before -->
$$ \ln K = -\frac{\qty{191.0}{}}{\qty{8.314}{}} = -\qty{22.97}{}, \qquad p(\ce{O2}) = \qty{1.1e-10}{bar}. $$

*Second way.* Ask for the prices. Oxygen at the pressure $p$ costs $RT\ln(p/p^\circ)$, because an element at 1 bar has the price zero. It must be as cheap as the 191.0 kJ/mol that the metal pays for it. So $8.314\,\ln(p/p^\circ) = -191.0$, and that is the same equation. The metal and the oxide set a price for oxygen, and the gas has to meet it.
:::

This is a pressure that a good vacuum pump reaches. If the pump takes the oxygen away faster than it comes off, the oxide turns to metal. If more oxygen is there, as in air with 0.21 bar, the metal turns to oxide. At exactly $1.1 \times 10^{-10}$ bar both can stay.

The tables allow the same sum for other metals and other temperatures (@fig:ext-oxygen-over-oxides).

::: figure fig:ext-oxygen-over-oxides {fig=p3-12-oxygen-over-oxides width=1}
The pressure of oxygen that stands in balance with a metal and its oxide. Above a line the metal turns to oxide, below it the oxide to metal. Computed from tables [@robie1995]. The line for iron joins $\ce{Fe2O3}$ and the metal on paper. In a real furnace other oxides of iron come between them.
:::

For aluminium at 1000 K the number is $4 \times 10^{-48}$ bar. What can such a pressure mean? One molecule of $\ce{O2}$ would have a cube to itself with edges of 33,000 km, more than twice as wide as the Earth. No vessel holds such a gas, and no gauge reads it. Yet the number is not nonsense. It is a price of oxygen, written in another unit: −908 kJ for one mole. Anything that takes oxygen at a lower price still can take it from the aluminium. Chapter 14 makes a trade of this.

Look at how the lines run. They all climb with the temperature, so a hotter oxide lets go more easily. Chapter 13 has the reason.

## A salt that keeps the air dry {#sec:ext-dry-box}

Now the blue crystals. Their formula is $\ce{CuSO4*5H2O}$. The water in them sits in fixed places, and it goes in steps: five, three, one, none.

::: example ex:ext-blue-salt (The humidity over blue copper sulfate)
The system is a closed box at 25 °C with the blue salt, the salt with three waters, and air. The first step is
$$ \ce{CuSO4*5H2O(s) <=> CuSO4*3H2O(s) + 2H2O(g)}, \qquad K = \left(\frac{p(\ce{H2O})}{p^\circ}\right)^{2}. $$
Which humidity does the box have?

An old table gives the Gibbs energies of formation in kilocalories per mole [@wagman1968; @wagman1969]. The salt with five waters has −449.344 and the one with three −334.65. Water vapour has −54.634 and liquid water −56.687. For two moles of vapour
<!-- chb:allow N007 the values are those of the old NBS table, printed in the line before -->
$$ \Delta G^\circ = -\qty{334.65}{} - 2 \times \qty{54.634}{} + \qty{449.344}{} = \qty{5.426}{kcal/mol} = \qty{22.70}{kJ/mol}. $$
<!-- chb:allow N007 the values are those of the old NBS table, printed in the line before -->
$$ \ln K = -\frac{\qty{22.70}{}}{\qty{2.479}{}} = -\qty{9.158}{}, \qquad \frac{p(\ce{H2O})}{p^\circ} = \sqrt{K} = \mathrm{e}^{-\qty{4.579}{}} = \qty{0.0103}{}. $$

<!-- chb:allow N007 the values are those of the old NBS table, printed in the line before -->
The air is full when liquid water stands in balance with it. For that step $\Delta G^\circ = 56.687 - 54.634 = \qty{2.053}{kcal/mol} = \qty{8.59}{kJ/mol}$, which gives 0.0313 bar. So the humidity in the box is $0.0103/0.0313 = 0.33$, or 33 percent.

*Second way.* Compare the vapour with nothing but liquid water. The salt sells one mole of water for $22.70/2 = \qty{11.35}{kJ}$ and liquid water does it for 8.59. The difference is 2.76 kJ/mol, and $\mathrm{e}^{-2.76/2.479} = 0.33$.
:::

So the cellar and the heated room are explained. Above 33 percent the salt with five waters stays blue. Below it, the salt gives water off, and the crust is a salt with less water. The step may still be slow, because the water has to find its way out of the crystal.

In a closed box the same thing works as a *thermostat for water*. Think of a box with both salts that somebody opens on a damp day. The air brings some vapour, the salt with three waters takes it, and the humidity goes back to 33 percent. On a dry day the other salt gives. As long as both are there, the pressure cannot move, because one number $K$ fixes one pressure. Only when one of the two is used up does the humidity drift (@fig:ext-drying-over-a-salt).

::: figure fig:ext-drying-over-a-salt {fig=p3-12-drying-over-a-salt width=1}
A closed box at 25 °C with the blue salt and the salt with three waters. Vapour that comes in is taken up, and vapour that is missing is given back. A drawing with computed numbers.
:::

Did you notice that this is not the all or nothing of @sec:ext-no-valley? There a piston held the gas at a fixed pressure, so the price of the gas was fixed. Here the gas has a fixed *volume*. Its pressure rises as the salt gives water, and the price rises with it until both sides agree. At constant volume it is the Helmholtz energy that falls, not the Gibbs energy. But its slope along the road is the same sum of prices $\sum\nu_\mathrm{B}\mu_\mathrm{B}$, because $\mathrm{d}A = \sum\mu_\mathrm{B}\,\mathrm{d}n_\mathrm{B}$ at constant $T$ and $V$. So $\Delta G = 0$ is the condition for balance here too, and $K$ is the same number.

## The acid in the glass {#sec:ext-carbonic}

Back to the sparkling water. For $\ce{CO2(aq) + H2O(l) <=> H2CO3(aq)}$ the water counts as 1, and the two dissolved substances count with their concentrations:
$$ K = \frac{[\ce{H2CO3}]}{[\ce{CO2}]}. $$

::: example ex:ext-carbonic-acid (One in 589)
The system is water at 25 °C that is in balance with $\ce{CO2}$ at 1 bar. It holds 0.033 mol/L of dissolved gas. A paper of 1960, quoted in a review of 2024, has the ratio $[\ce{CO2}]/[\ce{H2CO3}] = 588$ [@dolago2024]. What is $\Delta G^\circ$, and how much of the acid is there?

<!-- chb:allow N007 the number comes from a measured ratio, not from a table of Gibbs energies -->
$$ \Delta G^\circ = -RT\ln\frac{1}{588} = \qty{2.479}{} \times \qty{6.377}{} = \qty{+15.8}{kJ/mol}. $$
Of 589 molecules one is $\ce{H2CO3}$. So $[\ce{H2CO3}] = 0.033/589 = \qty{5.6e-5}{mol/L}$, or $3.4 \times 10^{19}$ molecules in a litre.

*Second way.* Look at the slope at the start. With one $\ce{H2CO3}$ among $10^6$ of $\ce{CO2}$, $\Delta G = 15.8 + 2.479\ln 10^{-6} = \qty{-18.4}{kJ/mol}$. That is steeply downhill. So the acid has to form, and it stops when the logarithm has eaten up the 15.8.
:::

@fig:ext-carbonic-acid-share shows how rare that is.

::: figure fig:ext-carbonic-acid-share {fig=p3-12-carbonic-acid-share width=1}
Dissolved carbon dioxide and carbonic acid in balance at 25 °C: 588 to 1. Each dot is one molecule, and the water is left out.
:::

There is the answer to the opening page. The step is uphill for one mole of each at 1 mol/L, and downhill in the glass, where the acid is rare.

Now you may ask how so little acid can make the water sour. It gives its protons away readily. Volume P2 counted all the dissolved gas as if it were the acid, and it used $\mathrm{p}K_\mathrm{a} = 6.37$ (@sec:pro-two-steps). But only one in 589 is an acid molecule. If the few do all the work, each of them must be 589 times as strong as the average:
$$ \mathrm{p}K_\mathrm{a}(\ce{H2CO3}) = \qty{6.37}{} - \log_{10} 589 = \qty{6.37}{} - \qty{2.77}{} = \qty{3.60}{}. $$
Carbonic acid is a stronger acid than the ethanoic acid in vinegar, with 4.76. An experiment with flashes of light looked at the acid itself, during the short time that it lives, and found $3.45 \pm 0.15$ [@dolago2024]. The two agree within the error. @fig:ext-two-ways-to-count-an-acid does the sum for the glass in both ways.

::: figure fig:ext-two-ways-to-count-an-acid {fig=p3-12-two-ways-to-count-an-acid width=1}
Two ways to keep the books for one glass of water under 1 bar of $\ce{CO2}$. One counts the dissolved gas as a weak acid, and the other counts only $\ce{H2CO3}$. The pH is the same.
:::

$[\ce{H+}]$ comes out as $\qty{1.2e-4}{mol/L}$, pH 3.9, from either. That is no accident. In logarithms, the constants of two steps add up to the constant of the whole, and the whole is what the pH sees. So you may go on with 6.37. Only do not call it the strength of $\ce{H2CO3}$.

Does $\ce{CO2}$ go through $\ce{H2CO3}$ on its way to $\ce{HCO3-}$, or does it take up $\ce{OH-}$ at once? The review says that this is still debated, and that constants cannot settle it [@dolago2024]. That fits what we found in @sec:ext-table. The proof knew nothing about the way. A valley has one bottom, whichever path the walker takes. If you need to know the path, ask for speeds.

## Same mixture, other start {#sec:ext-standard-states}

Volume P2 split $\ce{N2O4}$ into $\ce{NO2}$, a poisonous gas, sealed in glass. It had $\Delta G^\circ = \qty{+4.73}{kJ/mol}$ and $K = 0.148$. Suppose that a colleague measures gases in mol/L and takes 1 mol/L as the standard state. An ideal gas with 1 mol/L at 25 °C has the pressure $c^\circ RT = \qty{24.8}{bar}$. So each partial pressure in bar is 24.8 times the number in mol/L. The reaction $\ce{N2O4 <=> 2NO2}$ makes two out of one, and therefore
$$ K_p = \frac{(\qty{24.8}{}\,c_{\ce{NO2}})^2}{\qty{24.8}{}\,c_{\ce{N2O4}}} = \qty{24.8}{}\,K_c, \qquad K_c = \frac{\qty{0.148}{}}{\qty{24.8}{}} = \qty{0.0060}{}. $$
The colleague will say $\Delta G^\circ = -2.479 \times \ln 0.0060 = \qty{+12.7}{kJ/mol}$, and we say +4.73. Who is right? @fig:ext-solution-or-gas puts both beside each other.

::: figure fig:ext-solution-or-gas {fig=p3-12-solution-or-gas width=1}
One flask with $\ce{N2O4}$ and $\ce{NO2}$ at 25 °C, described from two standard states. The upper rows differ. The rows that an instrument could check agree.
:::

Both are. They stand on different starts, so their quotients differ as well, and $\Delta G = \Delta G^\circ + RT\ln Q_\mathrm{r}$ comes out the same for each mixture. A $\Delta G^\circ$ without its standard state says nothing. If a reaction makes as many gas molecules as it uses, the factors 24.8 cancel, and the choice does not matter. For the water-gas reaction you may take bars or moles per litre as you wish.

::: check chk:solids-and-solutions
1. @fig:ext-check-write-k has five reactions, each with an expression for $K$. Three are right. Which two are wrong, and why?
2. The box of @fig:ext-drying-over-a-salt gets twice as much of both salts. What happens to the humidity?
3. Copper lies at 1000 K in argon that still has $10^{-6}$ bar of oxygen. What happens to it?
4. In the box with salt you find 60 percent humidity after a week. Give two explanations.
:::

::: figure fig:ext-check-write-k {fig=p3-12-check-write-k width=1}
For question 1. Five reactions and five expressions. Pressures are in bar and concentrations in mol/L, both without their units.
:::
