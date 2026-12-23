---
title: The Weight of What Left
---

The list of the assistant has 710 g. He did not write "150 g fell off", but you can read it, because you know the whole vase. In a spectrum it is the same. The peaks are what stayed. The clue is in the gaps.

## Read the gaps {#sec:frg-subtract}

::: definition def:frg-neutral-loss (Neutral loss) {lean="none: a definition, with nothing to prove"}
A **neutral loss** is the piece without a charge that leaves an ion when it breaks. Its mass is the mass of the ion before the break minus the mass of the ion after it.
:::

::: example ex:frg-hexane (What did hexane lose?)
The spectrum of hexane has these peaks among others: 86 (23), 71 (6), 57 (100), 43 (59) and 29 (34). Its formula is $\ce{C6H14}$, so 86 is the molecular ion. Which pieces left?

*Subtract from the top.* From 86 to 71 are 15, a $\ce{CH3}$ group. From 86 to 57 are 29, from 86 to 43 are 43, and from 86 to 29 are 57.

*Give the pieces a formula.* 29 could be $\ce{C2H5}$ or $\ce{CHO}$. Hexane has no oxygen, so it is $\ce{C2H5}$. In the same way 43 is $\ce{C3H7}$, and 57 is $\ce{C4H9}$.

*Check with the exact masses.* The instrument gave 86.1096 for the molecular ion and 57.0706 for the base peak. The difference is 29.0390. The computed mass of $\ce{C2H5}$ is 29.0391, and that of $\ce{CHO}$ is 29.0027. The first one fits.

So the base peak is $\ce{C4H9+}$, and a $\ce{C2H5}$ radical left. @fig:frg-subtract has the four gaps.
:::

::: figure fig:frg-subtract {fig=a2-04-subtract width=1}
Hexane, measured. Each arrow starts at the molecular ion and ends at a peak, and its length is what left. Peaks below 5 percent are left out. Record: Empa in MassBank, by Begley and others, CC BY.
:::

Always start at the molecular ion. The gap between two *smaller* peaks may mean nothing at all.

::: pitfall pit:frg-fourteen (A loss of 14 is hardly ever a loss)
From 71 to 57 the gap is 14, the mass of $\ce{CH2}$. Did the ion at 71 lose a $\ce{CH2}$? No. A $\ce{CH2}$ in the middle of a chain hangs on two bonds, and you cannot pull it out with one break. The two peaks come from *two different molecules*. One of them broke at its first bond, and the other at its second. It is the shelf of vases again: the piece of 570 g did not come from the piece of 710 g.
:::

Some small breaks do follow each other. An ion at 57 may lose 28 and become 29. You may write such a chain only if each step takes one piece out that can leave.

## The ruler of losses {#sec:frg-ruler}

The same small pieces leave again and again. Learn the ruler of @fig:frg-loss-ruler as you learned the notes of a song, by using it.

::: figure fig:frg-loss-ruler {fig=a2-04-loss-ruler width=1}
What leaves most often, on one line from 1 to 81. A filled mark is a radical, from one broken bond. An open mark is a whole molecule. Where two pieces share one number, only an exact mass parts them. Computed from the masses of the atoms.
:::

| Gap | Piece | It hints at |
| --- | --- | --- |
| 1 | $\ce{H}$ | an aldehyde, a $\ce{CH3}$ on a ring |
| 15 | $\ce{CH3}$ | a $\ce{CH3}$ group at a good place |
| 17 | $\ce{OH}$ | an acid |
| 18 | $\ce{H2O}$ | an alcohol |
| 28 | $\ce{CO}$ or $\ce{C2H4}$ | measure it exactly |
| 29 | $\ce{CHO}$ or $\ce{C2H5}$ | an aldehyde, or an ethyl group |
| 31 | $\ce{CH3O}$ | a methyl ester |
| 35, 37 | $\ce{Cl}$ | the twin of chlorine is gone afterwards |
| 42 | $\ce{C2H2O}$ or $\ce{C3H6}$ | an ethanoyl group on oxygen, or a chain |
| 43 | $\ce{C3H7}$ or $\ce{CH3CO}$ | a chain, or a group $\ce{CH3-C=O}$ |
| 45 | $\ce{C2H5O}$ or $\ce{CO2H}$ | an ethyl ester, or an acid |
| 77 | $\ce{C6H5}$ | a ring of benzene |
| 79, 81 | $\ce{Br}$ | the twin of bromine is gone afterwards |

The last column says "hints at". A gap of 31 strikes out a suspect that has no way to lose 31. It does not close the case for a methyl ester.

There are also gaps that make no sense. No common piece has a mass between 3 and 14. If your first gap is 5 or 11, you have the wrong peak for the molecular ion, or something else flew with your substance.

## Even and odd {#sec:frg-even-odd}

Here is a small trick that saves much time. Take a molecule without nitrogen. Its mass is an even number (Chapter 2). Now look whether the peak of a piece is odd or even.

*One broken bond* takes off a radical, as $\ce{CH3}$ with 15 or $\ce{C2H5}$ with 29. These have odd masses, because one hand is free where the bond was. Even minus odd is odd. So the ions that come from one broken bond stand at *odd* numbers: 71, 57, 43, 29.

*A whole molecule* that leaves, as $\ce{H2O}$ with 18 or $\ce{C2H4}$ with 28, has an even mass. Then the ion that stays has an *even* number. For this, one broken bond is not enough. At least two bonds must open and a new one must form.

In hexane you find 56 (74), nearly as tall as 57. The measured gap is $86.1096 - 56.0628 = 30.0468$, and $\ce{C2H6}$ has 30.0469. A whole molecule of ethane left. So an even peak that is tall says that something more interesting than one cut has happened. We write it down and wait. In @sec:frg-jump an even peak solves a case.

::: remark rem:frg-nitrogen (With nitrogen it turns round)
A molecule with one nitrogen atom has an odd mass. One broken bond gives an even number, if the nitrogen atom is in the ion, and an odd one if it is in the piece that left. Isotope peaks do not count here: 58 beside 57 has a carbon-13 atom.
:::

## Two losses of 28 {#sec:frg-28}

The number 28 stands for carbon monoxide and for ethene. The first says that there was a $\ce{C=O}$. The second says that there was a chain. These are two different stories, and the whole number does not know which one it tells.

::: example ex:frg-28 (Carbon monoxide or ethene?)
Two ions with the same mass lose 28. One of them loses $\ce{CO}$, and the other loses $\ce{C2H4}$. By how much do the peaks differ?

*Add up the atoms.* For $\ce{CO}$: $12 + 15.9949 = 27.9949$ u. For $\ce{C2H4}$: $24 + 4 \times 1.00783 = 28.0313$ u. The difference is 0.0364 u.

*Can the instrument see this?* It depends on the mass at which you look. Near 72 the difference is $0.0364/72$, or 506 ppm. To part the two peaks takes a resolving power of about $72/0.0364 = 2000$, and near 208 about 5700. The instrument of our records has 3000. It would part them at 72 and not at 208.

*Do you need to part them?* Not always. When only *one* of the two is there, it is enough to measure where it stands. An error of 5 ppm at 208 is 0.001 u, and the gap between the two is 35 times as large.
:::

::: figure fig:frg-co-or-ethene {fig=a2-04-co-or-ethene width=1}
Pieces with the same whole number under the lens. Left: the two losses of 28, computed. Right: two *ions* that are both called 43, measured in hexane and in ethanal. Records: Empa in MassBank, by Begley and others, CC BY.
:::

The same care is needed for ions. The peak at 43 of hexane stands at 43.0550, and that is $\ce{C3H7+}$, computed as 43.0542. The peak at 43 of ethanal stands at 43.0185, and that is $\ce{CH3CO+}$, computed as 43.0178 (@fig:frg-co-or-ethene). Both spectra "have 43". If you only have whole numbers, write both formulas into your notes.

::: example ex:frg-acetyls (Two times 42)
A molecule $\ce{C11H12O4}$ gives ions at 208.0730, 166.0624 and 124.0519. (These are the computed masses of the ions. The molecule comes back in Chapter 14, with all its witnesses.) What leaves, and how often?

*Subtract.* $208.0730 - 166.0624 = 42.0106$, and $166.0624 - 124.0519 = 42.0105$. The same piece leaves two times.

*Name it.* With the mass 42 there are propene, $\ce{C3H6}$ with 42.0470, and ketene, $\ce{CH2=C=O}$ with 42.0106. It is ketene. Propene would be 0.0364 u away, the same difference as before, because again $\ce{CH4}$ stands against $\ce{O}$.

*What does it say?* A whole molecule leaves each time, so the masses stay even. Ketene leaves from a group $\ce{CH3-C(=O)-O}$ on a ring, and a hydrogen atom stays behind on the oxygen atom. Two times 42 says: there were two such groups. It does not say where on the ring they were.
:::

::: check chk:frg-losses
@fig:frg-check-losses has the peaks of methyl butanoate, $\ce{CH3CH2CH2-CO-O-CH3}$. The molecular ion at 102 is so small that it is not in the list.

1. Which pieces are missing at 87, at 71, at 59 and at 43? Which bond was cut each time?
2. Two of the peaks come from the same bond. Which two?
3. One peak has an even number. How large is the gap, and what does "even" tell you? You do not need to explain more yet.
4. A friend says that 71 lost 28 and gave 43, so there must be ethene. Give another loss of 28, and say how one could decide.
:::

::: figure fig:frg-check-losses {fig=a2-04-check-losses width=1}
For @chk:frg-losses. Five single peaks of methyl butanoate, and the place of the molecular ion. Heights from the NIST WebBook [@linstrom2026]; the other peaks are left out.
:::
