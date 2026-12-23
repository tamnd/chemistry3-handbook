---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. A pencil and a calculator are enough, and no problem needs a substance. The shares of the isotopes are in @sec:twp-shares and in the text. All ions have one charge.

## First steps

::: exercise exr:twp-chlorine-gas {level=1 kind=computation}
A molecule of chlorine gas has two chlorine atoms.

1. Draw the table of two draws and write the mass and the chance into each field.
2. Which pattern do you get, with 100 for the tallest peak?
3. The molar mass of the gas is 70.9 g/mol. How many of its molecules have the mass 71?
:::

::: exercise exr:twp-strike-out (Strike out) {level=1 kind=data}
A record of Empa has a molecular ion at 112 [@empaei2025]. Six formulas with this mass are on the list:

$\ce{C8H16}$, $\ce{C7H12O}$, $\ce{C6H8S}$, $\ce{C3H6Cl2}$, $\ce{CH2BrF}$ and $\ce{C6H5Cl}$.

Take the clues one after the other. For each suspect write "excluded because" or "still here".

1. At 114 there is a peak with more than 10 percent of the peak at 112.
2. At 116 there is less than 1 percent.
3. The peak at 114 has 31.1 percent.
4. The peak at 113 has 5.8 percent. How many carbon atoms are this?
5. Write the last line of the file. What do you know, and what do you not know?
:::

::: exercise exr:twp-carbons {level=1 kind=computation}
Four molecular ions without a halogen and without sulfur. The heights of M+1 are invented.

| Ion | A | B | C | D |
| --- | --- | --- | --- | --- |
| M+1, in percent of M | 4.4 | 8.7 | 13.0 | 21.5 |

1. How many carbon atoms has each of them?
2. Each height is good to one point. For which ion does this do the most harm, if you ask for the *percent* of the carbon atoms?
3. A fifth ion has 8.1 percent and one nitrogen atom. How many carbon atoms does it have?
:::

## Two ideas at once

::: exercise exr:twp-how-many-bromines {level=2 kind=data}
Another gas from the collection of Empa. The heights are in percent of the tallest peak [@empaei2025]. We left out some smaller peaks.

| $m/z$ | 50 | 79 | 81 | 129 | 131 | 189 | 191 | 193 | 208 | 210 | 212 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| height | 8.1 | 14.3 | 14.3 | 100 | 98.8 | 3.8 | 7.6 | 3.7 | 3.4 | 6.7 | 3.2 |

1. How many bromine atoms are in the ions of each group?
2. Which mass was lost on the way from 208 to 189, from 208 to 129, and from 129 to 50?
3. Write the formula of the molecule.
4. The group at 208 is small. Why is it still the most useful one?
:::

::: exercise exr:twp-lost-one {level=2 kind=data}
@fig:twp-cluster has the groups of peaks of one substance. The heaviest group is the molecular ion.

1. Which halogen atoms does the molecular ion have? Compute the pattern and compare.
2. For each other group: which halogen atoms are still there, and which mass was lost?
3. The small bar at 177 has 1.8 percent of the bar at 176. How many carbon atoms does this suggest?
4. Put the formula together. Which atoms can leave no mark in any pattern?
:::

::: figure fig:twp-cluster {fig=a2-03-problem-cluster width=1}
For @exr:twp-lost-one. Each group is named by its lightest peak. The heights are in percent of the tallest peak of the record. Measured: Empa, a record of MassBank, CC BY; its name is in the solution. We drew the bars again from the list, show four groups and left out the others.
:::

::: exercise exr:twp-sulfur-or-carbon {level=2 kind=context}
In a file, the molecular ion stands at 146. M+1 has 9.7 percent and M+2 has 4.9 percent. All numbers are computed. Three formulas are on the list: $\ce{C11H14}$, $\ce{C8H18O2}$ and $\ce{C8H18S}$.

1. A friend says: "The tall M+2 comes from two ¹³C atoms." How many carbon atoms would that need? How heavy would they be?
2. Estimate M+1 and M+2 for each of the three formulas. Which one is left?
3. Another friend uses only M+1, divides by 1.08 and gets nine carbon atoms. Where does the ninth come from?
:::

::: exercise exr:twp-not-the-lightest {level=2 kind=computation}
Think of a molecule with four chlorine atoms and one carbon atom, $\ce{CCl4}$. Carbon is ¹²C here.

1. Compute the five shares $P_0$ to $P_4$ with @eq:twp-binomial.
2. Which mass is the most common one? How many percent of the molecules have it?
3. Take a *single way* to build the molecule: heavy in the first place, light in the other three. Is this way more common or less common than "all four light"? How can the peak at 154 still be the tallest?
4. The record of this substance shows no molecular ion at all. Which group would you use to count the chlorine atoms, and what do you have to add?
:::

::: exercise exr:twp-thirty-pairs {level=2 kind=estimation}
Somebody plays the lab @lab:twp-cards with 30 pairs and stops. The pile with 74 is empty. "So my molecule has only one chlorine atom", the player writes.

1. How many pairs with 74 do you expect in 30 pairs?
2. What is the chance that there is none at all?
3. How large is the scatter of the pile with 72, in pairs and in percent of its height?
4. How many pairs would you need so that this scatter is 5 percent?
:::

::: exercise exr:twp-overlap {level=2 kind=data}
Trichloromethane, $\ce{CHCl3}$, has a weak group between 117 and 122 (@fig:twp-overlap). Two ions are there on top of each other: the whole molecule, $\ce{CHCl3^{.+}}$, and the ion that has lost its hydrogen atom, $\ce{CCl3^+}$.

1. Which of the six bars belong to which ion?
2. Both ions have three chlorine atoms. Take the bar at 117 as pure $\ce{CCl3^+}$ and the bar at 118 as pure $\ce{CHCl3^{.+}}$. Compute the four other bars.
3. Compare with the record. How large are the misses, in percent of the tallest peak of the whole spectrum?
4. Somebody reads 117 and 118 as M and M+1 of one ion. What would follow for the number of carbon atoms?
:::

::: figure fig:twp-overlap {fig=a2-03-problem-overlap width=1}
For @exr:twp-overlap. The heights are in percent of the tallest peak of the record, which stands at 83. Measured: Empa, record MSBNK-Empa_Air_Pollution-EAP__CHCL3 of MassBank, CC BY; we drew the bars again from the list.
:::

::: exercise exr:twp-slips {level=2 kind=context views=true}
A box holds 100 slips of paper, one for each molecule of a crowd. Somebody has sorted them. The box is invented.

| On the slip | ³⁵Cl ⁷⁹Br | ³⁷Cl ⁷⁹Br | ³⁵Cl ⁸¹Br | ³⁷Cl ⁸¹Br |
| --- | --- | --- | --- | --- |
| Slips | 39 | 12 | 37 | 12 |

1. *From slips to a spectrum.* Draw the pattern with 100 for the tallest peak.
2. *From a spectrum to slips.* An ion with two atoms of the same halogen gives 100 : 64 : 10. Draw a crowd of 20 molecules for it. Which halogen is it, and how many molecules have no heavy atom, one, and two?
3. A spectrum shows 100 : 98. Draw two *different* crowds that both give it: one pure substance, and one mixture of two substances. What would you ask next?
:::

## Three stars

::: exercise exr:twp-prove-n {level=3 kind=derivation}
The proof of @thm:twp-binomial counts all ways at once. Now prove it by letting the atoms join one after the other.

1. Show that the theorem is right for $n = 1$.
2. Let it be right for $n$ atoms. Let one more atom join. Show that the new share is $p\,P_k + q\,P_{k-1}$, and that this is the theorem for $n + 1$ atoms. Which rule of the boxes in @fig:twp-steps do you need?
3. Show that the mean number of heavy atoms is $nq$. So the mean mass of the crowd is the molar mass that you know from the periodic table.
:::

::: exercise exr:twp-overtake {level=3 kind=derivation}
Take a molecule with $n$ carbon atoms, and look only at carbon.

1. Show that $P_k/P_{k-1} = r\,(n-k+1)/k$ with $r = 0.0107/0.9893$.
2. From which $n$ on is M+1 taller than M?
3. From which $n$ on is M+2 taller than M+1?
4. Find a simple rule for the most common number of ¹³C atoms in a large molecule. Test it with $n = 2000$.
:::

::: exercise exr:twp-old-solvent {level=3 kind=data}
In a cellar stands an old can with the word "cleaner" on it, and nothing else. It stays closed. People from the collection of dangerous waste took it away, and a laboratory sent the list of @fig:twp-old-solvent. The story is invented. The list is the sum of two records of Empa, one part of each.

1. Compare each group with @fig:twp-family. Which groups fit one, two, three or four chlorine atoms, and which fit none of these?
2. Begin on the right. Which ion stands at 117? Which ion would it leave if it loses one more chlorine atom, and at which mass?
3. Peel the group 82 to 88. Take the bar at 82 as the ion that you found in question 2, and subtract its pattern. What stays?
4. Which two substances fit? Which sentence about the can may you write, and which one not?
:::

::: figure fig:twp-old-solvent {fig=a2-03-problem-old-solvent width=1}
For @exr:twp-old-solvent. The heights are in percent of the tallest peak. Added by us from two measured records of Empa in MassBank, CC BY; their names are in the solution.
:::

::: exercise exr:twp-how-many-ions {level=3 kind=estimation}
You see M and M+2 of an unknown ion, and nothing else, because the rest is lost in the grass. It is $\ce{Cl2}$ with 100 : 64 or one Br with 100 : 97.

1. Of all ions in the two peaks, which share is in M+2, for each of the two cases?
2. Let $N$ ions be counted in the two peaks together. How large is the scatter of this share?
3. You draw the border in the middle between the two cases, and you want the border to be three spreads away from both. How many ions do you need?
4. Now the grass is gone. How many ions do you need before the *absence* of M+4 strikes out $\ce{Cl2}$ with a risk of one in a thousand? Compare the two ways.
:::

::: exercise exr:twp-break-it (Break it) {level=3 kind=context views=true}
@fig:twp-break has a molecular ion at 400 and a verdict from a program: "M+2 is 4.3 percent. ³⁴S gives 4.5 percent. The molecule has one sulfur atom." The formula behind the numbers is invented, and it has only C, H and O.

1. Break the verdict with the bar at 401. How many carbon atoms are there, and what do they give at M+2?
2. How much is left? How many oxygen atoms could explain it?
3. Turn your answer into a picture. Draw the bar at 402 as a stack of its parts, once for your formula and once for a molecule with the same carbon atoms and one sulfur atom.
4. Which other measurement would settle it? Compute what it should show.
:::

::: figure fig:twp-break {fig=a2-03-problem-verdict width=1}
For @exr:twp-break-it. The two small bars are drawn again under a lens. The numbers are computed for a formula that stands in the solution, and the verdict is invented.
:::
