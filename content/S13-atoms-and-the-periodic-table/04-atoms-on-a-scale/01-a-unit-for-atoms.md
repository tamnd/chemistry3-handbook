---
title: A unit for atoms
---

What is the mass of one atom of gold? In grams it is the number in @fig:iso-gram-is-too-large. Try to read it aloud. Try to copy it without a mistake.

::: figure fig:iso-gram-is-too-large {fig=s13-04-gram-is-too-large width=1}
The mass of one atom of gold in grams. After the point come 21 zeros.
:::

The number is right, and nobody can work with it. The fault is in the unit. You do not weigh a letter in tonnes, and you do not measure a pencil in kilometres. An atom needs a unit of its own size.

## Weigh atoms against atoms {#sec:iso-against-carbon}

How do you find a good unit? Take one atom and compare all others with it. Chemists have agreed on an atom of carbon-12. Its nucleus has 6 protons and 6 neutrons.

@fig:iso-weigh-against-carbon shows the idea with a balance. No such balance exists for single atoms. The comparison is real all the same, and @sec:sort-them-in-flight shows how it is done.

::: figure fig:iso-weigh-against-carbon {fig=s13-04-weigh-against-carbon width=1}
One atom of carbon-12 against one and against three atoms of helium-4. The balance is only a picture of the comparison.
:::

One helium atom is far too light. Three helium atoms and one carbon atom stand nearly level. So a helium atom has about a third of the mass of a carbon atom.

Now cut the mass of the carbon atom into twelve equal parts. One part is the unit.

::: definition def:iso-atomic-mass-unit (The atomic mass unit) {lean="none: an agreement on a unit"}
One *[atomic mass unit]{.idx}*, written 1 u, is one twelfth of the mass of one atom of carbon-12.
:::

In this unit an atom of carbon-12 has the mass 12 u, exactly. This is no measurement. It is an agreement, like the length of a metre. All other masses are measured against it.

@fig:iso-one-u shows what the agreement is good for. The masses are now numbers that you can say. Hydrogen-1 has 1.008 u, helium-4 has 4.003 u, and gold-197 has 196.97 u.

::: figure fig:iso-one-u {fig=s13-04-one-u width=1}
Atoms as rows of bricks, and each brick is 1 u. This is a picture of the mass, and not of the form of an atom.
:::

The numbers are close to the mass numbers 1, 4 and 197. There is a reason. A proton and a neutron each have a mass near 1 u, and an electron has almost none. So the count of protons and neutrons is nearly the mass in u.

::: misconception mis:iso-whole-numbers (Atomic masses are whole numbers)
*"Gold-197 has the mass 197."* That is the mass number. It is a count, so it is a whole number. The mass is measured, and it is 196.967 u. Only for carbon-12 are the two exactly equal, and that is so because the unit was made from this atom.

In a study with more than 3000 students of the upper school years, many wrong answers had this pattern: masses of atoms are whole numbers [@schmidt2003]. For a quick guess the whole number is good enough. When you compute a mean, the small difference counts, as @sec:back-from-the-mean will show.
:::

## Back to the gram {#sec:iso-back-to-the-gram}

How large is 1 u in grams? This has been measured with great care [@codata2022]:
$$ \qty{1}{u} = \qty{1.66}{} \times 10^{-27}\ \text{kg} = \qty{1.66}{} \times 10^{-24}\ \text{g}. $$
With this one number you can go from an atom to things that you hold in your hand.

::: example ex:iso-unit (How many atoms are in a copper coin?)
A coin of pure copper has a mass of 5 g. The mean mass of a copper atom is 63.546 u. How many atoms are in the coin?

First write the mass of one atom in grams:
$$ \qty{63.546}{} \times \qty{1.6605}{} \times 10^{-24}\ \text{g} = \qty{1.055}{} \times 10^{-22}\ \text{g}. $$
Then see how often it fits into 5 g:
$$ \frac{\qty{5}{g}}{\qty{1.055}{} \times 10^{-22}\ \text{g}} = \qty{4.7}{} \times 10^{22}. $$
That is 47 thousand billion billion atoms. A billion is a thousand millions. Suppose that you count one atom each second and never sleep. You need 1.5 million billion years. The whole universe is a hundred thousand times younger.
:::

@fig:iso-coin-count shows the same way as a picture. Go along it from left to right when you do such a problem.

::: figure fig:iso-coin-count {fig=s13-04-coin-count width=1}
From a coin to a count. You divide the mass of all by the mass of one.
:::

"How many times as heavy" is the question that the unit answers best. An atom with 24 u is twice as heavy as one with 12 u. You need no gram for this. @fig:iso-check-how-many-times has four such pairs for you.

::: figure fig:iso-check-how-many-times {fig=s13-04-check-how-many-times width=1}
For the questions below. The numbers are mass numbers, and that is good enough here.
:::

::: check chk:a-unit-for-atoms
1. Look at @fig:iso-check-how-many-times. How many of the light atoms on the right does it take to make each balance level? In one case no whole number works. Which one is it?
2. Why is the mass of carbon-12 exactly 12 u, while the mass of helium-4 is not exactly 4 u?
3. Somebody says: "An atom of gold is heavy, it has 197 grams." What went wrong?
:::
