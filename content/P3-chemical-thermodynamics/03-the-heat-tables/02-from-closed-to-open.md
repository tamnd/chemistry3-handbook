---
title: From Closed to Open
---

One gram of naphthalene burns, and then another one. The first time it is in a steel vessel that cannot grow. The second time it is under a free lid, with the weight of the air on it. Start and end have the same temperature. Do the two give the same heat?

## A lid that gives way {#sec:tab-two-vessels}

@fig:tab-closed-free has both. Naphthalene is $\ce{C10H8}$, and it burns by $\ce{C10H8(s) + 12O2(g) -> 10CO2(g) + 4H2O(l)}$. Twelve moles of gas go in, and ten come out. In the steel this only changes the pressure. Under the free lid the gas needs less room at the end, so the lid sinks. The air pushes it down, and this push is work on the gas.

::: figure fig:tab-closed-free {fig=p3-03-closed-and-free width=1}
The same burning in steel and under a free lid, both back at 25 °C. In the steel nothing moves, so all the energy leaves as heat. The lid sinks, and the work of the air comes out as heat too.
:::

You know the account from the last chapter: $\Delta U = q + w$. In the steel there is no work, so the heat at constant volume is $\Delta U$. Under the lid the work of the air goes into the system. The end is the same, so this extra energy must also go out as heat. The open vessel gives a little *more* heat, and we call its heat $\Delta H$ (@def:hea-enthalpy).

How much is a little? Count the gas.

## Count the gas {#sec:tab-count-gas}

::: derivation der:tab-u-to-h (From the closed vessel to the open one) {lean="none: a difference of two sums with the ideal gas law; the model is physics"}
The enthalpy is $H = U + pV$. For a reaction with its start and end at the same temperature,
$$ \Delta H = \Delta U + \Delta(pV). $$
What is $pV$? For an ideal gas it is $nRT$. For a solid or a liquid it is so small that we leave it out, and the next heading looks at the mistake. So only the gases count. $T$ is the same before and after, and
$$ \Delta(pV) = n_\text{after}RT - n_\text{before}RT = RT\,\Delta n_\mathrm{gas}. $$
Together:
$$ \Delta H = \Delta U + RT\,\Delta n_\mathrm{gas}. $$ {#eq:tab-u-to-h}

*But wait.* In the steel the pressure changes, and a table is for 1 bar. Does it matter? For an ideal gas, no. Its $U$ and its $H$ depend on the temperature and not on the pressure. For real gases at 30 atmospheres it matters a little, and this is step 4 of @fig:tab-steps.

*Three checks.* No change in the gas gives $\Delta H = \Delta U$. More gas after the reaction gives a $\Delta H$ above $\Delta U$, because the system has to push the air away. And the unit of $RT$ is J/mol, so everything fits.
:::

At 25 °C $RT$ is 2.479 kJ/mol. Keep this number: *two and a half kilojoules for each mole of gas*. A heat of burning has hundreds or thousands. @fig:tab-count has five reactions, and you can count each line on your fingers.

::: figure fig:tab-count {fig=p3-03-count-the-gas width=1}
Five reactions and their gas. Only the substances with (g) count. The last column is $RT\,\Delta n_\mathrm{gas}$ at 25 °C.
:::

The reaction to ammonia loses half of its gas and has a small heat. So here the step is five percent. For methane it is half a percent. For carbon it is nothing at all. In @fig:tab-bars you can see how little the two heats differ, and why a chemist who works to one percent often forgets to say which one she means. A table may not forget it.

::: figure fig:tab-bars {fig=p3-03-u-and-h-bars width=1}
$\Delta U$ and $\Delta H$ for the five reactions. On this scale the two bars of a pair are almost the same, and you need a ruler to tell them apart. Computed with @eq:tab-u-to-h from the enthalpies in [@wagman1968; @cox1989].
:::

## Did we lose the solids? {#sec:tab-solids}

We left out $pV$ of the solids and liquids. Is that honest? Compute one. A mole of water has 18 mL. At 1 bar its $pV$ is $\qty{1.0e5}{Pa} \times \qty{1.8e-5}{m^3} = \qty{1.8}{J}$. A mole of gas has 2479 J. @fig:tab-condensed has one more, a stone. The mistake is one part in a thousand of a correction that is small already.

::: figure fig:tab-condensed {fig=p3-03-condensed-hardly-matters width=0.95}
$pV$ of one mole at 1 bar and 25 °C. The gas has many hundred times as much as the water or the stone. Volumes from [@robie1995].
:::

So you may drop them at pressures around that of the air. At the bottom of the sea, or in the factory of Chapter 13, you would look again.

## Benzoic acid goes into the table {#sec:tab-benzoic}

Now you have all five steps. Let us take the best number and walk the whole stair.

::: example ex:tab-benzoic-acid (From one gram to a line in the table)
*Inside the border:* the sample, the oxygen and all that they become. *Across it:* heat only, because the steel does not move.

Jessup burned benzoic acid in 1942. Steps 1 to 3 are done in his number: one gram gives 26.433 kJ in the vessel, in joules of today [@jessup1942]. The molar mass is 122.12 g/mol.

- *For one mole.* $\qty{26.433}{kJ/g} \times \qty{122.12}{g/mol} = \qty{3228.0}{kJ/mol}$. The heat goes out, so $\Delta U = \qty{-3228.0}{kJ/mol}$ in the vessel.
- *Step 4, the standard state.* The gases are pressed together, some carbon dioxide is dissolved, and there is a little water from the start. Jessup worked out what this does: it makes the heat larger by 2.4 kJ/mol. Take it off, and $\Delta U^\circ = \qty{-3225.6}{kJ/mol}$.
- *Step 5, the open vessel.* $\ce{C7H6O2(s) + 7.5 O2(g) -> 7CO2(g) + 3H2O(l)}$ has $\Delta n_\mathrm{gas} = 7 - 7.5 = -0.5$. So the standard heat of burning in the open vessel is
$$ -\qty{3225.6}{} - \qty{0.5}{} \times \qty{2.479}{} = \qty{-3226.8}{kJ/mol}. $$
- *Into the table.* The carbon dioxide and the water are in the table already. With @eq:hea-formation the formation value of the acid is
$$ 7 \times (\qty{-393.51}{}) + 3 \times (\qty{-285.83}{}) + \qty{3226.8}{} = \qty{-385.3}{kJ/mol}. $$

Somebody who forgets step 4 finds −382.9, which is 2.4 kJ/mol off. That is why you can meet two values for this acid in books.
:::

In @exr:hea-new-row of P2 the same paper gives −385.1. Why not −385.3? There the moles are not counted on the balance. Jessup caught the carbon dioxide and weighed it, and that gives a slightly larger heat. The two ways differ by 0.15 kJ/mol, and his own error is 0.32. So both numbers are right as far as anybody can tell.

::: check chk:tab-rt
1. @fig:tab-check-sign has two reactions in boxes with a free lid. In which one does the lid rise? Which is larger there, $\Delta H$ or $\Delta U$?
2. Hydrogen burns to liquid water, $\ce{H2(g) + 1/2 O2(g) -> H2O(l)}$, with $\Delta H^\circ = -285.83$ kJ/mol. What would a steel vessel measure for one mole?
3. The same, but the water stays steam. What is $\Delta n_\mathrm{gas}$ now?
4. A friend computes $\Delta n = 7 + 3 - 7.5 = 2.5$ for benzoic acid. What went wrong?
:::

::: figure fig:tab-check-sign {fig=p3-03-check-sign-of-rt width=1}
For @chk:tab-rt. Two reactions, each before and after, at the same temperature and the same pressure.
:::

One line of the table is done. It took a paper of more than twenty pages. But look at what we used on the last step: the lines for carbon dioxide and water. Where do *they* come from? And what happens to our new line if one of them is wrong?
