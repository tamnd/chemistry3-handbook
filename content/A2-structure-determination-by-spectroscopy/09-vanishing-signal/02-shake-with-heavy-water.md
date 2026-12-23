---
title: Shake with Heavy Water
---

## The hydrogen that changes its house {#sec:exh-swap}

Heavy water is water with heavy hydrogen. Each of its molecules has two atoms of deuterium, D, in place of H. The nucleus of D has a proton and a neutron. To a chemist it is hydrogen, since it makes the same bonds. To the instrument it is a stranger, because its small magnet has another strength. At the frequency at which protons answer, a D is silent. All the solvents of these chapters are made with D for this reason.

Now put an alcohol into it. An OH and a molecule of water do what an acid and a base always do: they pass protons. The oxygen atom of the alcohol takes a $\ce{D+}$ from one neighbour and gives its own $\ce{H+}$ to another one (@fig:exh-steps). The bonds of the frame are not touched. In the end an alcohol has gone in and an alcohol comes out:

$$ \ce{R-OH + D2O <=> R-OD + HOD}. $$ {#eq:exh-swap}

::: figure fig:exh-steps {fig=a2-09-swap-in-steps width=1}
The swap in two steps, with the electrons as arrows. First a D comes: a lone pair of the alcohol takes it from $\ce{D3O+}$. Then the old H goes: heavy water takes it. In between, the oxygen atom holds both.
:::

::: definition def:exh-chemical-exchange (Chemical exchange) {lean="none: a definition, with nothing to prove"}
In **chemical exchange** a nucleus changes its place again and again: it goes from one molecule to another one, or from one place of its molecule to another place. The kinds of molecules and their numbers stay the same all the time.
:::

The last sentence is the strange one. When the exchange is in balance, nothing happens that a balance, a thermometer or a pH meter could show. Yet the atoms wander. In a glass of water no molecule keeps its two protons for long. Only somebody who can mark an atom sees it, and the D is such a mark.

@fig:exh-who-swaps lets you follow it step by step.

::: figure fig:exh-who-swaps {fig=a2-09-who-swaps interactive=exh-who-swaps width=1}
One molecule of ethanol among seven molecules of heavy water. On the web page you go forward by one swap at a time. The hydrogens on carbon never move. The hydrogen on oxygen comes and goes, and after many steps the oxygen atom mostly holds a D. The partner of each step is drawn by lot.
:::

Follow the H. It was on the alcohol. Now it is on a molecule of water, and at the next step perhaps on another one. It has not vanished at all. It still answers, but in another house, and that house is called HOD.

## One drop is enough {#sec:exh-one-drop}

Will the alcohol get its H back? Sometimes. Each swap is a lottery, and what counts is how many H and how many D are in the pot.

::: example ex:exh-one-drop (How much of the signal stays?)
A tube holds 10 mg of 2-phenylethanol in deuterated chloroform. A drop of 0.05 mL of heavy water comes in. How large is the rest of the OH signal when everything is mixed?

*Hydrogens that swap.* The molar mass is 122.2 g/mol, so there are $10/122.2 = \qty{0.082}{mmol}$ of OH, with one H each.

*Atoms of D.* The drop weighs $0.05 \times 1.11 = \qty{0.055}{g}$. With 20.0 g/mol this is 2.77 mmol, and each molecule has two D: 5.5 mmol.

*Share the pot.* All atoms that can swap are mixed at random. The share of H is
$$ \frac{\qty{0.082}{}}{\qty{0.082}{} + \qty{5.5}{}} = \qty{0.015}{}. $$

So 1.5 percent of the signal stays, and nobody sees it in the noise. We have taken for granted here that an oxygen atom holds H and D equally well. This is nearly true, and it is good enough for a drop.
:::

And the H? It sits in HOD now. In heavy water its line stands at 4.79 ppm [@fulmer2010]. So the drop takes one signal away and can bring another one, near 4.8 (@fig:exh-after-drop). When the solvent is chloroform, most of the water floats on it as a layer of its own.

::: figure fig:exh-after-drop {fig=a2-09-after-the-drop width=1}
Before the drop and after it. The OH at 2.6 leaves, the line of HOD at 4.8 comes, and the $\ce{CH2}$ and the $\ce{CH3}$ stay where they were. The curves are computed for ethanol; the place of the OH and the area of the water are invented for this page.
:::

::: figure fig:exh-three-views {fig=a2-09-three-views-swap width=1}
The shake in three views: (a) what the sheet shows, (b) what two molecules do, (c) how we write it.
:::

## Who takes part, and who does not {#sec:exh-who-takes-part}

A hydrogen on oxygen has a partner with lone pairs, and the bond between O and H is polar. So a proton can go over with little help. The same holds for N and for S. A hydrogen on carbon has none of this. Carbon has no lone pair to take the new one, and it does not let the old one go. The bond can be opened, as you know from O1, but not by a drop of water in a second.

| Hydrogen on | Does a drop take it? |
| --- | --- |
| O, as in an alcohol, a phenol or an acid | yes, as fast as the chemist can shake |
| N, as in an amine | yes |
| N beside a C=O, as in an amide | yes, but it can take minutes or hours |
| S, as in a thiol | yes |
| C of a chain, a ring or an aldehyde | no |
| C beside a C=O | not with the drop; slowly with an acid or a base |

Table: What heavy water does to a hydrogen. The words "yes" and "no" are for a sheet that is measured within some minutes. {#tbl:exh-who}

The rows with "hours" and "slowly" are no weak spots of the method. They are more clues. A hydrogen that leaves in an hour is in another place than one that leaves at once.

::: check chk:exh-what-goes
@fig:exh-check-goes shows five molecules. Mark each hydrogen that a drop of heavy water takes. How many are there in each molecule?
:::

::: figure fig:exh-check-goes {fig=a2-09-check-what-goes width=1}
For @chk:exh-what-goes. Five molecules, A to E. Hydrogens on carbon are not drawn, as always in a skeleton.
:::

## The scale sees it, too {#sec:exh-mass-of-a-swap}

An atom of D weighs 2.0141 u, and an atom of H weighs 1.0078 u. The difference is 1.0063 u. A chemist who takes the substance out of heavy water and puts it into a mass spectrometer finds a molecule that has become heavier, by one unit for each hydrogen that has swapped.

::: example ex:exh-mass-of-a-swap (Counting OH groups on the scale)
Benzene-1,2-diol, $\ce{C6H6O2}$, has its molecular ion at 110. After a bath in heavy water it stands at 112. What do you read?

*Count.* $112 - 110 = 2$. Two hydrogens have swapped, so there are two hydrogens on O, N or S.

*Exact masses.* $\ce{C6H6O2}$ has 110.0368 u. With two D it has $110.0368 + 2 \times 1.0063 = \qty{112.0493}{u}$.

*Check with the formula.* There are two oxygen atoms and no N, so both hydrogens are on O. The other four are on the ring, and they have stayed.
:::

::: figure fig:exh-mass {fig=a2-09-mass-after-the-swap width=1}
The molecular ions of three substances before and after a bath in heavy water: phenol with one OH, benzene-1,2-diol with two, benzene-1,2,3-triol with three. Computed from the formulas; the small lines of $\ce{^{13}C}$ are left out, and the swap is taken as complete.
:::

Two witnesses that do not know each other now tell the same story. The proton sheet says, "one signal is gone, and its area was one". The scale says, "one unit more". When they agree, you can write down "one OH". If the formula has only one oxygen atom, this strikes out all the ethers. With two oxygen atoms it does not: one can sit in an OH and the other one in an ether, as in vanillin. The infrared is the third one: the broad hill of the O-H bond near 3300 cm⁻¹ goes to about 2400 cm⁻¹, because the heavier atom swings more slowly (Chapter 5).

But look at the DMSO strip of @fig:exh-opening once more. If the hydrogens on oxygen are such travellers, how can one of them give a sharp signal at a fixed place? And if it can, why is this place 10.26 in one record and 1.69 in another one?
