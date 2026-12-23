---
title: Odd and Even
---

## Count the hooks {#sec:mas-hooks}

Some clues cost nothing. Here is one that needs no decimals, no computer and no good instrument. You only look whether a number is odd or even.

Write down the common atoms of organic molecules with two numbers: the mass number of the most common isotope and the valence, which is the number of bonds that the atom makes (@def:shr-valence). Think of the bonds as hooks.

| Atom | Mass number | Hooks | |
| --- | --- | --- | --- |
| H | 1, odd | 1, odd | alike |
| C | 12, even | 4, even | alike |
| O | 16, even | 2, even | alike |
| S | 32, even | 2, even | alike |
| F, Cl, Br, I | 19, 35, 79, 127, odd | 1, odd | alike |
| P | 31, odd | 3, odd | alike |
| Si | 28, even | 4, even | alike |
| N | 14, even | 3, odd | *different* |

One atom does not fit in. Nitrogen is the only one with an even mass and an odd number of hooks.

::: figure fig:mas-odd-valence {fig=a2-02-odd-valence width=1}
Six atoms with their hooks. In five of them mass number and number of hooks are both odd or both even. Nitrogen breaks the pattern.
:::

Now hook the atoms together. A bond uses two hooks, one from each side. In a finished molecule no hook is left over, so the number of all hooks is even. This is the whole secret.

::: theorem thm:mas-nitrogen-rule (The nitrogen rule) {lean="none: the proof below is a count of odd and even numbers, and no file for it exists yet"}
Let a molecule be made of H, C, N, O, F, Si, P, S, Cl, Br and I. Each atom has its common isotope and the number of hooks from the table, and no hook is free. Then the mass number of the molecule is odd if the number of its nitrogen atoms is odd, and it is even if the number of its nitrogen atoms is even or zero.
:::

::: proof {of=thm:mas-nitrogen-rule}
Each bond uses two hooks, so the sum of all hooks in the molecule is twice the number of bonds. It is an even number.

Go through the atoms and compare two sums, the sum of the hooks and the sum of the mass numbers. For each atom that is not nitrogen the two numbers are both odd or both even, so their difference is even. For each nitrogen atom the difference is $14 - 3 = 11$, which is odd. So the difference of the two sums is odd if the number of nitrogen atoms is odd, and even if it is even. The sum of the hooks is even. So the sum of the mass numbers is odd exactly when the number of nitrogen atoms is odd.
:::

People call this the **nitrogen rule**. The proof does not ask how the atoms are joined, and it does not mind double bonds. It also does not mind sulfur with four or six hooks or phosphorus with five, because this does not change odd into even. Compare it with @eq:ske-unsaturation. There, too, an odd number of nitrogen atoms needs an odd number of hydrogen and halogen atoms, or $D$ is not whole. It is the same count, once for the hooks and once for the mass.

::: example ex:mas-odd (An odd number)
A molecular ion has the mass 185.0836. What can you say before you open a computer, and what after it?

Before: 185 is odd. If the peak is the whole molecule, it has one nitrogen atom, or three, or five. Every formula without nitrogen and every formula with two or four is struck out.

After: with C, H, up to four N and up to eight O, only one formula lies within 5 ppm. It is $\ce{C12H11NO}$ with 185.0835 for the ion, 0.5 ppm away. It has one nitrogen atom, and $D = (24 + 2 + 1 - 11)/2 = 8$. The two clues do not contradict each other.
:::

::: figure fig:mas-odd-or-even {fig=a2-02-odd-or-even width=1}
Two molecular ions with their small neighbours: 185 has a nitrogen atom, and 166 has none. Computed from the isotopes for $\ce{C12H11NO}$ and $\ce{C9H10O3}$ [@nistisotopes2015].
:::

## When a hook is free {#sec:mas-rule-fails}

The rule has the words "no hook is free" in it. Take them seriously. Nitrogen monoxide, $\ce{NO}$, has one nitrogen atom and the mass 30. Nitrogen dioxide, $\ce{NO2}$, has one nitrogen atom and the mass 46. Both are even, and both are radicals: they have an odd number of electrons, so one electron has no partner and one hook stays free. For them the rule does not hold.

The most important molecules with a free hook are in the spectrum itself. Break one bond, and each of the two pieces has a free hook. So for a fragment that came from one broken bond everything is reversed: without nitrogen its mass is *odd*. Look back at propane. The molecule has 44, and the pieces with one bond less are 43 and 29. Now 28. It is even, so more than one hook is free or closed again: $\ce{C2H4^{.+}}$ has lost a whole molecule, $\ce{CH4}$, and it is a complete molecule, too.

| Ion | Without N, or with an even number of N | With an odd number of N |
| --- | --- | --- |
| whole molecule, or what is left when a whole molecule has gone | even | odd |
| fragment by one broken bond; the molecule with a proton, [M+H]⁺ | odd | even |

Read the table in both directions. If a spectrum has nearly only odd peaks and the last one is even, this fits a molecule without nitrogen. If the last tall peak is odd, there are two stories: a molecule with nitrogen, or no molecule at all, as in tetrachloromethane with 117.

## Three small traps {#sec:mas-traps}

*The name of the peak.* The rule is about mass numbers. In small molecules the mass number is the rounded exact mass, but the decimals add up. The alkane $\ce{C31H64}$ has the mass number 436, and its exact mass is 436.501. Somebody who rounds gets 437 and starts to look for nitrogen. From about 400 u on, count the mass number from the formula and do not round.

*The isotope.* Take the peak with the common isotopes. The small neighbour one unit higher has a ¹³C, and it is odd in every molecule without nitrogen.

*The direction.* The rule excludes. An even mass excludes one nitrogen atom, and it allows two. Caffeine has four of them, and its mass is 194.

All in all the rule is a cheap test that a formula must pass, and it takes one second [@wikipedianitrogenrule2026]. It is a good habit to do it first, before you believe a list that a program has printed.
