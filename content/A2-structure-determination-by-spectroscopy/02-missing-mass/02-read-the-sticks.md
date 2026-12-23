---
title: Read the Sticks
---

## A real one {#sec:mas-ethanal}

Empa, a research institute in Switzerland, measures traces of gases in the air. To recognize them it keeps a collection of spectra, one for each pure gas, and it has made the collection free for all [@empaei2025]. @fig:mas-ethanal is its spectrum of ethanal, $\ce{CH3CHO}$. Take your time with it.

::: figure fig:mas-ethanal {fig=a2-02-ethanal-sticks width=1}
Ethanal, with all peaks that reach at least a twentieth of the tallest. Measured: Empa, record MSBNK-Empa_Air_Pollution-EAP__ACETALDEHYDE of MassBank, CC BY; we drew the bars again from the list.
:::

Read it from the bottom to the top. Along the bottom runs $m/z$. All ions here have one charge, so you can read it as the mass of the ion in u. The height of a bar says how many ions of this kind arrived. The number of ions depends on how much gas went in and how long somebody counted, so by itself it says little. The tallest bar gets the number 100, and the others are given in percent of it.

::: definition def:mas-base-peak (Base peak) {lean="none: a name for the tallest bar"}
The **base peak** of a mass spectrum is its tallest peak. Its height is set to 100, and all other heights are given in percent of it.
:::

In a text we write a peak with its height in brackets. So ethanal has the peaks 29 (100), 44 (94), 43 (52), 42 (16), 41 (7), 26 (6), 27 (5) and 28 (4).

Where is the molecule? Two carbon atoms, four hydrogen atoms and one oxygen atom have the mass 44 u. At 44 stands a tall bar, but it is not the tallest. Everything to the left of it is a piece. One hydrogen atom has gone from the ions at 43. At 29 the ion has lost 15 u, and $\ce{CHO^+}$ fits this mass: the bond between the two carbon atoms is broken, and the $\ce{CH3}$ is gone. In the source this happened more often than anything else.

What about the small bar at 28? Loss of 16 u would leave it, for example a $\ce{CH4}$. This is a good idea, and it is wrong. Keep the question until @sec:mas-empa-compare.

::: check chk:mas-hidden-half
Ethanal breaks between its two carbon atoms. One piece is $\ce{CHO}$ and the other one is $\ce{CH3}$. The range of this instrument begins at 19.

1. In the spectrum you see the piece with 29 u. In what form did the other piece leave the source?
2. Could some molecules break so that $\ce{CH3^+}$ has the charge? Would you see them here?
:::

## Three names on one spectrum {#sec:mas-three-names}

::: figure fig:mas-three-names {fig=a2-02-three-names width=1}
Propane with three labels. Two of them are about the mass, and one is only about the height. Measured: Empa, record MSBNK-Empa_Air_Pollution-EAP__PROPANE of MassBank, CC BY; we drew the bars again from the list.
:::

Propane, $\ce{C3H8}$, also has the mass 44 u. @fig:mas-three-names has the molecular ion at 44 (72). It has the base peak at 29. And it has fragments: 43 (72), 41 (37), 39 (42) and others. Each of the three names answers another question.

| Name | Question | Propane |
| --- | --- | --- |
| molecular ion | Which peak is the whole molecule? | 44 |
| fragment | Which peaks are pieces of it? | 43, 42, 41, 39, 29, 28, 27 |
| base peak | Which peak is the tallest? | 29 |

The first two names are about *what* an ion is. The third one is about how often it was counted. A base peak can be a fragment, and it can be the molecular ion, too. Nothing in the word "base" says that the molecule is there.

## Back to the prediction {#sec:mas-predict}

Now you can judge the pure liquid with a molecule of 72 u and a tallest peak at 43. It is 2-methylbutane, $\ce{C5H12}$, and its record has 43 (100), 42 (89), 41 (84), 57 (67), 29 (29) and 72 (10) [@empaei2025]. The instrument made no error, and the liquid is clean. Nine or more of ten molecular ions broke on the way. The ions at 57 have lost a $\ce{CH3}$, and those at 43 have lost a $\ce{C2H5}$.

So a tall peak says that this ion is made often and that it holds together. It does not say that the molecule has this mass.

## When the molecule is not there {#sec:mas-missing}

Then you look for the last peak on the right, don't you? The molecule is the heaviest thing in the box, so it must be there. Often this works. @fig:mas-not-there shows when it does not.

::: figure fig:mas-not-there {fig=a2-02-ion-that-is-not-there width=1}
Tetrachloromethane. The place of the molecule is empty. Measured: Empa, record MSBNK-Empa_Air_Pollution-EAP__CCL4 of MassBank, CC BY; we drew the bars again from the list.
:::

A molecule of tetrachloromethane, $\ce{CCl4}$, has at least 152 u: 12 for carbon and four times 35. The instrument counted up to 300, and at 152 it found nothing. The last tall bars stand at 117 (99.5), 119 (100) and 121 (32). They are $\ce{CCl3^+}$, three times, because chlorine has two isotopes (Chapter 3). As far as this list goes, every molecular ion had lost a chlorine atom before it could be counted.

If you had only the spectrum and no name, would you notice? Take the last group on the right, and ask three questions.

1. *Can it be a molecule at all?* A molecule in which all bonds are closed has a whole number $D$ of rings and double bonds. For $\ce{CCl3}$, @eq:ske-unsaturation gives $D = (2 + 2 - 3)/2 = \tfrac{1}{2}$. Half a ring does not exist. So this clue excludes that 117 is the molecule. It is a piece, and something heavier was there.
2. *Can the next peak on the left come from it?* An ion can lose 1 u (a hydrogen atom), 15 u ($\ce{CH3}$) or 18 u (water). But no piece of carbon, hydrogen, nitrogen and oxygen has a mass from 5 u to 11 u. If the gap between the last peak and the next one is 8, then the last peak is not the parent of the next, or something else is wrong.
3. *Does another witness say something else?* The carbon list may show more carbon atoms than the mass has room for.

A peak that passes the three questions is still on the list. It fits, and that is all. If an instrument has gentler ways to make ions, it can check the case, and volume A5 has several of them. One adds a proton to the molecule and gives the ion [M+H]⁺, which seldom breaks.

## Why some stay whole {#sec:mas-fragile}

How tall the molecular ion is depends on how the molecule is built. In @fig:mas-fragile three hydrocarbons stand in a row.

::: figure fig:mas-fragile {fig=a2-02-fragile-to-tough width=1}
The molecular ion of decane, methylbenzene and benzene, in the colour of the witness. All other peaks are pale. Measured: Empa, records DECANE, TOLUENE and BENZENE of MassBank, CC BY; we drew the bars again from the lists.
:::

Decane is a chain with nine bonds between carbon atoms. If one of them breaks, two pieces fly apart, and the molecule is gone. Its molecular ion has 11 percent. In benzene the carbon atoms form a ring. If one bond of a ring breaks, the ion is still in one piece, with the same mass. And the electrons between the ring atoms are spread over the whole ring, so one electron less weakens each bond only a little. Here the molecular ion is also the base peak. Methylbenzene (toluene) has a ring with a short arm: its molecular ion has 56, and the base peak at 91 has lost one hydrogen atom of the arm.

This gives a rule of thumb. A tall molecular ion fits a molecule with rings. A small one, or none, fits a chain, and it fits a weak bond at a branch or at a heavy atom, too.

::: figure fig:mas-find-m {fig=a2-02-check-find-m width=1}
For the question below. Three measured spectra: A is fluorobenzene, $\ce{C6H5F}$, B is chlorobenzene, $\ce{C6H5Cl}$, and C is trichloromethane, $\ce{CHCl3}$. Measured: Empa, records FLUOROBENZENE, CHLOROBENZENE and CHCL3 of MassBank, CC BY; we drew the bars again from the lists.
:::

::: check chk:mas-find-m
Look at @fig:mas-find-m. The formulas are given this time.

1. Compute the mass of each molecule with the lightest isotopes: 12, 1, 19 for fluorine and 35 for chlorine.
2. Which bar is the molecular ion in A, in B and in C?
3. In B the last bar is not the one that you computed. What could it be?
4. In which of the three would a beginner, who takes the last tall bar for the molecule, make the largest error?
:::

All of these are numbers from a collection, and none of them is a reason to buy the substance. Tetrachloromethane is toxic if it is swallowed, breathed in or gets on the skin, benzene can cause cancer, and trichloromethane is toxic if it is breathed in [@pubchem2026]. You work with the list, and the bottle stays with people who have the right to use it.
