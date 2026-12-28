---
title: The Diagram
---

We want to foretell the first chains from the mixture. Not one chain with its accidents, but the mean of millions. For this we need one more idea, and you have met it: a balance.

## As many out as in {#sec:cop-as-many}

Watch only the ends. Some are A, some are B. An end A becomes an end B when it takes a B. An end B becomes an end A when it takes an A. Now walk along a finished chain with a pencil and mark each place where the kind changes. After a change from A to B, the next change can only be from B to A. So the two sorts of changes come in turn. In a long chain there are as many of one as of the other.

That is all we need.

::: derivation der:cop-mayo-lewis (From two ends to the first chains) {lean="none: the balance of the two ends is an approximation, and the algebra stands in full"}
*What we assume.* Only the last unit counts. The chains are long. While one chain grows, the mixture does not change.

*Name the numbers.* In a certain time the ends A take in $n_{11}$ units of A and $n_{12}$ units of B. The ends B take in $n_{22}$ units of B and $n_{21}$ units of A.

*Changes come in turn:*
$$ n_{12} = n_{21} . $$

*Each end divides by constant times amount:*
$$ \frac{n_{11}}{n_{12}} = r_1 \frac{f_1}{f_2} , \qquad \frac{n_{22}}{n_{21}} = r_2 \frac{f_2}{f_1} . $$

*Count what went into the chains.* A came in $n_{11} + n_{21}$ times and B came in $n_{22} + n_{12}$ times. Divide both by $n_{12}$:
$$ \frac{\text{A in the chain}}{\text{B in the chain}} = \frac{1 + r_1 f_1/f_2}{1 + r_2 f_2/f_1} . $$ {#eq:cop-quotient}
:::

Read @eq:cop-quotient as a sentence. On top is a 1, for the A that comes to an end B, plus the A that follow it. Below is a 1, for the B that comes to an end A, plus the B that follow it. We will meet these two sums again in @sec:cop-how-long, for they are the mean lengths of the pieces.

Most books write shares instead of a quotient. The share of monomer 1 in the piece of chain that forms now is called $F_1$.

::: law law:cop-mayo-lewis (The copolymer equation) {lean="none: a model of measured shares"}
From a mixture with the share $f_1$ of monomer 1 grows a chain with the share
$$ F_1 = \frac{r_1 f_1^2 + f_1 f_2}{r_1 f_1^2 + 2 f_1 f_2 + r_2 f_2^2} , \qquad f_2 = 1 - f_1 . $$ {#eq:cop-mayo-lewis}
It holds for long chains, for a mixture that stays as it is while the chain grows, and when only the last unit of the chain counts.
:::

It is named after Frank Mayo and Frederick Lewis, who published it in 1944 [@mayolewis1944; @wikipediamayolewis2026]. Small f for the flask, large F for what is finished. If you mix them up, the whole chapter turns upside down.

::: example ex:cop-first-chains (The first chains of the opening)
Equal amounts, so $f_1 = f_2 = 0.5$, with $r_1 = 4$ and $r_2 = 0.25$. All squares are 0.25, and the factor 0.25 drops out:
$$ F_1 = \frac{4 + 1}{4 + 2 + \qty{0.25}{}} = \frac{5}{\qty{6.25}{}} = \qty{0.80}{} . $$
Four A of five units. This is what we read from the two ratios without an equation.

*Now a mixture with little A,* $f_1 = 0.1$: on top $4 \times 0.01 + 0.09 = 0.13$, below $0.04 + 0.18 + 0.25 \times 0.81 = 0.4225$. So $F_1 = 0.31$. From one A in ten comes a chain with nearly one A in three.
:::

## The square {#sec:cop-square}

An equation shows one mixture at a time. A drawing shows all of them. Put the mixture to the right and the chain up. Both go from 0 to 1, so we get a square.

::: figure fig:cop-the-diagonal {fig=m1-09-the-diagonal width=1}
How to read the diagram. Start at the mixture below, go up to the curve, then left to the chain. The curve is our model pair.
:::

The first thing to look for is the dashed diagonal. There the chain is the same as the mixture. If $r_1 = r_2 = 1$, both ends take what comes, and the curve *is* the diagonal. Every other pair leaves it. Above the diagonal the chain has more of monomer 1 than the mixture, below it has less (@fig:cop-the-diagonal).

::: figure fig:cop-three-pairs {fig=m1-09-three-pairs width=1}
Three real pairs. The ratios are measured, the curves are computed from them with @law:cop-mayo-lewis.
:::

@fig:cop-three-pairs has three real pairs, and they look as different as three pairs can. Here is what stands behind them. The hazards are from the records of PubChem [@pubchem2026], the ratios from the papers named below.

- **Styrene.** It burns, irritates the skin and the eyes, and harms organs when it is breathed for a long time.
- **Methyl methacrylate.** It catches fire easily, irritates the skin and the airways, and can cause an allergy of the skin.
- **Dibutyl itaconate.** This is an ester of itaconic acid, and this acid comes from the fermentation of starch [@gupta2025]. We did not open a hazard record of it, so we take it as a chemical for trained people only.
- **Maleic anhydride.** It burns the skin and the eyes severely, and its dust can cause asthma.

::: example ex:cop-styrene-mma (Styrene with methyl methacrylate)
Both ratios are 0.44 at 80 °C [@wakiuchi2026]. Each end is about twice as ready for the other kind. The equation gives

| share of styrene in the mixture | 0.10 | 0.25 | 0.50 | 0.75 | 0.90 |
| --- | ---: | ---: | ---: | ---: | ---: |
| share of styrene in the chain | 0.175 | 0.331 | 0.500 | 0.669 | 0.825 |

The curve stays near the diagonal and crosses it. Of whatever is rare, the chain has a bit more than its share. The rare monomer is the "other kind" for most ends.
:::

::: example ex:cop-itaconate (Methyl methacrylate with an itaconate)
At 70 °C the ratios are 3.53 for methyl methacrylate and 0.38 for dibutyl itaconate [@gupta2025].

| share of methyl methacrylate in the mixture | 0.10 | 0.25 | 0.50 | 0.75 | 0.90 |
| --- | ---: | ---: | ---: | ---: | ---: |
| share of it in the chain | 0.240 | 0.504 | 0.766 | 0.911 | 0.969 |

Here one monomer is preferred by *both* ends. The curve stays above the diagonal all the way. Our model pair 4 and 1/4 is nearly a twin of this real one.
:::

::: example ex:cop-alternate (Maleic anhydride with styrene)
The ratios are 0.01 for maleic anhydride and 0.02 for styrene [@wikipediamayolewis2026]. Neither end takes its own kind.

| share of maleic anhydride in the mixture | 0.10 | 0.25 | 0.50 | 0.75 | 0.90 |
| --- | ---: | ---: | ---: | ---: | ---: |
| share of it in the chain | 0.459 | 0.486 | 0.498 | 0.506 | 0.521 |

Put in whatever you like, the chain comes out half and half. The curve is a plateau. The mixture has almost nothing to say.
:::

## Do real points lie on it? {#sec:cop-real-points}

::: figure fig:cop-points-of-one-paper {fig=m1-09-points-of-one-paper width=1}
Ten runs of styrene with methyl methacrylate at 90 °C, from a paper of 2026. The points are our own sums from its table of masses. Each point is the mean of the chains made up to 10 to 34 percent. The curve has the two ratios that the authors give, and it stands for the first chains.
:::

A curve is a promise. @fig:cop-points-of-one-paper is a look at the facts [@wakiuchi2026]. The authors let the two liquids flow through a warm tube and changed the mixture on the way, so that one run after the other came out. Their table has the masses of what went in and what came out, and from these masses we worked out the shares. One warning: between 10 and 34 percent of the monomers had reacted. So a point is the mean of all chains up to there, and not the first chains, for which the curve is drawn.

The points follow the curve. They also scatter, by a few hundredths. If you search for the best pair with these ten points and @eq:cop-mayo-lewis, you get 0.54 and 0.62. If you also count how the mixture changes on the way (@sec:cop-goes-first), you get 0.51 and 0.59. The authors count this change too, but they rebuilt many more points from infrared spectra, and they got 0.485 and 0.418. Keep this in mind for @sec:cop-large-error. The points look good, and still the second ratio is not the same.

## Where the curve crosses {#sec:cop-crossing}

At the crossing with the diagonal the chain takes from the mixture just what is there. Then nothing changes, however long the reaction runs. Where is this point?

::: derivation der:cop-azeotrope (The mixture that stays) {lean="none: three lines of algebra"}
*We ask for* $F_1 = f_1$. Then the quotient of the units in the chain is the quotient in the mixture:
$$ \frac{1 + r_1 f_1/f_2}{1 + r_2 f_2/f_1} = \frac{f_1}{f_2} . $$

*Multiply both sides* by the lower sum. On the right $\frac{f_1}{f_2} \left( 1 + r_2 \frac{f_2}{f_1} \right) = \frac{f_1}{f_2} + r_2$. So
$$ 1 + r_1 \frac{f_1}{f_2} = \frac{f_1}{f_2} + r_2 , \qquad \frac{f_1}{f_2} = \frac{1 - r_2}{1 - r_1} . $$

*As a share:*
$$ f_1 = \frac{1 - r_2}{2 - r_1 - r_2} . $$ {#eq:cop-azeotrope}
:::

Look at the quotient $(1 - r_2)/(1 - r_1)$. Shares cannot be negative. So there is a crossing only if both ratios are below 1, or both are above 1. For methyl methacrylate with the itaconate one is above and one is below, and there is none.

::: figure fig:cop-azeotrope {fig=m1-09-azeotrope width=1}
A model pair with 0.2 and 0.6. The quotient is $0.4/0.8 = 1/2$, one of the first to two of the second, and this is a share of one third. The arrows show where the mixture goes when it does not start there.
:::

And if you do not start at the crossing? Take @fig:cop-azeotrope, and begin a little to the right of it. There the curve is *below* the diagonal. The chain takes less of monomer 1 than its share, so more and more of it stays behind, and the mixture walks to the right, away from the crossing. On the other side it walks to the left. The crossing is a ridge and not a valley. A ball stays on a ridge only if you put it exactly there. (With both ratios above 1 the arrows turn round, and the crossing is a valley. Such pairs are uncommon.)

## You have seen this curve {#sec:cop-seen-before}

::: figure fig:cop-like-a-boiling-diagram {fig=m1-09-like-a-boiling-diagram width=1}
On the left the vapour over an ideal mixture of two liquids, one with four times the vapour pressure of the other. On the right our model pair. It is the same curve.
:::

In Volume P3 a mixture of two liquids stands under its own vapour, and the vapour is richer in the one that evaporates more easily (@law:mix-raoult). Draw the vapour against the liquid, and you get the left side of @fig:cop-like-a-boiling-diagram. Our curve is on the right. They are not only alike. For a liquid with four times the vapour pressure, and for the ratios 4 and 1/4, the two formulas are one.

It goes further. Some mixtures of liquids boil without a change, because vapour and liquid are the same (@sec:mix-azeotrope). Such a mixture is called an azeotrope, and polymer chemists took over the word: our crossing is the **azeotropic mixture,** and the chains from it are azeotropic too. Nothing boils here. It is the *arithmetic* that is the same: something is taken out of a mixture, and what is taken is not like the mixture.

::: check chk:cop-read-the-diagram
::: figure fig:cop-check-read-the-diagram {fig=m1-09-check-read-the-diagram width=1}
A model pair with $r_1 = 2$ and $r_2 = 0.5$.
:::

1. Read from @fig:cop-check-read-the-diagram: which share of A do the first chains have from a mixture with 0.6 of A?
2. Check it with @eq:cop-quotient.
3. Is there a mixture that does not change?
4. Which mixture gives chains that are half and half?
:::
