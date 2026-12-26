---
title: The Cycle
---

Water says one thing and the gas says another. Which of them is right? Both are. Between the two lies what the solvent does, and that can be computed. We need no new law for it. The old one is enough: a Gibbs energy does not depend on the way.

## Round the corner {#sec:sup-cycle}

An acid in a liquid gives its proton to the liquid. That is the direct way. Now go round the corner. First pull the molecule HA out of the liquid into the gas. Then take it apart there. Then put the proton and the anion back into the liquid.

::: figure fig:sup-cycle {fig=o3-04-acid-cycle width=1}
Two ways from the whole acid in the liquid to its two ions in the liquid. The lower way is the one of the flask. The upper way goes through the gas. Both must cost the same.
:::

::: law law:sup-solvent-cycle (The cycle of an acid) {evidence=lab:sup-one-acid-three-places lean="none: the law of Hess for Gibbs energies, from P2"}
Let $\Delta G_\mathrm{s}(\mathrm{X})$ be the Gibbs energy that is set free or needed when X goes from the gas into the solvent. Then
$$ \Delta G^\circ(\text{liquid}) = \Delta G_\mathrm{acid} + \Delta G_\mathrm{s}(\ce{H+}) + \Delta G_\mathrm{s}(\ce{A-}) - \Delta G_\mathrm{s}(\ce{HA}), $$ {#eq:sup-cycle}
and $\Delta G^\circ(\text{liquid}) = RT\ln 10 \times \mathrm{p}K_\mathrm{a}$ in this liquid.
:::

The values $\Delta G_\mathrm{s}$ of ions are large and negative. That is how 1573 kJ/mol for methanol in the gas shrinks to 88 in water: the liquid pays nearly all of it back, first of all for the proton. But how large is the share of the proton, and how large is that of the anion? You cannot take one ion by itself out of a liquid and weigh it, and tables that split the sum have made an extra assumption.

There is a way around this trouble, and it is the most useful step of the chapter. *Compare two acids in the same liquid.* The proton is the same in both sums, so it drops out:
$$ \qty{5.71}{kJ/mol} \times (\mathrm{p}K_1 - \mathrm{p}K_2) = \delta\Delta G_\mathrm{acid} + \delta\Delta G_\mathrm{s}(\ce{A-}) - \delta\Delta G_\mathrm{s}(\ce{HA}). $$ {#eq:sup-difference}
Here δ means "acid 1 minus acid 2" each time. On the left stands what the flask says, and the first term on the right is what the gas says. The rest is the solvent.

::: example ex:sup-alcohols-turn (What the solvent did to the alcohols)
*In DMSO methanol has 29.0 and* tert*-butanol has 32.2. In the gas,* tert*-butanol is ahead by 26 kJ/mol, in a paper that has measured both [@deturi1999]. How much better does DMSO hold methoxide than the anion of* tert*-butanol?*

*Solution.* In DMSO methanol leads by $3.2 \times 5.71 = 18$ kJ/mol. In the gas it is behind by 26. To turn −26 into +18, the solvent must hold methoxide better by $26 + 18 = 44$ kJ/mol.

*In water.* Methanol leads by $3.7 \times 5.71 = 21$ kJ/mol. So water holds methoxide better by $26 + 21 = 47$ kJ/mol.

*How sure is this?* We have mixed a heat from the gas with Gibbs energies from the liquids, and we have taken the two neutral alcohols as equally well held. For water the second point can be tested. From the constants of the two vapours over water [@linstrom2026] methanol is held better by 2.5 kJ/mol, and this makes 47 into 50. Other papers have 23 and 29 kJ/mol for the gas. So say "40 to 50 kJ/mol" and not "44.2".
:::

::: figure fig:sup-turns {fig=o3-04-solvent-turns-the-order width=1}
The two anions in the gas, in DMSO and in water, each measured from its own alcohol. In the gas the big one lies lower. Both liquids pull the small one down by more, and the order turns.
:::

Now compare the two results of the example, 44 and 47. They are nearly the same! And yet water has an OH and DMSO has none. In Section 4.2 the hydrogen bond was everything, and here it seems to make no difference. How can that be?

Both sentences are right, because they are about two questions. *Water against DMSO* asks what the hydrogen bond is worth, and it is worth nearly the same for both anions: their shifts are 13.5 and 13.0 units. *Small against big* asks how near a solvent of any kind can come to the minus. In the anion of *tert*-butanol three methyl groups stand in the way (@fig:sup-turns). It is the bulk that decides here. A model with two balls shows that no more is needed: a charge in a ball of 2.0 Å gains 343 kJ/mol in water, and one in a ball of 2.3 Å gains 298. A third of an ångström is worth 45 kJ/mol.

So here is the answer to the question on the first page. The water did not make methanol better. It holds the small anion so well that the big one falls behind.

## Bond, electron, solvent {#sec:sup-three-costs}

The cycle can go one step further back. In the gas an acid can also be taken apart in three steps. Break the bond, and you have two atoms. Take the electron from the hydrogen atom. Give it to the other atom. So
$$ \Delta H_\mathrm{acid} = D(\ce{H-A}) + E_\mathrm{i}(\ce{H}) - E_\mathrm{ea}(\ce{A}). $$ {#eq:sup-three-costs}
The middle term, 1312 kJ/mol, is the same for each acid in the world. What differs is the bond $D$ and the energy that A sets free when it takes an electron, its [[electron-affinity]] $E_\mathrm{ea}$. For the four acids of the halogens everything has been measured [@linstrom2026]. (Hydrogen fluoride can kill when it touches the skin, is swallowed or is breathed in [@pubchem2026].)

| Acid | Bond | + 1312 − electron | = in the gas | Measured | p$K_\mathrm{a}$ |
| ------ | ------ | ------------ | ------------ | ------------ | ------ |
| HF | 571 | −328 | 1555 | 1555 | 3.2 |
| HCl | 432 | −349 | 1395 | 1395 | −7.3 |
| HBr | 366 | −325 | 1354 | 1354 | −9.8 |
| HI | 298 | −295 | 1315 | 1315 | −10.3 |

All numbers but the last column are in kJ/mol. The sums and the measured values agree to within 1 kJ/mol. This is how the ladder of Section 4.3 gets its feet on the ground.

::: figure fig:sup-costs {fig=o3-04-three-costs-of-an-acid width=1}
Three costs of four acids, each measured from hydrogen iodide. The bond makes HF weak. The electron helps it a little. Water helps it much more, and still not enough. The three bars of HF add up to 80 kJ/mol and not to 77, because the first two are heats and the third is a Gibbs energy.
:::

Many people say that HF is weak *because fluorine holds on so tightly*, or that HF should be strong *because fluorine is so greedy*. The columns tell you what each argument is worth. The electron goes to fluorine and to iodine at nearly the same gain, 328 and 295. The bond differs by 272. So in the gas HF is far behind HI, by 236 kJ/mol of Gibbs energy. Then comes the water. It holds the small fluoride ion much better than the big iodide ion, and it gives 159 back. What is left is 77 kJ/mol, and that is 13.5 units: 3.2 against −10.3. P2 showed the bond (@ex:pro-hf-hi). Now you know the other two.

## One water molecule at a time {#sec:sup-one-water}

Between the gas and the liquid there is a no man's land, and one can walk into it step by step. Let one water molecule come to an ion in the gas and measure the heat. Then let the next one come.

::: figure fig:sup-half {fig=o3-04-half-solvated width=1}
The heat that each new water molecule sets free when it comes to an ion in the gas [@linstrom2026]. The dashed line is the heat that a molecule sets free when it joins liquid water.
:::

The first water at hydroxide sets 113 kJ/mol free, more than four times as much as one hydrogen bond in ice. At methoxide it is about 100, and at the larger chloride ion about 60. Then the numbers fall. The first molecules have taken the best places, and they push at each other. When do they stop being special? A molecule that joins liquid water sets 44.0 kJ/mol free (@ex:sti-surface-molecule). Chloride reaches this line with the fourth water, methoxide soon after the fourth, and hydroxide with the seventh. From there on, the next molecule gains nothing more from the ion than from any other water.

So the great part of the help comes from the first handful of molecules. You can hold such an ion in your hand in the web edition (@fig:sup-shell).

::: figure fig:sup-shell {fig=o3-04-solvent-shell-turn width=1 interactive=solvent-shell-turn}
Methoxide with three water molecules. Each of them points one hydrogen atom at the oxygen atom with the minus. The model was built by hand, with a distance of 1.7 Å between H and O. Turn it and look for the side where a fourth one would find room. In the web edition you can add that one, or take all of them away.
:::

::: pitfall pit:sup-not-one-ion (What the cycle cannot tell)
The cycle gives you sums and differences. "Water holds methoxide with 400 kJ/mol" is a sentence that no cycle can give you, because the proton is always in the same sum. If a table has such a value, look for the line that says which value was chosen for the proton. Two tables with two choices differ by the same amount in every row.
:::

::: figure fig:sup-check-cycle {fig=o3-04-check-the-cycle width=1}
Two acids in one liquid, with one number missing, for @chk:sup-cycle.
:::

::: check chk:sup-cycle
1. Which number is missing in @fig:sup-check-cycle?
2. In which direction does the order of two acids move, when you go from the gas to a liquid and the anion of the first one is much smaller?
3. Why does the ionization energy of hydrogen never explain why one acid is stronger than another one?
4. A friend says: "In water HF is a weak acid because fluoride is badly held by water." Which column of the table answers him?
:::
