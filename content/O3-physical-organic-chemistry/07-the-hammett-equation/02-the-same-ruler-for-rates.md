---
title: The Same Ruler for Rates
---

The ruler comes from acids, and acids run to a balance. Now we lay it beside something else: how fast esters are cut by hydroxide. No law says that a ruler for a balance must fit a rate. So say first what would prove you wrong. If the guest acts on the two reactions in two unrelated ways, the points will be scattered over the whole sheet.

## Nine points {#sec:ham-nine-points}

The numbers belong to one reaction: ethyl benzoates with hydroxide in 85 % ethanol at 30 °C [@roberts1977]. The rate constants are given as $10^5 k$ in L/(mol s), and $k_0$ is the one of the ester without a guest, 81.7.

| Guest | σ from the acids | $10^5 k$ | $k/k_0$ | $\lg(k/k_0)$ |
| ------ | ------ | ------ | ------ | ------ |
| *p*-$\ce{OCH3}$ | −0.27 | 17.5 | 0.21 | −0.67 |
| *p*-$\ce{CH3}$ | −0.17 | 38.2 | 0.47 | −0.33 |
| *m*-$\ce{CH3}$ | −0.07 | 57.7 | 0.71 | −0.15 |
| none | 0 | 81.7 | 1 | 0 |
| *p*-$\ce{F}$ | 0.06 | 251 | 3.07 | 0.49 |
| *p*-$\ce{Cl}$ | 0.22 | 353 | 4.32 | 0.64 |
| *m*-$\ce{Cl}$ | 0.37 | 605 | 7.41 | 0.87 |
| *m*-$\ce{NO2}$ | 0.71 | 5,180 | 63.4 | 1.80 |
| *p*-$\ce{NO2}$ | 0.77 | 8,480 | 104 | 2.02 |

From the slowest to the fastest the factor is 485. Plot the last column over the second one (@fig:ham-line).

::: figure fig:ham-line {fig=o3-07-hammett-line-of-the-esters width=1 interactive=ham-take-a-point-away}
Nine measured points and the best line through them. The grey band shows where the line itself can lie, with a probability of 95 %. In the digital book you can take one point away and fit again.
:::

They are not scattered. They lie near a straight line. A change of the ring that makes the *acid* ten times as strong makes the *ester* three hundred times as fast, and this holds for guests that pull and guests that push, in *meta* and in *para*.

::: law law:ham-equation (Hammett equation) {lean="none: a regularity of measurements, not a theorem"}
For many reactions of molecules with a benzene ring, with guests in *meta* or *para*,
$$\lg\frac{k}{k_0} = \rho\,\sigma \qquad\text{or}\qquad \lg\frac{K}{K_0} = \rho\,\sigma,$$ {#eq:ham-equation}
where σ belongs to the guest and ρ to the reaction with its solvent and its temperature. This is the **Hammett equation**.
:::

::: definition def:ham-rho (Reaction constant) {lean="none: a definition, with nothing to prove"}
The **reaction constant** ρ is the slope of the line of $\lg(k/k_0)$, or of $\lg(K/K_0)$, over σ. For benzoic acids in water at 25 °C it is 1 by definition.
:::

For the nine esters the best line has the slope $\rho = 2.48 \pm 0.11$ (standard error, nine points, $R^2 = 0.985$). The book from which the numbers come has 2.43 [@roberts1977]. The two agree within the error. In this chapter a slope always has its error and the number of its points beside it.

One guest is 0.77 on the ruler, and the reaction multiplies it by 2.48. That is the whole equation. It splits the question "how fast?" into two questions that you can answer one at a time: *how strong is this guest?* and *how much does this reaction care?*

::: example ex:ham-nitro-ester
**What was measured, and what the line foretells.** *Take the book's slope 2.43 and its $\sigma_p = 0.78$ for the nitro group. How many times as fast as the plain ester should the nitro ester be? What was measured?*

*Solution.* $\lg(k/k_0) = 2.43 \times 0.78 = 1.90$, so $k/k_0 = 79$. The measured ratio is $8480/81.7 = 104$, for ethyl 4-nitrobenzoate against ethyl benzoate in 85 % ethanol at 30 °C.

*Check.* The two numbers differ by a factor of 1.3, and this is 0.12 in the logarithm. The points of the plot scatter about the line with a standard deviation of 0.12, so this is the usual size of a miss. A line of this kind foretells a factor of a hundred within a third of its value. It does not foretell more.
:::

::: example ex:ham-in-energy
**The same factor as an energy.** *How much lower is the pass of the nitro ester?*

*Solution.* $RT\ln 104 = 2.52 \times 4.64 = 11.7$ kJ/mol at 30 °C.

*Check.* A factor of ten is 5.8 kJ/mol at this temperature, and 104 is a little more than two factors of ten. The same guest lowered the minus of the acid by 4.4 kJ/mol. The pass of the ester feels the guest more than twice as much.
:::

## A line between two energies {#sec:ham-free-energy}

Why logarithms, and why a straight line? Behind each logarithm stands a Gibbs energy.

::: derivation der:ham-free-energy (What a straight line means) {lean="none: a rewriting of two known relations; the proportion itself is a finding"}
1. *Balance.* For the acids, $\Delta G^\circ = -RT\ln K$. The guest changes it by $\delta\Delta G^\circ = -RT\ln(K/K_0) = -RT\ln 10 \cdot \sigma$.
2. *Rate.* For the esters, $\Delta G^\ddagger$ and $k$ belong together by @law:pas-eyring. The factors in front are the same for all nine esters and drop out of the ratio, so $\delta\Delta G^\ddagger = -RT\ln(k/k_0)$.
3. *Together.* If the plot is a line, $\ln(k/k_0) = \rho\ln(K/K_0)$. At one temperature this gives
$$\delta\Delta G^\ddagger = \rho\,\delta\Delta G^\circ.$$ {#eq:ham-lfer}
:::

A Hammett line says: whatever the guest does to the energy of the acid's balance, it does ρ times as much to the energy of the pass. The first two steps are thermodynamics and are safe. The third one is not. No law forces two different reactions to share their energy changes in a fixed proportion. It is found, and sometimes it is not found.

::: definition def:ham-linear-free-energy (Linear free-energy relation) {lean="none: a definition, with nothing to prove"}
A **linear free-energy relation** is a straight line between the changes of Gibbs energy in two series of reactions, when the same small change is made in both. "Free energy" is an older name of the Gibbs energy.
:::

You will meet two more members of this family: Winstein's line for solvents in Chapter 11, and Brønsted's line for acids and bases as helpers in Chapter 12.

## What the slope says {#sec:ham-read-the-slope}

Now comes the reason for which people still draw these plots. The slope tells what happens to the charge near the ring on the way to the pass.

::: figure fig:ham-three-views {fig=o3-07-three-views-hammett width=1}
Three views. What one sees: some flasks are ready sooner. What the particles do: a minus builds up beside the ring, and a pulling guest helps to carry it. What we write: a line with a slope.
:::

Think of the attack on the ester. Hydroxide brings a minus, and at the pass a part of it is on the oxygen atom of the C=O group, one carbon away from the ring (@fig:ham-charge-builds). A guest that pulls makes this easier. So the pulling guests are fast, the pushing ones are slow, and the slope is positive.

::: figure fig:ham-charge-builds {fig=o3-07-charge-builds-near-the-ring width=1}
The start and the pass for two esters. At the pass the minus is near the ring, and the nitro group lowers it by 11.7 kJ/mol. The two starts are drawn at one height, so the picture has only the difference.
:::

- **The sign.** A positive ρ says that the place near the ring gets *richer* in electrons between the start and the pass: a minus builds up, or a plus goes away. A negative ρ says that it gets *poorer*. A ρ near zero says that nothing changes there, or that two changes cancel.
- **The size.** Compare it with the acids, where $\rho = 1$ stands for a full minus on a COO⁻ group in water. A larger number means more charge, or a charge nearer to the ring, or a solvent that does less to calm the charge.

::: figure fig:ham-five-slopes {fig=o3-07-slope-as-a-question width=1}
Five slopes, drawn as a model. Each one asks the same question about the place near the ring. The number is the slope ρ.
:::

The word "or" stands in the second point three times, and it stands there for a reason. The slope is one number, and it cannot separate three causes. This is the most common mistake with a Hammett plot: somebody reads the slope as an amount of charge (@mis:ham-rho-is-charge).

@fig:ham-rho-ladder has ten slopes from the same book. Look at the pairs.

::: figure fig:ham-rho-ladder {fig=o3-07-rho-ladder width=1}
Slopes of ten reactions [@roberts1977]. Above zero the place near the ring gets richer in electrons, and below zero it gets poorer.
:::

Most of these substances harm a person, and they stay on paper here [@pubchem2026]. Aniline is a poison that also goes through the skin. Benzoyl chloride burns the skin and the eyes, and diphenylmethyl chloride irritates them. Iodoethane is harmful, and it may cause allergy or asthma when it is breathed in. Methanol is a poison and catches fire easily. Acetone and ethanol, the liquids of the tables, catch fire easily too.

*Benzoic acid and phenylacetic acid.* Both end as a COO⁻ group with a full minus. In phenylacetic acid a $\ce{CH2}$ group stands between it and the ring. The slope falls from 1.00 to 0.49 (@fig:ham-far-less). The charge is the same, the distance is not. One $\ce{CH2}$ takes about half of the news away.

::: figure fig:ham-far-less {fig=o3-07-far-from-the-ring-less-slope width=1}
The lines of two families of acids, drawn from their slopes. One $\ce{CH2}$ group more between the ring and the charge halves the slope.
:::

*Phenols.* A phenol has its OH group on the ring itself. Phenol is a solid that burns the skin and is a poison that goes through it [@pubchem2026]. When it gives its proton to water, the minus sits beside the ring and partly in it. The slope is 2.11.

*Two reactions in which nitrogen gives its pair.* When an aniline attacks an acyl chloride, the nitrogen atom on the ring gives electrons away and gets a plus. The slope is −2.78. When the ion of an aniline, with its plus, gives a proton to water, the plus goes away: +2.77.

*The largest slope of the list*, −5.09, belongs to a chloride that loses its chlorine and leaves a full plus on the carbon atom between two rings. One guest changes the rate enormously. A methoxy group in *para* would give, with σ, a factor of $10^{5.09 \times 0.27} = 24$. Is σ still the right number for such a guest? This is the subject of the next section.

## The same esters with acid {#sec:ham-acid}

Esters are cut by water with an acid as a helper, too (@sec:acy-with-acid). Take the same esters and change only the helper. What will the slope be? The slow step is again an attack on the C=O carbon, so a pulling guest should help. But before that, the C=O oxygen must take a proton, and a pulling guest makes this harder. Two effects, and they point against each other.

::: example ex:ham-acid-says-zero
**A slope of nothing.** *In acetone with water and a strong acid at 100 °C the constants are, in $10^{-5}$ L/(mol s): no guest 9.44, p-$\ce{CH3}$ 8.31, p-$\ce{Cl}$ 8.75, p-$\ce{Br}$ 8.64, m-$\ce{NO2}$ 8.64 [@nbs1951]. What is ρ?*

*Solution.* All four guests give a constant between 0.88 and 0.93 of the plain one. The logarithms are 0, −0.06, −0.03, −0.04 and −0.04, while σ runs from −0.17 to 0.71. The best line has $\rho = 0.00 \pm 0.04$ (five points).

*Check.* The nitro group in *meta* makes the reaction with hydroxide 63 times as fast. Here it does nothing that one could see. $R^2$ is 0.00 as well, and this is no sign of a bad experiment. A flat line has nothing to explain.
:::

::: figure fig:ham-acid-zero {fig=o3-07-acid-gives-zero width=1}
One family of esters, two helpers. With hydroxide the line is steep. With acid it is flat. The two sets were measured in different solvents and at different temperatures, so compare the slopes and not the heights.
:::

This is a strong result (@fig:ham-acid-zero). The two ways of cutting an ester give the same products from the same ester. A chemist who saw only the products would call them one reaction. The slope says at once that the ring feels two different things. And notice what the flat line does *not* say. It does not say "no charge". It fits a mechanism in which two effects cancel, and it would also fit one in which the ring never notices anything.

## A guest from outside {#sec:ham-amino}

A line is worth something when it says what will be measured next. The amino group in *para*, $\ce{NH2}$, was not among our nine. It has $\sigma_p = -0.66$, far to the left of all the points.

::: example ex:ham-amino
**The amino ester.** *In acetone with water at 25 °C the plain ester has $k = 2.87 \times 10^{-3}$ and ethyl 4-aminobenzoate has $8.40 \times 10^{-5}$ L/(mol s) [@nbs1951]. How many times slower is it? What does the line of the nine foretell?*

*Solution.* Measured: $2.87 \times 10^{-3}/8.40 \times 10^{-5} = 34$ times slower. Foretold: $2.48 \times 0.66 = 1.64$, so $10^{1.64} = 43$ times slower.

*Check.* The difference is 0.10 in the logarithm, no more than the usual miss. But the forecast went outside the range of the points, and it used a slope from another solvent. It could have failed.
:::

::: figure fig:ham-amino {fig=o3-07-amino-against-the-line width=1}
The amino ester (open ring) far to the left of the nine esters, with the line drawn on. It comes from another solvent and another temperature.
:::

In this other solvent the *para* nitro ester is 85 times as fast as the plain one, and not 104 times. So say "104 times in 85 % ethanol at 30 °C", never "104 times".

::: figure fig:ham-check-slope {fig=o3-07-check-read-a-slope width=1}
Three plots for @chk:ham-slopes, drawn as a model.
:::

::: check chk:ham-slopes
1. Read the slope of each line in @fig:ham-check-slope. In which reaction does the place near the ring get poorer in electrons?
2. The oxygen atom of a phenoxide attacks iodoethane. The slope is −0.99. Explain the sign.
3. The acids are measured in alcohol with water, and the slope against σ is 1.25. What does the number say about the solvent?
4. A flat line, $\rho = 0.0 \pm 0.1$. Write two mechanisms in words that both fit it.
5. A paper has $\rho = 2.5$ and does not give an error. Which two things do you ask the author?
:::
