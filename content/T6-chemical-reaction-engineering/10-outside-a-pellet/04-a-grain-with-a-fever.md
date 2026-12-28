---
title: A grain with a fever
---

A thermometer in the gas shows 510 K. Is the grain that lies beside it at 510 K, too?

## Heat uses the same door {#sec:coa-same-door}

When A reacts at the grain, heat is made there and not in the gas. It has to leave, and it must go through the same still layer through which A came in. A flux of heat needs a difference of temperature. So a grain that makes heat is hotter than its gas, always. The question is how much.

::: figure fig:coa-grain-with-a-fever {fig=t6-10-grain-with-a-fever width=1}
From the gas into the grain. The concentration falls in the film, and the temperature rises in it. The two lines are mirror images.
:::

::: derivation der:coa-fever (How hot is the grain?) {lean="none: two balances of model fluxes"}
1. *Heat made.* Each square metre changes $k_\mathrm{m}(c - c_\mathrm{s})$ mol of A in a second, and each mole gives $-\Delta_\mathrm{r}H$.
2. *Heat that leaves.* With the heat transfer coefficient $h$ of the film (@def:cnv-heat-transfer-coefficient) it is $h\,(T_\mathrm{s} - T)$. In the steady state
$$ h\,(T_\mathrm{s} - T) = k_\mathrm{m}\,(c - c_\mathrm{s})\,(-\Delta_\mathrm{r}H) . $$ {#eq:coa-fever-balance}
3. *Heat and molecules cross alike.* One parcel of gas carries both (@sec:cnv-one-parcel). By @eq:cnv-analogy
$$ \frac{h}{k_\mathrm{m}} = \rho c_p\left(\frac{\mathrm{Sc}}{\mathrm{Pr}}\right)^{2/3} . $$
4. *Put it in.* On the right we find $(-\Delta_\mathrm{r}H)\,c/(\rho c_p)$. This is the rise that the gas would have if all of its A reacted and no heat got lost, the adiabatic rise $\Delta T_\mathrm{ad}$ (@def:wrm-adiabatic-rise). So
$$ T_\mathrm{s} - T = \left(\frac{\mathrm{Pr}}{\mathrm{Sc}}\right)^{2/3}\frac{c - c_\mathrm{s}}{c}\;\Delta T_\mathrm{ad} . $$ {#eq:coa-fever}
:::

In most gases the first factor is close to 1. For water vapour in air it is 1.1. The second factor is an old friend: the drop over the film, which is the film's part of the resistance (@eq:coa-share). So in a gas you can say it in words. *The grain is hotter by the film's part of the adiabatic rise.*

::: example ex:coa-hotter-than-the-gas (One percent)
*The question.* Air with 1.0 percent of carbon monoxide flows over a hot catalyst. Each mole that burns gives 283 kJ. One mole of air takes 30 J to get 1 K warmer. How much hotter than the gas is the grain, when the film has 10 percent of the resistance, and when it has all of it? Take the first factor of @eq:coa-fever as 1.

*The adiabatic rise.* For each mole of gas there is 0.010 mol of carbon monoxide:
$$ \Delta T_\mathrm{ad} = \frac{0.010\times\qty{283000}{J/mol}}{\qty{30}{J/(mol K)}} = \qty{94}{K} . $$

*The grain.* With 10 percent it is 9 K hotter. With all of it, it is 94 K hotter than the gas around it.

*Look back.* Nobody sees this. The thermometer sits in the gas. The grain is as hot as the gas will be only at the end of the bed, when everything has burned. So the first grains of a hot bed are as hot as the last ones.
:::

In water the picture is another one. There $\mathrm{Sc}$ is about 1000 and $\mathrm{Pr}$ is 7 (@eq:cnv-prandtl). The first factor of @eq:coa-fever is then $(7/1000)^{2/3}$ = 0.037. Heat escapes easily where molecules hardly get through. A bead in water has no fever.

And there is a case on the other side. A light gas such as hydrogen spreads faster than heat does. Then the first factor is larger than 1, and a grain can get *hotter* than the adiabatic rise allows for the gas as a whole. This breaks no law. The hydrogen finds the grain faster than the heat finds the way out. So the grain warms until the heat keeps up.

## Lit in a cool gas {#sec:coa-lit}

Now think one step further. A hot grain reacts faster. A faster reaction makes more heat. That makes the grain hotter still. Where does this end?

At the film. A grain cannot use more than the film brings. So the heat that is made climbs steeply with the temperature of the grain and then bends over to a level. The heat that leaves grows in a straight line with $T_\mathrm{s} - T$. You know these two curves from the stirred tank with heat, in Chapter 5. Here they belong to a single grain (@fig:coa-lit-in-a-cool-gas).

::: figure fig:coa-lit-in-a-cool-gas {fig=t6-10-lit-in-a-cool-gas width=1}
Heat made and heat removed for one model grain, against its own temperature. The gas has 510 K. The curves meet three times, and the grain can stay at the two outer points.
:::

Our model grain has $\Delta T_\mathrm{ad}$ = 200 K and a barrier of 100 kJ/mol, and at 600 K film and surface hold back equally much.

<!-- chb:allow H003 one series: where the two curves of the figure meet, for four temperatures of the gas -->
| gas | a sleeping grain | the point between | a lit grain |
| :-- | --: | --: | --: |
| 480 K | 481 K | | |
| 490 K | 492 K | 617 K | 666 K |
| 510 K | 518 K | 585 K | 699 K |
| 530 K | | | 724 K |

Read it as a story. Warm the gas slowly from 480 K. The grain sleeps and is a few degrees warmer than the gas. At 522 K the lower meeting point is gone. Within a short time the grain climbs by nearly 200 K. Now cool the gas again. At 510 K the grain could sleep, but it does not. It stays lit, down to about 485 K.

So one grain in one gas at one temperature can be in two states. Which one it is in depends on what happened before. This has a consequence for a bed. The thermometers in the gas may show nothing special, and somewhere there is a hot spot in the bed, a grain or a group of grains 200 K above the rest. Grains age there first. How large a safe distance must be is a question for Chapter 6, and we give no number for any real substance.

::: check chk:a-grain-with-a-fever
1. The film has 40 percent of the resistance and the adiabatic rise is 60 K. How much hotter than the gas is the grain?
2. A reaction *takes* heat. What is the sign of $T_\mathrm{s} - T$, and does this reaction have two states as well?
3. Someone measures a rate at rising and then at falling temperature of the gas. The two lines do not lie on each other. Name a reason from this section.
:::
