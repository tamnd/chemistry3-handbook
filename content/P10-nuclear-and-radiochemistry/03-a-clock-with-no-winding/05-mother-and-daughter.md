---
title: Mother and Daughter
---

Radon decays, and what it leaves behind is polonium-218, which decays too. A sample that began with one nuclide soon holds two, and then three. Some of its atoms are being made while others are lost. When is there most of the second one?

## Two dice games in one {#sec:clk-two-games}

People call the first nuclide the *mother* and the one that it becomes the *daughter*. Play it with dice first. Sixty mothers lie on the table. A mother that throws a 1 becomes a daughter. A daughter that throws a 1, a 2 or a 3 is out, and becomes a stable atom.

::: example ex:clk-two-steps (Sixty mothers)
In each round a sixth of the mothers changes, and half of the daughters leaves. A new daughter waits for the next round. In the mean:

- *Round 1:* 10 mothers change. There are 50 mothers and 10 daughters.
- *Round 2:* a sixth of 50 is 8.33, and half of the 10 daughters go. There are 41.67 mothers and $10 - 5 + 8.33 = 13.33$ daughters.
- *Round 3:* 6.94 come and 6.67 go. There are 13.61 daughters.
- *Round 4:* 5.79 come and 6.81 go. There are 12.59.

The third round has the most daughters. Before it more come than go, after it more go than come. *At the top the two streams are equal, or as near to it as whole rounds allow.*
:::

::: figure fig:clk-two-steps-numbers {fig=p10-03-two-steps-in-numbers width=1}
The game for ten rounds, in the mean of many games. The bars are the daughters, with their top in round 3. Mothers, daughters and stable atoms are 60 in each line.
:::

## Two equations {#sec:clk-two-equations}

Now without rounds. The mothers follow the law that you know. The daughters have a gain and a loss, each with its own constant:

$$ \frac{\mathrm{d}N_1}{\mathrm{d}t} = -\lambda_1 N_1, \qquad \frac{\mathrm{d}N_2}{\mathrm{d}t} = \lambda_1 N_1 - \lambda_2 N_2. $$ {#eq:clk-two-rules}

Read the second one as a bathtub (@fig:clk-bath). The upper tub flows into the lower one, and the lower one has a drain of its own.

::: figure fig:clk-bath {fig=p10-03-bath-with-two-drains width=1}
Two tubs, one above the other. The upper one is never filled again. The lower one gets what the upper one loses, and loses it through its own drain. Its level is highest at the moment when both streams are equal.
:::

F1 has solved such a pair with one trick (@der:req-chain). Here is another way, which follows the atoms.

::: derivation der:clk-daughter (The daughter at any time) {lean="none: a sum over births, with the integral of F1"}
Begin with $N_1(0)$ mothers and no daughter.

1. *Births.* In a short time $\mathrm{d}s$ around the moment $s$ the number of daughters born is $\lambda_1 N_1(0)\,\mathrm{e}^{-\lambda_1 s}\,\mathrm{d}s$.
2. *Survival.* A daughter born at $s$ is still there at the later time $t$ with the chance $\mathrm{e}^{-\lambda_2(t-s)}$. Her clock begins at her own birth, and it makes no difference how long the mother had waited.
3. *All births together.* Add over all moments from 0 to $t$:
$$ N_2 = \lambda_1 N_1(0)\,\mathrm{e}^{-\lambda_2 t}\int_0^t \mathrm{e}^{(\lambda_2-\lambda_1)s}\,\mathrm{d}s. $$ {#eq:clk-births}
4. *The integral* is $\left(\mathrm{e}^{(\lambda_2-\lambda_1)t} - 1\right)/(\lambda_2-\lambda_1)$, by @eq:are-exp. Multiply it out, and @eq:clk-daughter stands there.

*What went in:* the two chances are constant, each mother becomes one daughter, and nothing is added or taken away from outside.
:::

$$ N_2 = N_1(0)\,\frac{\lambda_1}{\lambda_2-\lambda_1}\left(\mathrm{e}^{-\lambda_1 t} - \mathrm{e}^{-\lambda_2 t}\right). $$ {#eq:clk-daughter}

Test it at the two ends. At $t = 0$ both exponentials are 1, and there is no daughter. After a very long time both are 0, and there is no daughter again. In between there is a hill. If the two constants are equal, the formula gives zero over zero, and F1 has the way out (@sec:req-equal).

## The top of the hill {#sec:clk-top}

At the top $N_2$ neither grows nor falls. By the second rule of @eq:clk-two-rules this means $\lambda_1 N_1 = \lambda_2 N_2$. In words: *at the top the daughter is exactly as active as the mother.* The time follows from the two constants (Problem @exr:clk-equal-at-the-top):

$$ t_\mathrm{max} = \frac{\ln(\lambda_2/\lambda_1)}{\lambda_2-\lambda_1}. $$ {#eq:clk-top}

::: example ex:clk-six-and-three (Six hours and three hours)
A thousand mothers have a half-life of 6 hours, and the daughter has one of 3 hours. When is there most of the daughter, and how much?

*Constants:* $\lambda_1 = 0.1155$ and $\lambda_2 = 0.2310$ per hour, one twice the other.

*Time:* $t_\mathrm{max} = 0.6931/0.1155 = 6.0$ h.

*Amount:* the fraction in front is 1. After 6 h one exponential is 1/2, after one half-life, and the other 1/4, after two. So $N_2 = 1000\times(1/2 - 1/4) = 250$.

*Check.* There are 500 mothers, 250 daughters and so 250 stable atoms, together 1000. The mothers have $500\times 0.1155 = 58$ decays per hour and the daughters $250\times 0.2310 = 58$. They are equal, as they must be at the top.
:::

::: figure fig:clk-daughter-curve {fig=p10-03-daughter-rises-and-falls width=1 interactive=daughter-rises-and-falls}
Mother, daughter and stable atoms for the half-lives 6 h and 3 h. The three together stay level at 1000. On the website you can change both half-lives and watch the top move. A model with chosen numbers.
:::

## Who sets the pace at the end? {#sec:clk-pace}

Wait long enough, and one of the two exponentials in @eq:clk-daughter has died away. The slower one stays, and it sets the pace.

- *The mother is the slower one.* Then the daughter falls with the half-life of the mother, although her own is shorter. She lives from hand to mouth: what is made goes at once. The ratio of the two activities settles at $\lambda_2/(\lambda_2-\lambda_1)$. For 24 h and 3 h this is 1.14.
- *The daughter is the slower one.* Then the mother is soon gone, and the daughter falls by her own clock. The sample has become a sample of the daughter.

So a half-life that is read from the end of a curve belongs to the *slowest* nuclide of the series, and it does not say which one that is. F1 found the same trap for reactions (@sec:req-swap). A second look is needed, at the start of the curve or at the kind of rays.

::: figure fig:clk-check-top {fig=p10-03-check-top-of-the-daughter width=1}
A mother and a daughter, for @chk:clk-top. The curve of the daughter has its top at P. The numbers are invented.
:::

::: check chk:clk-top
1. Which of these are true at P in @fig:clk-check-top? *(a)* There are as many mothers as daughters. *(b)* Both have the same activity. *(c)* No more daughters are made.
2. Left of P, which activity is larger, that of the mother or that of the daughter?
3. Here the mother has the half-life 8 h and the daughter 2 h. With which half-life do both curves fall in the end?
4. A counter clicks for the decays of both. Does its rate fall from the beginning, or does it rise first? Think of the first few minutes.
:::
