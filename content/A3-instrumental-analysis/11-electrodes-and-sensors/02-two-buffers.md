---
title: Two Buffers
---

## A line needs two points {#sec:sen-zero-and-slope}

@law:sen-slope has two numbers that you cannot know from a book: the constant $K$ and the true slope of *this* stick on *this* day. Two solutions with a known pH give both. In A1 you did it with a pen (@sec:elc-two-points). Here we ask what the scale is worth.

::: example ex:sen-two-buffers (Two buffers and a cup)
At 25 °C a stick gives 0.0 mV in the buffer with pH 7.00 and 177.5 mV in the buffer with pH 4.00. In a third cup it gives $-88.0$ mV.

*Slope:* $177.5/3.00 = 59.17$ mV for one unit of pH. This is the perfect value.

*The cup:* $7.00 + 88.0/59.17 = 8.49$.

*How good is it?* The cup lies *outside* the two buffers. Between 7.00 and 8.49 nobody has looked. We have only laid the ruler on.
:::

::: figure fig:sen-two-buffers-one-line {fig=a3-11-two-buffers-one-line width=1 interactive=make-the-scale}
Two buffers, one line and one cup, a model. The band shows where the line can lie when each reading is uncertain by 1 mV, and it is drawn ten times too wide. It is narrow between the buffers and gets wider outside. On the screen you move the two readings and see what the cup is said to have.
:::

## How wide is the line? {#sec:sen-width-of-the-line}

Every reading trembles. Say that each of the three readings has a standard uncertainty of 1 mV. How uncertain is the pH?

Three things add up: the reading in the cup, the reading in the first buffer and the reading in the second one. Call $t$ the place of the cup between the buffers. It is 0 at the first, 1 at the second and one half in the middle. The line at the place $t$ is made of $(1-t)$ parts of the first reading and $t$ parts of the second. Independent uncertainties add as squares, so
$$ u(\text{pH}) = \frac{u}{S}\sqrt{1 + (1-t)^2 + t^2} . $$ {#eq:sen-width}
Here $u$ is the uncertainty of each reading and $S$ the slope.

| pH of the cup | $t$ | $u(\text{pH})$ for 1 mV |
| ---: | ---: | ---: |
| 4.00 | 1 | 0.024 |
| 5.50 | 0.5 | 0.021 |
| 7.00 | 0 | 0.024 |
| 8.49 | −0.5 | 0.032 |
| 10.00 | −1 | 0.041 |

In the middle the scale helps you a little: the cup itself makes most of the error. Far outside, the errors of the buffers grow with a long arm. So the rule of every laboratory, "put the sample between the standards", is no habit. It is this root. Is the cup at 8.5? Then take the buffers 7 and 10.

A third buffer does one more thing, and this is worth more than a narrow line. Two points *always* lie on a straight line. Three points can say no.

## Old glass {#sec:sen-old-glass}

A new stick has nearly the perfect slope. With the years it loses some of it: the skin dries out, or fat and protein sit on it.

::: figure fig:sen-old-and-new-electrode {fig=a3-11-old-and-new-electrode width=1}
Three sticks with the slopes 100, 95 and 85 percent, a model. All were set in the buffer with pH 7.00. In lemonade they differ by half a unit, if the meter is not told about the slope.
:::

Take the stick with 85 percent. If you set it with one buffer only, the meter believes in 59.16 mV. In the lemonade it then shows $7.00 - 0.85 \times 3.90 = 3.69$ and not 3.10. With two buffers the line is right again, also for the old stick. A bad slope that is *known* does little harm. It makes $S$ in @eq:sen-width smaller, and so the error a little larger.

That is a pattern of this volume. An instrument does not have to be perfect. You have to know it.

## Warm and cold {#sec:sen-warm-cup}

There is a temperature in @eq:sen-slope. The slope is 55.19 mV at 5 °C and 61.54 mV at 37 °C.

::: figure fig:sen-warm-and-cold {fig=a3-11-warm-and-cold width=1}
The perfect line at three temperatures. All three meet at the pH of the liquid inside, here 7.00. Far from it the difference grows.
:::

::: example ex:sen-warm-cup (A warm cup)
A meter was set at 25 °C. A cup at 37 °C gives 177.5 mV. The meter shows 4.00. What is right?

At 37 °C one unit is 61.54 mV, so the cup is $177.5/61.54 = 2.88$ units below 7.00. The pH is 4.12.

*Which box?* The glass did its work well. The *number* was made with a wrong scale. This is why most sticks have a thermometer inside, and why you wait until it has the temperature of the cup.
:::

## The way back is a power {#sec:sen-back}

Up to now we have stayed with the pH, and an error of 0.02 sounds small. For other ions nobody wants a logarithm. A label on a bottle says 48 milligrams of calcium, and not "pCa 2.9". So you must go back from the voltage to the amount, and there the logarithm sends its bill.

::: derivation der:sen-four-percent (Why a millivolt costs four percent) {lean="none: a logarithm and its slope"}
*The law, turned round.* From @eq:sen-slope it follows that $\ln a = zF(E - K)/RT$.

*A small change.* When $E$ changes by $\delta E$, then $\ln a$ changes by $zF\,\delta E/RT$. For small changes the change of $\ln a$ is the *relative* change of $a$:
$$ \frac{\delta a}{a} = \frac{zF}{RT}\,\delta E = z \times \frac{\delta E}{\qty{25.7}{mV}} \quad\text{at 25 °C.} $$

*What it says.* One millivolt is $1/25.7 = 3.9$ percent for each charge. The amount itself has dropped out. It is the same bill for sea water and for rain.
:::

::: example ex:sen-one-millivolt (One millivolt)
For an ion with one charge the exact factor is $10^{1/59.16} = 1.040$, so 4.0 percent. For two charges it is $10^{1/29.58} = 1.081$, so 8.1 percent.
:::

This answers the first part of the prediction. The soup is wrong by 4 percent. A stick that repeats to 1 mV gives amounts to 4 percent at best, and no longer display helps. For many questions this is enough. For a label it often is not. Then one uses the electrode to find an end point (@sec:elc-gran), or takes another instrument.

::: check chk:sen-which-buffers
Use @fig:sen-check-which-buffers. A cup was read with the scale of the figure.

1. What does the scale say about the cup? Which pH?
2. Why is this number weaker than one at pH 5?
3. Which third buffer would you take, and which two things does it tell you?
4. The stick is old and has 90 percent of the slope. Is the number for the cup wrong?
:::

::: figure fig:sen-check-which-buffers {fig=a3-11-check-which-buffers width=1}
For @chk:sen-which-buffers. Two buffers and a cup, a model.
:::

**If it were not there.** What does a pH stick show in pure water? It shows a number, and the number walks. There is hardly an ion in the cup that could carry the tiny current, and a trace of the last sample or of the air decides. An electrode has no zero that it can rest on. A logarithm of nothing does not exist.
