---
title: Who Told the Bottle?
---

A tablet should have 500 mg of an acid in it. The laboratory dissolves it, adds sodium hydroxide solution until all the acid has reacted, and reads the volume. Then somebody calculates:

$$ \text{amount of acid} = \text{volume of base} \times \text{concentration of base.} $$

The volume was read here and today. The concentration was read from a label. If the label is wrong by 2 percent, the tablet is wrong by 2 percent, however well you read the burette.

## Each number leans on another one {#sec:std-chain}

So we ask the label the question of a small child: how do you know? It answers: "From a salt called potassium hydrogen phthalate. Somebody weighed it, and I had to match it." And how does the salt know? "From the paper that came with my bottle." The paper says that 99.9934 percent of the mass is this salt. And how does the paper know?

@fig:std-chain has the whole conversation. Each link is one comparison. Here the thing on the left was measured *against* the thing on the right.

::: figure fig:std-chain {fig=a1-03-chain-to-the-unit width=1}
A chain of comparisons, from a tablet to the units. Below each link stands what somebody did, and how far the number can be trusted. The numbers are those of this chapter.
:::

Volume F3 met such a chain with a balance and its weights (@sec:man-chain). There each link was a mass, and the chain went back to one definition of the kilogram. Here we go from a mass to an amount of a substance, and this step needs chemistry: a solid whose formula you know, and which is what the formula says.

Two things about chains are worth a moment. The first is that the doubt grows along the way. In our chain the paper is sure to 0.004 percent, the bottle to 0.12 percent, and the tablet cannot be better than the bottle. No link can give more than it got.

The second one is worse, because it makes no noise. Suppose that in one place of the chain nobody compared anything. Somebody wrote "0.1 mol/L" on a bottle because 4 g of sodium hydroxide were weighed for one litre, and the 4 g were partly water. In @fig:std-breaks this link is a guess. Now everything on its left is a guess, too. The titrations agree with each other to the third digit, and the report looks as good as ever.

::: figure fig:std-breaks {fig=a1-03-chain-breaks width=1}
One link is a guess. All results that lean on it are guesses, and they still agree with each other. The numbers are invented.
:::

::: pitfall pit:std-four-digits (Four digits are not a comparison)
"0.1000 mol/L" on a label tells you how carefully somebody printed it. Ask for three more things: against what was it compared, on which day, and how sure is the number? A label that answers all three is short: "0.1006 mol/L, 0.0001 mol/L uncertain, against phthalate, 3 March". If a label has no answer, the number is a promise of the seller, or a hope.
:::

## The last link of chemistry {#sec:std-current}

Where does the chain stop? Not with the purest salt of the world, because its paper had to learn the number somewhere, too. It stops when we no longer compare one substance with another.

The national institute for measurement in the United States, NIST, takes a portion of the phthalate, dissolves it, and lets an electric current make the base (@fig:std-current-and-clock). At one electrode water takes up electrons:

$$ \ce{2 H2O + 2 e- -> H2 + 2 OH-} $$

::: figure fig:std-current-and-clock {fig=a1-03-current-and-clock width=1}
A current makes the base, and a clock says for how long. The number of electrons is the number of protons. The plan of the idea, and not of a real apparatus. The current is an example.
:::

Each electron makes one hydroxide ion, and each hydroxide ion takes one proton of the salt. So the amount of acid is the amount of electrons, and this is a charge divided by the Faraday constant (@law:cor-faraday):

$$ n = \frac{I\,t}{F} . $$ {#eq:std-current}

Look at what is no longer there. No burette, no bottle and no other substance. A current, a time, a mass and one constant have taken their place. For half a gram of the salt, 2.448 mmol, the charge is $0.002448 \times 96{,}485 = 236$ coulombs. A current of 0.100 A needs 39 minutes for it. Chemists call this method [coulometry]{.idx}, and here it means: counting electrons.

The paper of the salt says it in one dry sentence. The number goes back to the units through the Faraday constant, the molar mass, and the units of current, time and mass [@srm84l]. A chain of comparisons that ends at the units, with a known uncertainty at each link, is called [traceability]{.idx}. How a unit itself is made is a story for Volume A11.

So this is who told the bottle: a salt did, and the salt was told by an ampere, a second and a kilogram. It took a whole laboratory to do it, once. Afterwards everybody who buys a jar of the salt has the end of the chain on the shelf, and needs a balance for the rest.

::: check chk:std-order
@fig:std-check-order has six links in a wrong order.

1. Put them in order, from the result to the unit.
2. Which link is the last one that you can hold in your hand?
3. One of them has no uncertainty on it. What does this do to the links on its left?
:::

::: figure fig:std-check-order {fig=a1-03-check-order-the-chain width=1}
For the check. Six links of one chain, mixed. The numbers are invented.
:::
