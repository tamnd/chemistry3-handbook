---
title: Half of each
---

Take two liquids that are almost twins on paper: 1,2-dibromoethane and 1,2-dibromopropane. The second one has one $\ce{CH2}$ more. In 1900 Jan von Zawidzki kept them at 85.05 °C in a closed apparatus in Leipzig and read the pressure of the vapour [@zawidzki1900]. The first one gave 172.6 mmHg, the second one 127.2 mmHg. Then he mixed them. Both are poisons, so this is work for a laboratory.

In one of the mixtures 52.6 % of the molecules were dibromopropane. Its part of the vapour had a pressure of 67.7 mmHg. That is 53 % of 127.2. The other substance, with 47.4 % of the molecules, gave 81.9 mmHg, and that is 47 % of 172.6. Half of the molecules, half of the pressure. He measured 17 mixtures of these two, and @fig:mix-ideal-lines has them all.

::: figure fig:mix-ideal-lines {fig=p3-10-ideal-lines width=1}
Two similar liquids at 85.05 °C. The dots are measured [@zawidzki1900, Table 30]. The three lines need only the pressures of the two pure liquids: each part goes straight from zero to the pressure of the pure liquid, and the total is their sum.
:::

## Fewer can leave {#sec:mix-fewer-leave}

What do the molecules do? Look at the surface of the liquid in @fig:mix-fewer-can-leave. In pure B each place at the surface has a molecule of B, and now and then one of them has enough energy to leave. When half of the places have an A, only half as many B stand ready to go. So half as many leave in each second.

The way back is not changed. A molecule of B that falls out of the vapour can land on any place, on an A or on a B. So the number that comes back depends only on how crowded B is in the vapour, that is on its pressure $p_\mathrm{B}$. Half as many go out. Then half as many must come back when all is in balance, and the pressure of B must be half.

::: figure fig:mix-fewer-can-leave {fig=p3-10-fewer-can-leave width=1}
The surface of pure B and of a mixture with half B. Fewer B stand at the surface, so fewer leave. A returning B can land anywhere, so half the pressure is enough to bring back as many.
:::

::: misconception mis:mix-lid (The strangers block the way out)
*"The dissolved particles sit at the surface like a lid, so the liquid cannot evaporate so well."*

A lid closes both ways. It would hold back the molecules that go out and also those that come in, and then the balance would stand at the same pressure as before. Only the wait would be longer. The pressure falls because there are fewer places from which a molecule can leave, while each place can still take one in. The measured pressures agree: a large molecule of a stranger lowers the pressure as much as a small one, if you count molecules (@sec:mix-twelve-solvents).
:::

::: law law:mix-raoult (Raoult's law) {evidence=lab:mix-zawidzki lean="none: a law of nature that holds in a limit; the evidence is the table of 1900"}
Over a liquid mixture in balance with its vapour, the pressure of B is the vapour pressure of pure B times the mole fraction of B in the liquid:
$$ p_\mathrm{B} = x_\mathrm{B}\,p_\mathrm{B}^*. $$ {#eq:mix-raoult}
This is **Raoult's law**. It holds for all $x_\mathrm{B}$ when the molecules are alike, and for every mixture when $x_\mathrm{B}$ is near 1.
:::

The star means "pure". The letter $x$ is always a mole fraction in the liquid, and for the vapour we write $y$. The two are not the same, as you will see now.

## The vapour is richer {#sec:mix-richer}

Both parts together make the pressure that a gauge shows. For two substances A and B with $x_\mathrm{A} + x_\mathrm{B} = 1$ it is

$$ p = x_\mathrm{A}\,p_\mathrm{A}^* + x_\mathrm{B}\,p_\mathrm{B}^* = p_\mathrm{B}^* + x_\mathrm{A}\,(p_\mathrm{A}^* - p_\mathrm{B}^*), $$ {#eq:mix-total}

a straight line from one pure liquid to the other. In the vapour the pressure of each gas is its share of the total, so the mole fraction of A there is

$$ y_\mathrm{A} = \frac{p_\mathrm{A}}{p} = x_\mathrm{A}\,\frac{p_\mathrm{A}^*}{p}. $$ {#eq:mix-vapour}

If A is the liquid that evaporates more easily, $p_\mathrm{A}^*$ is larger than $p$, and $y_\mathrm{A}$ is larger than $x_\mathrm{A}$. The vapour is richer in what evaporates easily. Nothing more is needed to part two liquids by boiling: catch the vapour, make it liquid, and let it evaporate again. @fig:mix-richer-vapour shows the steps. Volume F2 does it with glass, and T2 with a tower.

::: example ex:mix-two-bromides (What stands over the mixture?)
The liquid has the mole fraction $x_\mathrm{A} = 0.5263$ of dibromopropane, A, at 85.05 °C. The pure liquids have $p_\mathrm{A}^* = \qty{127.2}{mmHg}$ and $p_\mathrm{B}^* = \qty{172.6}{mmHg}$. What is the pressure, and what is in the vapour?

The two parts are
$$ p_\mathrm{A} = x_\mathrm{A}\,p_\mathrm{A}^* = \qty{66.9}{mmHg}, $$
$$ p_\mathrm{B} = (1 - x_\mathrm{A})\,p_\mathrm{B}^* = \qty{81.8}{mmHg}. $$

Together they make $p = p_\mathrm{A} + p_\mathrm{B} = \qty{148.7}{mmHg}$, and the vapour has
$$ y_\mathrm{A} = \frac{p_\mathrm{A}}{p} = \qty{0.450}{}. $$

*Compare.* Zawidzki read 149.6 mmHg, and his vapour had 45.3 % dibromopropane. The pressure is off by 0.6 %. The vapour has less of A than the liquid, because A is the one that evaporates less easily.
:::

::: figure fig:mix-richer-vapour {fig=p3-10-richer-vapour width=0.9}
Liquid and vapour of an ideal mixture, computed for the two liquids of @ex:mix-two-bromides. Go across from the liquid line to the vapour line, make that vapour liquid, and go across again. Each step has more of the liquid that evaporates easily.
:::

## A stranger that does not evaporate {#sec:mix-twelve-solvents}

Now let the stranger be sugar. It has no vapour pressure that you could measure, so all the vapour is water. Put $x_\mathrm{A} = 1 - x_\mathrm{B}$ into @eq:mix-raoult for the solvent A, and see how much is missing:

$$ \frac{p_\mathrm{A}^* - p_\mathrm{A}}{p_\mathrm{A}^*} = x_\mathrm{B}. $$ {#eq:mix-lowering}

The part of the pressure that is lost is the mole fraction of the stranger. The equation does not ask what the stranger is. It asks how many there are.

::: example ex:mix-sugar-water (Water with sugar in it)
You dissolve 100 g of sugar in 500 g of water at 25 °C. How much does the vapour pressure of the water fall?

The amounts are $n_\mathrm{B} = \qty{100}{g}/\qty{342.3}{g/mol} = \qty{0.2921}{mol}$ of sugar and $n_\mathrm{A} = \qty{500}{g}/\qty{18.015}{g/mol} = \qty{27.75}{mol}$ of water. The mole fraction of the sugar is
$$ x_\mathrm{B} = \frac{n_\mathrm{B}}{n_\mathrm{A} + n_\mathrm{B}} = \qty{0.0104}{}. $$

Pure water has $p_\mathrm{A}^* = \qty{3.17}{kPa}$ [@linstrom2026]. It falls by
$$ x_\mathrm{B}\,p_\mathrm{A}^* = \qty{0.033}{kPa}. $$

*Is this much?* The sugar weighs a fifth of what the water weighs, and the pressure falls by one percent. Sugar molecules are heavy, so there are few of them. This one percent is enough to move a freezing point and to push water through the wall of a cell. That is Chapter 11.
:::

François-Marie Raoult found the rule with liquids like these. In 1887 he compared twelve solvents, from water to ether, each with several substances dissolved in it. For each he gave the lost part of the pressure when 1 molecule is dissolved in 100 molecules of the solvent [@raoult1887]. Each of these values is a mean over several substances, small molecules and large ones, and in one solvent they gave nearly the same number. The values go from 0.0096 for ether to 0.0109 for chloroform, and their mean is 0.0105. Our equation says $1/101 = 0.0099$. A molecule of carbon tetrachloride is more than eight times as heavy as a molecule of water, and both stand in this list with nearly the same number, 0.0105 and 0.0102.

There were exceptions even then. Some substances gave only half of the expected fall. Raoult read this as a sign that their molecules go in pairs, so that there are only half as many. He counted particles with a column of mercury.

## What the law says about the push {#sec:mix-push}

A law of pressures becomes a law of energies in four lines. The vapour is the messenger.

::: derivation der:mix-raoult-to-mu (The chemical potential in an ideal mixture) {lean="none: a short calculation from the chemical potential of an ideal gas and the condition of equilibrium"}
We want $\mu_\mathrm{B}$ in the liquid. The liquid stands in balance with its vapour, and the vapour is thin enough to be an ideal gas.

*Step 1. Put the liquid and the vapour side by side.* There is no net change, so B has the same push in both. In the vapour we know it:
$$ \mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln\frac{p_\mathrm{B}}{p^\circ}. $$

*Step 2. Do the same for pure B at the same temperature.* Its vapour has the pressure $p_\mathrm{B}^*$:
$$ \mu_\mathrm{B}^* = \mu_\mathrm{B}^\circ + RT\ln\frac{p_\mathrm{B}^*}{p^\circ}. $$

*Step 3. Subtract.* The standard value belongs to the gas and is the same in both lines, so it drops out. A difference of logarithms is the logarithm of the ratio, and $p^\circ$ drops out as well:
$$ \mu_\mathrm{B} = \mu_\mathrm{B}^* + RT\ln\frac{p_\mathrm{B}}{p_\mathrm{B}^*}. $$ {#eq:mix-mu-from-pressure}

*Step 4. Use Raoult's law.* The ratio of the pressures is $x_\mathrm{B}$:
$$ \mu_\mathrm{B} = \mu_\mathrm{B}^* + RT\ln x_\mathrm{B}. $$ {#eq:mix-ideal-mu}

Where can this fail? Step 3 needs only a thin vapour, and at a few hundred mmHg the error is small. Step 4 needs Raoult's law, and this is the weak place. So remember @eq:mix-mu-from-pressure: it is true for every mixture, and we shall use it when the law is broken.
:::

We neglected one small thing. Pure B and the mixture stand under slightly different pressures, and pressure changes $\mu$ of a liquid a little. @ex:mix-ice-under-load will show how little.

::: definition def:mix-ideal-solution (Ideal solution) {lean="none: a definition, with nothing to prove"}
A mixture is an **ideal solution** when each of its substances has the chemical potential $\mu_\mathrm{B} = \mu_\mathrm{B}^* + RT\ln x_\mathrm{B}$ at every composition.
:::

The logarithm of a number below 1 is negative. So a substance in an ideal mixture always stands lower than in its pure liquid, and by the same amount for every substance: with $x_\mathrm{B} = 0.5$ at 25 °C it is 1.72 kJ/mol. No force pulls it down. There are more ways to place the molecules in a mixture, and a gas in a mixture had the same term in Chapter 7. @fig:mix-three-views-solution shows one such mixture in three ways.

::: figure fig:mix-three-views-solution {fig=p3-10-three-views-solution width=1}
One ideal mixture in three views: what stands on the table, what the molecules do, and how high each substance stands. Both have come down from their pure liquid by the same 1.72 kJ/mol.
:::

Why do our two bromides obey, and which other pairs will? Look at one molecule and its neighbours (@fig:mix-what-ideal-means). Take the simplest case first: an A holds a B as hard as A holds A and B holds B. Then a molecule cannot tell who stands beside it, and it needs the same energy to leave, from the pure liquid and from the mixture. The two like pairs need not be equal, and for our bromides they are not. It is enough that an unlike pair holds as hard as the mean of the two like pairs. Then only the count of places is left, and that is the law. The molecules must also have about the same size, so that one can take the place of another. Two bromides with one $\ce{CH2}$ of difference come near to that.

::: figure fig:mix-what-ideal-means {fig=p3-10-what-ideal-means width=1}
Ideal does not mean "no forces". Left: pure A. Middle: pure B. Right: the mixture. This is the simplest case: all pairs hold with the same strength, so a molecule needs the same energy to leave. In general the unlike pair holds like the mean of the two like ones.
:::

## The first test {#sec:mix-first-test}

Now to your prediction. Chloroform and acetone at 35.17 °C are not twins. Do they obey?

::: example ex:mix-chloroform-acetone (Half chloroform, half acetone)
The liquid has $x_\mathrm{A} = 0.4934$ of chloroform. The pure liquids have $p_\mathrm{A}^* = \qty{293.1}{mmHg}$ and $p_\mathrm{B}^* = \qty{344.5}{mmHg}$. Raoult's law gives the total
$$ p = x_\mathrm{A}\,p_\mathrm{A}^* + (1 - x_\mathrm{A})\,p_\mathrm{B}^* = \qty{319.1}{mmHg}. $$

Zawidzki measured 111.6 mmHg of chloroform and 143.9 mmHg of acetone [@zawidzki1900]. The measured total is $p_\mathrm{m} = \qty{111.6}{mmHg} + \qty{143.9}{mmHg} = \qty{255.5}{mmHg}$. That is a fifth less than the law says.
:::

The pressure of the mixture is even below that of both pure liquids. The middle of 293 and 344 was a good guess, and it is wrong by 64 mmHg. In this mixture each molecule holds on harder than it did at home. So Raoult's law is not a law for all mixtures, and for this one we need another.

Before we give up the law, look at the ends of the table. With 91.8 % chloroform the pressure of the chloroform was 266.3 mmHg, and the law gives 269.0. For the substance that is nearly pure, the law comes back. It does so in all three mixtures of Zawidzki that this chapter uses. The next section looks at the other substance in the same glass, the one that is rare.

::: check chk:half-of-each
1. In @fig:mix-check-raoult, read the vapour pressures of pure P and pure Q. What are the parts and the total at $x_\mathrm{P} = 0.25$?
2. What is the mole fraction of P in the vapour over this mixture? Is it larger or smaller than in the liquid, and could you have said so before you computed?
3. A friend dissolves 1 mol of sugar in 99 mol of water and 1 mol of glycerol in another 99 mol. The sugar molecule is almost four times as heavy. In which glass does the vapour pressure of the water fall more?
:::

::: figure fig:mix-check-raoult {fig=p3-10-check-raoult width=0.8}
For the questions. Pressure over mixtures of two liquids P and Q that obey Raoult's law, at one temperature.
:::
