---
title: Entropy and the Helmholtz energy
---

So far we asked about energy. But we came from ways, and $S = k\ln W$ is about ways (@eq:why-boltzmann). What does the sum know about them?

## The ways of a crowd {#sec:prt-crowd-ways}

Take $N$ marked molecules in a store, for example in fixed places of a crystal. Their shares are $p_i$. Chapter 1 gave the number of ways of such a crowd from nothing but its shares (@eq:thr-shares). For single states, each with its own share $p_i$,
$$ S = k\ln W = -Nk\sum_i p_i\ln p_i. $$ {#eq:prt-p-ln-p}

Now put in what we know about the shares.

::: derivation der:prt-entropy (Entropy from the sum) {lean="none: algebra with logarithms, on the limit of a large crowd in Chapter 1"}
1. For a single state $p_i = \mathrm{e}^{-\varepsilon_i/(kT)}/q$. Its logarithm is
$$ \ln p_i = -\frac{\varepsilon_i}{kT} - \ln q. $$
2. Multiply by $-p_i$ and add over all states. The first term gives the mean energy divided by $kT$. In the second one $\ln q$ is the same for all, and the shares add up to one:
$$ -\sum_i p_i\ln p_i = \frac{1}{kT}\sum_i p_i\,\varepsilon_i + \ln q. $$
3. Multiply by $Nk$:
$$ S = \frac{U}{T} + Nk\ln q. $$
:::

::: law law:prt-entropy (The entropy from the sum) {lean="none: the derivation before it"}
For $N$ marked molecules that do not feel each other
$$ S = \frac{U}{T} + Nk\ln q. $$ {#eq:prt-entropy}
:::

The entropy has two parts. The store gave the energy $U$ at the temperature $T$, and $U/T$ is the entropy that this cost it. The second part is the logarithm of the open doors. So the sample has *more* entropy than the store has lost. (The entropy that the heat brought in is another number. The sample was colder on its way, and there the same heat brings more. You will see it in the next section.)

::: example ex:prt-entropy-300 (The entropy of two states)
Again one mole, $1$ kJ/mol, 300 K. The energy is $U = \qty{401.1}{J/mol}$ and $q = 1.6697$.
$$ \frac{\qty{401.1}{J/mol}}{\qty{300}{K}} = \qty{1.337}{J/(mol.K)}, \qquad \qty{8.3145}{J/(mol.K)}\times\ln\qty{1.6697}{} = \qty{4.262}{J/(mol.K)}. $$
Together these are 5.60 J/(K mol). The same for other temperatures:

| Temperature in K | 50 | 100 | 200 | 300 | 1000 |
| ----------------------- | -----: | -----: | -----: | -----: | -----: |
| Entropy in J/(K mol) | 2.37 | 4.49 | 5.40 | 5.60 | 5.75 |
| Entropy in $R$ | 0.285 | 0.540 | 0.650 | 0.673 | 0.691 |

*Look back.* The numbers climb to $R\ln2 = 5.76$. In the heat each molecule has two equal states, and a crowd of $N$ has $2^N$ ways. At the other end there is one way, and $S = 0$. This is the third law (@law:low-third-law).
:::

::: figure fig:prt-zero-to-ln2 {fig=p6-03-entropy-from-zero-to-ln2 width=1}
The entropy of two states against the temperature, from zero to $R\ln2$. The gap is 1 kJ/mol.
:::

## The same number from an area {#sec:prt-area}

In P3 you got an entropy in another way. You measured a heat capacity, divided it by $T$ and took the area under the curve (@eq:low-area). There was no counting in it. The hump gives us both, so let us compare. @fig:prt-area has the curve $C/T$ and its area in four slices.

::: figure fig:prt-area {fig=p6-03-area-gives-the-same width=1}
The heat capacity of two states divided by $T$. The area from zero to 300 K is the entropy, 5.60 J/(K mol). The first slice, up to 50 K, has more than two fifths of it.
:::

The four slices are 2.37, 2.12, 0.91 and 0.20 J/(K mol). Their sum is 5.60, the same number as before. This is no test of nature. The curve was computed from the same $q$, and no heater was there. It says that the two ways to an entropy are one. For the hump this has a use. *The whole area under $C/T$ is $R\ln2$ for two states,* whatever the gap. A chemist measures the hump of a crystal, divides by $T$ and finds the area 5.76 J/(K mol). Then she knows that each molecule had two states to choose from.

## The Helmholtz energy {#sec:prt-helmholtz}

Take @eq:prt-entropy, multiply it by $T$ and bring $U$ to the other side. Then $U - TS$ stands there, the quantity that falls in a steel vessel (@def:gib-helmholtz-energy).

::: law law:prt-helmholtz (The Helmholtz energy from the sum) {lean="none: the law before it, multiplied by T"}
For $N$ marked molecules that do not feel each other
$$ A = -NkT\ln q. $$ {#eq:prt-helmholtz}
:::

No sum is left, no share, no slope. Of all quantities of P3 this one stands nearest to the count. All others come from it. Its slope against $T$ gives $-S$ (@eq:gib-slopes).

::: example ex:prt-a-300 (A mole at 300 K)
$$ A = -\qty{8.3145}{J/(mol.K)}\times\qty{300}{K}\times\ln\qty{1.6697}{} = \qty{-1279}{J/mol}. $$
From the other side: $U - TS = 401.1 - 300\times5.599 = -1279$ J/mol.

*Look back.* $A$ is negative at each temperature above zero. A second door can only help. It never makes $q$ smaller than one.
:::

::: figure fig:prt-a-u-ts {fig=p6-03-a-u-ts width=1}
The energy, $TS$ and the Helmholtz energy of a mole with two states. At each temperature $A$ is the first less the second.
:::

## A whole sample as one thing {#sec:prt-whole-sample}

Two words in our laws are a burden: *marked*, and *do not feel each other*. In a liquid the molecules push and pull, and one molecule has no ladder of its own (@sec:bol-push). But Chapter 2 also said what to do. Take a larger thing. The store does not ask how large its customer is. So let the customer be the *whole sample*.

The whole sample has states too. Each of them says what all its molecules do at one moment. (Chapter 1 called this a way. Other books say *microstate*.) The state $j$ has the energy $E_j$. Its share is the chance to find the whole sample in it.

::: definition def:prt-ensemble (The canonical ensemble) {lean="none: a definition, with nothing to prove"}
A sample with a fixed volume and a fixed number of molecules is in touch with a store of the temperature $T$. All its states, each with its share, are the **canonical ensemble**. The sum over them is
$$ Q = \sum_j \mathrm{e}^{-E_j/(kT)}. $$ {#eq:prt-big-q}
:::

You can think of a million copies of the same glass of water on one large table. Each copy has its own state at this moment. The share of a state is the part of the copies that are in it.

What does $Q$ mean? Count the ways of sample and store *together*. When the sample is in the state $j$, the store has the energy $E - E_j$. By the count of @der:bol-factor it then has $W_\text{store}(E)\,\mathrm{e}^{-E_j/(kT)}$ ways. Add over all states of the sample:
$$ W_\text{together} = W_\text{store}(E)\times Q. $$ {#eq:prt-together}

*$Q$ is the factor by which the ways of the world grow, because the sample may trade energy with it.* If the sample were tied to its lowest state, only $W_\text{store}(E)$ would be there. Each further door adds ways, and each adds less than a full one, because the store has to pay.

::: figure fig:prt-together {fig=p6-03-sample-and-store-together width=1}
All ways of sample and store together. Each state of the sample gets a block, as wide as the number of ways that the store keeps. All blocks together are $Q$ times the first one.
:::

::: example ex:prt-count-together (A count with a small store)
**Count it first.** The store has 100 places and 100 packets. Its number of ways is a number $W$ with 59 digits. The sample is one molecule with two states, one packet apart. If it takes the packet, the store keeps 0.5025 of its ways (@ex:bol-small-and-large-store). Together there are
$$ 1 + \qty{0.5025}{} = \qty{1.5025}{} $$
times $W$ ways. The formula for a large store, with one half for each packet, gives $q = 1.5$.

*Look back.* With one door more the world has half as many ways again. This is what the number on the strip is made of.
:::

Take the logarithm of @eq:prt-together and multiply by $k$. On the left is the entropy of everything. The ways of the store give the entropy that it had before. So $k\ln Q$ is the *gain* of entropy of the world. P3 had a name for this gain in a steel vessel: it is $-A/T$.

::: derivation der:prt-big-helmholtz (A for a whole sample) {lean="none: the entropy of sample and store, with the step of P3 between the two"}
1. Sample and store together have the entropy $S_\text{store}(E) + k\ln Q$, by @eq:prt-together.
2. Count the same entropy in two parts. The sample has $S$ and holds the energy $U$ on average. The store gave this energy away, so it has $S_\text{store}(E) - U/T$.
3. Both are the same number:
$$ S - \frac{U}{T} = k\ln Q. $$
4. Multiply by $-T$, and $U - TS$ stands on the left:
$$ A = -kT\ln Q. $$ {#eq:prt-big-helmholtz}
:::

Compare it with @eq:prt-helmholtz. For $N$ marked molecules that do not feel each other the two must agree. That asks for $Q = q^N$, and the next section shows why it is so. But @eq:prt-big-helmholtz does not need this. It holds for a liquid, a crystal, a protein in water. Whoever can find $Q$ for a sample knows its $A$, and with it the rest.

## Low energy or many ways {#sec:prt-balance}

P3 has told you that $A$ falls in a steel vessel. Now you can say why without the word energy. *$A$ is lowest when the ways of everything are the most.* The two parts of $U - TS$ are two bills. $U$ is what the store has paid, in ways that it lost. $TS$ is what the sample got, in ways of its own.

::: figure fig:prt-balance {fig=p6-03-low-energy-or-many-ways width=1}
One state below against five states above, at three temperatures. On the left pan lies the price of going up, on the right pan the gain of ways. In the cold the price is heavier, in the heat the gain.
:::

The five states of @ex:prt-many-doors show it. Give each *level* its own Helmholtz energy, $\varepsilon - kT\ln g$. The lower one has 0. The upper one has $\varepsilon - kT\ln5$. In the cold this is positive, and most molecules are below. At $kT = 0.62\,\varepsilon$ it is zero, and both are equally full. Above that it is negative. Nothing in the molecule changed. Only the price of a packet did.

Ice melts for this reason, and a protein unfolds when you boil an egg. In both cases a state with a low energy and few ways stands against one with a high energy and many ways, and the temperature decides.

::: check chk:prt-entropy-of-three
@fig:prt-check-three shows a molecule with three states. Where does its entropy go in the great heat, and where in the great cold? What changes at the two ends if the two upper states come down to the lowest one?
:::

::: figure fig:prt-check-three {fig=p6-03-check-entropy-of-three width=1}
A molecule with one state below and two states above. Fill in the entropy at both ends.
:::
