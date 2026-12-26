---
title: The Claisen and Its Last Step
---

In 1887 Ludwig Claisen, a German chemist, published his first work on esters that join in base [@wikipediaclaisen2026]. The first two moves are the ones of the aldol. Then an ester does what an ester does, and at the end comes a step that looks like an afterthought. Without it there would be no reaction.

## An ester meets an ester {#sec:ald-claisen}

Take ethyl acetate and the base ethoxide. An ester has alpha hydrogens too, but they are poor acids, with the number 25.6, for the oxygen atom beside the C=O pushes already (@sec:alp-push). Still, a few molecules become enolates, and one of these meets an ester (@fig:ald-claisen-frames).

::: figure fig:ald-claisen-frames {fig=o2-07-claisen-frames width=1}
Two molecules of ethyl acetate with ethoxide, in four frames: H, E, L and H once more. In the last frame the proton comes off a carbon atom between two C=O groups.
:::

1. *Move H.* Ethoxide takes a proton from the alpha carbon of the giver.
2. *Move E.* The enolate adds to the C=O of the taker. In the middle stands a carbon atom with four single bonds and an $\ce{O-}$.
3. *Move L.* The pair comes back down, and ethoxide leaves. Now there is a ketone where the taker had its ester, and the ester of the giver is still there.
4. *Move H.* The $\ce{CH2}$ between the two C=O groups gives a proton to ethoxide.

::: definition def:ald-claisen-condensation (Claisen condensation) {lean="none: a definition, with nothing to prove"}
In a **Claisen condensation** the enolate of one ester attacks the C=O of another ester, and an alkoxide ion leaves. The product is an ester with a second C=O at its beta carbon, a *3-oxo ester*.
:::

From ethyl acetate comes ethyl 3-oxobutanoate, a molecule from Chapter 6. The number 3 is the beta carbon, the place where the aldol has its OH.

## Two reactions side by side {#sec:ald-side-by-side}

::: figure fig:ald-beside {fig=o2-07-aldol-beside-claisen width=1}
Aldol above, Claisen below. The first two frames are the same. In the third the aldehyde has no group that can leave, and its oxygen atom takes a proton. The ester has one.
:::

Why do they part in the third frame (@fig:ald-beside)? Look at the middle. In the aldol the carbon atom holds an H, a carbon chain and the new bond, and none of these is a leaving group. So the $\ce{O-}$ can do no more than take a proton. In the Claisen it holds an $\ce{OCH2CH3}$, and this one can go. It is the difference between Chapter 2 and Chapter 5, with an enolate as the partner.

The place of the new bond is the same in both. It lies between the alpha carbon and the beta carbon, so @mod:ald-cut-between-alpha-and-beta serves here too. To cut a 3-oxo ester, find the *ester* C=O, count to alpha and beta, and cut between them. The beta side gets an $\ce{OR}$ back.

And the count? In an aldol nothing is lost. In a Claisen one alcohol goes out, and its carbon atoms go with it: $2\,\ce{C4H8O2} \rightarrow \ce{C6H10O3} + \ce{C2H6O}$.

## The last step pays {#sec:ald-last-step}

Now the question of the balance. The first step runs uphill, by almost ten powers of ten. Does the rest win this back?

Compare what is broken and what is made in the first three frames together. A C=O of an ester is gone, the one that oxygen pushed, and a C=O of a ketone has come. On the ladder of Chapter 5 a ketone stands higher than an ester: the C=O has lost its best helper. That is no good trade. We have found no measured constant for these three steps together, so @fig:ald-pays draws them without a number. If this were all, we would expect to find ester and ethoxide in the flask, and little else.

But the product has a hydrogen atom that the start did not have. It sits on a carbon atom between *two* C=O groups, and its number is 10.7 [@iupac2026].

::: figure fig:ald-pays {fig=o2-07-last-step-pays width=1}
The way through the Claisen condensation as a line. Only the last step has a number, and it goes down by \qty{30}{kJ/mol}. The heights before it are not measured here and are drawn dashed.
:::

::: example ex:ald-last-step
**How far down is the last step?** *Ethyl 3-oxobutanoate has the acid number 10.7 and ethanol has 15.9. Compute the constant of the last step, and the energy at 25 °C.*

*Solution.* The proton goes from the stronger acid to the base of the weaker one. By @eq:alp-constant
$$K = 10^{\qty{15.9}{} - \qty{10.7}{}} = 10^{\qty{5.2}{}} = \qty{1.6e5}{}.$$
The energy is $-RT \ln K = -2.479 \times 11.97 = \qty{-29.7}{kJ/mol}$.

*Check.* One power of ten is worth \qty{5.71}{kJ/mol} at 25 °C, and $5.2 \times 5.71 = 29.7$. Good. Many books take 11 as the round number for all such esters. This gives $10^{4.9}$ and \qty{-28}{kJ/mol}, so nothing changes.
:::

So the last proton pulls all the others behind it. Each molecule of product that forms is caught as its enolate, and the balance before it has to make a new one. It is the trick of @sec:acy-with-base: there the proton of the acid ended the reaction, and here a proton on carbon does.

This has a price. The last step uses up the base. In the aldol a little base goes round and round. In the Claisen each new molecule of product keeps one ethoxide, so there must be *one ethoxide for each molecule of product*. At the end somebody adds a weak acid, and the enolate gets its proton back.

Why ethoxide, and not hydroxide, which is cheaper? Hydroxide would add to the ester itself, and the ester would become a carboxylate (@sec:acy-with-base). Ethoxide can do the same thing, but then an ethoxide leaves and an ethoxide has come, and nothing has changed. For this reason the base and the ester carry the same alcohol.

## No proton, no product {#sec:ald-no-proton}

Is this story true? It can be tested. It says that the last H is needed. So take an ester whose product would have no such H (@fig:ald-no-proton).

::: figure fig:ald-no-proton {fig=o2-07-no-proton-no-product width=1}
Three esters, and what stands between the two C=O groups of their products. The first has two H, the second has one, and the third has none.
:::

Ethyl propanoate gives ethyl 2-methyl-3-oxopentanoate. There is one H between the C=O groups, and one is enough. Ethyl 2-methylpropanoate has a single alpha hydrogen. It loses it in the first step, and the product would have two $\ce{CH3}$ groups in the middle and no H. With ethoxide this ester does not give the product [@wikipediaclaisen2026]. The first three steps could happen, but they lead uphill, and nothing pulls.

If you made that product in another way and gave it ethoxide, what would you expect? The way *back*. The ethoxide adds to the ketone, the bond between alpha and beta breaks, and two esters are left. A line of balances can be read from both ends.

## Two different esters {#sec:ald-crossed-claisen}

Two esters that both give and take make four products, as in @der:ald-count. The way out is the same too: a partner without alpha hydrogens. Ethyl 2,2-dimethylpropanoate has none, and ethyl formate, $\ce{H-CO-OCH2CH3}$, has no alpha carbon. The first one is a slow taker, for its three $\ce{CH3}$ groups stand in the way.

::: example ex:ald-crossed
**One that takes, one that gives.** *Ethyl acetate and ethyl 2,2-dimethylpropanoate meet in base. Which crossed product is possible, and does it have the last proton?*

*Solution.* Only ethyl acetate can give. Its alpha carbon joins the C=O carbon of the other ester, and one ethoxide leaves:
$$\ce{(CH3)3C-CO-CH2-CO-OCH2CH3}$$
This is ethyl 4,4-dimethyl-3-oxopentanoate. The $\ce{CH2}$ between the two C=O groups still has its two H atoms, so the last step can pay.

*Check.* Carbon atoms: $7 + 4 = 11$, and two leave with the ethanol, so 9 are left. The formula in the drawing has $3 + 1 + 1 + 1 + 1 + 2 = 9$. Good. The second product is that of ethyl acetate with itself.
:::

When both ester groups sit in one molecule, a ring closes. The rule is the one of @sec:ald-ring: five and six are good. This closing of a ring has a name of its own, the Dieckmann condensation.

::: figure fig:ald-check-claisen {fig=o2-07-check-claisen-product width=1}
Three esters for @chk:ald-claisen. Each of them meets a second molecule of its own sort and ethoxide.
:::

::: check chk:ald-claisen
1. Draw the 3-oxo ester that each ester in @fig:ald-check-claisen would give, and count its carbon atoms.
2. For which of the three does the last step fail?
3. Why does the aldol need only a little base and the Claisen a full amount?
4. Someone uses *methoxide*, $\ce{CH3O-}$, with ethyl acetate. What else can happen to the ester besides the Claisen condensation?
5. Which step of the Claisen condensation runs uphill by nearly ten powers of ten? Show it with the two numbers.
:::
