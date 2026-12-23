---
title: First order
---

The fourth friend sits down beside you. She has a formula of her own, longer than yours. She says that it starts at 100, that it obeys the rule $\mathrm{d}N/\mathrm{d}t = -kN$ at every moment, and that it gives 62 at two o'clock. You have 50. Who is right?

Perhaps both are. The rule for the slope and the start are all that we have, and nobody has shown yet that they fix *one* curve. In @fig:req-slope-field there is one short line at each point and not two, so you may doubt her. But a field on paper has gaps, and a doubt is no proof.

We do two things in this section. First we find the curve without guessing. Then we answer the friend.

## Each to its own side {#sec:req-separate}

In Chapter 5 you got a curve from its slope by adding up strips. For that you had to know the slope at each time. Here you know it only when you know $N$, and $N$ is what you look for. The snake bites its tail.

So ask a better question. Do not ask how many nuclei go in an hour. That changes all the time. Ask which *share* of them goes in an hour. This never changes, it is $k$. The share is the slope divided by the height, and @eq:slo-relative says what that is: the slope of the logarithm. In the logarithm the hard equation is easy. A constant slope is a straight line.

The usual way to write this down takes five steps. It has the name [separation of variables]{.idx}, and it works for a concentration $c$ in the same way as for the nuclei.

::: derivation der:req-first (First order in five steps)
1. *Write the rule and the start.*
$$ \frac{\mathrm{d}c}{\mathrm{d}t} = -k\,c, \qquad c = c_0 \text{ at } t = 0. $$
2. *Separate.* Bring everything with $c$ to the left and everything with $t$ to the right. Divide by $c$ and multiply by $\mathrm{d}t$:
$$ \frac{\mathrm{d}c}{c} = -k\,\mathrm{d}t. $$
3. *Add up both sides*, from the start to the moment $t$. On the left the concentration runs from $c_0$ to $c$, and on the right the time runs from 0 to $t$. Inside the integrals we write $x$ and $t'$, because $c$ and $t$ are now the names of the ends:
$$ \int_{c_0}^{c} \frac{\mathrm{d}x}{x} = -k \int_0^t \mathrm{d}t'. $$
4. *Do the integrals.* The left one is @eq:are-log. The right one is a rectangle.
$$ \ln\frac{c}{c_0} = -k\,t. $$ {#eq:req-log}
5. *Undo the logarithm.*
$$ c = c_0\,\mathrm{e}^{-kt}. $$ {#eq:req-exp}
:::

Then the test of @sec:req-put-back: the slope is $-k$ times the height, and at $t = 0$ the curve is at $c_0$. Both are right.

::: figure fig:req-separation {fig=f1-07-separation width=1}
The derivation as a sorting job. What belongs to the concentration goes to the left, what belongs to the time goes to the right. After that each side is an area that you know.
:::

Is step 2 allowed? The sign $\mathrm{d}c/\mathrm{d}t$ is a slope and not a fraction, so how can you multiply by its lower half? Read step 2 as shorthand. In full it says
$$ \frac{1}{c}\,\frac{\mathrm{d}c}{\mathrm{d}t} = -k, $$
and now add up both sides over the *time*. The left side is the slope of $\ln c$, so its area is the change of $\ln c$. That is the left side of step 4. The chain rule stands behind the shorthand, and it always holds as long as you do not divide by zero.

::: pitfall pit:req-constant (The constant that came too late)
Suppose that you do the integrals without ends. You get $\ln c = -kt$, then $c = \mathrm{e}^{-kt}$. Now you remember the constant, and you write $c = \mathrm{e}^{-kt} + C$. Put it back. The slope is $-k\,\mathrm{e}^{-kt}$, and the rule asks for $-k\,(\mathrm{e}^{-kt} + C)$. It fails for each $C$ but zero, and @fig:req-late-constant shows how.

The constant comes in when you integrate, and there it must stand: $\ln c = -kt + C$. Then the power turns the sum into a product, $c = \mathrm{e}^{C}\,\mathrm{e}^{-kt}$. The factor in front is the start $c_0$. If you write the ends on the integrals from the beginning, this cannot go wrong.
:::

::: figure fig:req-late-constant {fig=f1-07-late-constant width=1}
Both curves start at 100. The lower one has the constant in its place, and it follows the short lines of the rule. The dashed one got 40 at the end, and it cuts across them. After 12 hours it is at 55 and falls by 1.7 per hour, and the rule asks for 6.3.
:::

## One start, one curve {#sec:req-one-curve}

Now to the friend. We do not know her formula, and we do not need it. We test *every* formula that obeys the rule, all at once.

::: derivation der:req-one-solution (Why there is no second curve)
<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
Let $y$ be any function of the time that obeys $\mathrm{d}y/\mathrm{d}t = -k\,y$ and starts at $c_0$. Compare it with our curve by dividing. If $y$ is another curve, the quotient must change at some time.

<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
Dividing by $\mathrm{e}^{-kt}$ is the same as multiplying by $\mathrm{e}^{kt}$. So look at $q = y\,\mathrm{e}^{kt}$. By the product rule its slope is
$$ \frac{\mathrm{d}q}{\mathrm{d}t} = \frac{\mathrm{d}y}{\mathrm{d}t}\,\mathrm{e}^{kt} + y\,k\,\mathrm{e}^{kt}. $$
Use the rule for the first term:
$$ \frac{\mathrm{d}q}{\mathrm{d}t} = -k\,y\,\mathrm{e}^{kt} + k\,y\,\mathrm{e}^{kt} = 0. $$
<!-- chb:allow U003, U004 the letters stand for any quantity that obeys the rule -->
The slope of $q$ is zero at all times. A function that never has a slope keeps its first value, and this is $q = c_0$. So $y\,\mathrm{e}^{kt} = c_0$, and
$$ y = c_0\,\mathrm{e}^{-kt}. $$
:::

::: lean der:req-one-solution
**A computer checked this.** Lean checked that two quantities with the same rule $\mathrm{d}y/\mathrm{d}t = -k\,y$ and the same start are equal at every later time. It also checked that @eq:req-exp obeys the rule. One thing went in as it is: the rule holds at every moment from the start on, with the same $k$. That technetium obeys it is not a part of the proof. Only a measurement can show that.
:::

The friend may write it in any way. If her formula starts at 100 and obeys the rule, it gives 50 at two o'clock. If it gives 62, she has made a mistake, and you know it before you have seen the paper.

The proof never divides by $y$, so it covers a case that step 2 had to leave out. A bottle that is empty at the start stays empty. That is a curve too, the flattest of all.

::: figure fig:req-one-curve {fig=f1-07-one-curve width=1}
On the left are three solutions of $\mathrm{d}N/\mathrm{d}t = -kN$. They come close and never meet. On the right is a drawing that cannot be right. Two curves cross, and at the crossing one height would have two slopes.
:::

@fig:req-one-curve shows what this means for the whole field. Two solutions can never cross, for the crossing point would be one start with two curves. They cannot even touch. In theory you could tell the past from the present: whoever knows $k$ and what is there today knows what was there last week. All dating with radioactive nuclei lives from this.

::: remark rem:req-empty-bucket (A rule with two answers)
Not every rule for a slope is so well behaved. Water runs out of a bucket through a hole, and a good model says that the height $h$ falls at a speed proportional to its square root, $\mathrm{d}h/\mathrm{d}t = -a\sqrt{h}$. Now you come into the room and the bucket is empty. When did it run out? You cannot know. A bucket that ran dry at noon and one that ran dry at three are the same empty bucket now. Many curves run into the same point, and the equation cannot tell them apart. The rate equations of this chapter are built from sums and products of concentrations, and for them one start gives one curve.
:::

## Ask the curve for a time {#sec:req-ask}

The equation answers two kinds of question. *How much is left at this time?* Use @eq:req-exp. *When is this much left?* Then the time is the unknown, and @eq:req-log is the better form. Turn it over once and keep it:
$$ t = \frac{1}{k}\,\ln\frac{c_0}{c}. $$ {#eq:req-time}

::: example ex:req-bottle (How long is the bottle good for?)
A scan needs at least a tenth of the technetium that was in the bottle at eight o'clock. This is a number for the sum and no rule of a hospital. *Until when is there enough?*

The quotient $c_0/c$ is 10, and $\ln 10 = 2.303$. So
$$ t = \frac{\qty{2.303}{}}{\qty{0.1154}{1/h}} = \qty{20.0}{h}. $$
That is four o'clock in the next morning. *Check:* three half-lives are 18 h and leave an eighth, which is 12.5 percent. Two hours later it is a little less. Good.

*And at eight the next morning?* After 24 h the share is $\mathrm{e}^{-0.1154 \times 24} = 0.063$, so 6.3 percent are left. The bottle of yesterday is of no use, and the column has to be washed again.
:::

Only the quotient counts, and each further factor of ten costs the same time (@fig:req-factors-of-ten).

| Share that is left | 1/2 | 1/e | 1/10 | 1/100 | 1/1000 |
| --- | --- | --- | --- | --- | --- |
| Time in units of $1/k$ | 0.693 | 1 | 2.303 | 4.605 | 6.908 |
| For the bottle | 6.0 h | 8.7 h | 20.0 h | 39.9 h | 59.9 h |

::: figure fig:req-factors-of-ten {fig=f1-07-factors-of-ten width=1}
The bottle on a scale of time. Each part of 20 hours takes away nine tenths of what is there. Below are the half-lives. A factor of ten is 3.32 of them.
:::

What would you see, if you could look at the bottle for a day? Nothing at all. @fig:req-first-three-views tells it in three views.

::: figure fig:req-first-three-views {fig=f1-07-first-three-views width=1}
A bottle with technetium, three times over. To the eye nothing happens. Of 64 nuclei on average half drop in each half-life, here with chances that a computer has drawn. The symbols say it in one line.
:::

## A sugar solution keeps its promise, nearly {#sec:req-wilhelmy}

You know Wilhelmy's day with the sugar from @sec:a-rate-over-an-interval. In @sec:slo-sugar-law we took slopes from his readings and found that they fit a constant share. He went the other way. He wrote down the rate equation first. With $Z$ for the sugar, $T$ for the time, $S$ for the acid and a constant $M$ it stands in his paper as
$$ -\frac{\mathrm{d}Z}{\mathrm{d}T} = MZS, $$
and then he integrated it: "log $Z$" is $-MST$ plus a constant, and he found the constant from the sugar at the start [@wilhelmy1850; @leicester1952]. He did the five steps, in other letters. He also remarked that by this formula the reaction never ends, strictly speaking.

Now we test the curve, and not the slopes. The first nine readings, from the first two hours, give the best line through the start with $k = 0.00315$ per minute. Then we let this curve run to the end of the day, and look how it does. The table keeps one more digit, $k = 0.003145$, and rounds only at the end.

| Time, min | 0 | 60 | 120 | 240 | 390 | 510 | 630 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sugar left, measured, % | 100 | 83.2 | 68.2 | 46.0 | 25.7 | 17.7 | 13.1 |
| Curve of the first two hours, % | 100 | 82.8 | 68.6 | 47.0 | 29.3 | 20.1 | 13.8 |
| Difference | 0 | +0.3 | −0.3 | −1.0 | −3.6 | −2.4 | −0.7 |

::: figure fig:req-wilhelmy {fig=f1-07-wilhelmy-exponential width=1}
The sugar of 1850. The curve has one constant, and it comes from the first two hours only (filled points). Below are the differences between reading and curve. They sink in the warm hours of the day and rise again in the cool evening [@wilhelmy1850].
:::

A curve from two hours foretells eight more, and it is never wrong by more than four percent of the sugar at the start. That is good. But look at the lower part of @fig:req-wilhelmy. The differences do not jump up and down like errors. They go down in one sweep and come back in another. A row of differences with a shape says that something is missing in the equation.

What is missing? Look for the step that is not true. In step 3 we took $k$ out of the integral, and this is only allowed if $k$ stays the same all day. The tube was at 15.5 °C in the morning, at 18 °C after five and a half hours and at 14.5 °C in the evening. Without this step the derivation still works. It gives
$$ \ln\frac{c}{c_0} = -\int_0^t k\,\mathrm{d}t'. $$ {#eq:req-k-varies}
So the logarithm keeps count of the *area* under $k$ (@fig:req-area-under-k). Between 240 and 330 minutes, on the way to the warmest reading, the logarithm falls by 0.0038 per minute. In the last three hours it falls by 0.0028. The curve needs no new law. It needs a room with a steady temperature. Wilhelmy says so himself: he explains the small deviations by the irregularities of the temperature [@wilhelmy1850; @leicester1952].

::: figure fig:req-area-under-k {fig=f1-07-area-under-k width=1}
The constant in five parts of the day, from the readings of 1850. The area of all blocks together is 2.03, and this is $\ln(100/13.1)$. The dashed line is the constant of the first two hours, 3.15, from the best line through the first nine readings. The three temperatures are those that Wilhelmy gives [@wilhelmy1850].
:::

This is a good habit: when a solution does not fit, do not throw the equation away at once. Go through the derivation and ask of each step what it needed.

::: check chk:first-order
1. Separate the variables in $\mathrm{d}c/\mathrm{d}t = -k\,c^2$ and in $\mathrm{d}c/\mathrm{d}t = -k\,c\,t$. Do not integrate. Can you also separate $\mathrm{d}c/\mathrm{d}t = r_0 - k\,t\,c$?
2. A friend writes $\ln c = -kt$ for a reaction that starts with 2.0 mol/L. What does this give at $t = 0$, and what is missing?
3. A first-order reaction has used up 20 percent of the substance after 10 minutes. How much is used up after 30 minutes? It is not 60 percent.
4. Two bottles hold 100 and 30 units of technetium at eight o'clock. When will the first have what the second has at eight? And when will both have the same?
5. In @fig:req-wilhelmy the difference is largest at 390 minutes, but the warmest reading was at 330. Why does the difference still grow after the warmest hour? Use @eq:req-k-varies.
:::

Order one is the friendly case. The unknown stands there by itself, and one division sets it free. What if two molecules must meet? What if B turns back into A, or if something flows in all the time?
