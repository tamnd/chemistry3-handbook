---
title: A small balance
---

You have written down a guess: 40, 400 or 4000 kJ for a mole of folded protein. If you thought of something firm, such as a pebble, you chose a large number. Now we do the sum.

## Two large sums {#sec:fld-two-sums}

What speaks *for* the folded shape, and what speaks against it? Take ribonuclease and go through the list with @fig:fld-balance.

*For it: the oily surface.* You met the rule in Chapter 2. Each square nanometre of oily surface that leaves the water is worth about 10 kJ/mol [@bionumbershydrophobic2026]. We computed the surface of ribonuclease from its crystal. The open chain would show about 102 nm² of carbon and sulfur to the water, and the folded one shows 33 nm². So about 69 nm² are hidden, and that is about 690 kJ/mol.

*Against it: the freedom of the chain.* An open chain can turn in two places of each residue and takes a new shape all the time. The folded one has a single shape. Suppose that each residue has about ten different places in the open chain and one in the folded one. Then folding costs a factor of ten for each residue, and a factor of ten is worth 5.7 kJ/mol. For 124 residues that is about 710 kJ/mol.

Look at the two numbers. *They are nearly the same.* We cannot even say from this sum which one is larger, since each is a rough estimate. The rest is what is left of two large, nearly equal amounts.

*And the hydrogen bonds?* A helix has many of them, and each is worth 6 to 30 kJ/mol. But count what happens. In the open chain the C=O and N-H groups had hydrogen bonds as well, with water. When the chain folds it gives these up and makes new ones inside. The difference is small, and it can have either sign. So the hydrogen bonds do not say much about *whether* the chain folds. They say a lot about *how*: a group that has left the water and finds no partner is a loss, so the inside must be helix and sheet.

::: figure fig:fld-balance {fig=b1-05-small-balance width=1}
The balance of ribonuclease at 25 °C. The two long bars are our rough estimates, and each may be wrong by a hundred kilojoules or more. The short bar is measured.
:::

The rest has been measured. For ribonuclease at 25 °C it is about *42 kJ/mol* (computed by us from melting data [@klink2000]). Collections of data on many proteins show the same size, about 40 kJ/mol [@manrubia2021]. So the nearest answer to the question at the start is *40 kJ*. That is the size of two or three hydrogen bonds, for a molecule with about 1900 atoms.

## Oily inside {#sec:fld-inside}

You do not have to believe the sum. If the oily surface drives the folding, then the oily side chains must be *inside*, and we can count that.

::: example ex:fld-core (Who is in the middle of ubiquitin?)
Ubiquitin has 76 residues. In 28 of them the side chain is oily, which is 37 percent. Take the file 1UBQ, find the centre of the molecule, and make a list of the 17 side chains that lie nearest to it [@vijaykumar1987]. How many of them are oily?

*Solution.* From the centre outwards the list is Leu 43, Leu 67, Val 26, Val 5, Ile 30, Lys 27, Leu 69, Leu 50, Gln 41, Ile 23, Leu 15, Ile 3, Leu 56, Val 17, Ile 61, Ile 13 and Ile 44. Only lysine 27 and glutamine 41 are not oily. So it is 15 of 17, or 88 percent.

*Check.* If the places had been given out by lot, we would expect $17 \times 0.37 = 6.3$ oily ones. The chance to draw 15 or more by lot is about one in a million.
:::

@fig:fld-inside shows this core. And lysine 27? Its long chain is oily up to the last atom. The NH₃⁺ at its end lies 2.9 Å from an oxygen atom of aspartate 52, a plus beside a minus. A charge can be inside, if it has its partner there.

::: figure fig:fld-inside {fig=b1-05-oily-inside width=0.97 interactive=oily-inside}
Ubiquitin from the file 1UBQ. The path of the chain is grey. The oily side chains near the centre are drawn as balls in ochre.
:::

## How many are open at this moment? {#sec:fld-share}

A balance of 42 kJ/mol is not zero, but it is not much. What does it mean for one tube of protein? Folding is a reaction like others, with an equilibrium:
$$ \text{unfolded} \rightleftharpoons \text{folded}. $$

::: derivation der:fld-share (From the balance to the share that is open) {lean="none: algebra with one exponential"}
Let $K$ be the equilibrium constant of folding, so $K = [\text{folded}]/[\text{unfolded}]$. From @eq:far-gibbs-constant we have $K = e^{-\Delta G/RT}$, where $\Delta G$ is the Gibbs energy of *folding*. For a stable protein it is negative and $K$ is large.

The share that is open is the unfolded part of the sum of both. Divide above and below by the unfolded amount:
$$ f = \frac{[\text{unfolded}]}{[\text{unfolded}] + [\text{folded}]} = \frac{1}{1 + K}. $$
:::

$$ f = \frac{1}{1 + e^{-\Delta G/RT}} $$ {#eq:fld-unfolded-share}

This formula holds for a protein with only two states, folded and open, and nothing in between. Many small proteins behave like that. $\Delta G$ is negative for a stable protein, so the exponent is positive and $f$ is small.

::: example ex:fld-share (Unfolded chains at 25 °C)
What share of the chains is open at 25 °C if the balance is −20, −30 or −40 kJ/mol?

*Solution.* At 25 °C, $RT = 2.479$ kJ/mol. For −30 kJ/mol the exponent is $30/2.479 = 12.1$, and $e^{12.1} = 1.8 \times 10^5$. So $f = 5.5 \times 10^{-6}$: five or six chains in a million. In the same way −20 kJ/mol gives 310 in a million, and −40 kJ/mol gives one in ten million.

*Check.* A factor of ten is 5.7 kJ/mol. From 30 to 40 kJ/mol it is $10/5.7 = 1.75$ factors of ten, that is, a factor of 57. And 5.5 in a million divided by 57 is 0.1 in a million. It fits.
:::

::: figure fig:fld-share-curve {fig=b1-05-share-against-stability width=0.97}
The share of open chains at 25 °C against the balance, computed with @eq:fld-unfolded-share. Each line of the grid is a factor of a hundred below the one above it. The dot is ribonuclease.
:::

For ribonuclease the share is one in 27 million at 25 °C. That seems to be nothing. But one milligram of it has $4 \times 10^{16}$ molecules, so more than a thousand million of them are open *right now*. And they are not always the same ones. Each molecule opens now and then, and folds again. A folded protein is not a pebble. It is a thing that comes back again and again to the same shape (@fig:fld-breathe).

::: figure fig:fld-breathe {fig=b1-05-two-states-breathe width=0.97}
A thousand molecules of a weak protein at two moments (simulated). The balance is −10 kJ/mol, so on average 17 of them are open. At the second moment they are other ones.
:::

## Melting {#sec:fld-melting}

Why does heat open a protein? Folding sets heat free, so $\Delta H$ is negative. It also takes freedom away, so $\Delta S$ is negative. This is the kind of reaction from the first ready question: cold helps it, and heat works against it. In $\Delta G = \Delta H - T\,\Delta S$ the second term grows with $T$, and at one temperature the two are equal.

This temperature is called the *melting temperature* $T_\mathrm{m}$ of the protein. Nothing becomes a liquid here. The word means that half of the chains are open. Now put $\Delta S = \Delta H/T_\mathrm{m}$ back into the formula, as you did in @der:why-turning-temperature:

$$ \Delta G = \Delta H \left(1 - \frac{T}{T_\mathrm{m}}\right) $$ {#eq:fld-stability}

*A word on signs.* $\Delta G$ and $\Delta H$ are for folding, from the open chain to the folded one, and both are negative for a stable protein. An instrument heats the protein and measures the heat that *unfolding* takes up. This has the same size and a plus. Books and papers often give the second one, so look twice.

*And a word on the limit.* The formula takes $\Delta H$ as the same at all temperatures. For proteins this is wrong over a wide range, because open chains need more heat for each degree than folded ones. Use it within some ten degrees of $T_\mathrm{m}$. For ribonuclease at 25 °C, which is 37 degrees below $T_\mathrm{m}$, it gives −52 kJ/mol in place of −42.

::: example ex:fld-melt (Ribonuclease near its melting temperature)
At pH 6 ribonuclease has $T_\mathrm{m} = 335$ K (62 °C), and unfolding takes up 476 kJ/mol [@klink2000]. What share is open at 325 K, 330 K and 340 K?

*Solution.* For folding, $\Delta H = -476$ kJ/mol. At 330 K,
$$ \Delta G = -476\left(1 - \tfrac{330}{335}\right) = -476 \times \qty{0.0149}{} = -\qty{7.1}{}\ \text{kJ/mol}. $$
With $RT = 8.314 \times 330 = 2744$ J/mol the exponent is 2.59, and $f = 1/(1 + 13.3) = 7.0$ percent. In the same way 325 K gives −14.2 kJ/mol and 0.5 percent, and 340 K gives +7.1 kJ/mol and 92 percent.

*Check.* At 330 K and 340 K the balance has the same size and the other sign. So the open share at 340 K should be close to the folded share at 330 K, which is 93 percent. It is.
:::

Look at how steep that is (@fig:fld-melt). Ten degrees below $T_\mathrm{m}$ nearly every chain is folded, and ten degrees above it nearly every chain is open. A single hydrogen bond would weaken slowly over hundreds of degrees. A protein melts in a narrow range because all its holds work together. If a part of it opens, the rest loses its neighbours and opens as well. The large $\Delta H$ is the sign of this: it is the heat of the *whole* molecule in one step.

::: figure fig:fld-melt {fig=b1-05-melting-curve width=0.97}
The melting curve of ribonuclease, computed from the example. At 335 K half of the chains are open. Between 10 and 90 percent lie about 9 degrees.
:::

Now play with it. In @fig:fld-slide you change the heat and the melting temperature. Before you move anything, guess: does a larger $\Delta H$ push the curve to the right, or does it do something else?

::: figure fig:fld-slide {fig=b1-05-slide-the-stability width=0.97 interactive=slide-the-stability}
Three melting curves with the same melting temperature and different heats: 200, 400 and 600 kJ/mol. The larger the heat, the steeper the curve.
:::

A larger heat makes the curve steeper and leaves its middle where it was. A higher $T_\mathrm{m}$ moves it to the right.

Why are proteins so weak, if a cell depends on them? People argue about this. One answer is that a protein must move to do its work, and a stiff one could not. Another answer is a count. Among all possible sequences there are far more that give a weak protein than a firm one. Chance changes in the letters lead to the large heap, and selection only stops them where the protein fails [@manrubia2021]. So a protein would be firm enough, and hardly more.

::: figure fig:fld-check-climate {fig=b1-05-check-warm-climate width=0.97}
For the check below. The melting curves of the same protein from two living things (computed with invented numbers). One lives in cold sea water, the other in a hot spring.
:::

::: check chk:a-small-balance
1. Which curve in @fig:fld-check-climate belongs to the hot spring? What share of the other protein is open at 60 °C?
2. A change in one residue makes the balance weaker, from −30 to −24 kJ/mol. By what factor does the open share grow?
3. Somebody says: "A protein is held together by its hydrogen bonds with water gone." What is right here, and what is missing?
4. Why is the melting curve of a protein so steep?
:::
