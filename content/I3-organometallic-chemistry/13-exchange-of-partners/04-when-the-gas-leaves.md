---
title: When the Gas Leaves
---

Why does propene change into ethene and but-2-ene at all? Two double bonds go in, two come out. The single bonds are the same. Nothing gets much better. So what pushes?

## Nothing but counting {#sec:mts-only-counting}

Almost nothing pushes. When the halves do not care where they are, the mixture goes to where chance puts it, and stays there.

::: example ex:mts-half-of-the-propene (Half of the propene)
*The question.* Propene exchanges its halves until nothing changes any more. How much is left?

*Halves.* Each propene brings one half $\ce{=CH2}$ and one half $\ce{=CH-CH3}$. So there are equally many of both. Think of them as cards in a bag from which pairs are drawn. The four equal cases are the ones of @prop:mts-one-two-one:

- two $\ce{=CH2}$: ethene, $\tfrac14$;
- one of each: propene, $\tfrac12$;
- two $\ce{=CH-CH3}$: but-2-ene, $\tfrac14$.

*Half of the propene is left.*

*The constant.* For $\ce{2 C3H6 <=> C2H4 + C4H8}$
$$K = \frac{\tfrac14 \times \tfrac14}{\left(\tfrac12\right)^2} = \frac14.$$

*Where it stops.* But-2-ene comes in two forms, and the double bond with two partners on it is a little better off than the one in propene. So the true constant is not exactly ¼, and it depends on the temperature. The number is what pure counting gives.
:::

$K = \tfrac14$ is a small thing with a large consequence. The free energy of the change is $RT\ln 4$, about 3.4 kJ/mol at 25 °C, and all of it is order and disorder. No energy of any bond is in it. A reaction that rests on so little can be pushed in both directions with a finger.

## Two alkenes in one bag {#sec:mts-two-in-a-bag}

Now take two alkenes that each have two equal halves, for example ethene and but-2-ene. Their mixed product is propene. How much of it you get depends on how you mix them.

Let the share of $\ce{=CH2}$ among all halves be $f$. Two halves drawn by chance are one of each with the probability
$$2f(1-f).$$ {#eq:mts-mixed}

::: figure fig:mts-mixture {fig=i3-13-mixture-of-halves width=1}
Shares of the three alkenes when two of them are mixed and exchange until the end. All halves are taken as equal. The mixed product has its maximum in the middle, and it is never more than one half.
:::

The curve has its top at $f = \tfrac12$, and there it is ½. So chance by itself never gives more than 50 % of the mixed product. That is a poor result if the mixed product is what you want.

But look at it from the side of one partner. Suppose that but-2-ene is dear and ethene is cheap. With three ethene for one but-2-ene $f = \tfrac34$, and a half $\ce{=CH-CH3}$ meets a $\ce{=CH2}$ in three of four cases. So 75 % of the dear partner ends in the mixed product, and what is left over is mostly cheap ethene. With nine to one it is 90 %.

This is done on a large scale. The process that the industry had found with propene is run backwards now: ethene and but-2-ene go in, and propene comes out, because propene is worth more [@wikipediaolefinconversion2026].

## Let the gas go {#sec:mts-gas-goes}

There is a second finger to push with, and you know it since P2. One of the products can be taken away.

Ethene is a gas. If the flask is open to a stream of an inert gas, ethene leaves as soon as it forms. The metal goes on exchanging, and each round that would need ethene to go back finds none.

::: figure fig:mts-gas {fig=i3-13-gas-leaves width=1}
How much of the propene is used when ethene is held at a small amount. The horizontal axis is ethene as a part of the propene at the start, on a scale with equal steps for equal factors. Computed with $K = \tfrac14$.
:::

::: example ex:mts-when-ethene-leaves (Hold the ethene down)
*The question.* Begin with 1 mol of propene in a volume that stays the same. A stream of gas holds the ethene at $\tfrac{1}{200}$ of this amount. How much of the propene is used at the end?

*Set up.* Let $x$ be the part that is used. Then $1 - x$ is left, and but-2-ene is $x/2$. The constant says
$$\frac{\tfrac{1}{200} \times \tfrac{x}{2}}{(1-x)^2} = \frac14, \qquad\text{so}\qquad \frac{x}{(1-x)^2} = 100.$$

*Solve.* Try $x = 0.9$: $0.9/0.01 = 90$. A little more is needed. $x = 0.905$ gives $0.905/0.00903 = 100$.

*The answer.* 90 % are used, against 50 % in a closed flask.

*Look back.* To get from 50 to 90 % the ethene had to go down from ¼ to $\tfrac1{200}$, a factor of 50. The last tenth is dear. With $\tfrac{1}{1000}$ one gets 96 %.
:::

This is why so many of the alkenes that people exchange have a $\ce{=CH2}$ at the end. The $\ce{=CH2}$ is the handle that is thrown away.

## Rings that close {#sec:mts-ring-or-chain}

Now let both double bonds sit in *one* molecule, one at each end. The metal takes one end, and with the half in its hand it can go two ways. It finds the other end of the same molecule, and a ring closes. Or it finds the end of a neighbour, and a chain grows. In both cases ethene leaves.

Who wins? For the metal it is a question of who is nearby. The other end of its own molecule is always at the same distance, whether the flask is full or not. The neighbours come nearer when the solution is strong. So

$$\frac{\text{rings}}{\text{chains}} = \frac{\text{effective molarity}}{\text{concentration}},$$ {#eq:mts-ring-share}

with the effective molarity of O3, the concentration at which both ways are equally fast (@def:nbr-effective-molarity).

::: figure fig:mts-ring-chain {fig=i3-13-ring-or-chain width=1}
The share of rings against the concentration. The concentration is written as a multiple of the effective molarity, and the scale has equal steps for equal factors. Computed from @eq:mts-ring-share for a step that does not go back.
:::

In a solution ten times thinner than the effective molarity ten of eleven molecules close to a ring. In one ten times stronger only one of eleven does. Rings of five and six close easily, because the ends meet often and the ring has little strain. For large rings one works in thin solutions.

And the way back? A ring with strain opens and goes on to chains, for its strain is paid out once and for all. That is how M1 made its polymers (@sec:rop-dance). A ring without strain, such as cyclohexene, does not open, and this was what made the test with the heavy ends so sharp.

::: figure fig:mts-three-uses {fig=i3-13-three-uses-one-square width=1}
Three uses of one square. What differs is who holds the double bonds and what pushes the mixture to one side.
:::

::: figure fig:mts-check-far {fig=i3-13-check-how-far width=1}
For @chk:mts-how-far. Three curves of the used part against time, without names.
:::

::: check chk:mts-how-far
The three curves in @fig:mts-check-far are computed for the same alkene, propene.

1. Which curve belongs to a closed flask with a good catalyst?
2. Which belongs to a closed flask with a quarter of this catalyst?
3. Which belongs to a flask through which an inert gas is blown?
4. Somebody wants more than 50 % and buys a better catalyst. What do you tell her?
:::
