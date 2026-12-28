---
title: Nine Degrees More
---

In the curd *Salmonella* had $D = \qty{16}{min}$ at 54 °C and 0.80 min at 70 °C. Sixteen degrees more, and the time is twenty times shorter. No ordinary reaction in a cup does that. Is there a rule in it?

## A second straight line {#sec:hur-second-line}

Draw the logarithm of $D$ against the temperature. @fig:hur-d-against-temperature shows the ten values of the last section. They lie near two straight lines, one for each microbe.

::: figure fig:hur-d-against-temperature {fig=e3-11-d-against-temperature width=1}
$D$ in curd against the temperature, on a scale with powers of ten. Dots: measured [@marquezgonzalez2022]. Lines: fitted by us through all five values.
:::

So the same thing happens twice. In time the *number of cells* falls by a tenth for equal steps. In temperature the *time $D$* falls by a tenth for equal steps. The first step was called $D$, and the second one has a name too.

::: definition def:hur-z-value (z value)
The **z value** $z$ of a microbe is the rise in temperature that makes its $D$ ten times smaller.
:::

Do not mix up the two. $D$ is a *time* and belongs to one temperature. $z$ is a *difference of temperatures* and belongs to no single one. From our lines we read $z = 10.7$ °C for *Salmonella* and 10.8 °C for *Listeria*. The authors print 11.3 °C for *Listeria*. In @lab:hur-line-of-the-dead you draw the lines yourself and look for the reason.

How steep is this? A reaction with an activation energy of 50 kJ/mol gets 1.7 times faster from 60 to 70 °C. A $z$ of 10.7 °C means 8.6 times faster in the same ten degrees. It fits an activation energy near 200 kJ/mol. Heat does not burn the cell. It unfolds large molecules, and a big molecule has to let go in many places at once (@def:fld-denaturation).

## Equal treatments {#sec:hur-equal}

Now we can trade time for temperature. If ten degrees with $z = 10$ °C make $D$ ten times smaller, then a tenth of the time does the same work.

::: law law:hur-equal-treatments (Equal treatments) {lean="none: follows from two fitted lines, which hold only near the data" evidence=lab:hur-line-of-the-dead}
A time $t_1$ at the temperature $T_1$ and a time $t_2$ at $T_2$ leave the same share of a microbe if

$$ t_2 = t_1 \cdot 10^{(T_1 - T_2)/z} $$ {#eq:hur-equal}

This holds for one microbe in one food, in the range of temperatures in which $\log_{10} D$ was measured to be a straight line. It says nothing about another microbe, and it leaves out the time that a food needs to get warm.
:::

::: figure fig:hur-equal {fig=e3-11-equal-treatments width=1}
All pairs of time and temperature that take away six powers of ten of *Salmonella* in this curd, by the fitted line. The dots are six times the measured $D$. A model for one food in one laboratory. Nobody may heat a food after it.
:::

::: example ex:hur-nine-degrees (Back to the two rules of the dairy)
**Is 15 seconds at 72 °C as much as 30 minutes at 63 °C?** *Take $z = 7$ °C. Which time at 72 °C is equal to 30 minutes at 63 °C? Which $z$ would make the two rules equal?*

*Solution.* The difference is 9 °C, so $t_2 = \qty{30}{min} \times 10^{-9/7} = 30 \times 0.0518 = \qty{1.55}{min}$, or 93 seconds. The rule says 15 seconds. This is six times less.

The rules are equal if $10^{9/z} = 1800/15 = 120$. Then $9/z = \log_{10} 120 = 2.08$ and $z = 4.3$ °C.

*Check.* So the factor in your prediction was 120. And by this model the two treatments do not kill the same: the slow one kills more, unless $z$ is as small as 4.3 °C.

*This is a sum about a model. Nobody may heat milk after it.*
:::

Is one of the two rules wrong, then? No. Look at what they have to do. Both must take away at least five powers of ten of *Coxiella burnetii*, a tough bacterium that can be in raw milk. A German group measured its $D$ in a small dairy plant [@wittwer2022]. For one strain from cattle two series gave $D_{65} = 7.0$ and 7.6 seconds, with $z = 6.4$ and 9.9 °C. By @eq:hur-equal 15 seconds at 72 °C then take away between 10 and 27 powers of ten, and 30 minutes at 63 °C more than a hundred. These are estimates and no counts. The group measured between 60 and 65 °C, so 72 °C lies outside of the range, and nobody has ever counted a fall by a hundred powers of ten.

So by this estimate both rules lie far above what is demanded, and they do not have to be equal to each other. They were not made by turning one into the other on paper. They rest on tests with whole plants, and on law. The European rule names both, and it allows any other treatment of equal effect. But it asks for a proof in the milk itself: after the heat a certain enzyme of the milk must be found dead [@efsa2021milk].

::: figure fig:hur-milk-line {fig=e3-11-milk-on-the-line width=1}
The two rules of the dairies as points. The solid line goes through the first point with $z = 7$ °C. The dashed one goes through both and has $z = 4.3$ °C. The band shows five powers of ten for a strain of *Coxiella*, from two series of [@wittwer2022].
:::

There is a lesson in the numbers of that group. The same strain in the same plant gave a $z$ of 6.4 in one series and of 9.9 °C in the next. A strain from a goat gave 4.9 °C in a series that the authors left out as an outlier. Two numbers from one laboratory can differ this much. Somebody who takes one $z$ from a table and computes a shorter time with it can be wrong by a lot, and the error does not show.

## One number for a whole can {#sec:hur-cans}

A can from a factory must hold for years without cold. Its enemy is a spore. Some bacteria, *Clostridium botulinum* among them, can pack themselves into a dry, hard form. A spore does not eat or divide. It waits, and it stands heat that kills any growing cell. In a can there is no air, and this suits it well.

First the sentence that belongs beside every can. *A can or a jar that is swollen, leaks or spurts is not opened, not tasted and not smelled at. The advice of the food authority of your country says what to do with it.*

To compare all kinds of treatments, the industry turns each one into minutes at one fixed temperature. For cans it is 121 °C.

::: definition def:hur-f-value (F value)
The **F value** of a treatment is the time at a fixed temperature that would have the same effect on a chosen microbe with a given $z$. For cans the fixed temperature is 121 °C (exactly 121.1 °C) and $z = 10$ °C.
:::

::: example ex:hur-cans (Twelve powers of ten)
**Where does the number 2.5 come from?** *A study takes $D_{121} = \qty{0.21}{min}$ for the spores of* Clostridium botulinum *[@munir2023]. How long do twelve powers of ten take at 121 °C?*

*Solution.* $12 \times 0.21 = \qty{2.5}{min}$.

*Check.* A long list of texts gives 2.5 to 3 minutes for this. Water boils at 100 °C, and 121 °C needs steam under pressure. With $z = 10$ °C each ten degrees less cost a factor of 10 in time. In boiling water the same treatment would take so long that no factory does it. *This is why factories use pressure. Nobody may can food at home after this sum.*
:::

Twelve powers of ten sound like too much. If a can had one spore in it at the start, one can in a million million would keep a living one. That is the margin people want where one mistake can kill.

A can does not jump to 121 °C. It warms from the outside, and its middle comes last. So one adds up small pieces. A minute at 111 °C counts 0.1 minutes, a minute at 121 °C counts 1, and a minute at 131 °C counts 10. You do such a sum in @exr:hur-can-record.

## Hot and short, or warm and long? {#sec:hur-hot-and-short}

Heat takes more than microbes. It takes vitamins, colours and taste. But it does not take them all with the same slope, and here is the trick behind the milk from the warm shelf.

A review has collected such numbers [@aamir2013]. The loss of vitamin C in mushrooms between 110 and 140 °C has an activation energy of 46 to 50 kJ/mol. Ten degrees more make this loss about 1.4 times faster. The same ten degrees make the death of spores with $z = 10$ °C ten times faster.

::: figure fig:hur-heat-takes {fig=e3-11-what-the-heat-takes-too width=1}
How much faster two things go when it gets hotter, both set to 1 at 120 °C. A spore with $z = 10$ °C, and the loss of vitamin C in mushrooms with 48 kJ/mol [@aamir2013]. Computed.
:::

Go from 120 to 140 °C. The spores die 100 times faster, so a hundredth of the time is enough. In this hundredth of the time the vitamin goes 2.0 times faster. So only about 2 percent of the old loss is left. *Hotter and shorter is gentler*, as long as the slope of what you want to kill is steeper than the slope of what you want to keep.

This is how the milk of the warm shelf is made. It is heated to about 135 °C for a few seconds, cooled at once and filled into clean cartons without a germ from the air [@wikipediapasteurization2026]. Another group works out that 10 seconds at 135 °C take away nine powers of ten of the spores of heat-loving bacteria [@deeth2017]. The first carton in the opening got a gentler treatment, and some spores and some tough cells are still in it. The cold must hold them.

::: figure fig:hur-check-warmer {fig=e3-11-check-warmer-shorter width=1}
For the check question 2. Three treatments of the same microbe with $z = 10$ °C. Invented numbers.
:::

::: check chk:nine-degrees-more
1. A microbe has $D_{60} = \qty{8}{min}$ and $z = 5$ °C. How large is $D_{70}$?
2. In @fig:hur-check-warmer turn the three treatments into minutes at 70 °C. Which one is the strongest?
3. Why does a sum with @eq:hur-equal say nothing about a thick piece of a food that has been in hot water for that time?
4. For an enzyme in a vegetable $z$ is 30 °C, and for the microbe it is 10 °C. Somebody goes from "warm and long" to "hot and short" with the same kill. What happens to the enzyme?
:::
