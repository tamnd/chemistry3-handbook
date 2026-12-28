---
title: Runs and Patterns
---

You know now how *much* of A sits in a chain. But a wall of red and white bricks is not described by the number of red ones. ABABABAB and AAAABBBB have the same amounts, and they are two materials. What decides about the order?

## How long is a piece? {#sec:cop-how-long}

A piece of a chain with units of one kind only is called a **run.** In AABAAAB there are two runs of A, with two and three units.

How long is a run of A? A run begins when an A comes to an end B. Now the end is A, and the wheel of the end A is turned. If an A comes, the run goes on. If a B comes, it is over. So it is the game with the coin from "Are you ready?", with an unfair coin. The mean number of throws until something happens is *one divided by its chance*.

::: law law:cop-mean-run (The mean run) {lean="none: the mean of a chance that stays the same at each step"}
In a mixture with $f_1$ and $f_2$ the mean run of monomer 1 has
$$ 1 + r_1 \frac{f_1}{f_2} $$ {#eq:cop-mean-run}
units, and the mean run of monomer 2 has $1 + r_2 f_2 / f_1$.
:::

It comes from @eq:cop-chance-a. The chance that the run ends is $f_2 / (r_1 f_1 + f_2)$. Turn it over and divide by $f_2$. The 1 is the A that opened the run, and the rest are the A that followed. These are the two sums in @eq:cop-quotient. The equation of Mayo and Lewis says no more than this: *the chain is made of runs in turn, so its composition is the length of the one divided by the length of the other.*

::: figure fig:cop-runs {fig=m1-09-runs-of-one-kind width=1}
Our model pair at equal amounts: how many runs of A have one unit, two units and so on. The mean is 5, but a run of one unit is the most frequent.
:::

For the model pair at equal amounts the mean runs are 5 units of A and 1.25 of B. The mean is not the typical one (@fig:cop-runs). One run in five has a single unit. One in ten has more than ten. Chance makes clumps, as always.

For methyl methacrylate with the itaconate the runs are 4.5 and 1.4, for styrene with methyl methacrylate 1.4 and 1.4.

## Three chains with the same composition {#sec:cop-three-orders}

Go back to your prediction. Two ends, and both take mostly the *other* kind. Or both take mostly their *own*. Or neither cares. In all three cases, if the two ratios are equal and the amounts are equal, the chain has as many A as B. The amounts cannot tell the three apart. Their order can.

::: figure fig:cop-three-orders {fig=m1-09-three-chains-by-chance width=1}
Three chains of 60 units, drawn by lot from equal amounts. The mean runs are 1.02, 2 and 11 units.
:::

- **Both far below 1.** After A comes B, and after B comes A. This is an *alternating* copolymer. Maleic anhydride with styrene is close to it.
- **Both near 1.** No order. The next unit does not follow from the last one. Look at the middle chain of @fig:cop-three-orders, it still has a piece with six in a row. That is chance and not a plan.
- **Both far above 1.** Long pieces of one kind. You can call them blocks.

Was your answer to the first question "A and B in turn"? Then you were right. If you said "no order", you were in good company: one hears "mixture" and thinks of the middle chain.

The third case is one for the drawing board. With radicals such pairs are uncommon. If both ends take only their own kind, one gets two plastics side by side in one flask and hardly a copolymer. Whoever wants real blocks writes them one after the other. This is the art of Chapter 10.

## One product tells the order {#sec:cop-product}

::: figure fig:cop-product {fig=m1-09-product-of-the-ratios width=1}
The product of the two ratios as a scale of the order.
:::

And our model pair? One ratio is above 1 and one below. For such pairs look at the product $r_1 r_2$ (@fig:cop-product).

If the product is 1, then $r_2 = 1/r_1$. Put this into @eq:cop-chance-b, and you get @eq:cop-chance-a. Both wheels are the same. The end does not matter, and each unit is drawn as from one and the same bag. The chain has no memory. This is why 4 and 1/4 are so easy to compute with, and why vapour over an ideal liquid has the same curve: a molecule that evaporates does not ask who evaporated before.

If the product is below 1, A and B change more often than by chance. If it is 0, they change at each step. If it is above 1, the kinds clump together.

| pair | $r_1$ | $r_2$ | product | the order |
| --- | ---: | ---: | ---: | --- |
| maleic anhydride, styrene | 0.01 | 0.02 | 0.0002 | in turn |
| styrene, methyl methacrylate, 80 °C | 0.44 | 0.44 | 0.19 | in turn more often than by chance |
| our model pair | 4 | 0.25 | 1 | without memory |
| methyl methacrylate, dibutyl itaconate | 3.53 | 0.38 | 1.3 | nearly without memory |

Why would an end take the other kind? One monomer has a double bond that is rich in electrons and the other one has a poor one. The poor radical looks for the rich double bond, and the rich radical for the poor one. Styrene is the rich one here, and maleic anhydride the poor one [@smith2025]. Rich and poor places of a molecule are in Volume O1 (@def:whe-electron-rich).

## One unit back {#sec:cop-one-unit-back}

We said that only the last unit counts. Is this true? For styrene with maleic anhydride it is not. If the end is a styrene, it matters what stands *behind* it. With another styrene behind it, the ratio of this end is 0.023. With a maleic anhydride behind it, the ratio is 0.15 [@smith2025]. That is six times as much. (These numbers belong to 60 °C and to one solvent.)

It is still little. In both cases the styrene mostly takes the other kind, and the chain is A, B, A, B as before. This is why the simple picture gets away with it so often: it foretells the *composition* well, also when it is wrong about the *steps*. A good fit is no proof that the picture behind it is right. Remember this for the next section.

## Why a bottle has two monomers {#sec:cop-why-two}

Now the question from the start. What is it good for?

::: figure fig:cop-why-a-bottle {fig=m1-09-why-a-bottle-has-two-monomers width=1}
Drawn, not measured. On the left chains with one kind of units lie side by side. On the right a few units of another shape make bends.
:::

Take the clear bottle. Its polyester is made by step growth (Chapter 4), so our two ratios do not belong to it, but the idea does. Its chain has straight units. Chains of straight units lie side by side and crystallize, and many small crystals make a plastic white. Put in a few units with an angle, and the chains fit badly. The crystals come more slowly, and the bottle stays clear [@wikipediapolyester2026]. A few strangers in the chain are enough.

| what you buy | the units | what the second one does |
| --- | --- | --- |
| rubber of car tyres | butadiene, styrene | more styrene makes it harder [@wikipediasbr2026] |
| soft soles and foam mats | ethylene, 1 to 40 % vinyl acetate by mass | more of it makes the plastic softer [@wikipediaeva2026] |
| toy bricks and cases | styrene, acrylonitrile, butadiene | three units, clear jobs: hard, resistant, tough [@wikipediaabs2026] |

A word about the monomers in this table, from the records of PubChem [@pubchem2026]. Butadiene is a gas that burns easily and can cause cancer. Acrylonitrile is a poison through the skin, through the mouth and through the air, and can cause cancer. Vinyl acetate catches fire easily and is suspected of causing cancer. These are poisons in the plant. In the finished plastic their double bonds are gone, and it is another substance.

::: check chk:cop-pattern
::: figure fig:cop-check-pattern {fig=m1-09-check-pattern width=1}
A piece of a chain with 24 units. The mixture had as many A as B.
:::

1. How many runs do you count, and how long is the mean run?
2. What can you say about the two ratios?
3. Somebody shows you only the numbers "12 A and 12 B" of @fig:cop-check-pattern. What do they not tell you?
:::
