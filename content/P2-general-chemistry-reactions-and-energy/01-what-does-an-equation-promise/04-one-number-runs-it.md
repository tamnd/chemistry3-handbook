---
title: One number runs it
---

Stop the film of the glass in the middle. It still foams, and the scale shows \qty{297.0}{g}. So 3.0 g of carbon dioxide have left. A little more, about 0.15 g, is still dissolved in the water. We leave it out here; it would change the soda by 0.3 g. How much baking soda is still in the water? How much acid? How much citrate has formed? You cannot weigh them, because all three are dissolved in the same water. Still you can know them all, from the 3.0 g.

Begin with the gas. With 44.009 g/mol, 3.0 g of it are \qty{0.068}{mol}. The equation makes three $\ce{CO2}$ each time it happens. So the number of times is one third of this, \qty{22.7}{mmol}. Can a thing happen 22.7 mmol times? Why not. A mole is a count, like a dozen but far larger, and you can count happenings with it as well as molecules. Each time the reaction took three units of soda and one of acid, and it left one of citrate. Now you can write the whole list, and you needed one reading for it. @fig:eqp-stopped-film has it in grams.

::: figure fig:eqp-stopped-film {fig=p2-01-stopped-film width=1}
The film stands still at 297.0 g. The dashed bars are the powders at the start. Everything on the right comes from the number on the scale. The 0.15 g of gas that can stay in the water are left out.
:::

::: definition def:eqp-extent (Extent of reaction) {lean="none: a definition, with nothing to prove"}
A substance J has the stoichiometric number $\nu_\mathrm{J}$ in an equation. The reaction changes its amount from $n_{\mathrm{J},0}$ to $n_\mathrm{J}$. The **extent of reaction** is
$$ \xi = \frac{n_\mathrm{J} - n_{\mathrm{J},0}}{\nu_\mathrm{J}}. $$ {#eq:eqp-extent}
The symbol is the Greek letter xi, and the unit is the mole. It tells how many times the equation has happened, in moles.
:::

The definition speaks of one substance J, and it does not say which one. May you take any? Yes, and this is the reason why the number is useful.

::: derivation der:eqp-extent (All amounts from one number)
Let the reaction happen $N$ times. Each time, the number of particles of J changes by $\nu_\mathrm{J}$, so after $N$ times it has changed by $\nu_\mathrm{J} N$. Divide by the Avogadro constant to get moles:
$$ n_\mathrm{J} - n_{\mathrm{J},0} = \nu_\mathrm{J}\,\frac{N}{N_\mathrm{A}}. $$
The fraction $N/N_\mathrm{A}$ is the $\xi$ of the definition, and there is no J in it. So $\xi$ is the same for all substances, and
$$ n_\mathrm{J} = n_{\mathrm{J},0} + \nu_\mathrm{J}\,\xi. $$ {#eq:eqp-amounts}

How far can it go? No amount can fall below zero. For a substance that is used up, $\nu_\mathrm{J}$ is negative, and $n_{\mathrm{J},0} - |\nu_\mathrm{J}|\,\xi \ge 0$ gives $\xi \le n_{\mathrm{J},0}/|\nu_\mathrm{J}|$. Each reactant sets such a limit. The smallest one holds:
$$ \xi_\text{max} = \text{the smallest } \frac{n_{\mathrm{J},0}}{|\nu_\mathrm{J}|} \text{ of the reactants.} $$ {#eq:eqp-xi-max}
:::

::: lean der:eqp-extent
**A computer checked this.** The amounts at the start are not negative, and $\xi$ starts at zero. Lean checked that no amount falls below zero exactly when $\xi \le n_{\mathrm{J},0}/|\nu_\mathrm{J}|$ for each substance that is used up. For a balanced equation it also checked that the atoms of each element, and the charge, are the same at every $\xi$. Lean did not check that a reaction goes as far as $\xi_\text{max}$. Many stop earlier.
:::

In @eq:eqp-amounts each amount is a straight line against $\xi$, and @fig:eqp-extent-lines draws them for the glass. Put your finger on the axis below and move it to the right. All lines move together. The slope of each one is its stoichiometric number.

::: figure fig:eqp-extent-lines {fig=p2-01-extent-lines width=1}
The glass with 10.0 g of soda and 7.62 g of acid. The unit is a thousandth of a mole. The dashed line is the moment at which 3.0 g of gas have left, if none stays in the water. Water has the same line as $\ce{CO2}$, without the water of the glass.
:::

On the dashed line you can read the answers: 51 mmol of soda and 17 mmol of acid are left, and there are 23 mmol of citrate. In grams, this is 4.3 g of soda.

The free number $t$ of the last section is back, with a new job. There it only multiplied the coefficients. Now it counts how often the reaction has happened in your glass. This also tells you what $\xi$ depends on. If a friend writes the equation with all numbers doubled, she has a "happening" twice as large, and her $\xi$ is half of yours. Her grams are the same. So when you give an extent, give the equation with it.

## Who stops the reaction? {#sec:eqp-who-stops}

In the glass of the figure both powders reach zero at the same point. We chose the masses so. Take what comes to hand, and one of them runs out first.

::: example ex:eqp-extent (Five grams of each)
You mix 5.00 g of baking soda and 5.00 g of citric acid in water. Which one runs out, and how much gas forms?

The amounts at the start are
$$ \frac{\qty{5.00}{g}}{\qty{84.006}{g/mol}} = \qty{0.05952}{mol}, \qquad \frac{\qty{5.00}{g}}{\qty{192.123}{g/mol}} = \qty{0.02602}{mol}. $$
The soda allows $\xi \le \qty{0.05952}{mol}/3 = \qty{0.01984}{mol}$. The acid allows $\xi \le \qty{0.02602}{mol}$. The smaller number holds, so the soda runs out, at $\xi_\text{max} = \qty{0.01984}{mol}$.

Gas: $3 \times \qty{0.01984}{mol} \times \qty{44.009}{g/mol} = \qty{2.62}{g}$.

Acid that is left: $(\qty{0.02602}{mol} - \qty{0.01984}{mol}) \times \qty{192.123}{g/mol} = \qty{1.19}{g}$.
:::

Look at what decided. The masses were equal. The soda even had more than twice as many moles as the acid, and it ran out all the same, because the reaction takes three of it at a time. The [[limiting-reagent>|limiting reactant]] is the one with the smallest $n_{\mathrm{J},0}/|\nu_\mathrm{J}|$, and not the one with the smallest mass or the smallest amount. @fig:eqp-xi-max shows it as two lines that go down.

::: figure fig:eqp-xi-max {fig=p2-01-xi-max width=1}
Five grams of each powder. The soda starts higher and falls three times as steeply. It meets zero first and stops the reaction. The dotted parts would need amounts below zero.
:::

You can now run the reaction by hand in @fig:eqp-extent-slider. The reactants shrink and the products grow, each by its own step.

::: figure fig:eqp-extent-slider {fig=p2-01-extent-slider width=1 interactive=extent-slider}
The amounts of all five substances at three extents, for five grams of each powder. At the end the soda is gone and some acid is left. The water of the glass is not counted.
:::

## Twice the soda {#sec:eqp-twice-the-soda}

At the start of the chapter you wrote down a prediction. Same acid, twice the soda: does the glass lose twice as much? Work it out with @eq:eqp-xi-max. The first glass has 10.0 g of soda and 7.62 g of acid. Both allow $\xi = \qty{39.7}{mmol}$. In the second glass the soda allows 79.4 mmol, but the acid still allows 39.7 and no more. The reaction stops where it stopped before. @fig:eqp-who-stops-first compares the two, and a third glass.

::: figure fig:eqp-who-stops-first {fig=p2-01-who-stops-first width=1}
How far each powder would let the reaction go, for three glasses. The shorter bar of a pair decides, and the dashed line marks it. Twice the soda does not move it.
:::

So the second glass gets lighter by the same 5 grams, and 10 g of soda stay in the water. If you wrote "twice as much", you are in good company. The thought behind it is that more powder gives more gas. It is true as long as the thing that you add is the one that runs out. For one of the three glasses more soda does help. Which one is it?

## More than itself {#sec:eqp-petrol}

One more number, and it surprises many people. A car burns 1 kg of petrol, which is about 1.4 litres. How much carbon dioxide comes out of the exhaust pipe? It cannot be more than 1 kg, or can it?

::: example ex:eqp-petrol (One kilogram of petrol)
Petrol is a mixture. Let octane, $\ce{C8H18}$, stand for it:
$$ \ce{2C8H18 + 25O2 -> 16CO2 + 18H2O} $$
One kilogram is $\qty{1000}{g} / \qty{114.232}{g/mol} = \qty{8.754}{mol}$. The equation takes two octane each time, so
$$ \xi = \frac{\qty{8.754}{mol}}{2} = \qty{4.377}{mol}. $$
The carbon dioxide is
$$ 16 \times \qty{4.377}{mol} \times \qty{44.009}{g/mol} = \qty{3082}{g}. $$
:::

That is three times the mass of the petrol. Has the law of the first section failed? Ask what else went in. The oxygen came from the air, and nobody paid for it at the pump. It weighs 3.50 kg, as @fig:eqp-octane-to-co2 shows. Each carbon atom with a mass of 12 leaves the engine with two oxygen atoms of 16 each.

::: figure fig:eqp-octane-to-co2 {fig=p2-01-octane-to-co2 width=1}
Above, the masses that go into the engine and that come out, for 1 kg of octane. Below, the same fuel in a bottle beside its carbon dioxide at 25 °C and 1 bar, drawn to one scale. The volume of the fuel is from its density, 0.70 g/mL [@pubchem2026].
:::

You do not see this mass and you do not feel it, because it leaves as a gas without a colour. It is the glass on the kitchen scale once more. Only the numbers are larger.

::: check chk:one-number-runs-it
1. Ammonia forms by $\ce{N2 + 3H2 -> 2NH3}$. You start with 1.0 mol of $\ce{N2}$, 2.0 mol of $\ce{H2}$ and no ammonia. What is there at $\xi = \qty{0.5}{mol}$? How large can $\xi$ get?
2. In @fig:eqp-extent-lines, why do the lines of soda and carbon dioxide cross exactly in the middle?
3. Answer the question under @fig:eqp-who-stops-first: which glass gives more gas when you add more soda? How much more soda can it use?
4. A friend uses $\ce{C8H18 + 12.5O2 -> 8CO2 + 9H2O}$ for the petrol. What is her $\xi$ for 1 kg, and what is her mass of $\ce{CO2}$?
5. Could $\xi$ be negative? Think of a vessel in which there are only products at the start.
:::

You can now compute the largest extent of any reaction with a pencil. The glass on the table came close to it. But look at what the calculation took for granted: that the reaction starts at all, and that it runs until something is used up.
