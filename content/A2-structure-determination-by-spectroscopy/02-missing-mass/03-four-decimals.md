---
title: Four Decimals
---

## One and one is not two {#sec:mas-not-a-count}

If atoms were made of bricks that weigh exactly one unit each, all masses would be whole numbers, and this chapter would end here. They are not. Here are the masses of the light isotopes that you need most, in u [@nistisotopes2015].

| Isotope | Mass, in u | Above or below the whole number, in thousandths |
| --- | --- | --- |
| ¹H | 1.007825 | 7.8 above |
| ¹²C | 12 | 0 |
| ¹⁴N | 14.003074 | 3.1 above |
| ¹⁶O | 15.994915 | 5.1 below |
| ¹⁹F | 18.998403 | 1.6 below |
| ³²S | 31.972071 | 27.9 below |
| ³⁵Cl | 34.968853 | 31.1 below |

Carbon is exactly 12, because people chose it so (@def:iso-atomic-mass-unit). For the others nobody had a choice. Six protons, six neutrons and six electrons weigh 12.0989 u if you weigh them one by one. Together, as an atom of carbon, they weigh 12. When a nucleus forms, it gives away energy, and this energy had a mass. Each nucleus gave away another amount. So each isotope has a small rest of its own, and @fig:mas-not-a-count shows these rests.

::: figure fig:mas-not-a-count {fig=a2-02-mass-is-not-a-count width=1}
How far each isotope is from its whole number. Hydrogen is above, oxygen and chlorine are below, and carbon stands on the line by agreement. Data: [@nistisotopes2015].
:::

That is a gift. If all rests were zero, propane and carbon dioxide could not be told apart by weighing. But propane has eight hydrogen atoms, and each of them adds 7.8 thousandths. Carbon dioxide has two oxygen atoms, and each of them takes away 5.1. So the decimals of a mass are a trace of the atoms that are in it.

## The mass of an ion {#sec:mas-exact-mass}

::: definition def:mas-exact-mass (Exact mass) {lean="none: a definition of a sum"}
The **exact mass** of a molecule or an ion is the sum of the masses of its atoms, each taken as one stated isotope. If nothing else is said, it is the most common isotope of each element. For an ion the missing electrons are subtracted.
:::

An electron has 0.00055 u. That looks like nothing. But of 44 u it is 12.5 millionths, and in this chapter we shall fight about five millionths. So take it away. @fig:mas-electron does the sum for carbon dioxide, and the table has all four gases.

::: figure fig:mas-electron {fig=a2-02-electron-counts width=1}
The exact mass of the ion $\ce{CO2^{.+}}$ as a sum with three rows. The last row is one electron, and it counts.
:::

| Gas | Formula | Mass of the formula, in u | Mass of the ion, in u |
| --- | --- | --- | --- |
| carbon dioxide | $\ce{CO2}$ | 43.9898 | 43.9893 |
| dinitrogen monoxide | $\ce{N2O}$ | 44.0011 | 44.0005 |
| ethanal | $\ce{C2H4O}$ | 44.0262 | 44.0257 |
| propane | $\ce{C3H8}$ | 44.0626 | 44.0621 |

These are the four numbers from the opening. Many tables and programs print the third column. The instrument never weighs that. It weighs ions, so compare a measured peak with the last column, and look twice at the heading of a table that somebody else made.

## The mean is nowhere {#sec:mas-average}

What about the molar mass from the periodic table? It is a mean over the isotopes of many atoms, and one molecule has no mean in it. For a molecule of carbon, hydrogen and oxygen the difference is small: for ethanal the mean is 44.053 and the ion has 44.026. With bromine the difference jumps at you.

::: figure fig:mas-average {fig=a2-02-average-is-nowhere width=1}
Left: chloromethane. Right: the molecular ions of dibromomethane. The dashed lines are the molar masses. Measured: Empa, records CH3CL and CH2BR2 of MassBank, CC BY; we drew the bars again from the lists.
:::

Dibromomethane, $\ce{CH2Br2}$, has the molar mass 173.83 g/mol. Its molecular ions stand at 171.8514, 173.8489 and 175.8482. The middle one comes near the mean, and this is an accident: the two isotopes of bromine are nearly equally common, so the mean falls close to the ion with one of each. Look at chloromethane, $\ce{CH3Cl}$, for the normal case. Its molar mass is 50.49 g/mol, and the ions stand at 49.99 and 51.99. At 50.49 there is nothing at all.

So use the molar mass when you weigh a spoonful, and the exact mass when you read a spectrum. Chapter 3 turns these pairs and triples into a clue of their own.

## One hump or two {#sec:mas-resolving}

Can every instrument tell the four gases apart? A peak in the raw data is no thin line. It is a hill, because ions of the same mass do not arrive at exactly the same moment. If two hills stand too close together, they grow into one.

::: definition def:mas-resolving-power (Resolving power) {lean="none: a definition of a ratio"}
The **resolving power of a mass spectrometer** is $R = m/\Delta m$. Here $m$ is the mass of a peak and $\Delta m$ is its width at half of its height.
:::

People use a second definition, too, with two neighbours that have a valley between them [@wikipediaresolutionms2026]. A number for $R$ means little if nobody says which one was taken. We always mean the width at half height.

::: example ex:mas-four-gases (Two gases at 44)
Which resolving power does an instrument need to show carbon dioxide and dinitrogen monoxide as two peaks?

The two ions have 43.98928 u and 44.00051 u. The gap is 0.01123 u. In millionths of the mass this is
$$ \frac{\qty{0.01123}{}}{44} = 255 \times 10^{-6} , $$
or 255 ppm. In this chapter ppm means a millionth of a mass, and it has nothing to do with a concentration.

Two equal hills begin to show a dip between them when their distance is about their width. So $\Delta m$ should not be larger than 0.0112 u, and
$$ R = \frac{44}{\qty{0.0112}{}} = 3900 . $$

An instrument with $R = 1000$ has peaks that are 0.044 u wide. It sees one hump. Ethanal and propane are 0.036 u apart, and for them a resolving power of about 1200 is enough.
:::

::: figure fig:mas-lens {fig=a2-02-four-under-the-lens width=1 interactive=resolve-slider}
A mixture with the same number of ions of all four gases, seen by three instruments. Computed, with hills in the shape of a bell curve. On the screen you can raise the resolving power and watch one hump become two.
:::

## Not sharp, and still exact {#sec:mas-centre}

The instrument of Empa has a resolving power of 3000. At 44 u its peaks are 0.0147 u wide. Then how can the list give 44.02619, with five decimals?

Think of a hill on a map. The hill may be a kilometre wide, and you can still say where its top is to ten metres. When thousands of ions form a peak, the centre of the peak is known much better than its width. So there are two different questions. *Can I see two neighbours as two?* That is the resolving power. *How near is the centre to the truth?* That is the error of the mass, and we give it in ppm:

$$ \Delta = \frac{m_\text{measured} - m_\text{computed}}{m_\text{computed}} \times 10^{6}\ \text{ppm} . $$ {#eq:mas-ppm}

::: example ex:mas-ppm (Is it ethanal?)
The record of ethanal has its molecular ion at 44.02619. Compare it with all four gases of the opening.

The ion of ethanal has 44.02567 u. So
$$ \Delta = \frac{\qty{44.02619}{} - \qty{44.02567}{}}{\qty{44.02567}{}} \times 10^{6} = \frac{\qty{0.00052}{}}{\qty{44.02567}{}} \times 10^{6} = 12\ \text{ppm} . $$

The same sum for the other three:

| Ion | Computed, in u | $\Delta$ of the measured mass, in ppm |
| --- | --- | --- |
| $\ce{CO2^{.+}}$ | 43.98928 | +839 |
| $\ce{N2O^{.+}}$ | 44.00051 | +584 |
| $\ce{C2H4O^{.+}}$ | 44.02567 | +12 |
| $\ce{C3H8^{.+}}$ | 44.06205 | −814 |

Most of the known peaks of this instrument miss by less than 40 ppm. An error of 584 ppm does not happen to it. So this clue excludes three of the four gases, and ethanal is still on the list.
:::

Notice what the clue did *not* say. A sum of masses has no memory of how the atoms were joined. Oxirane, a gas with a ring of two carbon atoms and one oxygen atom, is also $\ce{C2H4O}$ and has the same exact mass to the last digit. No resolving power of the world parts the two. You need another witness for it, or the pieces.
