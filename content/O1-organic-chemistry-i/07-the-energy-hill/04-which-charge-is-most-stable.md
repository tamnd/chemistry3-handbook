---
title: Which charge is most stable?
---

Chemists have compared four bromides that differ by one methyl group each time, in warm water with ethanol. At 55 °C half of the last one, with three methyl groups at its carbon atom, is gone after a minute. The one before it, with two, needs more than three days for that. What do methyl groups do for a carbon atom?

If the bromide leaves with both electrons of its bond, a cation is left. So a first step is to ask: how hard is it to make each cation? This section measures it, without any solvent and without any reaction in a flask. Then it asks the same for the other two things that a carbon atom can become, an anion and a radical.

## Two measurements and one sum {#sec:hil-two-measurements}

::: definition def:hil-carbocation (Carbocation)
A **carbocation** is an ion in which a carbon atom has three neighbours, six electrons and the charge +1. The three neighbours lie in one plane, and an empty p orbital stands across it.
:::

The methyl cation in @fig:hil-cation-is-flat is the smallest of them.

::: figure fig:hil-cation-is-flat {fig=o1-07-cation-is-flat width=0.9}
The methyl cation. Three bonds lie in one plane and push each other as far apart as they can, to 120°. Above and below the plane is the empty p orbital, drawn as an outline.
:::

It has the shape that electron pairs ask for: three pairs, one plane (volume P1, Chapter 11). The crystal of the last section showed it for four real carbon atoms.

To make this ion from a neutral molecule, we go in two steps that can both be measured in a gas. First we pull off a hydrogen atom, with one electron of the bond. This leaves a radical and costs the bond energy. Then light knocks one electron out of the radical. This costs its ionization energy. For methane:

- $\ce{CH4 -> CH3^. + H^.}$ costs 439 kJ/mol.
- $\ce{CH3^. -> CH3+ + e-}$ costs 9.84 eV for each radical, and this is $9.84 \times 96.485 = \qty{949}{kJ/mol}$.

Together this is 1388 kJ/mol. It is a huge number, three times the energy of a strong bond. No flask gives so much, and we will come back to that. For now only the comparison counts.

::: example ex:hil-cation-cost (Six cations)
The bond energies are those of Blanksby and Ellison [@blanksby2003], the ionization energies those in the NIST WebBook [@linstrom2026].

| Cation | C−H bond (kJ/mol) | Ionization (eV) | Together (kJ/mol) |
|:------------------|--:|--:|--:|
| methyl, $\ce{CH3+}$ | 439 | 9.84 | 1388 |
| primary, $\ce{CH3CH2+}$ | 423 | 8.117 | 1206 |
| allyl, $\ce{H2C=CH-CH2+}$ | 372 | 8.13 | 1156 |
| secondary, $\ce{(CH3)2CH+}$ | 413 | 7.37 | 1124 |
| benzyl, $\ce{C6H5CH2+}$ | 376 | 7.242 | 1075 |
| tertiary, $\ce{(CH3)3C+}$ | 404 | 6.70 | 1050 |

The uncertainties are 1 to 4 kJ/mol for each entry. The steps between the rows are at least twenty.
:::

The words *primary*, *secondary* and *tertiary* count the carbon atoms at the place with the charge: one, two, three. Read the table from the methyl cation down. The first methyl group in place of a hydrogen atom saves 182 kJ/mol. The second saves 82 more and the third 74. Each one helps, and each one less than the one before. @fig:hil-cation-ladder draws the order.

::: figure fig:hil-cation-ladder {fig=o1-07-cation-ladder width=1}
Six cations in the gas, each compared with its own hydrocarbon. A lower line is a cation that costs less to make. Data: @ex:hil-cation-cost.
:::

One warning belongs to this picture. A larger ion is helped in the gas simply because its charge has more room. In a solvent the solvent does a part of this work, for small ions more than for large ones. So the *order* holds in a flask, and the steps there are much smaller. @sec:the-pass-looks-like-its-neighbour shows how much smaller.

## Why a methyl group helps {#sec:hil-why-methyl-helps}

A methyl group has no lone pair and no double bond. What does it have to give? It has C−H bonds, and one of them can stand beside the empty orbital (@fig:hil-neighbour-bond-helps).

::: figure fig:hil-neighbour-bond-helps {fig=o1-07-neighbour-bond-helps width=1}
The ethyl cation, seen from the side. A C−H bond of the methyl group stands in line with the empty orbital, and its pair of electrons spreads a little into it.
:::

::: definition def:hil-hyperconjugation (Hyperconjugation)
When the electrons of a σ bond spread into an empty or half-empty orbital at the neighbouring carbon atom, we call it **hyperconjugation**. The bond gives a little of itself, and the charge is shared.
:::

This explains two things in the table. A hydrogen atom at the charged carbon atom cannot help in this way, because its only bond lies in the plane, across the empty orbital. A methyl group can, so more methyl groups are better. And the crystal has a trace of it. The three C−C bonds of the cation measure 1.43, 1.44 and $\qty{1.46e-10}{m}$ [@kato2004]. A normal C−C single bond has 1.54 and a double bond 1.34. A part of the difference comes from the flat carbon atom itself, whose bonds are always a little shorter. The rest is what we expect when each bond gets a small share of extra electrons.

Is hyperconjugation a *thing* that one can see? No. It is a word of the orbital model for something that is measured: the lower cost and the shorter bonds. Another model would use other words. The numbers would be the same.

## A neighbour with a double bond {#sec:hil-spread}

The allyl cation breaks the rule of counting. Its charge sits on a carbon atom with only one carbon neighbour, so it is primary. Yet it costs 50 kJ/mol less than the ethyl cation. The reason is in @fig:hil-spread-by-resonance. The π bond next door can move over, and then the charge is at the other end. Neither drawing is the ion. The ion has half of the charge at each end (volume P1, Chapter 10).

::: figure fig:hil-spread-by-resonance {fig=o1-07-spread-by-resonance width=1}
The allyl cation in two drawings, and the benzyl cation in four. A curved arrow turns one drawing into the next one. The ion does not jump between them; it is one thing that no single drawing can show.
:::

The benzyl cation has a ring of benzene at the charged carbon atom, and three places in the ring share the charge. Compare with the methyl cation, and see what one neighbour is worth in the place of one hydrogen atom:

| Neighbour | Saves (kJ/mol) |
|:------------------|--:|
| methyl, $\ce{-CH3}$ | 182 |
| vinyl, $\ce{-CH=CH2}$ | 232 |
| phenyl, $\ce{-C6H5}$ | 313 |

*One neighbour with a π system is worth more than one methyl group.* That sentence is safe. "Allyl is better than tertiary" is not: in the gas three methyl groups beat one vinyl group. Many lists in textbooks put allyl and tertiary at different places, and you now know why. It depends on what is counted, and where.

## Radicals and anions {#sec:hil-radicals-and-anions}

A radical has seven electrons at its carbon atom, one too few. A cation has two too few. So the same neighbours should help a radical too, and less. The first column of @ex:hil-cation-cost shows it. The C−H bond gets weaker from methane (439) over primary (423) and secondary (413) to tertiary (404 kJ/mol): together 35, where the cations differ by 338. A double bond or a benzene ring next door does more for a radical, 67 and 63. The left part of @fig:hil-radical-and-anion-ladders has the ladder of the radicals beside that of the cations.

::: figure fig:hil-radical-and-anion-ladders {fig=o1-07-radical-and-anion-ladders width=1}
Left: what a neighbour saves, for radicals (by the energy to break the C−H bond) and for cations, on one scale. Right: carbanions, by the acid strength of their C−H bond in water; the values for ethene and methane are estimates. Data: [@blanksby2003], [@libretextsacetylide2026], [@wikipediacarbanion2026] and [@reich2024].
:::

::: definition def:hil-carbanion (Carbanion)
A **carbanion** is an ion in which a carbon atom has three neighbours, a lone pair and the charge −1.
:::

A carbanion lacks no electrons. Its carbon atom has a full eight, with one lone pair and a negative charge that carbon holds badly. What helps it, then? Something that takes the charge over, or holds the pair more tightly. A good measure is the acid strength of the C−H bond that leaves the carbanion behind. A small p$K_\mathrm{a}$ is a stable anion.

- *The kind of orbital.* Methane has a p$K_\mathrm{a}$ of about 56 [@wikipediacarbanion2026], ethene 44 and ethyne 25 [@libretextsacetylide2026]. The lone pair sits in an sp³, an sp² and an sp orbital. The more s there is in it, the nearer the pair is to the nucleus. From methane to ethyne this is 31 powers of ten, about 180 kJ/mol.
- *A neighbour that takes the charge.* In propan-2-one the carbon atom beside the C=O group has a p$K_\mathrm{a}$ of 19.3 [@reich2024]. The charge goes over to the oxygen atom, which carries it more easily. That is about 37 powers of ten better than methane.

And methyl groups? Many books write the ladder of the cations upside down: methyl best, tertiary worst. The argument is that a methyl group pushes electrons to a place that has too many already. We looked for the measurement behind it. In the gas, the energy to take $\ce{H+}$ from an alkane was estimated from the ratio in which two products form; the NIST WebBook has the values [@linstrom2026; @depuy1989]. Methane needs $1744 \pm 3$ kJ/mol, ethane $1758 \pm 8$, and 2-methylpropane $1728 \pm 8$, for each of its two kinds of hydrogen atoms. So ethane is worse than methane, as the books say. But 2-methylpropane, with the most methyl groups, is *better* than methane. The simple ladder does not hold in the gas. In solution these anions take a proton from nearly everything, so their p$K_\mathrm{a}$ values are only estimates.

So we do not build on that ladder. For carbanions remember the two bullets above. They are worth 12 to 37 powers of ten, and nobody doubts them.

Look at the four cations of @fig:hil-check-lowest-valley before you answer.

::: figure fig:hil-check-lowest-valley {fig=o1-07-check-lowest-valley width=1}
Four cations that a bromide could leave behind.
:::

::: check chk:which-charge-is-most-stable
1. Put the four cations of @fig:hil-check-lowest-valley in order, the cheapest first. Which two are hard to compare, and why?
2. The third methyl group saves less than the first. Give a reason with the picture of a charge that is shared.
3. Which is the better place for a negative charge: a carbon atom of a double bond or one of a triple bond? Which number says so?
4. "The tertiary cation is stable." What is missing in this sentence, when the ion lives for some picoseconds?
:::

We have compared valleys. The question at the top was about time, and time belongs to the passes. Is there a bridge from the one to the other?
