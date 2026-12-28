---
title: Molecules that fall apart
---

Iodine vapour is violet. Make it hot enough and the molecules break: $\ce{I2 <=> 2 I}$. The bond costs 149 kJ/mol. At 1000 K this is 18 times $RT$, and the factor of Boltzmann is $1.7\times10^{-8}$. Should such a molecule ever break?

## The price and the number {#sec:keq-price-number}

Count the chairs on both sides, as in @eq:keq-chairs.

::: example ex:keq-iodine-atoms (Iodine at 1000 K)
*One atom.* $\Lambda = \qty{4.90}{pm}$, and the room at 1 bar is $kT/p^\circ = \qty{1.381e-25}{m^3}$. That gives $1.173\times10^9$ states of flight. The lowest level of an iodine atom has four states of the electrons. Together $4.69\times10^9$.

*One molecule.* It is twice as heavy, so $\Lambda = \qty{3.47}{pm}$, and there are $3.32\times10^9$ states of flight. Turning gives 9313 and shaking 3.78. With the corrections for a bond that is no spring their product is 36,080. Together $1.197\times10^{14}$.

*The constant.* Two atoms on one side, one molecule on the other:
$$ K = \frac{(\qty{4.69}{}\times10^9)^2}{\qty{1.197}{}\times10^{14}}\times\qty{1.68}{}\times10^{-8} = \qty{1.84}{}\times10^5\times\qty{1.68}{}\times10^{-8} = \qty{3.1}{}\times10^{-3}. $$

*Look back.* A molecule has more states than an atom, by far. But there are *two* atoms, and each can be anywhere in the vessel. So the pair has $1.8\times10^5$ times as many states as the molecule. That is the number against the price.
:::

::: figure fig:keq-price {fig=p6-07-price-and-number width=1}
Iodine at 1000 K. Down goes the price of the bond, a factor of 60 million against the atoms. Up go the open states, a factor of 184,000 for them. What is left is the constant.
:::

What share of the molecules is that? Let a share $x$ be split, at the whole pressure $p$. Of one mole $1-x$ is left and $2x$ atoms are there, so the pressures are $\frac{1-x}{1+x}\,p$ and $\frac{2x}{1+x}\,p$. This gives
$$ K = \frac{4x^2}{1-x^2}\,\frac{p}{p^\circ}, \qquad x = \sqrt{\frac{K}{K + 4p/p^\circ}}. $$ {#eq:keq-share-split}
At 1000 K and 1 bar $x$ is 0.028. Three molecules in a hundred are split. At 1600 K it is two of three.

::: figure fig:keq-iodine-share {fig=p6-07-iodine-falls-apart width=1}
The share of split iodine molecules from 600 to 1600 K, at three pressures. Computed.
:::

## Is it true? {#sec:keq-quartz}

In 1910 G. Starck and Max Bodenstein measured the density of hot iodine vapour in a vessel of quartz. When molecules split, there are more particles, and the pressure goes up. A book of tables printed their constants two years later [@tablesannuelles1912]. We turned its atmospheres into bars.

| °C | 800 | 900 | 1000 | 1100 | 1200 |
| --------------- | -----: | -----: | -----: | -----: | -----: |
| measured in 1910 | 0.0116 | 0.0480 | 0.167 | 0.499 | 1.25 |
| our sums | 0.0110 | 0.0479 | 0.166 | 0.484 | 1.22 |
| ours : measured | 0.95 | 1.00 | 0.99 | 0.97 | 0.98 |

Table: The constant of $\ce{I2 <=> 2 I}$ with a standard pressure of 1 bar.

The constant grows a hundredfold in this table, and the two lines stay within 5 % of each other. Is it a test? This time yes, and a clean one. Mass, turning and shaking come from light. So does the floor: the lines of iodine crowd together towards a limit, and the limit is the energy at which the molecule breaks [@huberherzberg2026]. The measured line comes from a pressure in quartz. The two know nothing of each other.

## Why hot things fall apart {#sec:keq-hot-apart}

::: figure fig:keq-why-apart {fig=p6-07-why-hot-things-fall-apart width=1}
Two logarithms for iodine against the temperature. The price $D_0/(RT)$ falls. The logarithm of the number of states hardly moves. Where they cross, $K$ is 1.
:::

@fig:keq-why-apart has the whole story in two lines. The number of states changes little: from $1.3\times10^5$ at 600 K to $2.4\times10^5$ at 1600 K. The price in units of $RT$ falls as $1/T$. At 1450 K the two are equal, and there $K = 1$. *A molecule does not break because heat tears at it. It breaks because each degree makes the price smaller, and the many states of two free atoms were waiting all the time.*

We did the same for $\ce{Cl2}$, $\ce{H2}$, $\ce{O2}$ and $\ce{N2}$. When half of the molecules are split at 1 bar, the ratio of the states lies between $10^5$ and $10^7$, and $D_0/(RT)$ lies between 12 and 16. So a bond of 149 kJ/mol gives way near 1480 K, and one of 942 kJ/mol near 7200 K. The rule is rough, but it needs only one number.

::: figure fig:keq-heat-iodine {fig=p6-07-heat-the-iodine width=1 interactive=heat-the-iodine}
Iodine vapour at 1000, 1200 and 1400 K and 0.1 bar. Fifty molecules at the start. Blue: whole. Brown: split. In the moving figure you choose the temperature and the pressure.
:::

And the pressure? @eq:keq-share-split has it under the root. A low pressure gives each particle more room. Two free atoms gain twice from it, and the molecule gains once. So thin gas falls apart sooner.

::: check chk:keq-low-pressure
Iodine vapour at 1000 K stands in a cylinder at 1 bar (@fig:keq-check-low). The piston is pulled out slowly until the pressure is 0.01 bar, and the temperature stays. *(a)* Does the number of atoms go up, go down or stay? *(b)* What does $K$ do? *(c)* What does the share of split molecules do?
:::

::: figure fig:keq-check-low {fig=p6-07-check-low-pressure width=1}
The same iodine at 1 bar and after the piston has moved. Only the first picture has its atoms. What belongs into the second?
:::
