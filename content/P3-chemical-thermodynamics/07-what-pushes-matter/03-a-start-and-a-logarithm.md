---
title: A start and a logarithm
---

The law of the last section needs two numbers to compare. Where do they come from? For a pure substance $\mu$ is the Gibbs energy of one mole, and Chapter 6 says how that moves with the pressure. So we begin there. A pure gas leads to a gas in a mixture, and the gas leads to everything that can evaporate, even a little.

## Squeeze it {#sec:pot-pressure}

Take one mole of a pure substance and hold the temperature fixed. From $\mathrm{d}G = -S\,\mathrm{d}T + V\,\mathrm{d}p$ with $\mathrm{d}T = 0$ only the second term is left, and for one mole it reads
$$ \mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p. $$ {#eq:pot-dmu-dp}
The volume is a slope: it says how fast $\mu$ rises when you squeeze. One mole of liquid water has 18.07 cm³ at 25 °C, so one more bar adds $\qty{18.07e-6}{m^3/mol} \times \qty{100000}{Pa} = \qty{1.8}{J/mol}$. That is next to nothing. A gas at 1 bar has a volume 1370 times as large, and its $\mu$ reacts 1370 times as strongly. This is why the pressure hardly matters for a liquid or a solid, and why it is the main thing for a gas.

For the gas the slope changes while you squeeze, because the volume shrinks. @fig:pot-why-a-logarithm has this curve, and the next lines find the area under it.

::: derivation der:pot-gas-potential (The chemical potential of an ideal gas) {lean="none: an area under one over p, from the ideal gas law"}
One mole of an ideal gas has the volume $V_\mathrm{m} = RT/p$. Put this into @eq:pot-dmu-dp:
$$ \mathrm{d}\mu = \frac{RT}{p}\,\mathrm{d}p. $$
Add up all the small steps from a starting pressure $p^\circ$ to the pressure $p$. The temperature is constant, so $RT$ goes in front. The area under $1/p$ is a logarithm (F1):
$$ \mu(p) - \mu(p^\circ) = RT\int_{p^\circ}^{p}\frac{\mathrm{d}p'}{p'} = RT\,(\ln p - \ln p^\circ) = RT\ln\frac{p}{p^\circ}. $$
In the integral the pressure has a dash, so that it does not get mixed up with the end of the way. The logarithm at the end has a pure number in it, because one pressure is divided by another. Write $\mu^\circ$ for $\mu(p^\circ)$:
$$ \mu = \mu^\circ + RT\ln\frac{p}{p^\circ}. $$ {#eq:pot-gas}
:::

::: figure fig:pot-why-a-logarithm {fig=p3-07-why-a-logarithm width=1}
The volume of one mole of an ideal gas at 25 °C against the pressure. The area under the curve is the rise of $\mu$. From 1 to 2 bar and from 2 to 4 bar the areas are equal, 1.72 kJ/mol each: twice as wide, half as high.
:::

So the logarithm is an area. Each doubling of the pressure costs the same. Ten times the pressure costs $RT\ln 10 = \qty{5.71}{kJ/mol}$ at 25 °C, whether you go from 0.001 to 0.01 bar or from 1 to 10 bar (@fig:pot-pressure-to-mu).

The first part, $\mu^\circ$, is the start. It belongs to the pressure $p^\circ = \qty{100000}{Pa}$, which is 1 bar, and it depends on the temperature and on the substance. The second part is the same for all gases. A gas does not have an absolute value of $\mu$, as we said in @sec:pot-plain-sum. The equation only tells how far it lies above or below its own start. Below 1 bar the logarithm is negative and $\mu$ lies under the start. When the pressure goes to zero, $\mu$ falls without end. So an empty room takes some molecules of everything. Nothing is ever perfectly dry, and no vacuum is perfect either.

::: figure fig:pot-pressure-to-mu {fig=p3-07-pressure-to-mu width=1 interactive=pressure-to-mu}
The chemical potential of an ideal gas at 25 °C. On the left against the pressure, on the right against its logarithm. The two pictures show the same numbers, and on the right each factor of ten is one step of 5.71 kJ/mol.
:::

## A gas among other gases {#sec:pot-gas-in-mixture}

Air is a mixture. What is the $\mu$ of its oxygen? The formula above is for a pure gas, and we may not use it without a reason. Here is one. It uses a wall that lets a single gas through. We imagine this wall, and no argument needs that somebody can build it for each gas.

::: derivation der:pot-gas-in-mixture (Each gas has its own logarithm) {lean="none: a physical argument with an imagined wall"}
On the left of a wall is a mixture of ideal gases, on the right is pure B, both at the temperature $T$. The wall lets B pass and holds all others back. Wait until nothing changes any more. Two things are then true.

*First,* the pressure of B is the same on both sides. The molecules of an ideal gas do not feel each other. Those of B hit the wall from the left as they would without company, and this part of the pressure is the partial pressure $p_\mathrm{B}$. As many must cross from the left as from the right. So on the right the pure gas has the pressure $p_\mathrm{B}$ too.

*Second,* the chemical potential of B is the same on both sides, by @law:pot-downhill. The two sides may have different total pressures here, since the wall is rigid. The law still holds. The two volumes are fixed, so the Helmholtz energy $A$ takes the place of $G$. Its slope with $n_\mathrm{B}$ is the same $\mu_\mathrm{B}$, and @eq:pot-two-rooms has the same form.

On the right B is pure, and @eq:pot-gas gives its $\mu$ at the pressure $p_\mathrm{B}$. So on the left it is the same number:
$$ \mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln\frac{p_\mathrm{B}}{p^\circ}. $$ {#eq:pot-gas-in-mixture}
:::

In the second step we said that the slope of $A$ is the same $\mu_\mathrm{B}$. The check takes two lines, and it is @exr:pot-helmholtz-price.

So each gas in the air has its own pressure, its own start and its own $\mu$, as if the others were not there. @fig:pot-gases-in-a-mixture shows it for nitrogen and oxygen. This is a statement about ideal gases. Chapter 8 repairs it for real ones, and there the partial pressure gets a correction.

::: figure fig:pot-gases-in-a-mixture {fig=p3-07-gases-in-a-mixture width=1}
A wall that only oxygen can cross, between air and pure oxygen. When nothing changes any more, the oxygen has the same partial pressure on both sides, 0.21 bar. The total pressures are not equal.
:::

::: example ex:pot-moist-air (From the weather report to an energy)
The weather report gives a humidity of 50 percent at 25 °C. The system is a drop of water with the air of the room. Vapour crosses between the two, at 1 bar and 25 °C. How far below the drop does the water in the air lie?

The humidity is a ratio. It compares the partial pressure of water in the air with the pressure in full air, which is 0.0317 bar at 25 °C. In full air nothing moves, so there the vapour has the $\mu$ of the liquid. Write @eq:pot-gas-in-mixture for the room and for full air, and subtract. The start $\mu^\circ$ and the pressure $p^\circ$ drop out:
$$ \mu_\mathrm{air} - \mu_\mathrm{drop} = RT\ln\frac{p}{p_\mathrm{full}} = \qty{2.479}{kJ/mol} \times \ln \qty{0.50}{} = \qty{-1.72}{kJ/mol}. $$
The water in the air lies 1.72 kJ/mol lower, so the drop dries up. Notice what we did not need: the number 0.0317 itself.

*Second way.* Volume P2 took the Gibbs energy of the reaction from liquid to vapour from a table, 8.56 kJ/mol, and added $RT\ln 0.016$ (@sec:far-towel). The result was −1.7 kJ/mol. The two ways agree, and they must, because the table and the full air describe the same balance.
:::

With this formula the weather turns into energies, as in @fig:pot-humidity-scale.

::: figure fig:pot-humidity-scale {fig=p3-07-humidity-scale width=1}
The chemical potential of water in air at 25 °C, counted from liquid water. A desert, a living room, the air above saturated salt water, fog. The scale of energy is even, and the humidities crowd together at the top.
:::

The figure has a point that we need later: the air above a saturated solution of table salt has a humidity of 75.3 percent at 25 °C [@greenspan1977].

## Why gases mix {#sec:pot-gases-mix}

Two gases in two rooms mix when you open the door. Nobody pushes them, and no heat flows. The logarithm says how much $G$ falls.

::: example ex:pot-mix-air (A mole of air from its parts)
The system is 0.79 mol of nitrogen and 0.21 mol of oxygen, at first in two rooms, each at 1 bar and 25 °C. The wall between them is taken away. No matter crosses the outer border. How much does $G$ change?

Before, each gas has the pressure $p^\circ$, and its $\mu$ is $\mu^\circ$. Afterwards the total pressure is still 1 bar, and the partial pressures are 0.79 and 0.21 bar. Use the plain sum, @eq:pot-sum, before and after:
$$ \Delta G = \qty{0.79}{}\,(\mu_\mathrm{N} - \mu_\mathrm{N}^\circ) + \qty{0.21}{}\,(\mu_\mathrm{O} - \mu_\mathrm{O}^\circ) = RT\,(\qty{0.79}{}\ln \qty{0.79}{} + \qty{0.21}{}\ln \qty{0.21}{}). $$
The bracket is $-0.186 - 0.328 = -0.514$, so for one mole of air
$$ \Delta G = \qty{2.479}{kJ/mol} \times (\qty{-0.514}{}) = \qty{-1.27}{kJ/mol}. $$
Both logarithms are negative, so this is negative for each ratio. Gases always mix. Turn the number around, and you have a bill: whoever has to have pure gases from one mole of air must pay at least 1.27 kJ of work.
:::

In general, for one mole of a mixture of ideal gases at the constant total pressure $p^\circ$,
$$ \Delta_\mathrm{mix}G = RT\,(x_\mathrm{A}\ln x_\mathrm{A} + x_\mathrm{B}\ln x_\mathrm{B}). $$ {#eq:pot-mixing}
@fig:pot-mixing-lowers-g shows it for all ratios. The curve is lowest in the middle, at $-RT\ln 2$. At its two ends it is infinitely steep. A gas that is nearly pure gains much from the first trace of another one, so the last traces are the hardest to take out.

::: figure fig:pot-mixing-lowers-g {fig=p3-07-mixing-lowers-g width=1}
The change of the Gibbs energy when two ideal gases make one mole of a mixture at 25 °C and constant pressure. The dot is air.
:::

What if both rooms hold the same gas? Take the wall away between two rooms of nitrogen at 1 bar. The formula with $x = 0.5$ would say −1.72 kJ/mol, and that is nonsense: slide the wall back, and everything is as it was. So where is the mistake? In @eq:pot-mixing each gas starts at $p^\circ$ and ends at its *partial* pressure, which is lower. With one gas there are no parts. Its pressure is 1 bar before and 1 bar after, so $\ln 1 = 0$ (@fig:pot-same-gas-no-gain). The gain does not come from molecules that wander about. They do that in both cases. It comes from two *different* gases that each get more room.

::: figure fig:pot-same-gas-no-gain {fig=p3-07-same-gas-no-gain width=1}
Above, two different gases: each has twice the room afterwards. Below, one gas on both sides: when the wall is gone, the pressure is what it was, and the wall can slide back at no cost.
:::

## What is dissolved {#sec:pot-solute}

Sugar in tea has no pressure that you could read. And yet the same logarithm holds for it, as long as the solution is thin.

::: derivation der:pot-solute (The chemical potential in a thin solution) {lean="none: rests on the measured law of Henry"}
Take a dissolved substance B that can also evaporate, as oxygen in water. Put the solution in contact with a gas and wait for balance. By @law:pot-downhill the $\mu$ of B is the same in the solution and in the gas:
$$ \mu_\mathrm{B} = \mu^\circ_\mathrm{B,\,gas} + RT\ln\frac{p_\mathrm{B}}{p^\circ}. $$
Now an observation. In a thin solution twice the concentration goes with twice the pressure in the gas, $p_\mathrm{B} = k\,c_\mathrm{B}$, with a constant $k$. This is the law of Henry, and Chapter 10 has the measurements and the limits. Put it in, and divide and multiply by $c^\circ = \qty{1}{mol/L}$, so that both logarithms get a pure number:
$$ \mu_\mathrm{B} = \mu^\circ_\mathrm{B,\,gas} + RT\ln\frac{k\,c^\circ}{p^\circ} + RT\ln\frac{c_\mathrm{B}}{c^\circ}. $$
The first two terms do not depend on the concentration. Together they are a new start, $\mu^\circ_\mathrm{B}$, for the dissolved substance:
$$ \mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln\frac{c_\mathrm{B}}{c^\circ}. $$ {#eq:pot-solute}
:::

What about sugar, which does not evaporate? Each substance has *some* pressure above its solution, even if no instrument could find it. The argument needs only that the pressure is not exactly zero.

The new start is a strange thing. It is the $\mu$ that B would have at 1 mol/L, *if* the thin solution still followed the same line there. A real solution of 1 mol/L does not follow it exactly. For ions the difference is large, and Chapters 10 and 11 deal with it. They write one formula for all cases, $\mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln a_\mathrm{B}$, and the pure number $a_\mathrm{B}$ takes up everything that is not ideal. In this chapter it is $p_\mathrm{B}/p^\circ$ for a gas, $c_\mathrm{B}/c^\circ$ for a thin solution and 1 for a pure liquid or solid.

So now @fig:pot-price-of-one-more has its reason. The price starts at minus infinity for the first molecule and climbs with a logarithm.

## Two cups, one box {#sec:pot-two-cups}

Now the two cups of the opening page. One holds pure water, the other a saturated solution of salt, and both stand under one box at 25 °C. The substance to follow is water. There are three places for it: the first cup, the air of the box, the second cup.

The first cup has a simple price. Pure water is our zero. For the second cup, let it stand under a box of its own first. The air there comes to a humidity of 75.3 percent, and then nothing changes any more. So the water in the solution has the $\mu$ of this air:
$$ \mu_\mathrm{salt\ cup} - \mu_\mathrm{water\ cup} = \qty{2.479}{kJ/mol} \times \ln \qty{0.753}{} = \qty{-0.70}{kJ/mol}. $$
Water in salt water lies 0.70 kJ/mol lower than pure water. In the common box, water leaves the pure cup, since the air is not full, and it enters the salt cup, since for that cup the air is too full. The cups do not have to touch. The air is the door.

So the answer is C, and the salt cup is the one that rises. When does it stop? The salt water gets thinner as it gains, and its $\mu$ climbs towards zero. It never arrives there while salt is in the cup. So the last drop of pure water goes too, if the box is tight and you have enough patience. How long that takes, the chemical potential does not say. @lab:pot-two-cups-one-box asks the cups themselves.

What about the salt? For sodium chloride the $\mu$ in the air reaches that of the solution at a pressure so small that no salt arrives in the pure cup in your lifetime. The door is open to water and shut to salt, and that is all we need.

::: check chk:a-start-and-a-logarithm
1. A gas goes from 2 bar to 20 bar at 25 °C. How much does its $\mu$ rise? Find the answer in @fig:pot-check-tenfold, and then without the figure.
2. In a closed room at 25 °C the humidity is 90 percent. How far below liquid water is the vapour? Compare with 50 percent. Which of the two is more than five times the other?
3. Two bottles of nitrogen, both at 1 bar and 25 °C, one large and one small, are joined. By how much does $G$ change?
4. The concentration of a drug in a thin solution falls from 0.10 to 0.010 mol/L. Someone says that $\mu$ is now ten times smaller. What is true?
:::

::: figure fig:pot-check-tenfold {fig=p3-07-check-tenfold width=0.8}
For question 1. The chemical potential of an ideal gas at 25 °C against the logarithm of the pressure, with two marks.
:::
