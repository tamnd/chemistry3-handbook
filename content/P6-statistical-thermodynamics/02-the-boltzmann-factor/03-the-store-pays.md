---
title: The store pays
---

A sample on your table is not closed. It trades energy with the glass, the glass with the table, and the table with the room. So we do not count one crowd any more. We look at *one* molecule, and we call everything else the store. (Other books say "heat bath".)

Molecule and store together are closed. For them the assumption of Chapter 1 holds: each way of the whole has the same chance (@law:thr-equal-ways). Now ask how often the molecule is in one given state, with the energy $\varepsilon$. Then the store has the energy $\varepsilon$ less. And for each way of the store there is one way of the whole, because the molecule sits in its one state and has nothing to arrange.

::: law law:bol-store (The store decides) {lean="none: it follows in one line from the assumption that all ways are equally likely"}
A molecule is in touch with a store, and the whole has the energy $E$. The chance to find the molecule in *one* state $i$ goes as the number of ways of the store:
$$ p_i \propto W_\text{store}(E - \varepsilon_i). $$
:::

Read it slowly, since it turns our usual story round. We like to say that the molecule sits low because low is comfortable. The molecule has no say here. In a low state it leaves more energy to the store, and the store has more ways with more energy. In @fig:bol-the-store-pays you see the bill for three steps.

::: figure fig:bol-the-store-pays {fig=p6-02-the-store-pays width=1}
One molecule beside a store. When the molecule goes up one step, the store pays one packet and loses a share of its ways. The bars are the ways that are left, for a large store with one packet for each place. It is drawn small here.
:::

## A store of five places {#sec:bol-store-of-five}

How much does the store lose? Let us count it for a small store. It has five places with equal packets, and there are five packets in all. The molecule takes 0, 1, 2 or more of them.

::: example ex:bol-small-and-large-store (A small store and a large one)
A store of $N$ places with $M$ packets has $(N+M-1)!/(M!\,(N-1)!)$ ways. For five places and 5, 4, 3, 2, 1, 0 packets this is 126, 70, 35, 15, 5 and 1. So the first packet leaves $70/126 = 0.556$ of the ways, and the second leaves $35/70 = 0.500$ of those.

| The molecule takes packet | 1st | 2nd | 3rd | 4th |
| ----------------------------- | ------: | ------: | ------: | ------: |
| 5 places, 5 packets | 0.556 | 0.500 | 0.429 | 0.333 |
| 20 places, 20 packets | 0.513 | 0.500 | 0.487 | 0.472 |
| 100 places, 100 packets | 0.5025 | 0.5000 | 0.4975 | 0.4949 |
| 1000 places, 1000 packets | 0.5003 | 0.5000 | 0.4997 | 0.4995 |

*Look back.* The small store gets poorer with each packet, and each one hurts more than the one before. The large store does not notice. It loses half of its ways each time.
:::

::: figure fig:bol-bigger-store {fig=p6-02-bigger-store width=1 interactive=bigger-store}
The share of its ways that a store keeps when the molecule takes one packet, then a second, a third and so on. Four sizes of the store, each with one packet for each place.
:::

In @fig:bol-bigger-store the points of the largest store lie on a level line. That is all we need. A large store loses *the same share of its ways for each unit of energy*, and this explains the puzzle of the last section. When the molecule jumps over two units, the share is lost twice.

## The share has a name: temperature {#sec:bol-temperature}

A store with one packet for each place loses half of its ways. One with three packets for each place loses a quarter. One that has a single packet for a thousand places loses 999 of 1000. So the share that is lost says how rich the store is. A rich store shrugs, and a poor one is nearly ruined.

That sounds like hot and cold, and it is. P3 has the exact words. At a fixed volume $\mathrm{d}U = T\,\mathrm{d}S$ (@eq:gib-fundamental), so $1/T$ is the slope of the entropy against the energy. With $S = k\ln W$ it becomes a statement about ways.

::: definition def:bol-temperature (Temperature, by counting)
At a fixed volume
$$ \frac{1}{kT} = \frac{\partial \ln W}{\partial U}. $$ {#eq:bol-temperature}
In words: $1/(kT)$ is the share of its ways that a body gains for each small unit of energy that it takes in, or loses for each that it gives away.
:::

::: example ex:bol-what-a-joule-buys (What one packet costs the room)
Take a packet of $u = \qty{1e-23}{J}$ from a room at $T = \qty{298.15}{K}$. The logarithm of its ways falls by
$$ \frac{u}{kT} = \qty{0.00243}{}. $$
So the room loses 0.24 % of its ways. From a store at 10 K the same packet takes 7.0 % of its ways, and from one at 1000 K only 0.07 %.

*Look back.* The ways of a room are a number with more than $10^{23}$ digits. A loss of 0.24 % leaves it huge. The share counts, and not what is left. @fig:bol-hot-and-cold compares two stores.
:::

::: figure fig:bol-hot-and-cold {fig=p6-02-hot-and-cold-store width=1}
Two stores give away the same packet of energy. The cold one loses half of its ways, the hot one loses one way in a hundred.
:::

Now you can say what happens when two bodies touch. A packet goes from A to B. A loses a share of its ways, and B gains a share. If B gains more than A loses, there are more ways after the move, and heat flows from A to B. It stops when one packet costs A just what it brings to B. *Equal temperature is equal price.* It does not mean equal energy.

P2 left one case open: two solids whose packets have different sizes (@sec:why-equal-temperature). Let A have 100 places with packets of one unit, and B 100 places with packets of two units. Together they have 200 units. @fig:bol-two-stores-touch shows the count.

::: figure fig:bol-two-stores-touch {fig=p6-02-two-stores-touch width=1}
Two solids with different packets share 200 units of energy. Left: the logarithm of the ways of both together. Right: the share of its ways that each solid keeps when it gives away two units. Where the curves cross, the sum on the left has its top.
:::

The count has its top at 118 units in A and 82 in B. They have the same number of places and not the same energy. But look at the price. A keeps 0.544 of its ways for one unit, so $0.544^2 = 0.30$ for two. B keeps 0.29 for its packet of two. The two agree as well as two samples of 100 places can. @exr:bol-two-kinds asks you to find the top with a pencil.

## From equal shares to e {#sec:bol-to-e}

One step is left. If each small unit of energy costs the store the same share, how much is left after a large packet? Cut the large packet into pieces. Suppose that the price of the whole is "one", in small pieces. Then two pieces cost a half each, ten pieces a tenth each, and a hundred pieces a hundredth each. @fig:bol-exponential follows what is left.

::: figure fig:bol-exponential {fig=p6-02-exponential-from-equal-shares width=1}
Pay the same price in 2, 4, 10 and 100 pieces. Each piece takes its share from what is still there. The more pieces, the nearer the points come to the smooth curve.
:::

Each piece takes its share from what is *left*, so the store never comes to zero. After two halves $0.5\times0.5 = 0.25$ is left. After four quarters it is 0.316, after ten tenths 0.349, and after a hundred hundredths 0.366. The row ends at $\mathrm{e}^{-1} = 0.368$. This is where the number $\mathrm{e}$ comes into chemistry: a price that is paid in tiny pieces.

::: law law:bol-share-per-step (One share for each unit of energy) {lean="none: the limit of a large store, tested in the text with counts"}
A molecule is in touch with a large store of the temperature $T$. The chance to find it in *one* state with the energy $\varepsilon_i$ is
$$ p_i \propto \mathrm{e}^{-\varepsilon_i/(kT)}. $$ {#eq:bol-factor}
The expression $\mathrm{e}^{-\varepsilon/(kT)}$ is the **Boltzmann factor**. The distribution of a crowd that follows it is the **Boltzmann distribution**.
:::

::: derivation der:bol-factor (The factor from the store) {lean="none: calculus with one limit, the store is taken as large"}
1. The chance goes as $W_\text{store}(E-\varepsilon)$. Write the logarithm, since logarithms of ways behave well.
2. By @eq:bol-temperature the logarithm falls by $1/(kT)$ for each unit of energy that leaves:
$$ \ln W_\text{store}(E-\varepsilon) = \ln W_\text{store}(E) - \frac{\varepsilon}{kT}. $$
3. This holds when $T$ of the store does not change while it pays, so the store must be large.
4. Take the exponential:
$$ W_\text{store}(E-\varepsilon) = W_\text{store}(E)\;\mathrm{e}^{-\varepsilon/(kT)}. $$
The first factor is the same for all states of the molecule. What remains is the Boltzmann factor.
:::

So the factor is *ways divided by ways*. It is the part of its ways that the store keeps when it has paid for the molecule. Keep this sentence, because it is the one that gets lost. Smith, Mountcastle and Thompson asked students about the factor, and many did not connect it with the number of ways [@smith2015]. (We read only the abstract.)

F1 went the same road in five lines (@der:cha-boltzmann). What is new? The steps need not be equal, the store may be anything, and $T$ is not taken from a thermometer. It is defined by the count.

## Any store will do {#sec:bol-any-store}

Is it only true for stores with places and packets? Take a gas of $N$ atoms. By @eq:one-gas-entropy its entropy at a fixed volume grows as $\tfrac32Nk\ln T$, and its energy is in step with $T$. So its ways go as $E^{3N/2}$. That looks nothing like bars and dots. Let a molecule take the energy $kT$ from such a gas. The exponential says that $\mathrm{e}^{-1} = 0.3679$ of the ways remain.

| Atoms in the store | 2 | 5 | 10 | 100 | 1000 |
| -------------------- | -----: | -----: | -----: | -----: | -----: |
| Share of ways left | 0.296 | 0.342 | 0.355 | 0.3666 | 0.3678 |

With ten atoms the store is 4 % off, and with a thousand nobody could see it. The store may be a gas, a crystal, a beaker of water or the hand that holds the glass. The molecule cannot find out which.

## Turn the temperature {#sec:bol-turn}

For two single states the common factor drops out.

::: law law:bol-ratio (Two states) {lean="none: a quotient of the law before it"}
For two single states $i$ and $j$ of one molecule, or of a crowd of equal molecules,
$$ \frac{n_j}{n_i} = \mathrm{e}^{-(\varepsilon_j-\varepsilon_i)/(kT)}. $$ {#eq:bol-ratio}
If a level has several states with the same energy, count each of them.
:::

Only the *difference* of the energies counts. You may put the zero where you like, and we put it at the lowest level of the molecule. For one mole write $R$ in place of $k$, and the energies in J/mol.

::: example ex:bol-one-kilojoule (A gap of one, five and ten kilojoules)
A state lies $\Delta E = \qty{5}{kJ/mol}$ above another one. At $T = \qty{300}{K}$
$$ \mathrm{e}^{-\Delta E/(RT)} = \qty{0.135}{}. $$
So for each hundred molecules below there are 13 or 14 above. The same calculation for other gaps and temperatures:

| Gap | 100 K | 300 K | 1000 K | 3000 K |
| ----------- | ------: | ------: | ------: | ------: |
| 1 kJ/mol | 0.300 | 0.670 | 0.887 | 0.961 |
| 5 kJ/mol | 0.0024 | 0.135 | 0.548 | 0.818 |
| 10 kJ/mol | $6\times10^{-6}$ | 0.018 | 0.300 | 0.670 |

*Look back.* Ten kilojoules at 3000 K give the same number as one kilojoule at 300 K. Only the quotient of the two counts.
:::

::: figure fig:bol-share-and-temperature {fig=p6-02-share-of-ways-and-temperature width=1}
The Boltzmann factor of three gaps against the temperature. Each curve starts at zero, and none ever reaches one.
:::

@fig:bol-share-and-temperature has two ends that are worth a look. In the cold everything is in the lowest state. That is the third law again (@law:why-third-law). In the heat the states become *equally* full, but the upper one never overtakes the lower one. More heat makes a crowd even. It does not turn it upside down. You can turn the temperature yourself in @fig:bol-temperature-slider.

::: figure fig:bol-temperature-slider {fig=p6-02-temperature-slider width=1 interactive=temperature-slider}
A hundred molecules on a ladder with equal steps, and a hundred on the levels 0, 1 and 3, at three temperatures. The temperature is given as $kT$ in units of one step.
:::

::: check chk:bol-which-is-hotter
@fig:bol-check-hotter shows two samples of the same molecule. Which one is hotter? And what would you have to know to say *how* hot it is?
:::

::: figure fig:bol-check-hotter {fig=p6-02-check-which-is-hotter width=1}
Two samples of the same molecule. The bars are the shares of the molecules on the first five levels.
:::
