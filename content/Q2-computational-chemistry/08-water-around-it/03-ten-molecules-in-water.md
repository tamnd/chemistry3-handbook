---
title: Ten molecules in water
---

A model for a solvent is only as good as its agreement with a flask. In this section you put computed values beside measured ones, with the same standard state on both sides. Then you can say which kind of molecule goes wrong, and on which side.

## One litre here, one litre there {#sec:sur-hydration}

What does a flask measure? Close a bottle that is half water and half air, and add a little acetone. Wait until nothing changes, and measure how much of it is in one litre of the air and how much in one litre of the water. That is all. The ratio of the two is an equilibrium constant without units, and it has a Gibbs energy.

::: definition def:sur-hydration (Gibbs energy of hydration) {lean="none: a definition, with nothing to prove"}
The *Gibbs energy of hydration* $\Delta G_\mathrm{hyd}$ of a substance belongs to the step
$$ \text{X (gas, \qty{1}{mol/L})} \longrightarrow \text{X (in water, \qty{1}{mol/L})}. $$
Both sides have the same concentration, and in the water each molecule meets only water. It gives the ratio of the concentrations at equilibrium:
$$ \frac{c(\text{water})}{c(\text{gas})} = \mathrm{e}^{-\Delta G_\mathrm{hyd}/RT}. $$ {#eq:sur-hydration}
:::

A negative value says that the substance goes into the water. At 25 °C each 5.7 kJ/mol is a factor of ten.

::: example ex:sur-ratio (Acetone and methane over water)
*The measured values are −15.9 kJ/mol for acetone and +8.4 kJ/mol for methane [@freesolvfile2017]. How do the two divide themselves between a litre of water and a litre of air?*

*Acetone.* $\mathrm{e}^{15.9/2.479} = 610$. A litre of water holds about 600 times as much as a litre of the air above it.

*Methane.* $\mathrm{e}^{-8.37/2.479} = 0.034$. A litre of water holds one thirtieth of what the litre of gas holds.

*And yet.* The two values are only 24 kJ/mol apart. That is about one hydrogen bond, and it makes a factor of 18,000.
:::

Now the trap. Many tables do not take 1 mol/L for the gas. They take 1 bar. A gas at 1 bar and 25 °C has only 0.040 mol/L. To press it together to 1 mol/L costs $RT\ln 24.8 = \qty{7.96}{kJ/mol}$, as you learned in Chapter 6. So the same measurement has two numbers:

$$ \Delta G(\text{from \qty{1}{bar}}) = \Delta G_\mathrm{hyd} + \qty{7.96}{kJ/mol}. $$ {#eq:sur-bar}

::: figure fig:sur-gas-litre-or-bar {fig=q2-08-gas-litre-or-bar width=1}
Two starting points and one end. The step from the thin gas of 1 bar is longer by 7.96 kJ/mol than the step from the dense gas of 1 mol/L. Methane is drawn to scale.
:::

If you compare a computed value of one kind with a measured value of the other kind, you find an "error" of 8 kJ/mol that is no error of the model. It is larger than most errors in this section. So write the standard state beside each number.

What does a program print? Look back at @alg:sur-circle. The molecule stands still, once in empty space and once in the body, and the program takes the difference. Nothing moves, so nothing is pressed together. That is a step from a litre to a litre, and it belongs beside $\Delta G_\mathrm{hyd}$ with 1 mol/L on both sides. The free moving about of the molecule is the same on both sides and drops out.

## The table {#sec:sur-table}

Our data folder has twelve small molecules. Two of them, ethane and acetic acid, are kept back for the lab. The other ten are here. Several of them are dangerous to handle, and here we use only their names and numbers. Benzene causes leukemia [@ncibenzene2024], and methanol can make a person blind [@njmethanol2016]. The vapour of toluene acts on the nerves [@njtoluene2016]. Butane and dimethyl ether are gases that burn easily [@cameobutane2026; @cameodimethylether2026]. Ethanal burns easily too, and like acetamide it is suspected of causing cancer [@wikipediaacetaldehyde2026; @wikipediaacetamide2026].

| Molecule | Measured | PCM, electric part only | SMD | Error of SMD |
| --- | --- | --- | --- | --- |
{{HYDROWS}}

All numbers are $\Delta G_\mathrm{hyd}$ in kJ/mol at 25 °C, from 1 mol/L to 1 mol/L. The measured values are from the collection FreeSolv [@freesolvfile2017; @mobley2014]. The computed ones are ours, with B3LYP/6-31G\*, at shapes from GFN2-xTB [@bannwarth2019]. The measured values have error bars too: 0.8 kJ/mol for methane, butane, benzene and toluene. For the others the file gives 2.5 kJ/mol, and it says that this was put in where nobody had stated an error.

::: figure fig:sur-computed-against-measured {fig=q2-08-computed-against-measured width=1}
Computed against measured Gibbs energies of hydration for ten molecules. On the line the two would be equal. {{CAMREAD}}
:::

::: example ex:sur-three-molecules (Three molecules, two models)
*Take methane, acetone and methanol. How far is the electric part from the measured value, and what does the first-layer part repair?*

{{THREEMOL}}
:::

{{TABLEREAD}}

## Three kinds of molecule {#sec:sur-kinds}

Do not stop at the mean error. Ask first whether the errors have a pattern. Sort the ten molecules by what they can do with a water molecule.

- *No partner.* Methane, butane, benzene, toluene. The ring of benzene is a weak partner at best.
- *One side only.* Dimethyl ether, ethanal, acetone. Their oxygen atom takes hydrogen bonds from water, and they have no O-H or N-H to give one.
- *Both sides.* Methanol, ethanol, acetamide. They take and give.

::: figure fig:sur-errors-by-kind {fig=q2-08-errors-by-kind width=1}
The errors of @fig:sur-computed-against-measured, sorted by kind. A point above zero is a molecule that the model holds too weakly. {{KINDREAD}}
:::

{{KINDTEXT}}

::: figure fig:sur-acetamide {fig=q2-08-acetamide-stands-out width=1}
Measured and computed Gibbs energies of hydration against the number of hydrogen bonds that a molecule can take or give in water. {{ACETREAD}}
:::

Acetamide has the largest gain of the ten, 40.6 kJ/mol. Its oxygen atom can take two hydrogen bonds, and its $\ce{NH2}$ group can give two. {{ACETTEXT}}

How good is this? For the ten molecules the mean size of the error of SMD is {{SMDMEAN}} kJ/mol. The authors give 2.5 to 4 kJ/mol (0.6 to 1.0 kcal/mol) for neutral molecules [@marenich2009]. Four kJ/mol is a factor of five in a concentration. That is good enough to say that acetone goes into water and butane does not. It is not good enough to choose between two medicines that differ by a factor of three.

## Why ions are hard {#sec:sur-ions-hard}

For ions the same authors give a mean error of 17 kJ/mol (4 kcal/mol). Why does the same model do so much worse?

Seen as a share, it does better. A chloride ion has 340 to 373 kJ/mol, and 17 of that is 5 percent. For acetone 5 percent would be 0.8 kJ/mol, and no smooth model comes that close. The trouble is that the flask does not care about percent. It asks for kilojoules, and 17 of them are a factor of a thousand.

::: figure fig:sur-ions-are-hard {fig=q2-08-ions-are-hard width=1}
What a hole that is 5 percent too large does to the computed gain. A chloride ion loses 18 kJ/mol. That is three times the 5.7 kJ/mol of a factor of ten.
:::

And now put the errors to work, in the most common task of all: how strong is an acid in water? The computer cannot do the step in water directly. It goes around, through the gas, as you did in O3 (@law:sup-solvent-cycle).

::: figure fig:sur-cycle {fig=q2-08-cycle-of-a-pair-of-charges width=1}
The way around for methanol as an acid. The upper step makes two charges in empty space. The three steps down go into water. The errors of the steps that the model computes stand beside them. The ion spoils the sum.
:::

::: example ex:sur-acid-cycle (Methanol gives a proton away)
*Methanol has a* p$K_\mathrm{a}$ *of 15.5 in water. In the gas the proton costs 1573 kJ/mol (@sec:sup-gas). What must the water give back to the two ions?*

*In water.* $15.5 \times 5.708 = \qty{88}{kJ/mol}$.

*In the gas, for 1 mol/L.* The 1573 belongs to gases at 1 bar. One molecule becomes two particles, so one more has to be pressed together: $1573 + 8 = \qty{1581}{kJ/mol}$.

*The two ions.* Methanol itself has −21 kJ/mol, and it must first come out of the water. So
$$ \Delta G_\mathrm{hyd}(\ce{H+}) + \Delta G_\mathrm{hyd}(\ce{CH3O-}) = 88 - 1581 - 21 = \qty{-1514}{kJ/mol}. $$

*The error.* The wanted number, 88, is a small difference of two numbers above 1500. If the model is wrong by 17 kJ/mol for the methoxide ion, the p$K_\mathrm{a}$ is wrong by $17/5.7 = 3$ units. A list of acids that is off by three units is not a list of acids.
:::

What can you do? Compare. Take an acid of the same kind with a known p$K_\mathrm{a}$, compute both in the same way, and use only the difference. The proton drops out, and the error of an $\ce{O-}$ group in water is nearly the same for both. This is @law:pln-difference once more, the oldest trick of this book. It fails when the two ions are not of one kind.

::: figure fig:sur-check-which-side {fig=q2-08-check-which-side width=1}
Four molecules with their measured values. For each one, a model with the electric part only gives a value above or below.
:::

::: check chk:ten-molecules-in-water
1. For each molecule in @fig:sur-check-which-side, does the electric part by itself come out too high or too low? Give the reason in one clause.
2. A table says "Gibbs energy of solvation of ethanol: −13.0 kJ/mol". Our table says −20.9. Who is wrong?
3. A substance has $\Delta G_\mathrm{hyd} = 0$. What do you find in a closed bottle that is half water and half air?
4. A model gives errors of +6, +5, +7 and +6 kJ/mol for four alcohols. Which use of the model is still safe?
:::
