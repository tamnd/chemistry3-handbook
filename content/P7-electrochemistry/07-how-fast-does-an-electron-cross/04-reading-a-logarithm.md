---
title: Reading a logarithm
---

You have an electrode, a liquid and a meter. You measure ten currents and ten voltages. How do you get $j_0$ and $\alpha$ out of them? $j_0$ is the current of one crowd at rest, and at rest the meter shows zero. You have to find a number at a place where you cannot see it.

## A line and its way back {#sec:btv-way-back}

In 1905 the Swiss chemist Julius Tafel described how hydrogen comes off at metals such as mercury and lead. He found that the overpotential goes with the logarithm of the current [@tafel1905]. This was 25 years before anybody had an equation for the hill. He had a rule from measurements, with two numbers and no reason.

The way to use it is a drawing. Put $\lg|j|$ on the horizontal axis and $|\eta|$ on the vertical one. Far from rest the points lie on a line (@eq:btv-tafel).

- The *slope* is $b$. From $b$ you get $\alpha$.
- The place where the line reaches $\eta = 0$ is $\lg j_0$. At this place the measured curve is long gone. It bends down to zero current, and only the ruler goes on.

::: figure fig:btv-tafel-line {fig=p7-07-tafel-line width=1}
A Tafel line for a reduction. The open rings are invented readings, computed with $j_0$ = 1 µA/cm² and $\alpha = 0.5$ at 25 °C. The dashed line goes through the points on the right, and it reaches zero at $j_0$. The first points leave the line, because there the way back still counts.
:::

::: example ex:btv-read-two-numbers (Two numbers from two points)
At 25 °C a reduction needs $|\eta| = \qty{237}{mV}$ for 0.10 mA/cm² and 355 mV for 1.0 mA/cm². Find $\alpha$ and $j_0$.

*Slope.* Ten times the current costs $355 - 237 = \qty{118}{mV}$. So $b = 118$ mV and $\alpha = 59.16/118 = 0.50$.

*Way back.* From 1.0 mA/cm² we have to go $355/118 = 3.0$ powers of ten to the left. So $j_0 = 10^{-3}$ mA/cm², or 1 µA/cm².

*Second way.* Put the result into the whole equation at 237 mV: $j = 10^{-3}\times\mathrm{e}^{0.5\times38.92\times0.237} = 0.10$ mA/cm². The way back is ten thousand times smaller, so it was right to leave it out.
:::

Two points always lie on a line. That is why nobody should do it with two. Take at least five, over at least two powers of ten, and look whether they bend.

## What spoils the line? {#sec:btv-what-spoils}

At each end something waits (@fig:btv-what-spoils-a-line).

*At the left end* it is the way back. Closer to rest than about 80 mV the other crowd counts, and the points fall away from the line. You can see this in @fig:btv-tafel-line.

*At the right end* it is a resistance. The meter does not touch the surface itself. Between the surface and the second wire there is liquid, and the current needs voltage there too. This part grows in proportion to $j$, and on an axis with powers of ten a proportional part turns up at the end like a ski. With 5 ohm cm² of liquid, 1 mA/cm² costs 5 mV and 10 mA/cm² costs 50 mV. The slope over this last factor of ten is then 163 mV in place of 118, and a person who does not know it reports $\alpha = 0.36$.

There is a way to see the resistance. Do not draw one line through all points. Take the slope of each short step from point to point. For a pure Tafel line all these slopes are equal. With a resistance $R$ they grow in proportion to the current:
$$ \frac{\Delta|\eta|}{\Delta\lg|j|} \approx b + 2.303\,R\,|j|. $$ {#eq:btv-local-slope}
Draw them against the current and go back to zero current. What you find there is $b$. The two labs of this chapter use this.

*Further to the right* the supply ends. The ions do not come fast enough any more, and the voltage runs away (Chapter 9).

::: figure fig:btv-what-spoils-a-line {fig=p7-07-what-spoils-a-line width=1}
The electrode of the last figure with a resistance of 5 ohm cm² in front of it. On the left the way back bends the curve, on the right the resistance does. The straight part between them is what you may use. Computed.
:::

And there is a third trouble, which no single measurement shows. *The way to $j_0$ can be long.* Suppose you measure lead at 1 mA/cm², and $j_0$ lies nine powers of ten away. If your slope is wrong by 5 percent, you arrive at a place that is wrong by $0.05\times9 = 0.45$ powers of ten. That is a factor of 2.8 in $j_0$. And you have trusted that the line stays a line over nine powers of ten where nobody measured. Tables of $j_0$ are full of this trust. Treat such a number as a power of ten, not as a number with digits.

## The curve of a fuel cell {#sec:btv-fuel-cell}

Now to the dots from the first page [@fensterle2026]. In a fuel cell a current runs, and the voltage that remains is
$$ U = E - \text{the losses}. $$
Hydrogen gives up its electrons at one side, and oxygen takes them at the other. On platinum, hydrogen is quick. The oxygen side needs four electrons for each molecule and is slow [@quaino2014]. So we look at the whole loss as if it came from the oxygen side, plus one resistance for membrane, plates and joints together:
$$ U = U_1 - b\,\lg\frac{j}{1\ \text{A/cm}^2} - Rj. $$ {#eq:btv-fuel-cell-curve}
$U_1$ is the voltage at 1 A/cm² without the resistance.

::: figure fig:btv-slope-of-the-fuel-cell {fig=p7-07-slope-of-the-fuel-cell width=1}
The ten lowest loads. Filled dots: measured. Dashed: the best straight line, with 116 mV for a factor of ten. It misses the dots by up to 12 mV, and they lie in a bow around it. Solid: @eq:btv-fuel-cell-curve, with 82 mV for a factor of ten and a resistance of 0.058 ohm cm². It misses them by less than 3 mV. Data of [@fensterle2026].
:::

Do you see the trap in @fig:btv-slope-of-the-fuel-cell? On the first page we said that the curve begins "almost" as a straight line. If you draw a line with a ruler through ten dots, you get 116 mV. That is so close to the 118 mV of one electron with $\alpha = 0.5$ that you could write a nice report. But the dots bend. Take only the first four, and the ruler gives 94 mV. A slope that changes with every point that you add is not a slope.

With the resistance in the equation, ten dots are described by three numbers, and the residues have no large bow any more.

::: example ex:btv-from-a-fuel-cell (What does 82 millivolts say?)
The fit gives $b = \qty{82}{mV}$ at about 70 °C. What $\alpha$ is this?

*One electron with $\alpha = 1$* would give $b = RT\ln10/F$. At 343 K this is $\qty{68.1}{mV}$.

*The ratio.* $\alpha = 68.1/82 = 0.83$.

*How sure is it?* The way down of the load alone gives 86 mV and the way up 77 mV. So we say 82 ± 5 mV, and $\alpha$ between 0.78 and 0.88.

*Does the fit know anything about rest?* Go back along the line to 1.2 V, close to where a cell with hydrogen and air should stand at rest. You arrive at about 4 µA/cm². But the real cell showed only 0.95 V with no current. So the line goes through a region where the cell does something else, and this "$j_0$" is a number for comparing cells, not the traffic at rest.
:::

An $\alpha$ of 0.83 for a reaction with four electrons cannot be the place of a top between two sides. What is it then?

## The same slope, two stories {#sec:btv-two-stories}

Hydrogen shows it best. From two hydrogen ions and two electrons comes one molecule, and it does not happen in one step. Three steps are possible at a metal in acid [@quaino2014]:
$$ \ce{H+ + e- -> H}\,(\text{on the metal}), $$ {#eq:btv-volmer}
$$ \ce{H}\,(\text{on the metal}) + \ce{H+ + e- -> H2}, $$ {#eq:btv-heyrovsky}
$$ 2\,\ce{H}\,(\text{on the metal}) \ce{-> H2}. $$ {#eq:btv-recombination}
Each way to H₂ begins with the first step, and then takes the second or the third. One of them is the slowest and holds up the others. Which slope do we see?

*The first step is slow.* Then we have one electron and one hill: 118 mV for $\alpha = 0.5$.

*The second step is slow, and few places are taken.* The first step is then in balance. Its balance is a law of Nernst: the number of H on the metal grows by a factor of ten for each 59 mV. On top of this comes the hill of the slow step. The current goes with $\mathrm{e}^{-F\eta/RT}\times\mathrm{e}^{-\alpha F\eta/RT}$, so with an apparent $\alpha$ of 1.5: 39 mV.

*The second step is slow, and nearly all places are taken.* There cannot be more H than places. The first factor is gone, and the slope is 118 mV again.

*The third step is slow, and few places are taken.* It needs two H and no electron. The current goes with the square of the number: 30 mV.

::: figure fig:btv-two-slopes-two-stories {fig=p7-07-two-slopes-two-stories width=1}
Four stories for the same gas and the slope that each gives at 25 °C, with $\alpha = 0.5$ for each step that has an electron. Two different stories give 118 mV.
:::

So a slope can *exclude* a story. If you find 118 mV, the last row of @fig:btv-two-slopes-two-stories is out. But a slope cannot *choose* one. Two stories give the same 118 mV, and only another kind of experiment can tell them apart: one that counts the H on the metal, for example.

The number that you compute from a slope with @eq:btv-tafel is therefore called the *apparent* transfer coefficient. For one step with one electron it is the $\alpha$ of the hill. For all other reactions it is a slope in other clothes, and it may be larger than one.

::: check chk:reading-a-logarithm
1. At 60 °C an oxidation has a Tafel slope of 132 mV. What is $1-\alpha$?
2. You have ten points from 5 to 300 mV and fit a line through all of them against $\lg|j|$. At which end does the fit go wrong first, and in which direction does it move $j_0$?
3. Someone reports $j_0 = 2.137\times10^{-13}$ A/cm², from points between 1 and 100 mA/cm². What do you think of the digits?
4. A slope of 30 mV is measured. Which rows of @fig:btv-two-slopes-two-stories are out?
:::
