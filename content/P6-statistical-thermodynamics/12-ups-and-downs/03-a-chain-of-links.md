---
title: A chain of links
---

RNA is a chain, and so are proteins and rubber. Before you pull at a chain, you must know what it does when nobody pulls. Again there is nothing to do but count.

## Ten throws of a coin {#sec:ups-ten-throws}

Take a chain of links on one line. Each link points to the right or to the left. Neither costs energy, and no link cares about the others. A coin decides: heads is right, tails is left. Ten throws give a chain of ten links, and the end lies somewhere on the line.

::: figure fig:ups-coins {fig=p6-12-chain-by-coins width=1}
Ten throws make a chain of ten links. The links are drawn one under the other, so that you can see each of them. This chain ends two links to the right of its start.
:::

::: example ex:ups-ten-links (Where is the end?)
Ten links have $2^{10} = 1024$ ways. With $r$ links to the right the end lies at $r - (10 - r) = 2r - 10$. The number of ways is the number of choices of $r$ links out of ten.

| Distance of the end, in links | 0 | 2 | 4 | 6 | 8 | 10 |
| ---------------------------- | --: | --: | --: | --: | --: | --: |
| Ways, both sides together | 252 | 420 | 240 | 90 | 20 | 2 |

The straight chain has one way to the right and one to the left. Weigh the squares of the distances with their ways:
$$ \frac{420\times4 + 240\times16 + 90\times36 + 20\times64 + 2\times100}{1024} = \frac{\qty{10240}{}}{1024} = 10. $$

*Look back.* The mean of the squares is 10, the number of links. That is no accident either.
:::

::: figure fig:ups-ways {fig=p6-12-ways-of-an-end width=1}
The number of ways for each place of the end of ten links. The chain could be ten links long, and in nearly all ways it is not.
:::

A chain whose links point where they like, without a price and without a memory, is an **ideal chain**. In space a link can point in all directions, and the rule stays the same.

::: law law:ups-chain-size (The size of a chain) {lean="none: the scatter of a sum in F3, for steps"}
An ideal chain has $N$ links of the length $b$. The distance $R$ between its ends has the mean square
$$ \langle R^2\rangle = N\,b^2. $$ {#eq:ups-chain-size}
:::

::: derivation der:ups-chain-size (Only the links themselves are left) {lean="none: algebra with a sum of steps that do not know of each other"}
1. Put an arrow $\vec b_i$ on each link. The way from start to end is the sum of all arrows. Its square has a term for each pair of links:
$$ R^2 = \sum_i \vec b_i\cdot\vec b_i + \sum_{i\ne j}\vec b_i\cdot\vec b_j. $$
2. Each term of the first sum is $b^2$, and there are $N$ of them.
3. In the second sum take a fixed link $i$. The link $j$ points to one side as often as to the opposite one. So the mean of each term is zero.
:::

::: example ex:ups-long-chain (Forty nanometres of four micrometres)
A long chain has $N = 10{,}000$ links of $b = 0.4$ nm. The numbers are round ones and belong to no special molecule. Pulled straight it is
$$ Nb = \qty{10000}{}\times\qty{0.4}{nm} = \qty{4000}{nm} = 4\ \text{µm} $$
long. Left to itself, its ends are
$$ \sqrt N\,b = 100\times\qty{0.4}{nm} = \qty{40}{nm} $$
apart. This is one hundredth.

*Look back.* A chain of this length makes a loose ball of some tens of nanometres. Four times the links make it only twice as wide.
:::

::: figure fig:ups-chains {fig=p6-12-three-long-chains width=1 interactive=three-long-chains}
Three ideal chains of 1000 links in space, made with random numbers. The two rings mark the ends of each chain. In the moving figure you can turn them.
:::

::: figure fig:ups-root {fig=p6-12-root-of-n width=1}
The distance between the ends against the number of links. Points: the root of the mean square of 400 chains that a program made. Line: the law $\sqrt N\,b$. Both scales go in powers of ten.
:::

## Now pull {#sec:ups-pull}

Hold the start and pull the end to the right with the force $f$. A link that points to the right brings the end closer to your hand, and your hand gets work. So such a link is cheaper by $fb$, and one that points left is dearer by $fb$. The two states of a link are $2fb$ apart. You know what to do with two states.

::: law law:ups-chain-force (The pull of a chain) {lean="none: the shares of two states"}
An ideal chain on a line is pulled with the force $f$. The mean place $\langle x\rangle$ of its end is
$$ \frac{\langle x\rangle}{Nb} = \tanh\frac{fb}{kT}. $$ {#eq:ups-chain-force}
For links that can point everywhere in space, with $y = fb/(kT)$,
$$ \frac{\langle x\rangle}{Nb} = \frac{\mathrm{e}^{y} + \mathrm{e}^{-y}}{\mathrm{e}^{y} - \mathrm{e}^{-y}} - \frac1y. $$ {#eq:ups-chain-space}
:::

::: derivation der:ups-chain-force (Two states for each link) {lean="none: algebra and one integral"}
1. *On a line.* The sum of one link is $q = \mathrm{e}^{y} + \mathrm{e}^{-y}$. The mean of its step is
$$ b\,\frac{\mathrm{e}^{y} - \mathrm{e}^{-y}}{\mathrm{e}^{y} + \mathrm{e}^{-y}}. $$
The quotient has a name, $\tanh y$. All $N$ links together give $N$ times as much.
2. *In space.* The link has the angle $\theta$ to the pull and the energy $-fb\cos\theta$. Write $c = \cos\theta$. On a ball each slice of equal height has the same area, so all values of $c$ from $-1$ to 1 are equally frequent. The sum becomes an area:
$$ q = \int_{-1}^{1}\mathrm{e}^{yc}\,\mathrm{d}c = \frac{\mathrm{e}^{y} - \mathrm{e}^{-y}}{y}. $$
3. The mean of $c$ is the derivative of $\ln q$ with respect to $y$. That is @eq:ups-chain-space.
:::

The table has both chains. For a small pull the first column is $y$ and the second $y/3$. In space the pull acts along one of three directions, and the mean of $\cos^2\theta$ is one third.

| $fb/(kT)$ | 0.1 | 0.5 | 1 | 2 | 3 | 5 | 10 |
| ------------------------- | --: | --: | --: | --: | --: | --: | --: |
| on a line, $\langle x\rangle/(Nb)$ | 0.100 | 0.462 | 0.762 | 0.964 | 0.995 | 1.000 | 1.000 |
| in space, $\langle x\rangle/(Nb)$ | 0.033 | 0.164 | 0.313 | 0.537 | 0.672 | 0.800 | 0.900 |

::: example ex:ups-pull (Half of its length)
Pull the chain with $b = 0.4$ nm at 300 K until its ends are half of its length apart. On a line you need $\tanh y = 0.5$, so $y = 0.549$:
$$ f = \qty{0.549}{}\times\frac{\qty{4.142e-21}{J}}{\qty{0.4e-9}{m}} = \qty{5.7e-12}{N}. $$
This is 5.7 pN, a millionth of a millionth of a newton, times 5.7. In space $y = 1.80$ and the force is 18.6 pN.

*Look back.* The number of links did not matter. A chain with twice the links gives twice the way for the same force.
:::

::: figure fig:ups-force {fig=p6-12-force-against-length width=1}
The pull against the distance of the ends, for a chain on a line and for a chain in space. The force has the unit $kT/b$. For $b$ = 1 nm at 25 °C this is 4.1 pN.
:::

In @fig:ups-pull-chain your hand is on the chain. See how the links turn one by one, and how a hotter chain pulls back harder.

::: figure fig:ups-pull-chain {fig=p6-12-pull-the-chain width=1 interactive=pull-the-chain}
Twenty links on a line under a pull of 0, 0.5 and 1.5 $kT/b$. The lower part shows how the links are shared out between right and left. In the moving figure you choose the pull and the temperature.
:::

## A spring without a spring {#sec:ups-no-spring}

Pull at a steel spring, and its atoms move apart. That costs energy, and the energy pulls back. Pull at an ideal chain, and no link gets longer or shorter. Its energy stays the same. What pulls back?

Count again. The chain of ten links has 252 ways with its ends together and one way fully stretched to the right. Your hand takes ways from it. In the water there is no hand that brings the ends back. The links turn at random, and nearly all their ways are short ones. So the pull is $T$ times a loss of entropy, and nothing else.

::: figure fig:ups-no-spring {fig=p6-12-no-spring-inside width=1}
Left: a steel spring under a pull has more energy, and its atoms are farther apart. Right: a chain under a pull has the same energy and fewer ways.
:::

You can test this without a microscope. In @eq:ups-chain-force stands $f/T$. To hold the *same* length at a higher temperature, you need a larger force, in proportion to $T$. From 25 °C to 80 °C it is 18 % more. A pull that came from the energy of bonds would have no reason to do this. M4 has the test with rubber, which is a net of such chains.

::: figure fig:ups-warm {fig=p6-12-warm-chain-pulls-harder width=1}
The same chain at the same length, at 25 °C and at 80 °C. The hot chain pulls 18 % harder. Its length and its number of links are the same.
:::

For small pulls both laws are straight lines. In space
$$ f = \frac{3kT}{Nb^2}\,\langle x\rangle. $$ {#eq:ups-soft-spring}
So a chain is a soft spring, and its stiffness is made of $kT$. The chain with 10,000 links needs 0.0078 pN for each nanometre. A longer chain is a softer spring.

Here too the wobble and the stiffness are one number. Without a pull $\langle x^2\rangle$ in one direction is $Nb^2/3$. Multiply it by the stiffness, and you get $kT$. *Who watches the end of a chain wobble knows how hard it will pull.*

::: remark rem:ups-real-chains (Real chains)
A real chain cannot run through itself. It takes more room than an ideal one, and in good water its size grows a little faster than the root of $N$. Its links also have a memory: the next bond of a chain cannot point back. This only makes the links longer (@exr:ups-no-turn-back). And near its full length a real chain is held by its bonds, and there the energy counts.
:::

::: figure fig:ups-check-chain {fig=p6-12-check-longer-chain width=1}
The pull of two chains against the distance of their ends in nanometres. Both have links of 1 nm, in water at 25 °C.
:::

::: check chk:ups-longer-chain
*(a)* Which chain in @fig:ups-check-chain has more links, and how many times as many? *(b)* A hand holds both chains with the same small force. Which one is longer? *(c)* How does the curve of chain A change in hotter water?
:::
