---
title: Yield Is Not Enough
---

Two people lose something on the same way. One loses what the plan had promised to lose. The other one loses what nobody had planned. If you mix the two up, you repair the wrong thing.

## Two losses {#sec:cta-two-losses}

The atom economy is a loss *by the plan*. The equation says that the atoms leave, and they leave in the best laboratory of the world. The yield (@def:yld-yield) is about a loss *against the plan*. Molecules that should have become product did not react, reacted to something else, stayed on the filter or stuck to the glass.

::: figure fig:cta-two-losses {fig=t3-03-two-losses width=1}
Ten molecules of each reagent. Above, the loss by the plan: each new pair gives off a small part. Below, the loss against the plan: one pair of ten never becomes product.
:::

A better flask, a better catalyst or a more careful chemist can mend the second loss. The first one needs another *reaction*. This is why the two numbers must stay apart. A yield of 99 percent says nothing about the first loss, and an atom economy of 100 percent says nothing about the second.

## The third loss {#sec:cta-third-loss}

There is one more. Often one reagent goes in with more than the equation asks for, to make sure that the dear one is used up (@def:lim-limiting). What is too much does not end in the product either.

So a kilogram on its way from the drum to the bottle is cut three times.

::: figure fig:cta-three-factors {fig=t3-03-three-factors width=1}
The bar of all that goes in, cut three times. First the excess, then the atoms without a place, then the molecules that got lost. What is left is the product.
:::

::: definition def:cta-rme (Reaction mass efficiency) {lean="none: a definition, with nothing to prove"}
The **reaction mass efficiency** is the mass of the product divided by the mass of all reagents that went in, solvent and water not counted:
$$ \mathrm{RME} = \frac{m_\mathrm{P}}{m_\text{in}}. $$ {#eq:cta-rme}
:::

::: proposition prop:cta-three-factors (Three cuts, one number) {lean="none: a product of three quotients of masses, shown in the text in three lines"}
Let $m_\mathrm{eq}$ be the mass of the reagents that the equation asks for when the limiting reagent is used up, and let $m_\text{in}$ be the mass that went in. Then
$$ \mathrm{RME} = \frac{m_\mathrm{eq}}{m_\text{in}} \times \mathrm{AE} \times Y. $$ {#eq:cta-three-factors}
All three factors lie between 0 and 1.
:::

Why is this so? Go backwards from the product. The promised mass is $m_\mathrm{eq} \times \mathrm{AE}$, because AE is the share of the equation's mass that has a place in the product. The real mass is the promised one times $Y$. So $m_\mathrm{P} = m_\mathrm{eq} \times \mathrm{AE} \times Y$, and dividing by $m_\text{in}$ gives the formula. Nothing in it is chemistry. It is a chain of three shares.

::: example ex:cta-one-step (What the driver takes away)
The reaction from the beginning has a yield of 95 percent and an atom economy of 40 percent. No reagent is in excess. How much goes in for one kilogram, and how much goes into the bin?

A guess first. Is it less than one kilogram of waste, or more?

*The sum.* The first factor is 1. So
$$ \mathrm{RME} = 1 \times \qty{0.40}{} \times \qty{0.95}{} = \qty{0.38}{}, \qquad m_\text{in} = \frac{\qty{1.00}{}\ \text{kg}}{\qty{0.38}{}} = \qty{2.63}{}\ \text{kg}. $$
One kilogram is product, so 1.63 kg are waste.

*Look back.* If the yield were perfect, $1/0.40 = 2.50$ kg would go in, and still 1.50 kg would be waste. The chemist's five percent cost 0.13 kg. The equation costs the other 1.50. So the chemist may be proud of the 95 percent, and the driver is right about the bin.
:::

## When the cure costs more {#sec:cta-cure}

Here is a trap in which good chemists walk. Somebody finds a new reaction with a better atom economy. But it is slow, and it needs a large excess of one reagent.

::: example ex:cta-excess (Three cuts with letters)
In A + B → P + W, one mole of A weighs 100 g, B 50 g, P 120 g and W 30 g. The chemist takes two moles of B for each mole of A. The yield is 90 percent. Find each cut and the reaction mass efficiency.

*The sum.* The equation asks for $100 + 50 = 150$ g, and $100 + 100 = 200$ g went in.
$$ \mathrm{RME} = \frac{150}{200} \times \frac{120}{150} \times \qty{0.90}{} = \qty{0.75}{} \times \qty{0.80}{} \times \qty{0.90}{} = \qty{0.54}{}. $$

*Check it on the scale.* $0.90 \times 120 = 108$ g of product come from 200 g. And $108/200 = 0.54$.

*Look back.* Which cut costs most? The excess, with a factor of 0.75. It is the one that nobody had put on the poster. If the spare 50 g of B can be brought back and used again, they do not count as lost, and the number rises to 0.72.
:::

A map shows how two of the cuts work together. Take a reaction without excess. For each point of @fig:cta-lines the kilograms of waste for one kilogram of product are
$$ \frac{1}{\mathrm{AE} \times Y} - 1. $$ {#eq:cta-waste-of-a-step}

::: figure fig:cta-lines {fig=t3-03-lines-of-equal-waste width=1}
Yield against atom economy. All points on one line have the same mass of waste for a kilogram of product. The opening reaction stands far to the left and high up. Even a perfect yield would leave it with 1.50 kilograms of waste.
:::

Look at the shape of the lines. In the corner at the top right they are nearly straight, and the two losses weigh the same: five percent more yield saves as much as five percent more atom economy. Farther to the left the lines are steep. A step to the right crosses more of them than a step up. For the opening reaction five points more yield save 0.13 kg, and five points more atom economy save 0.29 kg.

::: figure fig:cta-check-map {fig=t3-03-check-point-on-the-map width=1}
Two processes, P and Q, on the same map, without the lines.
:::

::: check chk:cta-map (Check yourself)
1. Compute the waste of P and of Q in @fig:cta-check-map for one kilogram of product. Which bin is fuller?
2. Both raise their yield by 5 points, from 90 to 95 or from 55 to 60. Who saves more waste?
3. A reaction has the atom economy 100 percent, and a reagent is taken five times over. The masses of the two reagents for one mole are equal, and the yield is 100 percent. Find the reaction mass efficiency.
:::
