---
title: The wobble of the energy
---

A sample stands in a store and shares energy with it. Now a packet comes in, now one goes out. The temperature is fixed, and the energy is not. How far does it go up and down?

## A second look at the shares {#sec:ups-second-look}

The states of the whole sample have the energies $E_j$ and the shares $p_j$ (@def:prt-ensemble). From the shares you can take a mean, and Chapter 3 did. You can take a spread from the same shares.

::: example ex:ups-two-states (The spread of one molecule)
A molecule has two states, 0 and 1 $kT$. The shares are 0.731 and 0.269. The mean energy is 0.269 $kT$. The variance is that of one coin with the chance 0.269:
$$ \sigma^2 = \qty{0.269}{}\times\qty{0.731}{}\ (kT)^2 = \qty{0.197}{}\,(kT)^2, \qquad \sigma = \qty{0.443}{}\,kT. $$
Now look up the heat capacity of this molecule in Chapter 3 (@eq:prt-hump). With $x = 1$ it is
$$ \frac{C_V}{k} = \frac{\mathrm{e}}{(\mathrm{e}+1)^2} = \qty{0.197}{}. $$

*Look back.* It is the same number. One is a spread at one temperature. The other says how much energy goes in when the temperature rises. Why should they know of each other?
:::

Try other gaps.

| Gap in $kT$ | Upper share $p$ | Variance $x^2p(1-p)$ | $C_V/k$ |
| ----: | ----: | ----: | ----: |
| 0.5 | 0.378 | 0.059 | 0.059 |
| 1 | 0.269 | 0.197 | 0.197 |
| 2 | 0.119 | 0.420 | 0.420 |
| 3 | 0.047 | 0.407 | 0.407 |
| 5 | 0.007 | 0.166 | 0.166 |

Table: The wobble of a molecule with two states, in $(kT)^2$, and its heat capacity.

So it is no accident of the number 1. Here is the reason. When the sample gets warmer, each share changes. States above the mean energy win, and states below it lose. If all states lie near the mean, nobody wins much. If they are spread far out, a little warmth moves a lot of energy.

::: derivation der:ups-energy (The wobble is the heat capacity) {lean="none: calculus, the derivative of a share with respect to the temperature"}
1. A share is $p_j = \mathrm{e}^{-E_j/(kT)}/Q$. Take the logarithm and its derivative. The first part gives $E_j/(kT^2)$. The second is the derivative of $\ln Q$, and this is $\langle E\rangle/(kT^2)$ (@eq:prt-energy):
$$ \frac{1}{p_j}\,\frac{\mathrm{d}p_j}{\mathrm{d}T} = \frac{E_j - \langle E\rangle}{kT^2}. $$ {#eq:ups-share-grows}
2. The heat capacity is the change of the mean energy when the levels stay:
$$ C_V = \sum_j E_j\,\frac{\mathrm{d}p_j}{\mathrm{d}T} = \frac{1}{kT^2}\sum_j p_j\,E_j\,(E_j - \langle E\rangle). $$
3. The sum is $\langle E^2\rangle - \langle E\rangle^2$. This is the variance of the energy.
:::

::: law law:ups-energy (The wobble of the energy) {lean="none: the derivation before it"}
A sample with fixed volume stands in a store of the temperature $T$. Its energy has the standard deviation $\sigma_E$, with
$$ \sigma_E^2 = kT^2\,C_V. $$ {#eq:ups-energy}
$C_V$ is the heat capacity of the whole sample, in J/K.
:::

Read it from the right to the left and it is a law about noise. Read it from the left to the right and it is a way to measure. Sit still, change nothing, and watch how the energy wobbles. You learn how much heat the sample *would* take if you warmed it.

::: figure fig:ups-number {fig=p6-12-the-wobble-is-a-number width=1}
The energy of 100 molecules with two states, 1 $kT$ apart, that take packets from a store and give them back. A program played it with random numbers. The line in the middle is the mean, and the band is one spread to each side.
:::

In @fig:ups-number the mean is 27 packets, and the spread of 4.4 packets says $C_V = 19.7\,k$. This is how a computer finds a heat capacity. It plays one temperature and looks at the wobble. It never has to warm its molecules.

## Why you never saw it {#sec:ups-never-saw}

Energy adds up, and so does $C_V$. The spread grows only with the root. So the *part* by which the energy wobbles shrinks as the sample grows.

::: example ex:ups-energy-of-a-gas (Ten atoms, a hundred, a mole)
$N$ single atoms have $\langle E\rangle = \tfrac32NkT$ and $C_V = \tfrac32Nk$. So
$$ \frac{\sigma_E}{\langle E\rangle} = \frac{\sqrt{\tfrac32N}\,kT}{\tfrac32N\,kT} = \sqrt{\frac{2}{3N}}. $$
This is 26 % for 10 atoms, 8.2 % for 100 and 2.6 % for 1000. A mole of argon at 25 °C has 3718 J, and its energy wobbles by $3.9\times10^{-9}$ J. That is one part in $10^{12}$.

*Look back.* No thermometer will ever see the wobble of a mole. This is why P3 could speak of *the* energy of a sample. A gas in a store and a gas in a perfect flask have the same $U$ for all purposes of a chemist.
:::

::: figure fig:ups-ten-hundred {fig=p6-12-energy-of-10-100-1000 width=1}
The chance of each energy for 10, 100 and 1000 atoms of a gas, as a part of the mean energy. All three curves have the same area.
:::

Take two gases with the same number of molecules at the same temperature. Which one wobbles more? The one with more places for energy. An argon atom only flies. A molecule of iodine flies, turns and shakes, and its heat at constant volume is 28.57 J/(K mol) (@sec:stp-six), or 3.44 $k$ for each molecule. For 100 molecules the spreads are $\sqrt{150} = 12\,kT$ and $\sqrt{344} = 19\,kT$.

::: figure fig:ups-two-gases {fig=p6-12-two-gases-two-heats width=1}
The chance of each distance from the mean energy, for 100 atoms of argon and for 100 molecules of iodine at 25 °C. More heat capacity makes a wider curve. Computed from the two heat capacities.
:::

## A cube of water {#sec:ups-cube}

Now the question from the start of the chapter. The small cube has no wall, so its volume and its molecules change a little too. We forget this and let only heat pass. The cube takes the heat of the table, 4.18 J for one gram and one degree [@wagman1968].

What does "the temperature of the cube" mean when its energy wobbles? A thermometer that is smaller than the cube would read its energy at this moment. If the cube holds $\sigma_E$ more than its mean, it reads $\sigma_E/C$ more degrees:
$$ \sigma_T = \frac{\sigma_E}{C} = T\sqrt{\frac{k}{C}}. $$ {#eq:ups-sigma-t}

::: example ex:ups-cube-of-water (Ten nanometres)
The cube has the volume $10^{-24}$ m³ and the mass $\qty{9.97e-22}{kg}$. This is 33,300 molecules. Its heat capacity is
$$ C = \qty{9.97e-22}{kg}\times\qty{4180}{J/(kg.K)} = \qty{4.17e-18}{J/K}. $$
So
$$ \sigma_T = \qty{298}{K}\times\sqrt{\frac{\qty{1.381e-23}{J/K}}{\qty{4.17e-18}{J/K}}} = \qty{0.54}{K}. $$

*Look back.* Half a degree. So a large molecule in water lives in a neighbourhood that is now half a degree warmer and now half a degree colder, all the time, in a glass that stands still.
:::

::: figure fig:ups-cube {fig=p6-12-cube-of-water width=1}
A cube of 10 nm in a glass of water. Heat passes through its sides, and its temperature goes up and down by half a degree. The curve on the right shows how often it is how warm.
:::

An edge that is ten times as long means a thousand times as much water, and a wobble that is $\sqrt{1000} = 32$ times as small. At one micrometre it is half a thousandth of a degree.

::: figure fig:ups-size {fig=p6-12-size-against-wobble width=1}
How much the temperature of a cube of water wobbles, against its edge. Both scales go in powers of ten. Below 2 nm the line is broken: a few hundred molecules at the most, and "temperature" loses its meaning.
:::

::: pitfall pit:ups-which-c (Of the whole sample)
In @eq:ups-energy stands the heat capacity of the *sample*, in J/K. Do not put in the number for one gram or for one mole. If the table gives $C$ for a mole, multiply it by the amount in moles first.
:::

::: figure fig:ups-check-wobble {fig=p6-12-check-which-wobbles-more width=1}
The energies of two samples in the same store, against the time. The two means are the same. The curves are invented.
:::

::: check chk:ups-which-wobbles
*(a)* Which sample in @fig:ups-check-wobble has the larger heat capacity, and about how many times as large? *(b)* Both get 1000 $kT$ of heat. Which one is warmer in the end? *(c)* Ice at 0 °C melts, and it takes heat without getting warmer. What does @eq:ups-energy say about the energy of a glass of ice and water in a store of exactly 0 °C?
:::
