---
title: K and the temperature
---

At 25 °C the table gives $K = 5.4 \times 10^5$ for $\ce{N2 + 3H2 <=> 2NH3}$. At 450 °C it is about $5 \times 10^{-5}$. Between a warm room and a hot tube the constant falls by a factor of ten thousand million. The reaction gives off heat at both temperatures, and the equation is the same. What does warmth do to a constant?

## Why the constant falls {#sec:sqz-why}

Chapter 12 left us with $\ln K = -\Delta G^\circ/(RT)$. Both parts of the fraction change with the temperature, and that looks like work. But Chapter 6 has already done it. There we asked for the slope of $\Delta G/T$, and the entropy dropped out.

::: derivation der:sqz-van-t-hoff (The slope of ln K is a heat) {lean="none: two lines of algebra on the relation that Chapter 6 derives"}
*Line 1.* Write the rule of Chapter 12 (@eq:ext-rule) with the temperature beside the energy:
$$ \ln K = -\frac{1}{R}\,\frac{\Delta G^\circ}{T}. $$

*Line 2.* The relation of Gibbs and Helmholtz (@eq:gib-gibbs-helmholtz) holds for each pure substance at constant pressure. The standard states are at 1 bar for all temperatures, so the pressure *is* constant. Add the substances with their $\nu_\mathrm{B}$, and it holds for the reaction:
$$ \frac{\mathrm{d}(\Delta G^\circ/T)}{\mathrm{d}(1/T)} = \Delta H^\circ. $$

*Line 3.* Divide by $-R$:
$$ \frac{\mathrm{d}\ln K}{\mathrm{d}(1/T)} = -\frac{\Delta H^\circ}{R}. $$ {#eq:sqz-van-t-hoff}
A small step in $1/T$ is $-\mathrm{d}T/T^2$. So the same law, for those who think in kelvin, reads
$$ \frac{\mathrm{d}\ln K}{\mathrm{d}T} = \frac{\Delta H^\circ}{RT^2}. $$ {#eq:sqz-van-t-hoff-t}
:::

This is the equation of van 't Hoff. Volume P2 used it with a constant heat (@eq:far-van-t-hoff). Here nothing is constant and nothing is left out: $\Delta H^\circ$ is the heat of the reaction at the temperature at which you stand.

Look at the sign. If a reaction gives off heat, $\Delta H^\circ$ is negative and $K$ falls when it gets hotter. If a reaction takes up heat, $K$ grows. If it does neither, warmth cannot move it.

But why? An equation is not yet a reason. Split $\Delta G^\circ$ into its two parts, and count entropy:
$$ R\ln K = -\frac{\Delta H^\circ}{T} + \Delta S^\circ. $$
The first term is the entropy that the *surroundings* gain from the heat of the reaction. The second is what the gases themselves gain or lose. When ammonia forms at 25 °C, 91.8 kJ go into the room, and $91\,800/298.15 = \qty{308}{J/K}$ of entropy come into being there. The gases lose 198 J/K, because four molecules become two. The sum is positive, and $K$ is large. At 450 °C the reaction gives even more heat, 105.7 kJ. But in a hot place the same heat makes less entropy: $105\,700/723.15 = \qty{146}{J/K}$. The gases lose 229 J/K. Now the sum is negative.

So the heat did not get smaller. It lost its *weight*. That is why warmth works against each reaction that gives off heat. And it is why a hot oxide lets go of its oxygen more easily than a cold one. There the surroundings pay with heat, and a hot room pays less entropy for the same heat.

::: figure fig:sqz-up-or-down-with-heat {fig=p3-13-up-or-down-with-heat width=1}
Three reactions, drawn so that hot is on the left. The ammonia line rises to the right, towards the cold. The water-gas line does the same with less than half the heat. The line of the oxide that sets oxygen free falls.
:::

In @fig:sqz-up-or-down-with-heat you can see the sign of a heat across a room. A line that climbs towards the cold belongs to a reaction that gives off heat.

## A thermometer in a slope {#sec:sqz-slope}

@eq:sqz-van-t-hoff has a use in both directions. If you know the heat, you can compute how $K$ moves. And if you know $K$ at a few temperatures, you can read the heat of the reaction from the slope, without a calorimeter. @fig:sqz-slope-is-heat does this for ammonia.

::: figure fig:sqz-slope-is-heat {fig=p3-13-slope-is-heat width=1}
Two rulers on the curve of the ammonia reaction. At 25 °C the slope is 11 041 K, and times $R$ this is 91.8 kJ/mol. At 450 °C it is 12 718 K, and that makes 105.7 kJ/mol.
:::

The two slopes differ by 15 percent, so the curve is not straight. You hardly see it. That is a gift and a trap. It is a gift because a straight line is a good first guess for a small step. The trap comes when the step is large, and we now walk into it with open eyes.

If $\Delta H^\circ$ did not change on the way from $T_1$ to $T_2$, the curve would be a straight line, and
$$ \ln\frac{K_2}{K_1} = -\frac{\Delta H^\circ}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right). $$ {#eq:sqz-integral}

## From the table to the furnace {#sec:sqz-furnace}

::: example ex:sqz-k-at-450 (K at 450 °C, on two ways)
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
The reaction is $\ce{N2(g) + 3H2(g) <=> 2NH3(g)}$, with the gases as the system. The tables have for 298.15 K $\Delta H^\circ = \qty{-91.80}{kJ/mol}$ and $\Delta S^\circ = \qty{-198.1}{J/(K mol)}$, and the heat capacities of the three gases from 298 to 800 K [@janaf1998]. What is $K$ at 450 °C, which is 723.15 K?

*The full sum.* $\Delta C_p$ is −44.3 J/(K mol) at 298 K and shrinks to −21.3 at 723 K. The area under its curve is −13.94 kJ/mol. Chapter 3 shows how to get it (@eq:tab-kirchhoff-area, @ex:tab-kirchhoff-ammonia). For the entropy we need the area under $\Delta C_p/T$, and it is −30.6 J/(K mol). So at 723.15 K
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \Delta H^\circ = -\qty{91.80}{} - \qty{13.94}{} = \qty{-105.74}{kJ/mol}, \qquad \Delta S^\circ = -\qty{198.1}{} - \qty{30.6}{} = \qty{-228.7}{J/(K mol)}, $$
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \Delta G^\circ = -\qty{105.74}{} + \qty{723.15}{} \times \qty{0.2287}{} = \qty{+59.7}{kJ/mol}, $$
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \ln K = -\frac{\qty{59.7}{}}{\qty{6.013}{}} = -\qty{9.92}{}, \qquad K = \qty{4.9}{} \times 10^{-5}. $$
With all digits of the tables it is $4.90 \times 10^{-5}$.

<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
*The short way.* Take the heat of 25 °C for the whole road, with $\ln K = 13.20$ at the start (@eq:sqz-integral):
<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \ln K = \qty{13.20}{} - \frac{91\,800}{\qty{8.314}{}}\left(\frac{1}{\qty{298.15}{}} - \frac{1}{\qty{723.15}{}}\right) = \qty{13.20}{} - \qty{21.76}{} = -\qty{8.56}{}, \qquad K = \qty{1.9}{} \times 10^{-4}. $$

<!-- chb:allow N006 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
*Second way.* The tables also have the constant of formation of ammonia. Its $\log_{10}K_\mathrm{f}$ is −2.029 at 700 K and −2.524 at 800 K. A straight line in $1/T$ gives −2.156 at 723 K. Our equation makes two molecules, so $\log_{10}K = -4.312$ and $K = 4.9 \times 10^{-5}$. The full sum is right.
:::

The short way misses by a factor of 3.9 (@fig:sqz-constant-heat-costs). It said that the heat is 91.8 all the way, and it is 105.7 at the end. The sum of all these small mistakes stands in an exponent. The factor has nothing to do with bad data.

::: figure fig:sqz-constant-heat-costs {fig=p3-13-constant-heat-costs width=1}
The constant at 450 °C, computed with the heat of each temperature and with the heat of 25 °C for the whole road.
:::

@fig:sqz-line-of-ln-k lets you see where the two ways part. For a hundred kelvin around the start they are one line. If you begin at 400 °C instead of 25 °C, the step to 450 °C is short, and even a constant heat errs by 7 parts in a thousand.

::: figure fig:sqz-line-of-ln-k {fig=p3-13-line-of-ln-k width=1 interactive=line-of-ln-k}
$\ln K$ of the ammonia reaction against $1/T$. The curve uses the heat of each temperature, the straight line the heat of 25 °C. At 450 °C they are 1.36 units apart, which is the factor 3.9.
:::

::: example ex:sqz-ten-degrees (What ten degrees do)
A thermometer in the hot gas reads 450 °C, and the gas is at 460 °C. The system is the same mixture of three gases. How wrong is the $K$ that you use? The step is short, so @eq:sqz-integral with the heat of 450 °C is good enough:
<!-- chb:allow N006, N007 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
$$ \ln\frac{K(460)}{K(450)} = 12\,718 \times \left(\frac{1}{\qty{733.15}{}} - \frac{1}{\qty{723.15}{}}\right) = -\qty{0.240}{}, \qquad \frac{K(460)}{K(450)} = \qty{0.79}{}. $$
Ten degrees take away 21 percent of the constant.

<!-- chb:allow N006, N007 the values are those of the JANAF tables, which are the source of this chapter; chb takes another table -->
*Second way.* The slope against $T$ is $\Delta H^\circ/(RT^2) = \qty{-0.0243}{K^{-1}}$ (@eq:sqz-van-t-hoff-t), so 2.4 percent for each kelvin. Ten of them make about 24 percent, a little too much, because each step starts from a smaller $K$.
:::

Larson and Dodge say that they knew their temperature to half a degree [@larson1923]. That is 1.2 percent in $K$. Remember this number, we shall need it in @sec:sqz-budget.

## The valley moves {#sec:sqz-valley}

What does this mean in the mixture? @fig:sqz-valley-moves-with-t has the Gibbs energy of one mole of nitrogen with three moles of hydrogen at 100 atmospheres, along the extent of the reaction, as Chapter 12 drew it (@sec:ext-valley).

::: figure fig:sqz-valley-moves-with-t {fig=p3-13-valley-moves-with-t width=1}
One mixture at 100 atmospheres and three temperatures. The tilt of the road changes its sign, and the lowest point slides towards the start. It does not jump.
:::

At 183 °C the constant passes through 1. Nothing happens in the vessel at this temperature. A constant of 1 depends on the choice of 1 bar for the standard state, and a gas does not know what a bar is. At 450 °C the constant is $5 \times 10^{-5}$, and still a sixth of the gas at 100 atmospheres is ammonia. How can that be, with so small a constant? The pressure does it, and it is the next question.

::: check chk:k-and-temperature
1. @fig:sqz-check-slope shows three reactions. Which one takes up heat? Which one gives off the most?
2. Read two points of line A and compute its heat.
3. A reaction has $\Delta H^\circ = 0$ and $K = 10$ at 300 K. What is $K$ at 600 K? What drives this reaction?
4. "Warmth favours a reaction that takes up heat, because the reaction needs the heat." Which part of this sentence is true, and what is the reason in terms of entropy?
:::

::: figure fig:sqz-check-slope {fig=p3-13-check-slope width=0.9}
For questions 1 and 2. Three invented reactions A, B and C.
:::
