---
title: Add and Read Backwards
---

You have one soup, you do not know what is in it, and there is no second soup without dye. The ruler from the water does not fit. Then let the soup make its own ruler.

## The soup is its own ruler {#sec:cal-additions}

Take five equal portions of the soup. The first one stays as it is. To the others you add 1, 2, 3 and 4 mg/L of dye, and you fill all five up to the same volume. Now each glass has the same soup in it, and so the same partner, and each dye molecule is dimmed in the same way. You read them:

| Added, mg/L | 0 | 1 | 2 | 3 | 4 |
| --- | --: | --: | --: | --: | --: |
| Signal | 0.080 | 0.120 | 0.160 | 0.200 | 0.240 |

One milligram more in a litre gives 0.040 more. This is the slope *in this soup*, and nobody had to tell it to you. The first glass gives 0.080 with nothing added. So how much dye must be in it already? As much as gives 0.080 at this slope, and that is 2.0 mg/L.

On paper it looks even nicer. Draw the line and let it run on to the left, down to where the signal would be zero (@fig:cal-run-back). It meets the axis at $-2.0$. You would have to take away 2.0 mg/L until nothing is left.

::: figure fig:cal-run-back {fig=a1-11-run-back-to-zero width=1}
Standard additions. The line through the five glasses runs back to the axis. The distance from zero to the crossing is the amount that was there at the beginning.
:::

::: definition def:cal-standard-addition (Standard addition) {lean="none: a definition of a word, with nothing to prove"}
A **standard addition** is a known amount of the substance that you measure, put into a portion of the sample itself. In the *method of standard additions* several portions get different additions, and the line through their signals gives both the slope in this matrix and the amount in the sample.
:::

Why is the result right, although the soup dims the signal? Not because the additions repair anything. The soup goes on dimming. The trick is that it dims the added dye and the old dye by the same factor, and the factor falls out.

::: law law:cal-additions-meet-the-axis (Additions meet the axis at the amount) {evidence=lab:cal-the-blue-unknown}
A sample holds the concentration $c_0$ of a substance. The signal is proportional to the total concentration, with a slope $k$ that is the same in all portions. Then the line of the signal against the added concentration $x$ meets the axis at $x = -c_0$, whatever $k$ is.
:::

::: derivation der:cal-crossing (Why the slope does not matter)
1. A portion with the addition $x$ holds $c_0 + x$ in all. Its signal is $S = k\,(c_0 + x)$.
2. This is a line in $x$ with the slope $k$ and the height $k c_0$ at $x = 0$.
3. It is zero when $k\,(c_0 + x) = 0$. Since $k$ is not zero, $x = -c_0$.
:::

::: lean der:cal-crossing
**A computer checked this.** Lean checked that the line meets the axis at $-c_0$ and nowhere else, for each slope $k$ that is not zero. It also checked that two portions with different additions are enough: their two signals give $c_0$, and $k$ is not needed. That the signal is proportional to the total concentration, with the same $k$ in all portions, went in as it is. Only your experiment can test that.
:::

@fig:cal-additions-slider lets you see it. You make the soup thicker, the line gets flatter and flatter, and the crossing does not move.

::: figure fig:cal-additions-slider {fig=a1-11-additions-slider interactive=additions-slider width=1}
Three soups with the same 2.0 mg/L of dye. Each one dims the signal in another way, and all lines meet at one point. In the web edition you change the soup with a slider.
:::

::: example ex:cal-additions (The soup, with a bar)
The best line through the five points has the slope 0.040 L/mg and the height 0.080. The points of this instrument scatter with 0.0012. What is the result, and how good is it?

*The value.* $c_0 = 0.080/0.040 = 2.00$ mg/L. The water line had said 1.60.

*The bar.* We read back at the height zero, and nobody measured this height, so the term $1/M$ is absent. The mean of the additions is 2, $S_{cc} = 4 + 1 + 0 + 1 + 4 = 10$, and the crossing is 4 away from the mean:
$$ u = \frac{\qty{0.0012}{}}{\qty{0.040}{}}\sqrt{\frac{1}{5} + \frac{4^2}{10}} = \qty{0.030}{} \times \qty{1.34}{} = \qty{0.040}{}\ \mathrm{mg/L} . $$

*Is it sensible?* The bar is longer than the one from the water line, 0.028 mg/L. The crossing lies outside the points, and there the band is wide. You pay with a longer bar, and you get rid of an error of 0.40.
:::

How large should the additions be? If the last one is only as large as what is in the soup, the bar is 0.058 mg/L. With twice as much it is 0.040, and with four times as much 0.031. Twice is a good plan. Far above that the line may bend, or the partner may run out.

There is a price. A water line serves forty soups, and here each soup needs five glasses of its own. So make the test with one addition first. If it finds 100 percent, stay with the water.

## What additions cannot mend {#sec:cal-additions-fail}

The proof has three conditions, and each of them can fail.

**The signal must be proportional.** If the soup has a colour of its own, it adds 0.020 to every glass. The line moves up, its slope is unchanged, and the crossing goes from $-2.0$ to $-2.5$. Now the result is 25 percent too large, with a line on which every point sits well (@fig:cal-additions-fail). *Additions mend a tilt and not a shift.* You need a blank for the shift, as before.

::: figure fig:cal-additions-fail {fig=a1-11-what-additions-cannot-mend width=1}
A background of 0.020 in each glass. The line is as straight as before, and the crossing has moved by a quarter.
:::

**The line must be straight, all the way down.** You read at a place where you have no points, and we said in @sec:cal-where that this is dangerous. Here we do it on purpose, because we know one thing about that place: without any dye there is no signal of the dye.

**The new dye must behave like the old one.** What you add has been in a clean bottle. What is in the soup may sit inside a piece of carrot, and the light never meets it. The addition does not see that. So give the added dye time to find the partner, and bring the sample into a clear solution first (Chapter 2).

One more thing belongs here, because it is so easy to forget. Each addition brings some liquid with it. If you do not fill all portions to the same volume, the last glass is thinner than the first. @exr:cal-volume-grows shows what this costs.

## A runner at your side {#sec:cal-runner}

Some errors are different in each glass. A little of the sample stays in the funnel. The syringe draws 4 percent less this time. The flame flickers. Additions do not help against this, because each portion has its own bad luck.

Think of a runner. Is she in good form today? The time by itself does not say it, because there is wind. But if a friend runs beside her, a friend whose speed she knows, both run in the same wind. The difference between them tells her more than the clock (@fig:cal-runner).

::: figure fig:cal-runner {fig=a1-11-runner-at-your-side width=1}
Two substances go the same way and lose the same share. The amounts at the end say little, and their ratio says what the ratio was at the start.
:::

::: definition def:cal-internal-standard (Internal standard) {lean="none: a definition of a word, with nothing to prove"}
An **internal standard** is a second substance that is not in the sample by nature. You add the same known amount of it to every sample and every standard, as early as possible, and you use the *ratio* of the two signals in place of one signal.
:::

::: example ex:cal-internal (Fifteen percent on the floor)
A glass with 5.0 mg/L of the dye and 5.0 mg/L of a second dye gives the signals 0.250 and 0.200. Later, a sample gets 5.0 mg/L of the second dye at the beginning. Then it is filtered and moved from cup to cup, and 15 percent of the liquid is lost and replaced with water. At the end the signals are 0.170 and 0.170. How much of the first dye was in the sample?

*The factor.* At equal concentrations the first dye gives $0.250/0.200 = 1.25$ times the signal of the second.

*The sample.* The ratio of its signals is $0.170/0.170 = 1.00$. So the ratio of the concentrations is $1.00/1.25 = 0.80$, and $c = 0.80 \times 5.0 = 4.0$ mg/L.

*Is it sensible?* Without the friend you would have said $0.170/0.050 = 3.4$ mg/L, and this is 15 percent too low. The loss has hit both signals with the same factor 0.85, and the ratio did not move.
:::

@fig:cal-ratio-stays shows ten runs of such a method. The single signals jump by several percent, and the ratio stays nearly level.

::: figure fig:cal-ratio-stays {fig=a1-11-ratio-stays width=1}
Ten runs of one sample. The two signals jump together, because in each run a different share is lost. Their ratio scatters by 0.6 percent. Simulated.
:::

It works only with the right friend. She must run in the same wind. The second substance has to be like the first in everything that can happen on the way: it must dissolve, stick, evaporate and pass a filter in the same way. And in one thing it must be different, or the instrument could not tell the two apart. The best friend is the same molecule with a few heavier atoms in it, for an instrument that weighs molecules. Volume A3 has such instruments. And if the substance is in the sample already, it is the wrong friend, because then you do not know how much of it there is.

::: check chk:cal-which-way
@fig:cal-check-which-way describes three samples. Choose a way for each one: the line made in water, standard additions, or an internal standard. Give the reason in one sentence.
:::

::: figure fig:cal-check-which-way {fig=a1-11-check-which-way width=1}
For the check. Three samples and what is known about them.
:::

All of our samples gave a signal so far. What do you say when there is hardly any?
