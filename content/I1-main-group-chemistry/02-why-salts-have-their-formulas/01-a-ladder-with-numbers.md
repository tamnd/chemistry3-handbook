---
title: A ladder with numbers
---

How strongly do the ions of salt hold together? You would like to do the experiment: take a crystal, pull all its ions apart until each floats by itself, and measure the energy. Nobody can do that. Heat a crystal of salt until it boils, and what leaves it are molecules and small clumps, hardly any single ions.

Still, tables give 787.4 kJ/mol for this step, with a digit behind the point. How can people know a number so well that nobody has measured?

## Five steps and a gap {#sec:cyc-five-steps}

@fig:cyc-three-views-salt-ladder sets the stage. On the left is the salt on your table. In the middle are its ions, each with six neighbours. On the right is a ladder: each rung is a set of particles, and its height is its enthalpy.

::: figure fig:cyc-three-views-salt-ladder {fig=i1-02-three-views-salt-ladder width=1}
Common salt in three views: the grains, the ions in their rows, and the ladder from the elements to the crystal. The ions are drawn, the heights are to scale.
:::

The lowest place is the crystal. Sodium metal and chlorine gas stand 411.15 kJ/mol above it, because this much heat comes out when they make one mole of salt. The numbers of this section are for 25 °C and come from one table [@wagman1982].

Now go up from the elements, one step at a time.

1. *Metal to single atoms.* One mole of sodium metal becomes gas: +107.32 kJ.
2. *Molecules to atoms.* Half a mole of $\ce{Cl2}$ becomes one mole of chlorine atoms: +121.68 kJ.
3. *An electron out.* $\ce{Na -> Na+ + e-}$: +502.04 kJ.
4. *An electron in.* $\ce{Cl + e- -> Cl-}$: −354.81 kJ. This is the only step down.
5. *The ions come together.* $\ce{Na+ + Cl- -> NaCl(s)}$: here is the gap.

@fig:cyc-ladder-of-salt draws it to scale. After step 4 you stand high above the start. The crystal lies far below it. The long arrow between them is the step that nobody can do in one piece, and yet its length is fixed. Both of its ends are known.

::: figure fig:cyc-ladder-of-salt {fig=i1-02-ladder-of-salt width=1 interactive=salt-ladder-chooser}
The ladder of one mole of NaCl at 25 °C, to scale. Four steps lead from the elements to the ions in the gas, and the heat of formation leads to the crystal. The long arrow closes the gap. Data: [@wagman1982].
:::

::: definition def:cyc-lattice-enthalpy (Lattice enthalpy) {lean="none: a definition, with nothing to prove"}
The **lattice enthalpy** $\Delta H_\mathrm{latt}$ is the enthalpy that it costs to turn one mole of a crystal into its ions, as gases, far apart from each other. In this volume it is always a positive number.
:::

Some books count the same step the other way round, from the ions to the crystal, and write a minus sign. Both ways are in use, so look at the arrow before you compare two tables [@libretextslattice2026].

::: definition def:cyc-born-haber-cycle (Born-Haber cycle) {lean="none: a definition, with nothing to prove"}
A **Born-Haber cycle** is the closed way from the elements to a crystal and back: once directly, and once over the atoms and ions in the gas. By Hess's law both ways have the same sum, so one unknown step follows from all the others.
:::

::: example ex:cyc-nacl (The missing step of salt)
Go up by the four steps:
$$ \qty{107.32}{} + \qty{121.68}{} + \qty{502.04}{} - \qty{354.81}{} = \qty{376.23}{kJ/mol}. $$
So the ions lie 376.23 kJ/mol above the elements. The crystal lies 411.15 below them. From the crystal up to the ions it is
$$ \Delta H_\mathrm{latt} = \qty{376.23}{} + \qty{411.15}{} = \qty{787.38}{kJ/mol}. $$
Is the size right? P1 found 861 kJ/mol for point charges that only pull (@ex:bon-salt). Real ions also push a little, so a number somewhat below 861 is what we should expect.
:::

@fig:cyc-two-ways-same-height says the same with two staircases. It does not matter how many steps a staircase has. If both begin on one floor and end on one floor, they climb the same height.

::: figure fig:cyc-two-ways-same-height {fig=i1-02-two-ways-same-height width=0.9}
Two staircases from the crystal to the free ions. The left one is one step that nobody can take. The right one has five steps, and each was measured.
:::

## Who measured what? {#sec:cyc-who-measured}

A cycle is as good as its worst step. @fig:cyc-who-measured-which-step shows that the five numbers come from five different corners of the laboratory. The heat of formation is a matter of heat. How easily the metal turns into vapour shows in the pressure of this vapour. The three others come from light: a colour that splits $\ce{Cl2}$, the lines of sodium vapour, and the light that can tear the extra electron from $\ce{Cl-}$.

::: figure fig:cyc-who-measured-which-step {fig=i1-02-who-measured-which-step width=1}
Five numbers and the kind of measurement behind each of them.
:::

None of these people measured a crystal of ions being pulled apart. The number for it is a child of all five, and it has the errors of all five. For salt they are small, a few tenths of a kilojoule. For iodides they are larger: the source prints the enthalpy of $\ce{I-}$ as −197 without a decimal, so the lattice of $\ce{NaI}$, 700 kJ/mol, is sure only to about 3.

::: remark rem:cyc-electron-heat (Why 502 and not 496?)
Chapter 9 of P1 took 495.8 kJ/mol for the electron of sodium, and here it is 502.0. Both are right. The first is the energy at absolute zero, straight from the light. The second is an enthalpy at 25 °C. There the free electron and the ion count as gases, and the difference is $\tfrac52 RT = \qty{6.2}{kJ/mol}$. When chlorine takes the electron, the same 6.2 comes back: 354.8 instead of 348.6. So in the ladder of any salt the two corrections cancel. You must only never mix the two kinds in one sum.
:::

## One ladder for all {#sec:cyc-one-ladder}

The table that we use has already added steps 1 and 3, and also steps 2 and 4. It gives the enthalpy of formation of each ion as a gas, counted from the elements: +609.36 for $\ce{Na+}$ and −233.13 for $\ce{Cl-}$. Then the ladder of any salt with one metal M and $n$ atoms of a halogen X is one line:

$$ \Delta H_\mathrm{latt} = \Delta_\mathrm{f}H(\ce{M}^{n+}) + n\,\Delta_\mathrm{f}H(\ce{X-}) - \Delta_\mathrm{f}H(\text{crystal}). $$ {#eq:cyc-ladder}

For salt: $609.36 - 233.13 + 411.15 = 787.38$, as before. This is @eq:cyc-ladder for $n = 1$. Here are the numbers that you need for the rest of the chapter. Do not learn them.

| Ion in the gas | kJ/mol | Ion in the gas | kJ/mol |
| --- | --: | --- | --: |
| $\ce{Li+}$ | 685.8 | $\ce{F-}$ | −255.4 |
| $\ce{Na+}$ | 609.4 | $\ce{Cl-}$ | −233.1 |
| $\ce{K+}$ | 514.3 | $\ce{Br-}$ | −219.1 |
| $\ce{Cs+}$ | 458.0 | $\ce{I-}$ | −197 |
| $\ce{Mg^2+}$ | 2348.5 | $\ce{Ag+}$ | 1021.7 |
| $\ce{Ca^2+}$ | 1925.9 | $\ce{Tl+}$ | 777.8 |

And here is what comes out for six salts of the simplest kind.

| Salt | Heat of formation | Lattice enthalpy |
| --- | --: | --: |
| LiF | −616.0 | 1046 |
| NaF | −573.6 | 928 |
| NaCl | −411.2 | 787 |
| KCl | −436.7 | 718 |
| CsCl | −443.0 | 668 |
| CsI | −346.6 | 608 |

Compare the two columns for $\ce{NaCl}$, $\ce{KCl}$ and $\ce{CsCl}$. From sodium to caesium the crystal holds less and less strongly. The heat of formation goes the other way: caesium chloride gives the most heat. @fig:cyc-three-ladders shows why. Caesium keeps its electron so loosely that the way up is much shorter, and this saves more than the crystal loses. If you know only the heat of formation, you see a sum and not its parts.

::: figure fig:cyc-three-ladders {fig=i1-02-three-ladders width=1}
Three chlorides on one scale. For caesium the way up is shorter and the way down is shorter too. The crystals end at nearly the same depth. Data: [@wagman1982].
:::

## Who pays? {#sec:cyc-who-pays}

Now read the ladder of salt for its story. Three steps cost, together 731 kJ/mol. The atom of chlorine takes the electron and pays back 355 of them. If the story ended here, sodium would never burn in chlorine. What makes it happen is the last step.

::: misconception mis:cyc-breaking-gives (A crystal gives energy when it breaks)
*"The lattice energy is stored in the crystal. When the crystal breaks, it comes out."* The words *lattice energy* invite this thought. The belief that a broken bond gives energy is old and strong. In one survey more than 600 students of biochemistry and physiology were asked, and the title of the paper calls the idea "persistent" [@galley2004]. In another study 250 students were followed through a whole course on energy and bonds [@barker2000].

Go back to the ladder of @sec:cyc-five-steps, and look at @fig:cyc-breaking-costs. If the crystal gave 787 kJ when it broke, then the free ions would lie *below* the crystal. Each grain of salt would fly apart into ions by itself. The salt stays in its shaker, so the ions lie above. The energy comes out when the crystal *forms*. The lattice enthalpy is not a store. It is a debt, and whoever asks for the free ions must pay it.
:::

::: figure fig:cyc-breaking-costs {fig=i1-02-breaking-costs width=0.9}
Left, the wrong account: the ions lie under the crystal, and no salt could stay on the table. Right, the measured account.
:::

::: figure fig:cyc-check-missing-step {fig=i1-02-check-missing-step width=0.75}
For the check: the ladder of a salt with one step without a number.
:::

::: check chk:a-ladder-with-numbers
1. @fig:cyc-check-missing-step has the ladder of potassium bromide with one empty step. Which step is it, and how large is it?
2. A table from another book has −787 kJ/mol for the lattice enthalpy of salt. Is this table wrong?
3. Somebody finds a better value for the heat of formation of $\ce{NaCl}$, 0.3 kJ/mol deeper than ours. Which other number of the ladder changes, and which way?
4. In which steps of the ladder is a chlorine atom or its ion changed, and in which a sodium atom or its ion?
:::

A ladder can be built from any table for any salt that somebody has made. But the question of this chapter is about a salt that nobody has made. It has no heat of formation that we could look up. Can we build its ladder all the same?
