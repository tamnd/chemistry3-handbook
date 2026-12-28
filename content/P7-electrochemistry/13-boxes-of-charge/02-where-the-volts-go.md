---
title: Where the volts go
---

You have a cell with good numbers on paper. You join a lamp, and the voltage falls. You join a second lamp, and it falls again. Which part of the cell takes these volts?

## Three chapters in one curve {#sec:pwr-one-curve}

A current through a cell has to do three things in a row. Charge must *step* across a border at each electrode. It must *walk* through the liquid or the wall between them. And fresh partners must *come* to the border from far away. You know the price of each one.

::: figure fig:pwr-three-losses {fig=p7-13-three-losses width=1}
A working cell three times. Above: what you see. Middle: the places where volts stay behind. Below: the shape of each loss when the current grows. A sketch.
:::

- *The step* is quick to cost. The first small current takes hundreds of millivolts, and then each factor of ten takes the same again (@law:btv-tafel).
- *The walk* is the honest part. Twice the current costs twice the volts (Chapter 1).
- *The way* costs nearly nothing for a long time. Then the partner at the metal runs out, and the price has no end (@sec:way-lack).

::: law law:pwr-three-losses (Three losses) {lean="none: a law of nature; it is the definition of the losses with the conservation of charge"}
A cell with the voltage at rest $E$ that gives the current $I$ has at its ends the voltage
$$ U = E - \eta_\text{step} - IR - \eta_\text{way}. $$ {#eq:pwr-three-losses}
All three losses are positive numbers here. $\eta_\text{step}$ holds the crossings at both electrodes, $R$ is the resistance of everything between them, and $\eta_\text{way}$ is the price of a lack of partners.
:::

When you charge the cell or run it backward, all three change their side. Then $U = E + \eta_\text{step} + IR + \eta_\text{way}$. You get less than $E$ and you pay more than $E$, whichever way you go.

Be careful with one word. A *loss of volts* is no loss of electrons. The same current runs through the step, the wall and the wire. What gets lost on the way is energy for each electron, and it becomes heat (@law:ent-heat-of-a-cell).

## Taking a curve apart {#sec:pwr-take-apart}

Now to the dots of a real cell. A laboratory in Germany measured a stack of ten fuel cells at fifteen loads [@fensterle2026]. In Chapter 7 we fitted the first ten loads with a logarithm and a resistance, @eq:btv-fuel-cell-curve. The last five fell below the curve. Now you know a third loss, so we can take all of them.

We need the price of the way for a slow step.

::: derivation der:pwr-price-of-the-way (The way behind a slow step) {lean="none: Tafel's law with the concentration at the metal"}
*What is left at the metal.* At the current density $j$ the partner at the metal has the share $1 - j/j_\mathrm{lim}$ of its full concentration, from @eq:way-straight with @eq:way-limit.

*A slow step is proportional to it.* With less partner, the same push gives a current that is smaller by this factor.

*Hold the current.* So the push must be as large as for a current $j/(1 - j/j_\mathrm{lim})$ with full concentration. By Tafel's law this costs in addition
$$ \eta_\text{way} = b\,\lg\frac{1}{1 - j/j_\mathrm{lim}}. $$ {#eq:pwr-way}
:::

Here $b$ is the slope of the step, the volts for a factor of ten. If the step were at rest, the number before the logarithm would be smaller, see @eq:way-lack. The whole curve is then
$$ U = U_1 - b\,\lg\frac{j}{1\ \text{A/cm}^2} - Rj - b\,\lg\frac{1}{1 - j/j_\mathrm{lim}}. $$ {#eq:pwr-whole-curve}

::: example ex:pwr-fit (Four numbers for fifteen dots)
*Two losses first.* A fit of @eq:btv-fuel-cell-curve to all fifteen loads gives
$$ U = \qty{0.763}{} - \qty{0.0756}{}\,\lg j - \qty{0.0674}{}\,j, $$
with $U$ in volts and $j$ in A/cm². It misses the dots by up to 4.6 mV.

*Three losses.* @eq:pwr-whole-curve gives $U_1 = \qty{0.751}{V}$, $b = \qty{84}{mV}$, $R = 0.034$ ohm cm² and $j_\mathrm{lim} = 2.41$ A/cm². The largest miss is now 3.2 mV.

*The parts at 1.80 A/cm².* At rest a cell with hydrogen and air at 70 °C should have 1.18 V. We measured 0.617 V, so 0.562 V are missing:

- the way: $0.0843\,\lg\bigl(1/(1 - 1.80/2.41)\bigr) = \qty{0.050}{V}$;
- the resistance: $0.0343\times1.80 = \qty{0.062}{V}$;
- the step: the rest, 0.450 V.
:::

::: figure fig:pwr-stack-of-losses {fig=p7-13-stack-of-losses width=1}
The curve of a fuel cell with its parts. Dots: measured, mean of the way down and up. Lines: @eq:pwr-whole-curve. Each band is one loss, counted down from 1.18 V. Data: Fensterle and others, 2026, CC BY 4.0 [@fensterle2026]; means and fit are ours.
:::

Most people guess that the resistance is the main loss, because they know the law of Ohm. @fig:pwr-stack-of-losses says something else. The step leads everywhere, from the first dot to the last one. At 0.033 A/cm² it has already taken 0.304 V, and the other two together less than two millivolts. A part of the step was gone before any current flowed: at rest the stack showed only 0.955 V (@lab:btv-logarithm-in-a-fuel-cell).

::: figure fig:pwr-volts-in-a-row-again {fig=p7-13-volts-in-a-row-again width=1}
**Where are the volts?** The same cell at three currents. Each row is 1.18 V long, and each block is one part of it. Computed from the fit.
:::

But *leads* and *grows* are two things. Between 0.9 and 1.8 A/cm² the step takes 26 mV more, the resistance 31 mV and the way 34 mV. An engineer who wants a better cell at a high current must look at the growth, too. A better catalyst moves the whole curve up. A thinner wall makes it less steep.

## How good is the fit? {#sec:pwr-left-over}

A curve with four free numbers can follow many dots. So look at what it leaves over.

::: figure fig:pwr-fit-and-left-over {fig=p7-13-fit-and-left-over width=1}
Measured minus computed for the fifteen loads. Open squares: two losses. Filled dots: three losses. The scatter of one reading is less than half a millivolt. Computed from the data of [@fensterle2026].
:::

The misses in @fig:pwr-fit-and-left-over are small, and they are no noise. The readings scatter by less than half a millivolt, and the misses run in a bow. So the cell does something that the equation does not know. It had more air for each ampere at the four smallest loads, and a wall that is damp in one hour can be drier in the next. It also does not remember well: on the way up its voltage was up to 14 mV lower than on the way down, and we use the mean.

This is the state of every good fit: *consistent with* three losses, and no proof of them. Another formula with the same shape would do as well. The fit without a ceiling is nearly as good on these dots, and the two disagree about the next ones. @lab:pwr-where-the-volts-go lets you see which of the numbers you may keep.

::: figure fig:pwr-fuel-cell-dial {fig=p7-13-fuel-cell-dial width=1 interactive=fuel-cell-losses}
One change at a time. The thick line is the fuel cell of the text. A ten times faster step lifts the whole line. Half the resistance turns it. A lower ceiling bends its end. Computed.
:::

## Two questions to every cell {#sec:pwr-two-questions}

You can ask the same two questions of any cell that disappoints you. *Where are the volts?* A curve and a spectrum tell you. In a spectrum the walk, the step and the way stand side by side, because they need different times (@sec:imp-read-the-circle). *Which part is slow?* Change one thing and look. Stirring helps only the way. Warmth helps all three. A finer powder helps the step.

::: figure fig:pwr-step-line-way {fig=p7-13-step-line-way width=1}
Three parts, three signs. How each one shows itself in a curve, in a spectrum, and when you change something.
:::

::: figure fig:pwr-check-which-loss {fig=p7-13-check-which-loss width=1}
For the check question. The grey line is the same cell each time. In P, Q and R one thing was changed.
:::

::: check chk:where-the-volts-go
1. In @fig:pwr-check-which-loss, what was changed in P, in Q and in R: the step, the walk or the way?
2. A cell loses 0.30 V at 0.1 A/cm² and 0.40 V at 1 A/cm². Can this be a pure resistance? Can it be a pure step?
3. A battery gives 1.45 V at a small current. You double its area and keep the current. Which of the three losses get smaller?
4. You draw a current at 95 percent of the ceiling. How much does the way cost with $b = \qty{84}{mV}$? And at 99 percent?
:::
