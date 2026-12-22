---
title: One number for the pull
---

Hydrogen and fluorine share a pair of electrons in HF. Who has more of it? The two price lists do not settle this. Ionization energy and electron affinity belong to single atoms in a gas, and here the atoms are together. You would like one number for each element that says how strongly it pulls on the electrons of its bonds.

Nobody can hang a spring balance on a shared pair. So where could such a number come from? Linus Pauling found a trace of it in 1932, in a place where you may not have looked: in the strength of the bonds.

## Bonds that are too strong {#sec:pul-too-strong}

Make a simple guess. If two atoms A and B share their pair fairly, the bond between them should be about as strong as the mean of the bonds in $\ce{A2}$ and $\ce{B2}$. For HF the two pure bonds have 436.0 and 158.8 kJ/mol. The mean is 297.4. The measured bond has 570.7 kJ/mol [@cox1989]. This is not a small miss. The bond is nearly twice as strong as a fair one would be.

@fig:pul-bond-too-strong does the same for three more bonds. All four have a surplus, and it shrinks from HF to HI.

::: figure fig:pul-bond-too-strong {fig=p1-08-bond-too-strong width=1}
Bond energies of four molecules [@cox1989]. The pale part is the mean of the two pure bonds, as of $\ce{H2}$ and $\ce{F2}$. The brown part is what the real bond has on top.
:::

Pauling read the surplus as the mark of an unfair share. When the pair leans to one side, that side becomes a little negative and the other a little positive. The two ends attract each other, and this makes the bond stronger. The more unequal the pull, the larger the surplus $\Delta$. He then looked for numbers $\chi$, one for each element, whose *differences* give the surplus:
$$ \chi_\mathrm{A} - \chi_\mathrm{B} = \sqrt{\frac{\Delta}{\qty{1}{eV}}}. $$ {#eq:pul-pauling}
Here $\Delta$ is the surplus of one bond in eV. The rule only gives differences, so one element needs a number by agreement. Pauling gave fluorine 4.0 [@salem2026]. In the table that is used today, fluorine has 3.98.

::: definition def:pul-electronegativity (Electronegativity) {lean="none: a definition, with nothing to prove"}
The **electronegativity** $\chi$ of an element is a number that says how strongly its atoms pull on the electrons of their bonds, compared with other elements. It has no unit. On [Pauling's scale]{.idx} it comes from bond energies, by @eq:pul-pauling. On [Allen's scale]{.idx} it comes from single atoms: it is the mean price of all the outer electrons, divided by 5.91 eV so that the numbers look like those of Pauling.
:::

::: example ex:pul-chi-two-ways (One number from a bond, one from an atom)
*Pauling, HF.* The surplus is $570.7 - 297.4 = 273.3$ kJ/mol. For one bond this is $273.3/96.485 = 2.83$ eV. The root is 1.68. So fluorine stands 1.68 above hydrogen. With 2.20 for hydrogen this gives 3.88. The table has 3.98. It averages over many bonds with this element, and not only over one.

*Allen, sodium.* There is one outer electron, and its price is 5.139 eV. So $\chi = 5.139/5.91 = 0.87$. Pauling's number is 0.93.

The two recipes share nothing, and for sodium they still come out close to each other.
:::

@fig:pul-surplus-to-scale does the first recipe for all four bonds. For HI it does badly. The surplus of 4.7 kJ/mol gives a difference of 0.22, and the table has 0.46. For small surpluses the method is weak, because it takes a small difference of large numbers, and "the mean of two pure bonds" was a guess from the start.

::: figure fig:pul-surplus-to-scale {fig=p1-08-surplus-to-scale width=1}
From hydrogen at 2.20, each arrow goes as far as the root of the surplus of one bond. The brown marks are the values of the table [@pubchem2026], which come from many bonds.
:::

## The table and its two scales {#sec:pul-two-scales}

@fig:pul-pull-table shows Pauling's numbers for the main groups. You know this picture. It is the metal corner of @fig:pul-metal-corner once more, with fluorine now at the top. Small atoms with much pull left stand dark at the upper right. Large atoms with little pull left stand pale at the lower left. No new cause has come in. Electronegativity is the pull and the shield again, seen from a bond.

::: figure fig:pul-pull-table {fig=p1-08-pull-table width=1}
The electronegativity on Pauling's scale, dark for a strong pull. Helium, neon, argon and radon have no value, for want of bonds to measure. Values from [@pubchem2026].
:::

How far can you trust such numbers? Compare the two scales, as in @fig:pul-two-scales. One comes from the strength of bonds and the other from the light of single atoms. They had every chance to disagree.

::: figure fig:pul-two-scales {fig=p1-08-two-scales width=0.85}
Allen's numbers against Pauling's for 38 elements of the main groups [@pubchem2026]. On the dashed line both are equal. The four brown points are off by 0.25 or more.
:::

Most points lie within 0.2 of the line. Chlorine, bromine and iodine come out lower with Allen. On Pauling's scale nitrogen and chlorine are nearly equal, 3.04 and 3.16. On Allen's, nitrogen is ahead, 3.07 against 2.87. So do not ask which of these two pulls harder. The scales do not decide it. Lead is the worst case, and there even the tables for Pauling's scale do not agree: some print 2.33 and others 1.87.

Two rules follow. Use the numbers for large differences, and never build an argument on 0.1. And never mix two scales. In Chapter 9 you will meet a newer list made from bond energies, with 2.98 for chlorine, and there you stay inside that list.

## What it is not {#sec:pul-chi-is-not}

The number is handy, so it gets used for more than it can carry. It is not a force. It is not an energy, and you cannot measure it on a single atom with one experiment. It is a grade, like the hardness of a pencil: made by a recipe, useful in comparison, and a little different with another recipe. An atom does not have the same pull in all its bonds either. One number for each element is an average.

::: misconception mis:pul-chi-is-affinity (Electronegativity is another word for electron affinity)
*"The atom that gives out most energy with an extra electron is the most electronegative."* Then chlorine would be first, with 3.61 eV against 3.40 eV for fluorine, and nitrogen would be last, because it takes no electron at all. The table has fluorine first and nitrogen next to oxygen.

The electron affinity is about a whole extra electron on a lone atom in a gas. Electronegativity is about a pair that belongs to two atoms, and it depends as much on how well the atom holds what it already has. Nitrogen holds its electrons well. @sec:pul-two-scales shows how a scale is made from that and nothing else. This mix-up is our own warning, and we know of no study that counts it.
:::

## Five trends in one place {#sec:pul-five-trends}

You now have five numbers for every element. @fig:pul-trend-explorer puts them side by side for the third row. Before you read on, look for the brown columns and give a reason for each.

::: figure fig:pul-trend-explorer {fig=p1-08-trend-explorer width=1 interactive=trend-explorer}
Radius, effective charge by Slater's rules, ionization energy, electron affinity and electronegativity from sodium to argon. Brown marks a step against the trend.
:::

| Number | Along a row | Down a column | Exceptions to remember |
|------|-----------|-------------|--------------------------|
| radius | falls | grows | Ga is no larger than Al; the rare gases are a case of their own |
| $Z_\mathrm{eff}$ | grows | nearly constant | none by the rules, which are rough |
| $E_\mathrm{i}$ | grows | falls | steps down at groups 13 and 16; Ga |
| $E_\mathrm{ea}$ | grows, with many gaps | falls, but not from row 2 to row 3 | low or none in groups 2, 15 and 18; F below Cl, O below S |
| $\chi$ | grows | falls | Ga above Al, Ge above Si |

All five have the same two causes. Along a row each step adds one proton, and the new electron hides only a third of it. Down a column a new shell begins, and distance wins. The exceptions have a cause too: a room higher up, a shared room, a crowded shell, or ten badly hiding 3d electrons. If you remember the two causes, you can rebuild the table. If you remember only the arrows, gallium will catch you.

::: check chk:one-number-for-pull
1. The bonds in $\ce{H2}$, $\ce{Cl2}$ and HCl have 436.0, 242.6 and 431.6 kJ/mol. What difference of electronegativity does @eq:pul-pauling give?
2. Which end of the bond is a little negative: in HF, in NaH, in $\ce{CH4}$?
3. Why has neon no value on Pauling's scale, and why does it have one on Allen's?
4. A friend finds 3.16 for chlorine in one table and 2.87 in another. Is one of them wrong?
5. Which of the five trends has no step against it in the third row?
:::
