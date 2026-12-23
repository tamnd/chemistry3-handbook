---
title: Atoms of one element
---

From the density of chlorine gas one finds that a chlorine atom has a mean mass of 35.45 u. For the chemists of the nineteenth century this was a strange number. So many other atoms had masses close to a whole number: carbon 12, nitrogen 14, oxygen 16, sodium 23. What does half a unit mean?

A scale in the laboratory cannot answer this. It weighs a million million atoms and more at once, and from it you get a mean. In a jar with coins of 35 g and coins of 37 g the mean may be 35.45 g, and no coin has this mass. So you must weigh the atoms one by one.

## A scale for single ions {#sec:nuc-a-scale-for-single-ions}

You have met the tools for it in @sec:a-ray-that-bends. A voltage can push a charged particle, and a magnet bends its path. Knock an electron off an atom, and you have a positive ion that both can move. @fig:nuc-mass-spectrometer shows one way.

::: figure fig:nuc-mass-spectrometer {fig=p1-04-mass-spectrometer width=0.85}
One kind of mass spectrometer. With 3000 V and a field of 0.5 T the ions of mass 35 go around a circle with a radius of 9.3 cm. Those of mass 37 need 9.6 cm. The difference is drawn five times too large.
:::

Follow the ions. Each has lost one electron, so each gets the same energy from the 3000 V. At the same energy a heavy ion is slower than a light one, but it is also harder to turn, and this counts for more. The heavy ion makes the wider circle. The two streams arrive about 5 mm apart, and a counter tells how many ions come in each. A graph of the count over the mass is a **mass spectrum**.

::: experiment xp:nuc-aston-chlorine (Chlorine on a photographic plate)
In 1919 Francis Aston sent a stream of positive ions from a tube with a chlorine compound through his instrument [@aston1922, pp. 65-66]. The plate showed four sharp lines, at 35, 36, 37 and 38. There was no line at the atomic weight of that time, 35.46. The lines at 36 and 38 came from chlorine atoms that carry a hydrogen atom, HCl⁺. With a stream of negative ions only 35 and 37 were left.
:::

Today the same lines are measured with many more digits, as in @fig:nuc-chlorine-two-peaks.

::: figure fig:nuc-chlorine-two-peaks {fig=p1-04-chlorine-two-peaks width=0.85}
The mass spectrum of single chlorine ions, drawn from the measured masses [@ciaaw2026] and shares [@iaealivechart2026].
:::

On other mass spectra you find the letters $m/z$ under this axis: the mass number of the ion divided by the number of its charges. Our ions have one charge each, so here $m/z$ is the mass number. An ion of ³⁵Cl that has lost two electrons would stand at 17.5.

So there are two kinds of chlorine atoms. Three of four have a mass near 35 u, and one of four has a mass near 37 u. They make the same green gas and the same salt, and they have the same place in the periodic table. That is where their name comes from. Frederick Soddy called such atoms **isotopes**, from the Greek words for "same place".

## What makes them different? {#sec:nuc-what-makes-them-different}

Moseley had shown that the place in the table is the number of protons. Both kinds of chlorine have 17 of them. The heavier kind must have something more in its nucleus, with mass and without charge.

In 1932 James Chadwick found it. Alpha particles that hit the metal beryllium set free a radiation with no charge, and it throws protons out of materials that contain hydrogen. He concluded that it is a stream of particles about as heavy as a proton [@chadwick1932]. They are called neutrons. @fig:nuc-three-particles puts the three parts of an atom side by side.

::: figure fig:nuc-three-particles {fig=p1-04-three-particles width=0.85}
The three parts of an atom [@codata2022]. The bars show the masses to one scale. The circles show no sizes.
:::

Count the protons and the neutrons together, and you have the **mass number** $A$ of the atom. We write it at the upper left of the symbol: ³⁵Cl has $35 - 17 = 18$ neutrons, and ³⁷Cl has $37 - 17 = 20$. We say "chlorine-35". You may write the proton number at the lower left, but the symbol Cl already says 17. Of the three isotopes of hydrogen in @fig:nuc-isotope-row only the heavier two have neutrons at all.

::: figure fig:nuc-isotope-row {fig=p1-04-isotope-row width=1}
Three isotopes of hydrogen and two of chlorine. Only the nuclei are drawn, and not to scale. ³H is not stable: half of it is gone after 12.3 years [@iaealivechart2026].
:::

What does a neutron change in chemistry? An atom reacts with its electrons, and it has as many electrons as protons. A neutron does not change this number. So isotopes form the same compounds and take part in the same reactions. The difference in mass still shows in small ways. Aston tells of hydrochloric acid that was evaporated slowly until the atomic weight of its chlorine had moved by about 0.02 [@aston1922, p. 136]. For hydrogen the difference is larger than for any other element, because ²H has twice the mass of ¹H.

Now the question about cobalt and nickel has an answer. All natural cobalt is ⁵⁹Co, with 27 protons and 32 neutrons. In nickel 68 of 100 atoms are ⁵⁸Ni, with 28 protons and only 30 neutrons, and the heavier ones are rarer [@ciaaw2026]. Nickel has one proton more and, on average, more than one neutron less. And number 43 was hard to find for a good reason. None of its isotopes is stable. The one that lives longest has a half-life of 4.2 million years, so what was in the young Earth is gone [@iaealivechart2026].

With all this, look once more at the gold leaf that Rutherford shot at, in @fig:nuc-three-views-gold.

::: figure fig:nuc-three-views-gold {fig=p1-04-three-views-gold width=1}
Gold is of one kind only. (b) The dot in each atom should be nearly two thousand times smaller. (c) What is in one atom of ¹⁹⁷Au.
:::

In each atom there are 79 protons and 118 neutrons in the small heavy centre, and 79 electrons in the wide room around it.

::: pitfall pit:nuc-mass-number (A mass number is a count, a mass is a measurement)
The mass number of ³⁵Cl is 35 exactly, because it counts particles. The mass of the atom is 34.96885 u. Its parts, 17 hydrogen atoms and 18 neutrons, have together 35.28899 u when they are far apart. The atom has 0.32014 u less, about one percent. This mass left with the energy that was set free when the nucleus formed.
:::

## From the spectrum to the mean {#sec:nuc-from-the-spectrum-to-the-mean}

Now compute the 35.45 u from the two lines. Do it for a pile of atoms, as for the coins at the start of the chapter.

::: derivation der:nuc-mean-mass (The mean mass from the shares)
Take $N$ atoms. The share $x_1$ of them has the mass $m_1$, and the share $x_2$ has the mass $m_2$. So there are $x_1 N$ atoms of the first kind, and together they have the mass $x_1 N m_1$. The mass of the whole pile is
$$ x_1 N m_1 + x_2 N m_2. $$
Divide it by the number of atoms. The $N$ cancels:
$$ \overline{m} = x_1 m_1 + x_2 m_2. $$ {#eq:nuc-mean-mass}
With more isotopes there are more terms. The shares must add up to 1.

You can also go back. With $x_2 = 1 - x_1$ the equation is $\overline{m} = m_2 - x_1 (m_2 - m_1)$, and so
$$ x_1 = \frac{m_2 - \overline{m}}{m_2 - m_1}. $$ {#eq:nuc-share}
:::

::: example ex:nuc-chlorine (Chlorine from its two lines)
The masses are $m_1 = \qty{34.96885}{u}$ and $m_2 = \qty{36.96590}{u}$ [@ciaaw2026], and the shares are 0.758 and 0.242.

*Solve.* Put them into @eq:nuc-mean-mass:
$$ \overline{m} = \qty{0.758}{} \times m_1 + \qty{0.242}{} \times m_2 = \qty{35.45}{u}. $$

*Look back.* A quick test: the heavy kind is 2.00 u heavier and has 24 percent of the atoms, so the mean must be $0.24 \times 2.00 = 0.48$ u above the light one. That gives 35.45 u again. The beam in @fig:nuc-weighted-balance does the same with two heaps.
:::

::: figure fig:nuc-weighted-balance {fig=p1-04-weighted-balance width=0.85}
The mean mass is the point where the beam is in balance. The large heap has the short arm. The numbers on the arrows are in u.
:::

The beam also shows why 36 cannot be right, although it is halfway between 35 and 37. Halfway is the balance only for two equal heaps. Bromine comes close to this. It has the isotopes ⁷⁹Br with 78.91834 u and ⁸¹Br with 80.91629 u, and the mean mass 79.904 u [@ciaaw2026]. With @eq:nuc-share the share of ⁷⁹Br is $1.01229/1.99795 = 0.507$. There are nearly as many heavy atoms as light ones, and natural bromine has no atom at all with the mass number 80.

How sure is the 35.45? The masses of the isotopes are known to eight digits and more. The shares are less sure, and they are not the same everywhere, because slow changes in nature move the light and the heavy atoms a little apart. In normal materials from the Earth the mean mass of chlorine goes from 35.446 u to 35.457 u [@ciaaw2026]. More digits than the four of 35.45 would be true for one bottle and false for the next.

## Three lines from two kinds of atoms {#sec:nuc-three-lines}

Chlorine gas is made of molecules of two atoms, Cl₂. Send whole molecules through the instrument. Which lines do you expect? Stop here and write down their masses, and which one is the highest.

::: derivation der:nuc-chlorine-pattern (The pattern of a molecule with two chlorine atoms)
Build a molecule from two atoms that you take without looking. The share of ³⁵Cl is $x_1$, and the share of ³⁷Cl is $x_2 = 1 - x_1$. The second atom does not depend on the first one, so the shares multiply:

| First atom | Second atom | Mass number | Share |
| --- | --- | --- | --- |
| 35 | 35 | 70 | $x_1 \times x_1$ |
| 35 | 37 | 72 | $x_1 \times x_2$ |
| 37 | 35 | 72 | $x_2 \times x_1$ |
| 37 | 37 | 74 | $x_2 \times x_2$ |

The spectrometer cannot tell the two middle rows apart, because they have the same mass. So they make one line, and its share is $2x_1x_2$. The three lines have the shares $x_1^2$, $2x_1x_2$ and $x_2^2$. Their sum is $(x_1 + x_2)^2 = 1$, so no pair was forgotten. @fig:nuc-cl2-pattern shows the four rows as a square.
:::

::: lean der:nuc-chlorine-pattern
**A computer checked this.** Lean is a program that checks a proof, step by step. Here it did the count for a molecule with any number $n$ of chlorine atoms. The line with $k$ heavy atoms has the share $x_1^{\,n-k}\,x_2^{\,k}$, multiplied by the number of ways to choose $k$ places out of $n$. For two atoms these are the three lines above. Lean also checked the way back in @der:nuc-mean-mass: the mean mass fixes the shares of two isotopes. It took as given that each atom of a molecule is picked by chance.
:::

::: example ex:nuc-cl2 (The three lines of Cl₂)
With $x_1 = 0.758$ and $x_2 = 0.242$ the shares are
$$ x_1^2 = \qty{0.575}{}, \qquad 2x_1x_2 = \qty{0.367}{}, \qquad x_2^2 = \qty{0.059}{}. $$

*Look back.* The mean of the mass numbers is $70 \times 0.575 + 72 \times 0.367 + 74 \times 0.059 = 71.0$, twice 35.5, as it must be. The printed shares add up to 1.001 because each one is rounded.
:::

::: figure fig:nuc-cl2-pattern {fig=p1-04-cl2-pattern width=1}
(a) Each side of the square is cut at the share of ³⁵Cl, so the areas are the shares of the pairs, in percent. (b) The two equal fields fall on one line, at 72 (computed).
:::

It is easy to forget the middle line, or to expect one line at 71, two times 35.5. But no molecule has the mass number 71. The square shows how common the mixed pair is: more than one molecule in three.

Such a pattern is a fingerprint. In @fig:nuc-pattern-builder chlorine goes down from left to right like a staircase, bromine has its highest line in the middle, and a molecule with one atom of each is different again. Two lines that are 2 units apart, with heights of about 3 to 1, tell a chemist that there is probably one chlorine atom in the ion, before anything else is known about it.

::: figure fig:nuc-pattern-builder {fig=p1-04-pattern-builder width=1 interactive=pattern-builder}
The patterns of three molecules, in percent, over the mass number (computed from the shares in [@iaealivechart2026]). Each atom that is added splits every line in two.
:::

::: simulation sim:nuc-isotope-pattern (The pattern of any molecule) {sim=isotope-pattern}
The program takes a formula and lets each line of one atom meet each line of the next, as in the table of @der:nuc-chlorine-pattern. It throws no dice. For Cl₂ it gives 57.5, 36.7 and 5.9 percent. It knows the isotopes of 23 elements.

- Change the formula from Cl₂ to Br₂ and then to BrCl. Say before each run which line will be the highest.
- Change the shares of the chlorine isotopes. Which mixture gives Cl₂ the shape of Br₂?
- Put one carbon atom and one hydrogen atom into the molecule. Small lines appear between the large ones. Which isotopes make them?
:::

What had to go this time? The old belief that all atoms of one element are equal. They have the same number of protons, and this makes them one element. Their masses can differ. For a long time the mean mass looked like a property of the atom, because nearly every bottle of chlorine has the same mixture.

::: check chk:atoms-of-one-element
1. How many protons, neutrons and electrons are in the ion ³⁷Cl⁻?
2. Natural copper has two isotopes with the masses 62.93 u and 64.93 u, and its mean mass is 63.55 u. Without a calculation, which isotope is more common?
3. Three bottles of chlorine gas come from three countries. Why do you find about the same 35.45 u in each, although no atom has this mass?
4. A friend says that Cl₂ must give two lines, at 70 and 74, with heights of about 3 to 1. What did your friend forget?
:::
