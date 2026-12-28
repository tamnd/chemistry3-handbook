---
title: Why the perfect crystal loses
---

"A fault costs energy, and nature avoids what costs energy." This sentence sounds right, and it would end the argument at once: the best crystal is the perfect one, and only bad work puts faults into it.

The first half is true. One mole of Schottky pairs in salt costs 205 kJ (@sec:vac-schottky-pair). At 1000 K the heat gives an ion something like $RT = \qty{8.3}{kJ/mol}$. That is 25 times less. And yet the perfect crystal loses. To see why, you have to count.

## Count the ways {#sec:vac-ways}

There is *one* way to have a perfect crystal. Each ion is at home, and nothing is left to choose. Now let two places stand empty. Which two?

::: figure fig:vac-ways {fig=m2-09-ways-to-leave-two-out width=1}
Two places stand empty. The number of ways grows fast with the size of the crystal.
:::

For 4 places there are 6 ways, for 9 places 36 and for 16 places 120 (@fig:vac-ways). A grain of salt has more than $10^{17}$ places for sodium. Even a *single* vacancy can lie there in more than $10^{17}$ ways. Each additional way counts for the entropy, $S = k_\mathrm{B}\ln W$ (@eq:why-boltzmann).

Entropy counts with the factor $T$ against the enthalpy, for the crystal seeks the lowest Gibbs energy, $G = H - TS$. So we have to compare two amounts. The *cost* is the enthalpy of the pairs. The *gain* is $T$ times the entropy that comes from the choice of places.

::: figure fig:vac-valley {fig=m2-09-cost-against-mixing width=1 interactive=cost-against-mixing}
Cost and gain of empty places at 1000 K. Left: two lines that nearly hide each other. Right: their difference on a larger scale. In the moving figure you look for the lowest point yourself, at any temperature.
:::

In @fig:vac-valley the two run side by side, and the eye takes them for one line. Look at the difference on the right. It falls at first. The perfect crystal, at the left end, is *not* the lowest point. From there the crystal gains by making faults, up to 4.6 in a million. After that each further fault costs more than it brings.

::: example ex:vac-minimum (Too few, enough, too many)
*Take one mole of salt at 1000 K. Compare the cost and the gain for three shares of empty places.*

A share $x$ means $x$ mole of pairs, and so the cost is $x\,\Delta H_\mathrm{S}$. The gain is $-2RT\left[x\ln x + (1-x)\ln(1-x)\right]$. The 2 is there because the sodium places and the chloride places both give a choice (the derivation below shows it).

| Share $x$ | Cost in J/mol | Gain in J/mol | Cost minus gain |
| --- | ---: | ---: | ---: |
| $10^{-6}$ | 0.205 | 0.246 | −0.042 |
| $10^{-5}$ | 2.05 | 2.08 | −0.035 |
| $10^{-3}$ | 205 | 131 | +73 |

One in a million is better than none, and there is still something to win. One in a hundred thousand is better than none too, but it is beyond the lowest point. One in a thousand would be a bad deal.
:::

These are tiny amounts. For all the faults of one mole the crystal gains less than a tenth of a joule. A tiny gain is enough. The balance asks only where the lowest point is.

## Why it can never be zero {#sec:vac-never-zero}

Perhaps the cost of 205 kJ is just not high enough? With a pair ten times as expensive, would the perfect crystal win?

No. Go closer to the left end of the curve. In @fig:vac-never-zero the share gets a hundred times smaller from picture to picture. The cost stays a straight line. But the gain gets steeper beside it.

::: figure fig:vac-never-zero {fig=m2-09-never-zero width=1}
Cost and gain, looked at closer and closer to a share of zero. The unit of the upright axis is the cost at the right end of each picture.
:::

Each further pair costs the same. But what it *gains* depends on how many are there already. For a small share $x$, one pair more brings
$$ T\,\Delta S = -2RT\ln x $$ {#eq:vac-next-pair}
for one mole of pairs. When $x$ goes to zero, $-\ln x$ grows without an end. You have met this before, with the curve of the Gibbs energy along a reaction: its ends are infinitely steep (@sec:ext-steep-ends). So whatever a pair costs, a crystal that is large enough gains with the first ones.

That is what the second person in the argument means. Above 0 K a perfect crystal is not the state of balance. If you give the ions time, they make faults by themselves.

## How many it will be {#sec:vac-how-many}

The lowest point is where the next pair costs exactly what it gains. This gives the number.

::: derivation der:vac-share (The share of empty places) {lean="none: a count of ways with Stirling's formula, and one derivative set to zero"}
*We need:* the count of ways (@eq:thr-ways), Stirling's formula (@law:thr-stirling), and the Gibbs energy as the thing that is lowest in balance.

1. A crystal has $N$ places for sodium and $N$ for chloride. A share $x$ of each kind is empty. The empty sodium places can be chosen in $W = N!/\left[(Nx)!\,(N-Nx)!\right]$ ways.
2. By Stirling's formula $\ln W = -N\left[x\ln x + (1-x)\ln(1-x)\right]$ (@eq:thr-shares).
3. The chloride places give the same number of ways again. Each choice here goes with each choice there, so the numbers are multiplied and the logarithms are added. For one mole
$$ \Delta S_\mathrm{mix} = -2R\left[x\ln x + (1-x)\ln(1-x)\right] . $$
4. A pair also has an entropy $\Delta S$ of its own, because the ions beside an empty place swing in another way. For $x$ mole of pairs the Gibbs energy changes by
$$ \Delta G = x\,\Delta H_\mathrm{S} - x\,T\Delta S - T\Delta S_\mathrm{mix} . $$
5. At the lowest point the slope is zero:
$$ \Delta H_\mathrm{S} - T\Delta S + 2RT\ln\frac{x}{1-x} = 0 . $$
6. The share is tiny, so $1-x$ is 1. Solve for $x$ and call it $x_\mathrm{v}$:
$$ x_\mathrm{v} = \mathrm{e}^{\Delta S/2R}\;\mathrm{e}^{-\Delta H_\mathrm{S}/2RT} . $$ {#eq:vac-share}
*Look back.* The exponent has the form of a Boltzmann factor, but with *half* the cost of a pair. This half comes from the 2 in step 3: a pair pays once, and it brings two choices.
:::

If you forget the 2, you are wrong by a factor of 220,000 at 1000 K. It is the most common slip with this formula.

There is a second way to read it, and it is the more useful one. The law is about the *product* of the two shares. We write a sign in square brackets for the share of this defect among the places of its kind. Then
$$ [\mathrm{V_{Na}^{\prime}}]\,[\mathrm{V_{Cl}^{\bullet}}] = K_\mathrm{S}(T) = \mathrm{e}^{\Delta S/R}\;\mathrm{e}^{-\Delta H_\mathrm{S}/RT} . $$ {#eq:vac-product}

This is the equilibrium constant of @eq:vac-schottky. It looks like a solubility product, and it works like one. In a pure crystal the two shares are equal, and each is $\sqrt{K_\mathrm{S}}$. But if something else makes sodium places empty, the chloride places have to follow and close. Section 9.4 lives on this.

## Numbers for salt {#sec:vac-numbers}

For the pair in salt the enthalpy is 2.12 eV and the entropy $6.2\,k_\mathrm{B}$ [@dreyfus1962]. The uncertainty of the entropy is large, 1.8 $k_\mathrm{B}$.

::: example ex:vac-table (From 1000 K to a warm room)
*How many places for sodium are empty in pure salt at 1000 K and at 298 K?*

*1000 K.* For one pair $k_\mathrm{B}T = 8.617 \times 10^{-5} \times 1000 = \qty{0.08617}{eV}$. The exponent is $-2.12/(2 \times 0.08617) = -12.30$, and $\mathrm{e}^{-12.30} = 4.6 \times 10^{-6}$. The neighbours give the factor $\mathrm{e}^{6.2/2} = \mathrm{e}^{3.1} = 22$. Together
$$ x_\mathrm{v} = 22 \times 4.6 \times 10^{-6} = 1.0 \times 10^{-4} . $$

*298 K.* Now the exponent is $-2.12/(2 \times 0.02568) = -41.3$. The share is $1.2 \times 10^{-18}$ from the cost only, and $2.6 \times 10^{-17}$ with the factor 22.

| Temperature | From the cost only | With the entropy of the neighbours |
| --- | ---: | ---: |
| 298 K | $1.2 \times 10^{-18}$ | $2.6 \times 10^{-17}$ |
| 500 K | $2.1 \times 10^{-11}$ | $4.6 \times 10^{-10}$ |
| 800 K | $2.1 \times 10^{-7}$ | $4.7 \times 10^{-6}$ |
| 1000 K | $4.6 \times 10^{-6}$ | $1.0 \times 10^{-4}$ |
| 1074 K, salt melts | $1.1 \times 10^{-5}$ | $2.4 \times 10^{-4}$ |

*Look back.* The table can be trusted for the powers of ten, not for the second digit. The uncertainty of the entropy by itself is a factor of 2.5 up or down.
:::

::: figure fig:vac-table {fig=m2-09-share-against-temperature width=1}
The same numbers on log paper. The axis of the temperature is divided like $1/T$, and this makes the lines straight.
:::

From a warm room to the melting point the share grows by 13 powers of ten. And even just below the melting point, 9998 of 10,000 places are taken. A crystal does not melt because it is full of vacancies.

Two questions are left. The first: at 298 K the crystal *should* have 3 empty places in $10^{17}$. Does a real crystal of salt have so few? No, not by far, and the next section says why.

The second is a riddle. To take an ion out of the inside of salt, you have to pull it away from all its neighbours. If the neighbours sat still, a pair would cost as much as the lattice enthalpy (@def:cyc-lattice-enthalpy), 787 kJ/mol. The measured cost is 205. Why only a quarter? Because the neighbours do *not* sit still. Around an empty sodium place the chloride ions lose the partner that held them, and they move outwards. The sodium ions behind them move in a little. The electrons of all ions shift as well. All this pays back three quarters of the price. A vacancy is more than an empty line in a list. It is a place with a changed neighbourhood.

::: figure fig:vac-check-lines {fig=m2-09-check-hotter-or-colder width=0.75}
Two invented salts with Schottky pairs.
:::

::: check chk:vac-hotter-or-colder
1. Which of the two salts in @fig:vac-check-lines has the more expensive pair?
2. Which of them has more empty places at 900 K, and which one at 600 K?
3. Read the shares of A at 1000 K and at 500 K, and compute the enthalpy of its pair in eV.
4. Salt is cooled from 1000 K to 298 K within a second. Which share of empty places do you expect in it afterwards: that of 1000 K, that of 298 K, or something else?
:::
