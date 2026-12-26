---
title: The pressure of a mixture
---

Pure propane has 8.36 bar at 20 °C, and pure butane has 2.08 bar. What does a gauge show on a mixture of half and half? Perhaps you say 5.22 bar, the middle. Perhaps you say 8.36, because the stronger one wins. Or the sum, 10.4. Nobody can know this by thinking. Somebody has to measure it.

## Seventeen mixtures of 1900 {#sec:fls-measured-line}

In 1900 Jan von Zawidzki measured the pressure above mixtures of two liquids, with great care, for one pair after another [@zawidzki1900]. One pair was dibromopropane and dibromoethane, two molecules that are almost twins. @fig:fls-straight-line-of-pressure has his points.

::: figure fig:fls-straight-line-of-pressure {fig=t1-07-straight-line-of-pressure width=1}
The pressure above seventeen mixtures at 85.05 °C, measured in 1900, and the straight line between the two pure liquids. No point is more than 1.2 mmHg away from the line.
:::

It is the middle. More than that, each mixture lies where the *line* says. A mixture with a quarter of one liquid has gone a quarter of the way. The largest miss is 0.8 percent.

::: remark rem:fls-line (Alike molecules make a straight line)
For two substances whose molecules are alike, the pressure above the liquid mixture lies on the straight line between the two pure vapour pressures:
$$ p = x_\mathrm{A}\,p_\mathrm{A}^* + x_\mathrm{B}\,p_\mathrm{B}^* . $$ {#eq:fls-line}
Each substance gives its own part, its share in the liquid times its own vapour pressure. The line is measured here. Volume P3 explains it (@law:mix-raoult).
:::

The two sums in @eq:fls-line are two pressures that you can think of one by one. @fig:fls-two-parts-of-the-pressure shows them for propane and butane.

::: figure fig:fls-two-parts-of-the-pressure {fig=t1-07-two-parts-of-the-pressure width=1}
Propane and butane at 20 °C. The part of propane climbs from left to right, the part of butane falls, and the sum is the line on top. At the mark the liquid is half and half.
:::

At the mark propane gives $0.50 \times 8.36 = 4.18$ bar, and butane gives $0.50 \times 2.08 = 1.04$ bar. Together they make 5.22 bar. Now look at the vapour. In a thin gas the parts of the pressure are the parts of the molecules. So the share of propane in the vapour is $4.18/5.22 = 0.80$. There are your four of five.

So you do not have to take a sample of the vapour. Divide the part of J by the whole pressure, and then by $x_\mathrm{J}$:
$$ y_\mathrm{J} = \frac{x_\mathrm{J}\,p_\mathrm{J}^*}{p}, \qquad K_\mathrm{J} = \frac{p_\mathrm{J}^*}{p} . $$ {#eq:fls-k-line}
On the straight line the ratio $K$ is a pure vapour pressure, divided by the pressure in the tank. It does not even depend on the mixture.

## How good is the line? {#sec:fls-how-good}

Propane and butane are cousins, not twins, and at 5 bar their vapour is not as thin as a gas should be for our rule. We have compared the line with a fuller equation, one that counts how the molecules attract each other in the gas and in the liquid. For all mixtures at 20 °C the line lies up to 2.5 percent too high, and at 0 °C up to 1.4 percent. For the vapour above the half and half liquid that equation gives 0.77 of propane instead of 0.80. This is a comparison of two computations and not a measurement. For a cartridge it is good enough. A person who builds a plant takes the fuller equation.

And if the molecules are *not* alike? Then the line bends, and sometimes by a lot.

::: figure fig:fls-when-the-line-bends {fig=t1-07-when-the-line-bends width=1}
Carbon disulfide and acetone at 35.17 °C, measured in 1900 [@zawidzki1900]. At its worst the straight line has 403 mmHg where the gauge had 622. At the ring liquid and vapour have the same mixture.
:::

In @fig:fls-when-the-line-bends the two kinds hold each other less than they hold themselves. So both leave more easily than they would from the pure liquid, and the pressure climbs far above the line. At one place it reaches a top, and there the vapour has the same mixture as the liquid. No tank can part them there. Alcohol and water have such a place too, and it is the reason why simple boiling never gives pure alcohol. Volume P3 has the story (@sec:mix-azeotrope). In this chapter you stay with cousins, and you remember one rule: *first ask whether somebody has measured it.*

::: figure fig:fls-check-pressure {fig=t1-07-check-pressure width=1}
For questions 1 and 2. The pressure above propane and butane at 0 °C.
:::

## A cartridge that empties {#sec:fls-empties}

Now you can say what happened in the snow. The vapour that leaves is richer in propane than the liquid that stays. So with each cup of tea the liquid gets poorer in propane. Its point walks down the line, toward butane.

::: example ex:fls-cold-cartridge (Four fifths later)
*The question.* The liquid in a cartridge has 30 percent propane and 70 percent butane. It is kept at 0 °C, and gas leaves slowly at the top. What is the pressure at the beginning, and what is it when a fifth is left?

*At the beginning:*
$$ p = \qty{0.30}{} \times \qty{4.74}{} + \qty{0.70}{} \times \qty{1.03}{} = \qty{2.14}{bar} . $$
The vapour has $0.30 \times 4.74/2.14 = 0.66$ of propane. Two of three molecules that leave are propane, though it was less than one of three in the liquid.

*Later.* Each small bit that leaves carries away two parts of propane for one of butane, then a little less, and so on. You can follow it on paper in steps, and @lab:fls-cartridge does it. With tiny steps our program finds that only half a percent of propane is left when a fifth of the liquid is still there. The pressure has come down to 1.05 bar.

*And outside?* The air has 1.01 bar. The gas has almost no push left, and the flame dies. There is still a fifth of the fuel in the cartridge, nearly pure butane.

*Look back.* This is the answer to "Predict": the last tenth is much poorer in propane. The example keeps 0 °C. A real cartridge that gives gas gets colder by it, because evaporation takes heat, so its flame dies earlier.
:::

::: figure fig:fls-cartridge-empties {fig=t1-07-cartridge-empties width=1}
The pressure at 0 °C while a cartridge empties. The line is for tiny steps, and the dots are the six large steps of the paper lab. Below the dashed line no gas comes out at the sea.
:::

And the mystery of the two cartridges is solved, too. Both were half full, and both weighed the same. But the first one had been *used* in summer: most of its propane was gone. If it had 30 percent at first and the summer took half of the liquid at 20 °C, 10 percent of propane is left. At −10 °C this liquid has $0.10 \times 3.45 + 0.90 \times 0.696 = 0.97$ bar, less than the air. The other one had been filled with another mixture. With isobutane in the place of butane, and used just as much, it still has 1.4 bar. A scale cannot see the difference, and a gauge can.

::: check chk:fls-pressure
1. Read in @fig:fls-check-pressure: which pressure does a liquid with 60 percent propane have at 0 °C? Which liquid has 2.0 bar?
2. What is the share of propane in the vapour above the liquid with 2.0 bar?
3. A cartridge is half empty. Is its pressure half as large as at the beginning? Use @fig:fls-cartridge-empties.
4. A mixture of two liquids has a pressure that is *above* both pure ones. What do you know about the molecules, and may you use @eq:fls-k-line?
:::
