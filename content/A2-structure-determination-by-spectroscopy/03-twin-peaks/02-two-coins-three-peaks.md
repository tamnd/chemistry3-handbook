---
title: Two Coins, Three Peaks
---

With one bromine atom, a molecule throws one coin. With two bromine atoms it throws two. This section turns the picture into numbers, and it settles your prediction.

## Two bromine atoms {#sec:twp-two-bromines}

Draw a square (@fig:twp-table). On the left side stands what the first bromine atom can be, and at the top what the second one can be. Each of the four fields is one way to build the molecule. Its mass is the sum of the two sides, and its chance is the *product* of the two shares, because the second draw knows nothing of the first.

::: figure fig:twp-table {fig=a2-03-table-of-two-draws width=1}
The table of two draws for two bromine atoms. Two of the four fields have the same mass, 160 u. The instrument cannot part them, so their chances add. Computed from the shares of the isotopes [@nistisotopes2015].
:::

One field has the mass 158, one has 162, and *two* fields have 160. A molecule with ⁷⁹Br on the left and ⁸¹Br on the right weighs as much as one with the two exchanged. The two fields land in one peak. So the middle is about twice as high as its neighbours: answer B of the prediction. Answer A forgets that there are two ways to the middle. Answer C would need atoms that agree with each other before they are drawn.

::: example ex:twp-two-bromines (Two bromine atoms, with numbers)
The shares are $p = 0.5069$ for ⁷⁹Br and $q = 0.4931$ for ⁸¹Br. The three chances are:
$$ p^2 = \qty{0.2569}{}, \qquad 2pq = \qty{0.4999}{}, \qquad q^2 = \qty{0.2431}{}. $$
Together they are 1, as they must be. Divide by the largest one and multiply by 100:
$$ \qty{51.4}{} : 100 : \qty{48.6}{}. $$
Dibromomethane, $\ce{CH2Br2}$, has its molecular ion at 172, 174 and 176. The record of Empa has the heights 51.8, 100 and 53.1 [@empaei2025]. The first number fits. The last one is 4.5 points too high, and we do not know why. The shape is still easy to see, and no other small number of halogen atoms has it.
:::

::: figure fig:twp-dibromomethane {fig=a2-03-dibromomethane-measured width=1}
Dibromomethane. Bars: measured. Rings: computed for two bromine atoms at 172 to 176 and for one bromine atom at 93 and 95. Which peaks belong to an ion that has lost a bromine atom? Measured: Empa, record MSBNK-Empa_Air_Pollution-EAP__CH2BR2 of MassBank, CC BY; we drew the bars again from the list and left out bars below 3.
:::

At 93 and 95 there is a second group, 100 to 97. This is a pair of equal twins, so *one* bromine atom is left in it. The distance to the molecular ion is 172 less 93, and that is 79, the mass of the bromine atom that has gone. The molecule lost one atom, and the signature lost one step.

## Two chlorine atoms {#sec:twp-two-chlorines}

Chlorine throws a coin that falls on "heavy" only one time in four. The table is the same, with other numbers on its sides.

::: example ex:twp-dichloromethane (Dichloromethane)
With $p = 0.7576$ and $q = 0.2424$:
$$ p^2 = \qty{0.5740}{}, \qquad 2pq = \qty{0.3673}{}, \qquad q^2 = \qty{0.0588}{}, $$
and with the tallest one set to 100 this is $100 : 64.0 : 10.2$. The record of dichloromethane, $\ce{CH2Cl2}$, has 100 : 63.7 : 10.1 at 84, 86 and 88 [@empaei2025]. All three agree within half a point.

The tallest peak below them is at 49, with a neighbour at 51 that has 32.6 percent of its height. This is the signature of one chlorine atom. And 84 less 49 is 35.
:::

::: figure fig:twp-dichloromethane {fig=a2-03-dichloromethane-measured width=1}
Dichloromethane. Bars: measured. Rings: computed, for two chlorine atoms from 84 on and for one chlorine atom at 49 and 51. Measured: Empa, record MSBNK-Empa_Air_Pollution-EAP__CH2CL2 of MassBank, CC BY; we drew the bars again from the list and left out bars below 5.
:::

Dichloromethane makes people drowsy when they breathe it, and it is suspected of causing cancer. Dibromomethane is harmful to breathe [@pubchem2026]. Here they are lists of numbers, and they stay that.

## From two atoms to many {#sec:twp-many}

For three atoms a square is not enough, and for four atoms nobody can draw the table on paper. But you do not need all its fields. You need only to know how many fields land in the same peak.

Think of the molecule as a row of $n$ places, one for each atom of the element. In each place stands a light atom or a heavy one. A row with $k$ heavy atoms has $k$ places that are chosen out of $n$. The number of such choices is the binomial coefficient $\binom{n}{k}$ from F1 (@eq:cha-ways).

::: theorem thm:twp-binomial (The pattern of n equal atoms) {lean="none: the binomial distribution, proved by counting in this section"}
An ion has $n$ atoms of an element with two isotopes. The heavy isotope is $d$ units heavier than the light one. A light atom has the share $p$ and a heavy one the share $q = 1 - p$, and each atom is drawn without regard to the others. Then the share of the ions that have exactly $k$ heavy atoms is
$$ P_k = \binom{n}{k}\, p^{\,n-k}\, q^{\,k}, $$ {#eq:twp-binomial}
and their peak stands $k\,d$ units above the lightest one.
:::

::: proof {of=thm:twp-binomial}
Take one fixed row, for example with heavy atoms in the first $k$ places and light atoms in all others. The draws do not depend on each other, so the chances multiply. The product has $k$ factors $q$ and $n-k$ factors $p$, and this gives $p^{n-k}q^k$. Now move the heavy atoms to other places. The factors are the same in another order, so each row with $k$ heavy atoms has the same chance.

How many such rows are there? As many as there are ways to choose $k$ places out of $n$, and this is $\binom{n}{k}$. Two different rows cannot both be true for one ion, so their chances add. The sum of $\binom{n}{k}$ equal terms is $P_k$. Each heavy atom adds $d$ units to the mass, so all these ions weigh $k\,d$ units more than the lightest one.
:::

::: figure fig:twp-steps {fig=a2-03-binomial-steps width=1}
One, two, three and four atoms. The numbers in the boxes count the ways. Each box is the sum of the two boxes above it, because the last atom is light or heavy. The bars beside each row are the patterns of bromine. Computed.
:::

For the tallest peak you still have to divide. There is a shorter way that you can do without a calculator. Compare a peak with its left neighbour:
$$ \frac{P_k}{P_{k-1}} = \frac{n-k+1}{k}\cdot\frac{q}{p}. $$ {#eq:twp-steps}
For the first step, from M to M+2, this is $n\,q/p$. For chlorine it is $0.320\,n$ and for bromine $0.973\,n$.

So the second peak counts for you. If M+2 is at 32 percent of M, there is one chlorine atom. At 64 percent there are two, and at 96 percent there are three. With four chlorine atoms it is 128 percent, and then M+2 is the tallest peak and M is no longer the first thing you see.

Do you see the trap? *Three chlorine atoms* have M+2 at 96, and *one bromine atom* has it at 97. No eye can part these. The rest of the pattern does: three chlorine atoms go on with 31 and 3, and one bromine atom stops.

::: figure fig:twp-toss {fig=a2-03-toss-and-stack width=1 interactive=toss-and-stack}
Molecules with two chlorine atoms are drawn by chance, first 10, then 100, then 1000 and 10,000. The bars settle at the computed heights. On paper you see four steps of one run; on the screen you draw yourself. Computed with a random number generator, no measurement.
:::

@fig:twp-toss also warns you. After ten molecules nothing looks right. A pattern is a promise about a crowd, and a small crowd does not keep it. In @sec:twp-weak this becomes a number.

::: check chk:twp-how-many
@fig:twp-check-many has four computed patterns, each with one kind of halogen.

1. How many atoms of which halogen does each of them have?
2. In which of them is the lightest ion not the tallest?
3. Patterns B and C begin nearly the same. What parts them?
:::

::: figure fig:twp-check-many {fig=a2-03-check-how-many width=1}
Four patterns for @chk:twp-how-many. The axis counts from the lightest ion. Computed from the shares of the isotopes [@nistisotopes2015].
:::
