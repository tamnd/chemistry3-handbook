---
title: Chains from one carbon
---

If two carbon atoms can be joined on a metal, why not three? Why not twenty? In 1925 Franz Fischer and Hans Tropsch in Mülheim let carbon monoxide and hydrogen run over iron and cobalt and found an oil that looked like petroleum. It was not one substance. It was *all* of them, from methane to wax [@wikipediafischertropsch2026].

## One chance for every step {#sec:mtl-one-chance}

On cobalt or iron the carbon monoxide is torn apart. Pieces with one carbon atom and some hydrogen lie on the metal. A chain takes one of them and gets longer by one. Or it takes a hydrogen atom and leaves. It has this choice after every single step (@fig:mtl-chain-grows-by-one).

::: figure fig:mtl-chain-grows-by-one {fig=t4-12-chain-grows-by-one width=1}
At each length a chain either takes one more carbon atom, with the chance α, or leaves the metal. Below, the share by number for α = 0.76: each length has 0.76 times as many chains as the one before.
:::

Now let us be bold. We say that the chain does not know how long it is. A chain with three carbon atoms and one with thirty have the same chance to grow. We call this chance $\alpha$. Then one number must fix the whole mixture.

::: proposition prop:mtl-chain-share (The share of a chain length) {lean="none: a product of chances and one sum"}
Each chain takes one more carbon atom with the chance $\alpha$ or leaves with the chance $1-\alpha$, whatever its length. Then the chains with $n$ carbon atoms hold this share of the mass:
$$ w_n = n\,(1-\alpha)^2\,\alpha^{\,n-1} . $$ {#eq:mtl-chain-share}
:::

::: derivation
A chain ends with $n$ carbon atoms when it grows $n-1$ times and then stops. The chance for this is $\alpha^{n-1}(1-\alpha)$. This is the share of the *number* of chains.

A chain with $n$ carbon atoms weighs $n$ times as much as one with a single carbon atom, if we count each as $\ce{CH2}$ and forget the two hydrogen atoms at the ends. So its share of the mass goes with $n\,\alpha^{n-1}(1-\alpha)$. The mean length is $1/(1-\alpha)$. Divide by it, and you have the formula.
:::

You may have met this line before. In Volume M1 it is the distribution of Flory for the chains of a plastic, with another letter (@def:flr-flory-distribution). There a bond is made or not made, here a chain grows or stops. *Chance does not ask what it is used for.*

## The most petrol {#sec:mtl-most-petrol}

::: example ex:mtl-one-number (Three plants)
Petrol has chains of about 5 to 11 carbon atoms, and wax those of more than 20. Put three values of $\alpha$ into @eq:mtl-chain-share, and add up the groups. All numbers are percent of the mass.

| $\alpha$ | C1 | C2 to C4 | C5 to C11 | C12 to C20 | above C20 |
| :-- | --: | --: | --: | --: | --: |
| 0.50 | 25 | 56 | 18 | 0 | 0 |
| 0.76 | 6 | 29 | 48 | 15 | 2 |
| 0.95 | 0 | 2 | 10 | 17 | 72 |

*Look back.* With $\alpha = 0.76$ the petrol group gets 48 percent, and no other $\alpha$ gives more. More than half of the product is always something else.
:::

::: figure fig:mtl-one-number-decides {fig=t4-12-one-number-decides width=1 interactive=mtl-one-number-decides}
Five groups against the chance to grow. One number moves all of them at once. On screen you slide it and see the chains one by one. Computed from the formula.
:::

::: figure fig:mtl-forty-eight-percent {fig=t4-12-forty-eight-percent width=1}
The best case for petrol, chain by chain, at α = 0.76. The teal bars are C5 to C11 and add up to 48 percent. Computed.
:::

So no catalyst that works in this way can make only petrol. This is a hard sentence, for it does not say "not yet". It follows from one chance that is the same for all lengths. How do plants live with it? They walk around the rule. They choose a large $\alpha$, near 0.95, and make mostly wax. Then a second catalyst breaks the wax into pieces of the wanted length. *They do not aim at the middle. They overshoot and cut.*

Methane is an exception. Real mixtures have more of it than the formula says, because a single carbon atom has another life on the metal than a chain. And nickel gives so much methane that nobody uses it here [@wikipediafischertropsch2026].

The process has been used where oil was missing and coal was not: in Germany during the Second World War, and in South Africa from the 1950s on. The largest plant today stands at Secunda in South Africa. In Qatar one makes 140,000 barrels a day from natural gas [@wikipediafischertropsch2026].

::: check chk:chains-from-one-carbon
1. What is $\alpha$ if half of all chains leave after the first carbon atom?
2. A catalyst gives a mean length of 10 carbon atoms. What is its $\alpha$?
3. "We have found a catalyst of this kind that gives 80 percent petrol." What do you ask?
:::
