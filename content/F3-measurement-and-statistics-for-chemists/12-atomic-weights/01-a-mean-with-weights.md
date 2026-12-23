---
title: A mean with weights
---

The periodic table gives 35.45 for chlorine. How many chlorine atoms have a mass of 35.45 u? Not one. If you weigh them one by one, as Volume P1 does in its Chapter 4, you find two kinds. One has a mass of 34.97 u and the other 36.97 u [@nistisotopes2015]. Both have 17 protons, so both are chlorine. They differ by two neutrons, and we call them isotopes.

So 35.45 is a mean. But the middle between the two masses is 35.97, and that is half a unit off. What is missing? @fig:awt-chlorine-again shows it.

::: figure fig:awt-chlorine-again {fig=f3-12-chlorine-again width=1}
Two kinds of chlorine atoms. The bars show how many of 100 atoms are of each kind. The broken line does not know these numbers, and the full line does. Data: [@nistisotopes2015].
:::

The two kinds are not equally common. Of 100 chlorine atoms 76 are light and 24 are heavy. Give each atom one vote, and the light kind has 76 votes of 100. It pulls the mean to its side.

::: definition def:awt-isotopic-abundance (Isotopic abundance and atomic weight) {lean="none: a definition, with nothing to prove"}
Take the atoms of one element in a sample. The **isotopic abundance** of an isotope is its share $x$ of these atoms: the number of its atoms, divided by the number of all atoms of the element. The shares of all isotopes add up to 1.

The *atomic weight* $A_\mathrm{r}$ of the element in the sample is the mean mass $\bar{m}$ of its atoms, divided by the unit u, which is one twelfth of the mass of a carbon-12 atom. For two isotopes with the masses $m_1$ and $m_2$ it is
$$ A_\mathrm{r} = \frac{\bar{m}}{\qty{1}{u}}, \qquad \bar{m} = x_1 m_1 + x_2 m_2. $$ {#eq:awt-weight}
With more isotopes there are more terms.
:::

For chlorine this is $0.7576\times 34.969 + 0.2424\times 36.966 = 35.45$, the number of the table. An atomic weight has no unit, because we divide by u. And it is no weight. The name is older than our care about mass and weight, and everybody has kept it.

One part of the definition is easy to read over: *in the sample*. The masses of the two isotopes are the same in every bottle on Earth. Nobody has promised this for the shares.

## A seesaw of atoms {#sec:awt-seesaw}

A mean is a balance point (@sec:sca-balance-point), and this one is too. Copper has two isotopes, with 62.93 and 64.93 u. Take 100 atoms from a copper wire. About 69 of them are light and 31 are heavy [@nistisotopes2015]. Pile them on a light ruler, each pile at its mass, as in @fig:awt-seesaw-of-isotopes.

::: figure fig:awt-seesaw-of-isotopes {fig=f3-12-seesaw-of-isotopes width=1 interactive=seesaw-of-isotopes}
One hundred atoms of copper on a ruler. Each square is one atom. The ruler balances at the atomic weight. Masses and shares: [@nistisotopes2015].
:::

The ruler balances at 63.55. The arm to the many light atoms is short, 0.62 u, and the arm to the few heavy ones is long, 1.38 u. Atoms times arm is the same on both sides: $69\times 0.62 = 43$ and $31\times 1.38 = 43$. If you change one light atom for a heavy one, the balance point moves by a hundredth of the way between the two masses. That is 0.02 u.

This tells you how a table can be wrong for your sample. Nobody can change the masses. But anything that prefers one isotope, even by a little, moves an atom from one pile to the other, and the balance point goes with it.

## From the mean back to the share {#sec:awt-back-to-the-share}

You can also ask the other way round. If you know the balance point, how many atoms are on each side?

::: derivation der:awt-two-isotopes (The share from the atomic weight) {lean="none: one linear equation, solved in the text"}
Let $x_2$ be the share of the heavy isotope. The light one has the rest, $x_1 = 1 - x_2$. So the mean mass in @eq:awt-weight is
$$ \bar{m} = (1-x_2)\,m_1 + x_2 m_2 = m_1 + x_2\,(m_2 - m_1). $$
In words: start at the light mass and go the part $x_2$ of the way to the heavy one. Solve for the share:
$$ x_2 = \frac{\bar{m} - m_1}{m_2 - m_1}. $$ {#eq:awt-share}
How sure is it? The masses of isotopes are known to eight digits and more, so in practice the whole doubt sits in the atomic weight. If $\bar{m}$ is off by a small amount, then $x_2$ is off by this amount divided by $m_2 - m_1$. With $u$ for a standard uncertainty, and not for the unit of mass, this is
$$ u(x_2) = \frac{u(\bar{m})}{m_2 - m_1}. $$ {#eq:awt-share-uncertainty}
:::

::: example ex:awt-silver (The votes in a silver spoon)
Silver has two isotopes, with 106.90509 and 108.90476 u, and its atomic weight is 107.8682 with an uncertainty of 0.0002 [@nistisotopes2015]. Which of them is more common, and how sure are you?

*Look first.* Halfway between the masses is 107.905. The atomic weight is a little below, so the light kind has a small majority.

*Solve.* With @eq:awt-share and @eq:awt-share-uncertainty
$$ x_2 = \frac{\qty{107.8682}{} - \qty{106.90509}{}}{\qty{108.90476}{} - \qty{106.90509}{}} = \qty{0.4816}{}, \qquad u(x_2) = \frac{\qty{0.0002}{}}{\qty{2.000}{}} = \qty{0.0001}{}. $$

*Look back.* Of 10,000 silver atoms 4816 are heavy, give or take one. The table lists 0.4816 as well.
:::

@fig:awt-share-on-a-ruler shows what the formula does: it measures a way, and divides it by the whole way.

::: figure fig:awt-share-on-a-ruler {fig=f3-12-share-on-a-ruler width=1}
The share of the heavy silver as a part of a way. If all atoms were light, the atomic weight would stand at the left end. If all were heavy, it would stand at the right end.
:::

An atomic weight with seven digits holds a count that you could not make by hand.

## One in 6400 {#sec:awt-one-in-6400}

Now to the hydrogen in the two glasses. It has two stable isotopes. The common one is ¹H, one proton, with 1.007825 u. The other is ²H, one proton and one neutron, with 2.014102 u [@possolo2015, example E33]. It has a name of its own, [deuterium]{.idx}, and we will also say heavy hydrogen.

The votes are not split 69 to 31 here. All laboratories compare their water with the same standard water, which stands for the mean water of the oceans. In it there are 155.76 atoms of ²H for each million atoms of ¹H. That is one heavy atom in about 6400, and @fig:awt-one-in-6400 shows how lonely it is.

::: figure fig:awt-one-in-6400 {fig=f3-12-one-in-6400 width=1}
Hydrogen from the standard water. Each small square is one atom, and there are 6400 of them.
:::

Put this on the seesaw. If the arm to the heavy atom is 1 m long, the arm to the light ones is 0.16 mm. The balance point lies almost on top of the light mass:
$$ A_\mathrm{r} = \qty{1.0078250}{} + \qty{0.00015574}{}\times \qty{1.0062768}{} = \qty{1.0079817}{}. $$
So the light atoms make the digits 1.0078, and the few heavy ones decide what comes after. If their number changes by a few in a million, the last digits change, and no others.

That is the whole difference between the two glasses. In a million hydrogen atoms from the juice 158.3 are heavy, and from the tap 153.1, each with an uncertainty of 0.3. @fig:awt-three-views-two-hydrogens puts the glass, the atoms and the number side by side.

::: figure fig:awt-three-views-two-hydrogens {fig=f3-12-three-views-two-hydrogens width=1}
Two glasses in three views. (b) Each square stands for a million hydrogen atoms, and only the heavy ones are drawn, at places taken by lot. (c) The short lines above and below each dot show one standard uncertainty. Computed from the measurements in [@possolo2015, example E33].
:::

Look at the two squares in the middle. Can you tell which has more dots? Hardly. Yet somebody told 158 from 153 in a million, and was sure to a third of an atom. Nobody can count that well. The next section shows the trick, and it starts with not counting at all.

::: check chk:a-mean-with-weights
1. Gallium has two isotopes with 68.93 and 70.92 u, and its atomic weight is 69.72. About how many of 100 gallium atoms are heavy?
2. Can there be a piece of silver with the atomic weight 109.2?
3. Fluorine has one stable isotope. What is its atomic weight a mean of?
4. A friend says: "Copper is 63.546, so a copper atom has 34.546 neutrons." What would you answer?
:::
