---
title: One bar or one mole
---

Your program has printed a $G$. For how much gas in how much room? This last step has no quantum mechanics in it at all. It has one logarithm, and people get its sign wrong all the time.

## A mole in two rooms {#sec:ens-two-rooms}

The entropy of flight has the pressure in it, as you see in @eq:ens-fly. Programs for gases take 1 bar, and several take 1 atm. A chemist with a solution counts in moles per litre. So which room does a mole get?

::: figure fig:ens-a-mole-in-two-rooms {fig=q2-06-a-mole-in-two-rooms width=1}
The same number of molecules in two rooms at 298.15 K. At 1 bar a mole of gas fills 24.79 litres. At 1 mol/L it has one litre. In the smaller room each molecule has fewer places, so the entropy is lower and $G$ is higher.
:::

::: derivation der:ens-standard-state (From 1 bar to 1 mol/L) {lean="none: it puts numbers into the entropy of flight, and P6 has the formula"}
1. A mole of thin gas at the pressure $p$ fills $V = RT/p$. With $T = \qty{298.15}{K}$ and $p = \qty{1}{bar}$ this is 24.79 litres.
2. We press it into one litre and hold the temperature. The energy of a thin gas does not change, and neither does $H$.
3. The number of places for each molecule falls by the factor 24.79. The turning and the shaking do not notice the walls. So $\Delta S = -R\ln 24.79$.
4. $G = H - TS$, and therefore
$$ G(\qty{1}{mol/L}) - G(\qty{1}{bar}) = RT\ln \qty{24.79}{} = \qty{7.96}{kJ/mol} \quad\text{at 298.15 K.} $$ {#eq:ens-litre}
:::

::: example ex:ens-litre (Bar and atmosphere)
One atmosphere is 1.01325 bar, so a mole fills $24.79/1.01325 = \qty{24.47}{L}$.
$$ RT\ln \qty{24.47}{} = \qty{2.479}{kJ/mol}\times \qty{3.1973}{} = \qty{7.93}{kJ/mol}. $$

*Look back.* From 1 bar it is 7.96 and from 1 atm 7.93 kJ/mol. The step between bar and atmosphere is only $RT\ln 1.01325 = \qty{0.03}{kJ/mol}$. The documents of GoodVibes print the step from 1 atm to 1 mol/L as 1.89 kcal/mol [@goodvibes2026]. Our 7.93 kJ/mol are 1.895 kcal/mol, so the two differ by less than a hundredth.
:::

## Count the molecules {#sec:ens-count-molecules}

The step is the same for each mole of gas, whatever the gas is. So in a reaction it matters only how the *number* of molecules changes. We write $\Delta n$ for the moles of product minus the moles of reactant.

::: law law:ens-change-of-state (Change of the standard state) {lean="none: it counts moles and uses one logarithm of the derivation"}
At 298.15 K,
$$ \Delta G(\qty{1}{mol/L}) = \Delta G(\qty{1}{bar}) + \Delta n\times\qty{7.96}{kJ/mol}. $$ {#eq:ens-change}
:::

When two become one, $\Delta n = -1$, and the reaction looks *better* at 1 mol/L by 7.96 kJ/mol. This makes sense: in the small room the partners meet more often. When one falls apart into two, the smaller room is worse for it. For $\ce{CO + H2O -> CO2 + H2}$ nothing changes, because two go in and two come out.

::: figure fig:ens-two-become-one {fig=q2-06-two-become-one width=1}
Two molecules join, for a reaction invented for this figure. Each of the free molecules climbs by 7.96 kJ/mol when it goes from 1 bar to 1 mol/L. The pair climbs by the same amount once. So $\Delta G$ falls by 7.96 kJ/mol.
:::

::: figure fig:ens-check-sign-of-seven {fig=q2-06-check-sign-of-seven width=1}
Three reactions in a gas, for the second question.
:::

## Into the water {#sec:ens-into-water}

Chapter 8 puts molecules into water. The tables of that step mostly say "1 mol/L in the gas to 1 mol/L in water": the molecule goes from a litre of gas into a litre of solution, and nothing else changes. Your $G$ for the gas belongs to 1 bar. So one arrow is missing.

::: figure fig:ens-gas-to-water-arrow {fig=q2-06-gas-to-water-arrow width=1}
Four arrows for a reaction in water. Above: the gas, first at 1 bar, then at 1 mol/L. Below: the same molecules in water at 1 mol/L. The way over the gas and the direct way end at the same place, so the numbers of the arrows add up.
:::

Leave the arrow out, and each molecule is wrong by 7.96 kJ/mol. In a reaction with $\Delta n = 0$ you will never notice. In a reaction where two become one it is a factor of 24.79 in the constant.

A liquid has a room of its own. Pure water has 55 moles in a litre, and a mole that has 1/55 litre is not the gas of one litre. Then one more logarithm comes, and P3 has the rules for it.

::: pitfall pit:ens-twice (The step taken twice)
Some programs change the standard state for you when you ask for a solvent, some do it only with a keyword, and some never do it. If you add 7.96 to a number that has it already, the error is as large as if you had forgotten it. Look for the pressure or the concentration in the output, and write it beside each $G$.
:::

::: check chk:one-bar-or-one-mole
1. You have $\Delta G = \qty{-5.0}{kJ/mol}$ at 1 bar and 298.15 K for $\ce{A + B -> C}$. What is it at 1 mol/L? Is the pair more or less favoured?
2. @fig:ens-check-sign-of-seven has three reactions. Which sign has the change for each when you go from 1 bar to 1 mol/L?
3. Somebody says that $K_p$ changes when you change from bar to atmosphere, so chemistry depends on units. What do you answer?
:::
