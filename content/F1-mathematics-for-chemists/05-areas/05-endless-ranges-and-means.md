---
title: Endless ranges, and means
---

The current that puts copper on the net falls and falls, and by the formula it never becomes zero. It would run for a day, a year, for ever. Yet the charge never got past 300 C. How can something that never stops add up to a finite amount?

Cut the time into half-lives. In the first one the height falls from 1 to 1/2. In the second one it falls from 1/2 to 1/4. This is the same piece of curve once more, at half the height. So its area is half as large. The third piece has half of that, and so on, as in @fig:are-endless-tail.

::: figure fig:are-endless-tail {fig=f1-05-endless-tail width=0.85}
The area under a decay, cut at each half-life. Every piece has half the area of the piece before it. The numbers are parts of the whole area.
:::

Now fill a glass in this way. Pour in half of what fits, then half of the space that is left, then half of that. You never stop pouring, and the glass never runs over.

## An end that goes away {#sec:are-endless}

For writing this down, stop at some end $b$ first. By @eq:are-exp

$$ \int_0^{b} \mathrm{e}^{-kt}\,\mathrm{d}t = \frac{1 - \mathrm{e}^{-kb}}{k}. $$ {#eq:are-up-to-b}

Then push the end further out. The term $\mathrm{e}^{-kb}$ goes to zero, and one number is left. This number is what we mean by an area with an endless range:

$$ \int_0^{\infty} \mathrm{e}^{-kt}\,\mathrm{d}t = \frac{1}{k}. $$ {#eq:are-endless}

The sign $\infty$ is no time at which you could read a clock. It says "push the end out as far as you like, and see where the area goes". For the current $k$ is $1/\tau$, so the area is $\tau$ = 600 s. Times 0.50 A this is the 300 C.

Does every curve that goes to zero have a finite area? Look at $1/x$. From 1 to $b$ its area is $\ln b$. From 1 to 10,000 this is 9.2, and it goes on climbing, slowly and without an end. For $1/x^2$ the area is $1 - 1/b$. It comes as near to 1 as you like and never gets past it. @fig:are-finite-or-not has both.

::: figure fig:are-finite-or-not {fig=f1-05-finite-or-not width=1}
Left: the curves $1/x$ and $1/x^2$. Both go to zero. Right: their areas from 1 up to $b$, with $b$ on a logarithmic axis. One area climbs for ever, and the other one stops at 1.
:::

So it is not enough that a curve falls to zero. It must fall fast enough.

Nature has uses for both. The pull between a positive and a negative ion falls as $1/r^2$ with their distance. So the work of taking them apart is finite, however far you go, and a table can give one number for it. If the pull fell only as $1/r$, no work in the world would part them. The gas of @sec:a-small-table is such a case. Its pressure falls as $1/V$, and on paper, with an endless cylinder and an endless bath, it would give work without a limit.

## The mean is a height {#sec:are-mean}

At the start of this chapter somebody wanted to multiply. Heat capacity times the change of temperature, and the job is done. We said no, because the heat capacity does not stay the same. But is there *one* number with which the multiplication would come out right?

There is. Think of the area under the curve as water in a narrow tank. Let it settle. The hills sink, the valleys fill, and the surface comes to rest at one height. The width is the same and the area is the same. This height is the mean.

::: definition def:are-mean (The mean of a curve) {lean="none: a definition, with nothing to prove"}
The mean of a quantity $f$ from $a$ to $b$ is the height of the rectangle that is as wide as the way from $a$ to $b$ and has the same area as the curve:
$$ \bar f = \frac{1}{b - a}\int_a^b f\,\mathrm{d}x. $$ {#eq:are-mean}
:::

Say "f bar". This is the mean that you know, the sum over the number. Take a reading on each of $n$ strips. Then the sum of the readings times $\Delta x$ is the area, $n\,\Delta x$ is the width, and $\Delta x$ cancels.

::: example ex:are-mean-ice (One number for the ice)
From 20 K to the melting point the ice takes 5369 J, and the way is 253.15 K:
$$ \bar C_p = \frac{\qty{5369}{J}}{\qty{253.15}{K}} = \qty{21.2}{J/K}. $$
With this number the friend from the opening can multiply. The mean of the two *ends* was 19.9 J/K, and it is a different thing. It is right only for a straight line. The curve of the ice bulges above that line. @fig:are-mean-as-height has the tank for the ice.
:::

::: figure fig:are-mean-as-height {fig=f1-05-mean-as-height width=0.85}
The heat capacity of the ice, and the rectangle with the same area. What lies above the line at 21.2 J/K fills up what is missing below it.
:::

The number 21.2 holds for this way and for no other one. For the way from 200 K to 273 K the mean is 33.0 J/K. A table that prints "the" heat capacity of a substance has in truth a mean, or the value at one temperature, and a good table says which.

## How long does a nucleus live? {#sec:are-mean-life}

In @sec:the-rules a hospital had technetium-99m. Half of its nuclei have dropped to their lower state after 6.0067 hours [@lnhb]. Some do it in the first second, and some are still there the next day. How long does such a nucleus last on the average?

You can guess "six hours" now, or "twelve, because the other half needs as long again". Both are wrong, and it is worth a minute to see why.

Take twenty nuclei. For each one draw a bar as long as its life, and stack the bars with the longest at the bottom, as in @fig:are-stack-of-lives. The mean life is the total length of all bars divided by twenty. And now look at the ends of the bars. At any time $t$, the height of the stack is the number of nuclei that are still there. The ends of the bars *are* the decay curve.

::: figure fig:are-stack-of-lives {fig=f1-05-stack-of-lives width=0.85}
Twenty lives as bars, the longest at the bottom. The bars are drawn as the decay law expects them, not from a measurement. The curve is the number of nuclei that are left, and the area under it is the sum of all lives.
:::

So the sum of all lives is the area under the curve $N = N_0\,\mathrm{e}^{-kt}$. By @eq:are-endless it is $N_0/k$, and for each nucleus this is $1/k$.

::: definition def:are-mean-life (Mean life) {lean="none: a definition, with nothing to prove"}
The **mean life** $\tau$ of something that decays with the rate constant $k$ is the mean of the times that its members last:
$$ \tau = \frac{1}{k}. $$ {#eq:are-mean-life}
:::

You have met it already. The $\tau$ of the current was this $1/k$. After one mean life $\mathrm{e}^{-1}$ is left, 37 percent. And with the half-life, for which $\mathrm{e}^{-k t_{1/2}} = 1/2$, it goes like this:
$$ t_{1/2} = \frac{\ln 2}{k} = \qty{0.693}{}\,\tau. $$ {#eq:are-half-and-mean}

::: example ex:are-life (Technetium-99m)
The half-life is 6.0067 h, so
$$ \tau = \frac{t_{1/2}}{\ln 2} = \frac{\qty{6.0067}{h}}{\qty{0.6931}{}} = \qty{8.67}{h}. $$
The mean life is 44 percent longer than the half-life. The rectangle in @fig:are-mean-life is as wide as the mean life. A few nuclei last far longer than the rest, and they pull the mean up. They do not pull up the half-life, because it only counts how many are gone.
:::

::: figure fig:are-mean-life {fig=f1-05-mean-life width=0.85}
The nuclei of technetium-99m that are left, and a rectangle with the same area. All nuclei would have the same total life if each one lasted 8.67 hours and then dropped.
:::

Do you trust the bars? Here is the same result in the way that a textbook writes it. It also shows a trick for areas under a product.

::: derivation der:are-mean-life (The mean life as a sum over lives)
1. Between $t$ and $t + \mathrm{d}t$ the number of nuclei that go is $k N\,\mathrm{d}t = k N_0\,\mathrm{e}^{-kt}\,\mathrm{d}t$. This is the rate law.
2. Each of them has lived for the time $t$. Add up all these lives and divide by the number of nuclei, $N_0$:
$$ \tau = \int_0^\infty t\,k\,\mathrm{e}^{-kt}\,\mathrm{d}t. $$
3. No line of the table fits. But the product rule (@sec:slo-product) gives the slope of $-t\,\mathrm{e}^{-kt}$:
$$ \frac{\mathrm{d}}{\mathrm{d}t}\bigl(-t\,\mathrm{e}^{-kt}\bigr) = -\mathrm{e}^{-kt} + t\,k\,\mathrm{e}^{-kt}. $$
4. The last term is what we want. Solve for it. It is $\mathrm{e}^{-kt}$ plus the slope of $-t\,\mathrm{e}^{-kt}$.
5. Take the area of both parts from 0 to $\infty$. The area under a slope is the difference of the two ends, by @eq:are-ends. At the start $t\,\mathrm{e}^{-kt}$ is zero because $t$ is zero. Far out it goes to zero as well, because the exponential falls faster than $t$ grows. So this part gives nothing.
6. The other part is @eq:are-endless, and $\tau = 1/k$.
:::

::: lean der:are-mean-life
**A computer checked this.** Lean checked that the integral of step 2 is exactly $1/k$, for each $k$ above zero. That the part $k\,\mathrm{e}^{-kt}\,\mathrm{d}t$ of the members goes in each step went in as it is. For nuclei this is the rate law, and the counts of real samples have to support it.
:::

Step 5 is the trick. @fig:are-there-and-back shows it for $t\,\mathrm{e}^{-kt}$: what the curve climbs, it falls again, so its slope has as much area above the axis as below.

::: figure fig:are-there-and-back {fig=f1-05-there-and-back width=0.85}
A curve that starts at zero and comes back to zero, and its slope. The green and the red area have the same size, and their sum is zero.
:::

This trick is called [integration by parts]{.idx}. It is the product rule, read backwards.

## All of it, in the end {#sec:are-exposure}

One more use of an endless area comes from the study of medicines. Suppose that a drug is spread in the water of the body and that the body clears a fixed volume of this water in each hour. How much does it remove in all? In a short time it removes the concentration times the cleared volume. The volume is the same in each hour, so the whole amount is this volume times the area under the concentration. The area measures how much drug the body has seen.

::: example ex:are-drug (The same area by two ways)
These numbers are invented for a sum on paper. They are no dose. An injection gives a concentration of 12.5 mg/L at once, and it falls with a half-life of 4.0 h. Then $k = \ln 2/\qty{4.0}{h}$, which is 0.173/h, and
$$ \int_0^\infty c\,\mathrm{d}t = \frac{c_0}{k} = \qty{12.5}{mg/L} \times \frac{\qty{4.0}{h}}{\qty{0.693}{}} = \qty{72}{mg.h/L}. $$
Now the same amount comes as a tablet that dissolves slowly. The concentration climbs first, reaches a lower top later, and then falls. The curve looks different, and @fig:are-same-amount has it. But if all of the drug gets into the blood, the area is the same, 72 mg h/L.
:::

::: figure fig:are-same-amount {fig=f1-05-same-amount width=0.85}
One amount of a drug, given in two ways, with invented numbers. The heights are different at nearly every hour, and the areas are the same.
:::

And if the area of the tablet is smaller, then a part of the drug never arrived in the blood. You can read this from two areas and you do not have to look into the body. This is the argument of the peaks once more. A height is a moment, and an area is the whole.

::: check chk:endless-ranges-and-means
1. The current of @ex:are-charge is switched off after 1800 s. How much of the 300 C is missing?
2. What is the mean of $x^2$ from 0 to 3? What is the mean of its values at the two ends?
3. A substance reacts with the rate constant $k$ = 0.0900/min. Find its mean life and its half-life.
4. What is $\int_1^\infty x^{-3}\,\mathrm{d}x$?
5. Somebody says: "The mean life of these nuclei is 8.67 hours, so after 8.67 hours they are all gone." What is wrong, and how many are left?
:::

You have two tools for the way from a rate to a whole: a formula where there is one, and strips where there is none. Chapter 7 turns the question round. There the *rate itself* depends on how much is there, and you do not know the curve before you have solved for it. Before that, Chapter 6 takes slopes of quantities that depend on two things at once.
