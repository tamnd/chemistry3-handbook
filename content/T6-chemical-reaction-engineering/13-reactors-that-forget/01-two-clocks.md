---
title: Two clocks
---

You look at your watch when a molecule comes into the bed, and again when it leaves. Five seconds. You look at the calendar when the catalyst is filled in, and again when it is taken out. Two years. Both times belong to the same vessel.

## How much is left {#sec:fgt-how-much-is-left}

A tube is filled with a catalyst. The reaction is of first order, and the fresh catalyst has $k\tau = 3.0$. (These numbers are invented, and so are all other numbers of this plant.) So on the first day $1 - e^{-3.0} = 0.950$ of the feed reacts.

A hundred days later somebody takes out a spoonful of the grains and measures them in the laboratory. At the same temperature and in the same gas they do half of what they did when they were new. We write this as a number.

::: definition def:fgt-activity (Activity of a catalyst) {lean="none: a definition"}
The *activity* $a$ of a catalyst at a time $t$ is its rate divided by the rate of the fresh catalyst, in the same gas and at the same temperature:
$$ a(t) = \frac{\text{rate now}}{\text{rate when fresh}} . $$
Fresh catalyst has $a = 1$. It has no unit.
:::

The letter $a$ was the surface in a cubic metre in Chapter 12. Here it is the activity, up to the end of Section 13.3. It is also not the activity of a solution, which corrects a concentration.

So the rate constant of the old catalyst is $a\,k$. For our spoonful, $a = 0.50$.

Why did it fall? The next section opens the grain and looks. First we need only *how* it falls. The simplest guess is the one that you know from radioactive atoms and from medicines in the blood: in each day the same share of what is still there gets lost.

::: definition def:fgt-deactivation (Deactivation) {lean="none: a definition"}
**Catalyst deactivation** is the loss of activity while the catalyst works. The simplest law for it is
$$ a(t) = e^{-k_\mathrm{d}\,t} = \left(\tfrac{1}{2}\right)^{t/t_{1/2}}, $$ {#eq:fgt-fading}
where $k_\mathrm{d}$ is the *deactivation constant*, in 1/day, and $t_{1/2} = \ln 2/k_\mathrm{d}$ is the half-life of the catalyst.
:::

This law is a guess that often fits for a while. It is no law of nature. In a power station that cleans its smoke with a catalyst, a fifth of the activity was gone after 14,000 hours, that is 1.6 years. The plant needs a change when 50 to 60 percent is gone. With the same share in each year, that would take 5 to 7 years. The source gives 3 to 4 [@argyle2015]. So there the later part goes faster than the first. A catalyst that dies from coke often does the opposite, fast at first and slower afterwards. *Fit the law to the first hundred days, and do not trust it for the last hundred.*

## The slow clock stands still for a molecule {#sec:fgt-stands-still}

Now two times are at work. A molecule stays for $\tau = \qty{5}{s}$. The catalyst has a half-life of 100 days.

::: figure fig:fgt-two-clocks {fig=t6-13-two-clocks width=1}
One vessel, two clocks. The hand on the left goes round once while a molecule is inside. The hand on the right needs a hundred days for half of its way. In between lies a factor of 1.7 million.
:::

One hundred days are $8.64\times10^{6}$ s. That is 1.7 million stays of a molecule (@fig:fgt-two-clocks). How much activity gets lost during one stay? $\ln 2\times 5/(8.64\times10^{6})$, or $4\times10^{-7}$ of it. No instrument would see that.

So for each molecule the catalyst is as good as unchanging. You can use the equation of the tube as you learned it. You put in the activity *of that day*. On the next day you do it again, with the activity of the next day. This is the main tool of the chapter. Each day is steady, and the days are different.

$$ X(t) = 1 - e^{-a(t)\,k\tau} \qquad\text{(tube)}, \qquad X(t) = \frac{a(t)\,k\tau}{1 + a(t)\,k\tau} \qquad\text{(tank)} . $$ {#eq:fgt-conversion-of-the-day}

*When does it go wrong?* When the two clocks come near each other. In the cracking of heavy oil a grain is black after seconds, and the oil stays for seconds, too. Then a molecule at the entrance and one at the exit do not meet the same catalyst, and you must follow the grains and the gas together. This is why that plant needs the circle of @sec:bds-circle.

## A hundred days {#sec:fgt-a-hundred-days}

::: example ex:fgt-a-hundred-days (Half the activity, half the product?)
*The question.* Our tube starts with $k\tau = 3.0$, and its half-life is 100 days. What is the conversion on day 100? How much of the product is lost?

*The activity.* After one half-life $a = 0.50$.

*The conversion.* $a\,k\tau = 0.50\times3.0 = 1.5$, and $X = 1 - e^{-1.5} = 0.777$.

*The loss.* The product fell from 95.0 to 77.7, by 18 percent. The activity fell by 50 percent.

*Look back.* The curve of the tube is flat at high conversion. On the first day the back part of the bed had little to do, for the molecules were already gone when they arrived. Now it gets work. *A bed has a reserve, and you do not see it until it is needed.* On day 200 the reserve is gone: $a = 0.25$, and $X = 0.528$.
:::

::: figure fig:fgt-fall-of-x {fig=t6-13-fall-of-x width=1}
Three tubes with the same half-life of 100 days. Only the amount of catalyst differs, so that they start with $k\tau$ = 1, 3 and 6. The activity falls in the same way in all three. A model.
:::

@fig:fgt-fall-of-x shows three plants whose catalyst dies at the same speed. The one with much catalyst looks healthy on day 100, with 0.950. The one with little has fallen from 0.632 to 0.393. If you saw only the conversions, you would say that the third plant has a bad catalyst. It has the same one.

So the conversion of a full bed is a poor thermometer for its health. This has bitten many people who compare catalysts. Two samples are tried for a day, both give 99 percent, and both look steady. The one may have lost half of its places in this time. *Test a catalyst at a low conversion, where nothing is hidden.* It is the same advice as in @sec:pel-small-enough, for a different reason.

On screen you can set the half-life yourself.

::: figure fig:fgt-half-life-slide {fig=t6-13-half-life-slide width=1 interactive=fgt-half-life-slide}
Activity and conversion of a tube on each day of a year. On screen two sliders change the half-life and the amount of catalyst. In print the half-life is 100 days, and $k\tau$ is 3.0 at the start. A model.
:::

## A tank hides it even better {#sec:fgt-tank-hides}

Take a stirred tank that also starts with 0.950. It needs $k\tau = 19$, for $19/20 = 0.95$. On day 100 it has $9.5/10.5 = 0.905$, and on day 200 still 0.826. Compare that with 0.777 and 0.528 of the tube.

Is a tank the better vessel for a dying catalyst, then? Look at what you paid. The tank holds 6.3 times as much catalyst for the same work on the first day. You bought the reserve at the start. In the tank all of it works all the time, but at the poor concentration of the outflow, as @sec:tnk-two-areas has shown with two areas. With the same amount of catalyst the tube is ahead on each day of the year. In the test of this volume, $k\tau = 2$, the tube falls from 0.865 to 0.632 when half of the activity is gone, and the tank from 0.667 to 0.500.

::: figure fig:fgt-check-same-half-life {fig=t6-13-check-same-half-life width=1}
Two plants, P and Q, on day 0 and on day 100. Both are tubes with a reaction of first order. The numbers are invented.
:::

::: check chk:two-clocks
1. Which plant of @fig:fgt-check-same-half-life has the catalyst that dies faster? Compute $k\tau$ for both days first.
2. A catalyst has $a = 0.25$ after 60 days, and @eq:fgt-fading holds. What is the half-life?
3. A grain lives for 4 s, and the gas is in the vessel for 3 s. May you compute with one activity for the whole bed?
:::
