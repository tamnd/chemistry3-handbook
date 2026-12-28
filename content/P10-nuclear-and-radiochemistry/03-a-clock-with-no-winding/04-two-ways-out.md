---
title: Two Ways Out
---

Some nuclei have a choice. A nucleus of potassium-40 can send out an electron and become calcium-40, or it can swallow one of its own electrons and become argon-40. Does it then have two half-lives?

## Two exits, one clock {#sec:clk-two-exits}

Think of a jar of water with two holes in it, a wide one and a narrow one (@fig:clk-two-exits). The level falls because of both. Somebody who looks at the level sees *one* fall. And whoever watches one of the two jets sees it grow weak in the same time, because both jets live on the same level.

::: figure fig:clk-two-exits {fig=p10-03-two-exits-one-clock width=1}
A jar with two holes. The jets differ in width, and the level that drives them is the same for both. For atoms the level is the number that is left. A drawing for the idea: water does not follow the law of decay to the letter.
:::

For an atom each exit has its own chance for each second, $\lambda_1$ and $\lambda_2$. Both can happen, so the chance to go at all is the sum:

$$ \lambda = \lambda_1 + \lambda_2, \qquad t_{1/2} = \frac{\ln 2}{\lambda_1 + \lambda_2}. $$ {#eq:clk-sum}

::: definition def:clk-branching (Branching ratio) {lean="none: a definition, with nothing to prove"}
The **branching ratio** of a way of decay is the share of all decays that take this way:
$$ b_i = \frac{\lambda_i}{\lambda}. $$ {#eq:clk-branching}
The branching ratios of all ways of a nuclide add up to 1.
:::

You know this from excited molecules, where the share of a way was a quantum yield (@def:glw-quantum-yield). The nucleus divides its fate in the same manner.

## Potassium-40 {#sec:clk-potassium}

For potassium-40 the half-life is $1.248\times 10^{9}$ years. The way to calcium takes 89.28 percent of the decays, and the capture of an electron takes 10.72 percent [@iaealivechart2026].

::: figure fig:clk-potassium-split {fig=p10-03-potassium-split width=1}
A hundred decays of potassium-40: 89 end as calcium-40 and 11 as argon-40. Values from the data service [@iaealivechart2026].
:::

::: example ex:clk-potassium-shares (Eleven atoms of argon)
In the banana of @ex:clk-banana 13.4 atoms of potassium-40 decay in each second. How many become argon?
$$ \qty{0.1072}{}\times \qty{13.4}{Bq} = \qty{1.4}{Bq}, \qquad \qty{0.8928}{}\times \qty{13.4}{Bq} = \qty{12.0}{Bq}. $$
In a hundred seconds some 144 atoms of argon are made, and 1196 of calcium.

*What if only one exit were open?* Then the half-life would be longer. With only the first exit it would be $1.248/0.8928 = 1.40$ billion years, and with only the second one $1.248/0.1072 = 11.6$ billion years. Nobody sees these two times in any sample. They are only another way to write $\lambda_1$ and $\lambda_2$.
:::

Argon is a gas, and a mineral that grows from a melt has next to none of it. What is found later in a closed crystal has been made there, atom by atom. So the narrow exit is the one that dates volcanic rock. The clock counts eleven of a hundred, and whoever forgets the other 89 gets a wrong age. Chapter 7 does this calculation.

::: check chk:clk-exits
1. A nuclide has two ways with $\lambda_1 = 0.03$ and $\lambda_2 = 0.01$ per hour. What are the branching ratios and the half-life?
2. A counter sees only the decays of the narrow way. Which half-life does it find?
3. After one half-life of potassium-40, how many of 1000 atoms are potassium, calcium and argon?
:::
