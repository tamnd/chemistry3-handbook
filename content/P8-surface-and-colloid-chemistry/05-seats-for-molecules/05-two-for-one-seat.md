---
title: Two for One Seat
---

Air is a mixture, and so is nearly each gas in a factory. *Two gases want the same seat. Who gets it?*

## One line more {#sec:sts-one-line-more}

Take gas A and gas B with the partial pressures $p_\mathrm{A}$ and $p_\mathrm{B}$. An empty seat takes the first one that comes and stays. This is **competitive adsorption**. We write a balance for each gas, as in @eq:sts-balance, and there is only one kind of empty seat for both.

::: derivation der:sts-two-gases (Two gases on one surface) {lean="none: two balances with one share of empty seats"}
Let $\theta_0$ be the share of the empty seats. The balance of each gas gives
$$ \theta_\mathrm{A} = K_\mathrm{A}p_\mathrm{A}\,\theta_0, \qquad \theta_\mathrm{B} = K_\mathrm{B}p_\mathrm{B}\,\theta_0. $$ {#eq:sts-two-balances}
All shares together are 1, so $\theta_0\,(1 + K_\mathrm{A}p_\mathrm{A} + K_\mathrm{B}p_\mathrm{B}) = 1$, and
$$ \theta_\mathrm{A} = \frac{K_\mathrm{A}p_\mathrm{A}}{1 + K_\mathrm{A}p_\mathrm{A} + K_\mathrm{B}p_\mathrm{B}}. $$ {#eq:sts-two-gases}
For B write the $K_\mathrm{B}p_\mathrm{B}$ above the line.
:::

Three things stand in this line. B never touches A, and yet it lowers $\theta_\mathrm{A}$, because it sits on seats. Next, what counts is the product $Kp$ and not $K$. A weak gas with a high pressure can win. And last, divide the two equations of @eq:sts-two-balances:
$$ \frac{\theta_\mathrm{B}}{\theta_\mathrm{A}} = \frac{K_\mathrm{B}}{K_\mathrm{A}}\times\frac{p_\mathrm{B}}{p_\mathrm{A}}. $$ {#eq:sts-selectivity}
The surface multiplies the ratio of the gas by a fixed number, $K_\mathrm{B}/K_\mathrm{A}$. This number is called the *selectivity*.

::: example ex:sts-mixture (80 to 20 in the gas)
*Question.* A mixture has 80 percent A and 20 percent B, and its pressure is 1 bar. $K_\mathrm{A} = 1$ and $K_\mathrm{B} = 5$ per bar. What sits on the seats?

*Work.* $K_\mathrm{A}p_\mathrm{A} = 0.8$ and $K_\mathrm{B}p_\mathrm{B} = 5\times0.2 = 1.0$. So $1 + 0.8 + 1.0 = 2.8$, and
$$ \theta_\mathrm{A} = \qty{0.8}{}/\qty{2.8}{} = \qty{0.29}{}, \qquad \theta_\mathrm{B} = \qty{1.0}{}/\qty{2.8}{} = \qty{0.36}{}, \qquad \theta_0 = \qty{0.36}{}. $$

*Check.* The three shares add up to 1. The ratio on the surface is 1.25 and in the gas it is 0.25, which is a factor of 5, as @eq:sts-selectivity says.

*What it means.* Of the molecules on the surface 44 percent are A and 56 percent are B. The rare gas has become the common one.
:::

::: figure fig:sts-two-gases {fig=p8-05-two-gases-one-board width=1 interactive=two-gases-one-board}
Left the gas, right the seats. In the reader you move the mixture and the pressure. Find the two neighbouring mixtures between which the winner changes.
:::

::: figure fig:sts-who-wins {fig=p8-05-who-wins width=1}
Gas A stays at 1 bar, and B comes in. Beside a B that is held as strongly, A loses slowly. Beside a B that is held five times as strongly, A loses most of its seats before B has 1 bar.
:::

## How to part a mixture {#sec:sts-swing}

A factory uses this in two strokes (@fig:sts-swing). In the first stroke the mixture goes at high pressure through a bed of grains. The strongly held gas stays on the seats, and the weakly held one comes out at the end. Before the bed is full, the valves turn. In the second stroke the pressure falls, the seats get empty, and the strongly held gas comes out. Two beds take turns, and so the stream never stops.

::: figure fig:sts-swing {fig=p8-05-swing-the-pressure width=1}
Two strokes of one bed. Left, high pressure fills the seats with the strongly held gas. Right, low pressure empties them again. The grains stay where they are.
:::

Here the price of a strong hold becomes visible. A solid with a large $K$ picks well. But at low pressure it does not let go. Look at @thm:sts-half-full: with $K$ = 100 per bar half of the seats are still taken at 0.01 bar. *A good seat for parting is not the best seat. It is one that fills at the high pressure and empties at the low one.*

## What a sum can say, and what it cannot {#sec:sts-mixture-limits}

We looked for an open set of data in which somebody measured two gases on one solid at the same time. We found none. For methane and ethane on MOF-5 there are single gases [@pygaps2026]. At low pressure ethane takes five times as much as methane. With @eq:sts-two-gases and the two fits a mixture of equal parts at 10 bar gives 83 percent ethane on the solid. The open program has a better theory for mixtures and gets 88 percent. The two numbers are near each other. *And both are sums. Neither is a measurement.*

@eq:sts-two-gases also has all assumptions of the last sections in it, and one more: A and B take the same seats, one each. A long molecule covers more than one, and a wide one does not get into a narrow hole.

A filter of carbon for drinking water lives from the same picture, with a solution in place of the gas. It does not hold all things. According to our source it takes out many substances that smell or taste, and it is not effective for minerals, salts and dissolved inorganic substances [@wikipediacarbonfiltering2026]. What a certain filter holds stands on its own paper from the maker. Do not build one from this page, for water or for air. A sum about equal seats cannot tell you whether water is safe to drink.

::: check chk:sts-two
1. In @ex:sts-mixture the pressure goes up to 10 bar with the same mixture. What happens to $\theta_0$, and what happens to the ratio $\theta_\mathrm{B}/\theta_\mathrm{A}$?
2. Which pressures of A and B give the same number of both on the surface when $K_\mathrm{B}/K_\mathrm{A} = 5$?
3. Why is a solid that holds water vapour strongly a poor choice for taking carbon dioxide out of moist air?
:::
