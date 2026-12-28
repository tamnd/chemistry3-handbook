---
title: Ten molecules in water
---

A model for a solvent is only as good as its agreement with a flask. In this section you put computed values beside measured ones, with the same standard state on both sides. Then you can say which kind of molecule goes wrong, and on which side.

## One litre here, one litre there {#sec:sur-hydration}

What does a flask measure? Close a bottle that is half water and half air, and add a little acetone. Wait until nothing changes, and measure how much of it is in one litre of the air and how much in one litre of the water. That is all. The ratio of the two is an equilibrium constant without units, and it has a Gibbs energy.

::: definition def:sur-hydration (Gibbs energy of hydration) {lean="none: a definition, with nothing to prove"}
The *Gibbs energy of hydration* $\Delta G_\mathrm{hyd}$ of a substance belongs to the step
$$ \text{X (gas, }\qty{1}{mol/L}\text{)} \longrightarrow \text{X (in water, }\qty{1}{mol/L}\text{)}. $$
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

$$ \Delta G(\text{from }\qty{1}{bar}) = \Delta G_\mathrm{hyd} + \qty{7.96}{kJ/mol}. $$ {#eq:sur-bar}

::: figure fig:sur-gas-litre-or-bar {fig=q2-08-gas-litre-or-bar width=1}
Two starting points and one end. The step from the thin gas of 1 bar is longer by 7.96 kJ/mol than the step from the dense gas of 1 mol/L. Methane is drawn to scale.
:::

If you compare a computed value of one kind with a measured value of the other kind, you find an "error" of 8 kJ/mol that is no error of the model. It is larger than most errors in this section. So write the standard state beside each number.

What does a program print? Look back at @alg:sur-circle. The molecule stands still, once in empty space and once in the body, and the program takes the difference. Nothing moves, so nothing is pressed together. That is a step from a litre to a litre, and it belongs beside $\Delta G_\mathrm{hyd}$ with 1 mol/L on both sides. The free moving about of the molecule is the same on both sides and drops out.

## The table {#sec:sur-table}

Our data folder `hydration-12` has twelve small molecules. Two of them are kept back for the lab: ethane, a gas that burns, and acetic acid, which burns the skin [@njaceticacid2016]. The other ten are here. Several of them are dangerous to handle, and here we use only their names and numbers. Benzene causes leukemia [@ncibenzene2024], and methanol can make a person blind [@njmethanol2016]. The vapour of toluene acts on the nerves [@njtoluene2016]. Butane and dimethyl ether are gases that burn easily [@cameobutane2026; @cameodimethylether2026]. Ethanal burns easily too, and like acetamide it is suspected of causing cancer [@wikipediaacetaldehyde2026; @wikipediaacetamide2026].

The computed values are not from a smooth body. They come from the most expensive way of @sec:sur-three-ways, the full box: water molecules that move, and a force field with a fixed charge on each atom. The collection FreeSolv prints them beside the measured ones [@freesolvfile2017; @mobley2014]. The values of the smooth body for the same ten will get a place here when our runs have ended (@rem:sur-to-come).

| Molecule | Measured | Full box | Error |
| --- | ---: | ---: | ---: |
| Methane | 8.4 | 10.2 | +1.9 |
| Butane | 8.8 | 10.8 | +2.0 |
| Benzene | −3.8 | −3.4 | +0.4 |
| Toluene | −3.8 | −3.3 | +0.5 |
| Dimethyl ether | −8.0 | −3.6 | +4.4 |
| Ethanal | −14.6 | −14.1 | +0.5 |
| Acetone | −15.9 | −14.7 | +1.2 |
| Methanol | −21.3 | −14.6 | +6.7 |
| Ethanol | −20.9 | −14.2 | +6.7 |
| Acetamide | −40.6 | −36.9 | +3.7 |

All numbers are $\Delta G_\mathrm{hyd}$ in kJ/mol. The error is computed minus measured. The measured values have error bars too: 0.8 kJ/mol for methane, butane, benzene and toluene. For the others the file gives 2.5 kJ/mol, and it says that this was put in where nobody had stated an error.

But from which litre to which? The file does not say, and you have learned to ask. So test one row. Another collection gives $1.8\times10^{-3}$ mol/(m³ Pa) for benzene, the concentration in water over the pressure of the gas at 25 °C [@sander2023]. Times $RT = \qty{2479}{J/mol}$ it is the ratio of the two concentrations, 4.5. Our row gives $\mathrm{e}^{3.77/2.479} = 4.6$. With 1 bar for the gas it would have been 25 times less. So the table goes from 1 mol/L to 1 mol/L.

::: figure fig:sur-computed-against-measured {fig=q2-08-computed-against-measured width=1}
Computed against measured Gibbs energies of hydration for ten molecules. On the line the two would be equal. At the top right the full box is right to about 2 kJ/mol, and lower down both alcohols lie far above the line.
:::

Ten times out of ten the error is positive. The mean error is +2.8 kJ/mol, and the mean size of the error is 2.8 as well. So this program holds each molecule too weakly. That is good news: an error with one sign can be repaired. But look before you subtract 2.8 everywhere. For ethanal that would be too much, and for ethanol far too little.

## Three kinds of molecule {#sec:sur-kinds}

Do not stop at the mean error. Ask first whether the errors have a pattern. Sort the ten molecules by what they can do with a water molecule.

- *No partner.* Methane, butane, benzene, toluene. The ring of benzene is a weak partner at best.
- *One side only.* Dimethyl ether, ethanal, acetone. Their oxygen atom takes hydrogen bonds from water, and they have no O-H or N-H to give one.
- *Both sides.* Methanol, ethanol, acetamide. They take and give.

::: figure fig:sur-errors-by-kind {fig=q2-08-errors-by-kind width=1}
The errors of @fig:sur-computed-against-measured, sorted by kind. A point above zero is a molecule that the model holds too weakly.
:::

The mean errors of the three kinds are +1.2, +2.1 and +5.7 kJ/mol. The four without a partner lie close together. Both alcohols are wrong by the same 6.7. Our guess is this: an O-H group holds water by a strong bond with a direction, and fixed charges make this bond too weak. The lab @lab:sur-ten-molecules tests the guess. And dimethyl ether is off by 4.4 and ethanal by only 0.5, although both stand in the same group. So three kinds are a first sorting and no law. Chapter 12 has more molecules of each kind.

::: figure fig:sur-acetamide {fig=q2-08-acetamide-stands-out width=1}
Gibbs energies of hydration, measured and from the full box, against the number of hydrogen bonds that a molecule can take or give in water. We count two for each oxygen atom and one for each H on an oxygen or a nitrogen atom.
:::

Acetamide has the largest gain of the ten, 40.6 kJ/mol. Its oxygen atom can take two hydrogen bonds, and its $\ce{NH2}$ group can give two. @fig:sur-acetamide puts the ten in a row by this count. Each hydrogen bond is worth something near 10 kJ/mol, but the spread within one column is almost as large. For a first guess without a computer that is not bad.

How good is a smooth body? For SMD the authors give 2.5 to 4 kJ/mol (0.6 to 1.0 kcal/mol) for neutral molecules [@marenich2009]. That is as good as the full box on our ten, for a small part of the work. Four kJ/mol is a factor of five in a concentration. That is good enough to say that acetone goes into water and butane does not. It is not good enough to choose between two medicines that differ by a factor of three.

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

::: check chk:ten-molecules-in-water
1. Sort these into the three kinds of @sec:sur-kinds: propane, butan-2-one, propan-1-ol, and hexane. Which one would you trust least in the full box?
2. A table says "Gibbs energy of solvation of ethanol: −13.0 kJ/mol". Our table says −20.9. Who is wrong?
3. A substance has $\Delta G_\mathrm{hyd} = 0$. What do you find in a closed bottle that is half water and half air?
4. A model gives errors of +6, +5, +7 and +6 kJ/mol for four alcohols. Which use of the model is still safe?
:::
