---
title: Count the Shares
---

Back to the ten photographs. You know the valleys of butane now, a low one and two higher ones. Does every molecule sit in the lowest one? A ball would, if you left it there with some friction. But a molecule gets a kick from its neighbours at every moment, and the kicks have the size of $RT$. So a part of the crowd is always up in the other valleys. How large a part?

## From an energy to a share {#sec:trn-shares}

You have the tool already. In @der:cha-boltzmann the chance to find a molecule in one arrangement falls with its energy, by the factor $\mathrm{e}^{-E/(RT)}$ for one mole. We call this factor the *weight* of the shape.

::: derivation der:trn-share-of-a-shape (The share of a shape)
1. A molecule has some conformers, numbered 1, 2, 3 and so on. Give the lowest one the energy 0, and call the energies of the others $E_1, E_2, \ldots$ above it, for one mole.
2. We take all valleys as equally wide. Then each conformer counts as one arrangement, and the chance to find a molecule in conformer $i$ goes as its weight
<!-- chb:allow U004 the energy is given for one mole of molecules -->
$$ w_i = \mathrm{e}^{-E_i/(RT)}. $$
3. Each molecule is in one of the valleys, so all chances together are 1. We get this when we divide by the sum of all weights. The share of conformer $i$ is
$$ x_i = \frac{w_i}{w_1 + w_2 + w_3 + \ldots}. $$ {#eq:trn-share}
:::

::: lean der:trn-share-of-a-shape
**A computer checked this.** Lean checked @eq:trn-share for any number of conformers. The shares add up to 1, and the lower of two conformers always has the larger share. It also checked that the ratio of two shares needs only the difference of their energies. So you may count the energy from any zero you like. Two things went in as they are: the law of Boltzmann, and that all valleys are equally wide.
:::

If several conformers have the same energy, each of them stands in the sum by itself. Butane has two gauche forms, a left one and a right one, so the weight of gauche stands there twice. To forget the second one is the most common mistake in this sum.

::: example ex:trn-seventy-percent (Seventy percent)
**The shares of butane.** *The gauche forms lie 3.8 kJ/mol above anti. Which part of the molecules is anti at 25 °C?*

*Solution.* The weight of anti is 1. The weight of each gauche form at $T = \qty{298.15}{K}$ is
$$ \mathrm{e}^{-\frac{\qty{3.8}{kJ/mol}}{\const[4]{R} \times T}} = \qty{0.216}{}. $$
The sum of the weights is $1 + 0.216 + 0.216 = 1.432$. The share of anti is $1/1.432 = 0.698$, and that is 70 percent. Each gauche form has $0.216/1.432 = 0.151$, or 15 percent.

*Check.* The three shares of @fig:trn-three-valleys add up to 1. And they lie where they must: more than a third for the lowest form, less than a third for each of the others.
:::

::: figure fig:trn-three-valleys {fig=o1-05-three-valley-shares width=0.8}
The weights of the three conformers of butane at 25 °C, and the shares that they give.
:::

So a camera that catches ten molecules would find about seven stretched ones and three bent ones. The picture at the start of the chapter has seven and three. In a real try it might be six and four, or nine and one. For a crowd as large as the one in a lighter the share is as good as exact.

## A share is not a property {#sec:trn-not-a-property}

Seventy percent of the molecules are anti. Does that mean that there are two sorts of butane molecules, a stretched sort and a bent sort? Look at @fig:trn-shares.

::: figure fig:trn-shares {fig=o1-05-shares-not-shapes width=1}
Simulated with a fixed seed. Left, a thousand molecules at one moment, with the counts of the three valleys. A dot is drawn above the line only so that you can see it. Right, one molecule followed for some time. It is anti for 69 percent of the moments shown.
:::

On the left you see many molecules at one moment. On the right you see *one* molecule at many moments. All molecules obey the same rule, and each one visits all three valleys. If you follow one of them long enough, it spends 70 percent of its time in the lowest valley. The share belongs to the crowd, or to a long time. It does not belong to one molecule at one moment.

::: law law:trn-one-population (One substance) {lean="none: a statement about what can be separated"}
Shapes that turn into each other faster than anybody can sort them are not different substances. They are one substance, with one boiling point and one bottle, and its properties are means over all shapes, each counted with its share.
:::

There is no bottle of anti butane and no bottle of gauche butane. A bottle with only the stretched form would be mixed again before you had closed it. This is the difference between conformers and the isomers of F4. To make butane from its isomer 2-methylpropane, bonds must break. To make gauche from anti, a molecule needs one good kick.

The words "faster than anybody can sort them" matter. If a hill is made much higher, by groups that cannot pass each other or by a cold that few hits can beat, the same two shapes can be kept apart. So the line between a conformer and an isomer is drawn by a height and a temperature.

## Warmer, colder, and never one hundred {#sec:trn-never}

@fig:trn-temperature shows how the shares change with the temperature. At 200 K, a cold winter night in Antarctica, 83 percent are anti. At 1000 K only 44 percent are left.

::: figure fig:trn-temperature {fig=o1-05-shares-against-temperature width=0.8}
The share of anti butane, and of the two gauche forms together, from @eq:trn-share with 3.8 kJ/mol.
:::

You can read two limits from the curve. In the cold all molecules go to the lowest valley. In great heat the energies no longer matter and only the *number* of valleys counts. There are three, so anti goes down to one third, and never below it. At 659 K one half of the molecules are bent. Even there each single gauche form is rarer than anti. They win together because there are two of them.

How much energy makes a shape rare? Take the simplest case, two shapes with an energy $E$ between them. @fig:trn-never-hundred shows among how many molecules you find one of the dearer sort.

::: figure fig:trn-never-hundred {fig=o1-05-never-one-hundred width=0.8}
One molecule in how many has the dearer of two shapes, at 25 °C. The scale goes up by a factor of ten at each line.
:::

With 5 kJ/mol it is one in 8.5, with 10 one in 57, and with 20 one in about 3200. These three numbers are worth keeping. The scale also tells you why no answer is ever "100 percent". One molecule in 3200 sounds like nothing. In one gram of butane, which has $1.0\times10^{22}$ molecules, it would be $3\times10^{18}$ of them. A reaction can go by way of a rare shape, if this shape reacts and the common one does not. A later chapter of this volume has a case where it does.

## A long chain is hardly ever straight {#sec:trn-decane}

Decane has ten carbon atoms in a row. It is one of the many liquids in petroleum. We draw it as a straight zigzag. How many of its molecules look like the drawing?

::: example ex:trn-decane-straight (One decane in twelve)
**Seven bonds that turn.** *@fig:trn-decane has four shapes of decane. Each of the seven inner C-C bonds of decane is anti with the chance 0.698, as in butane. Which part of the molecules is fully stretched, and how many bonds are gauche on average?*

*Solution.* We take the bonds as if none knew about the others. Then the chances multiply. All seven bonds are anti in
$$ \qty{0.698}{}^7 = \qty{0.081}{} $$
of the molecules. That is 8 percent, or one molecule in twelve. The mean number of gauche bonds is $7 \times (1 - 0.698) = 2.1$.

*Check.* A chain with one turning bond is butane, and $0.698^1$ gives its 70 percent back. Each further bond must lower the share, and it does.
:::

::: figure fig:trn-decane {fig=o1-05-decane-ball width=1}
Four conformers of decane. The first is the one that we draw. All four, and hundreds of others, are the same substance.
:::

The drawing in the book shows the most common *single* conformer, and still 92 percent of the molecules look different. There is no contradiction. There are $3^7 = 2187$ combinations of anti and gauche, and the rare ones win by their number.

Two limits of this sum. First, two gauche turns of opposite direction, one after the other, bring two carbon atoms as near as 2.50 Å. The molecule must open its angles and pay for it, so such shapes are much rarer than our sum says. Of the 2187 combinations 1610 have such a pair somewhere, and in our sum they are 23 percent of the crowd. If we leave them out, one molecule in ten is straight and not one in twelve. Second, we used 3.8 kJ/mol from the textbooks. With the 2.8 kJ/mol of the gas, butane has 61 percent anti, and decane even fewer straight molecules.

This is one reason why an oil flows. A box of straight sticks can lie in order, side by side. A box of chains that change their shape at each moment cannot, until it is cold enough. You can feel the number yourself: in @lab:trn-wire-chain you bend ten such chains with your own hands and measure how long they are.

::: check chk:trn-shares
1. Two shapes have the same energy. What are their shares, and does the temperature change them?
2. @fig:trn-check-gas has the shares of butane for two energies, 2.8 and 3.8 kJ/mol. Which bar belongs to which energy?
3. A student gets 82 percent anti for butane at 25 °C with 3.8 kJ/mol. Which mistake did he make?
4. Say in your own words why nobody can sell a bottle of gauche butane.
:::

::: figure fig:trn-check-gas {fig=o1-05-check-anti-in-a-gas width=0.8}
The shares of anti and gauche butane at 25 °C, computed with two different energies.
:::
