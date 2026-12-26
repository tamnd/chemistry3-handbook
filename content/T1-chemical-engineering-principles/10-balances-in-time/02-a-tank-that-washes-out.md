---
title: A tank that washes out
---

A tank holds 100 L of salt water with 2 kg of salt in it. You open a tap, and clean water runs in, 5 L in each minute. The same amount runs off at the other side. A stirrer turns. How long does it take until the tank is clean?

"Twenty minutes," says your friend. "The tank holds 100 L and 5 L come each minute. After 20 minutes all the water is new." That sounds good. Where is the mistake?

::: figure fig:tim-stirred-tank {fig=t1-10-stirred-tank width=1}
The stirrer keeps the salt equal everywhere. So a litre that leaves has just as much salt as a litre that stays. Clean water runs off, too, and it has only just come in.
:::

## What leaves is like what stays {#sec:tim-stirred}

The stirrer is the mistake. The new water does not wait politely behind the old one until the old one has gone. It mixes with it at once, and a part of it leaves again with the next litre (@fig:tim-stirred-tank).

So say what we assume. *The tank is stirred well*: every litre in it has the same concentration $c$, and what flows out has this $c$, too. And *the tank keeps its volume* $V$: as much water goes out as comes in. Then the account of the *salt* is short. In comes nothing, because the new water is clean. Out goes $\dot V c$. What is stored is $V c$. So
$$ V\,\frac{\mathrm{d}c}{\mathrm{d}t} = 0 - \dot V c . $$ {#eq:tim-wash}

Read it before you solve it. The more salt there is, the faster it leaves. The less there is, the longer the rest takes. In the first minute 5 of the 100 litres leave, so a twentieth of the salt goes with them. In the second minute a twentieth of the *rest* goes. It is never all of it.

Do you want to see this with your own eyes, without any calculus? Go in steps of five minutes, and use the numbers of the exact curve:

| Time, min | 0 | 5 | 10 | 15 | 20 | 40 | 60 | 80 |
| ------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Salt in the tank, g | 2000 | 1558 | 1213 | 945 | 736 | 271 | 100 | 37 |
| Share of the start | 100 % | 78 % | 61 % | 47 % | 37 % | 14 % | 5.0 % | 1.8 % |

In each five minutes 22 percent of what is there leaves: $2000 \to 1558$, $1558 \to 1213$, $1213 \to 945$. Equal times, equal *shares*. You know this from radioactive atoms and from first-order reactions. It is no accident. Each piece of salt has the same chance to be in the next litre, just as each atom has the same chance to decay.

::: figure fig:tim-equal-shares {fig=t1-10-equal-shares width=1}
The salt in the tank every fifteen minutes. In each step 53 percent of what is there leaves. The dark part of each column is what stays.
:::

## The mean time {#sec:tim-mean-time}

In @eq:tim-wash there are two numbers of the tank, and only their quotient matters. It is a time, and it says how large the tank is *in minutes of flow*.

::: definition def:tim-mean-time (Mean time in a tank) {lean="none: a definition, with nothing to prove"}
The content of a tank, divided by the flow through it, is the **mean time in a tank**:
$$ \tau = \frac{V}{\dot V} , \qquad \text{or} \qquad \tau = \frac{m}{\dot m} . $$ {#eq:tim-tau}
:::

For our tank it is $100/5 = 20$ min. So your friend has not calculated anything wrong. The twenty minutes are a real number of this tank. They are the time that a drop stays in it *on average*. Some drops leave after one minute, and some are still there after an hour. But they are not the time at which the tank is clean.

::: theorem thm:tim-washout (Washing out a stirred tank)
A tank is stirred well and keeps its volume. Clean water flows in. At the start the concentration is $c_0$. Then
$$ c = c_0\,\mathrm{e}^{-t/\tau} , \qquad \tau = \frac{V}{\dot V} . $$ {#eq:tim-washout}
:::

::: lean thm:tim-washout
**A computer checked this.** Lean checked that the account of the salt and the curve of @eq:tim-washout say the same at each time from the start on. So no other curve does it. That the tank is stirred well and keeps its volume went in as it is.
:::

*Why is this so?* Divide @eq:tim-wash by $V$. You get $\mathrm{d}c/\mathrm{d}t = -c/\tau$. This is the rule of a first-order reaction with $k = 1/\tau$, and Volume F1 has solved it in five steps (@der:req-first). You can also check it by putting it back. The slope of $c_0\,\mathrm{e}^{-t/\tau}$ is $-\frac{1}{\tau}\,c_0\,\mathrm{e}^{-t/\tau}$, so it is $-c/\tau$, just as the account wants it. And at $t = 0$ it gives $c_0$. No other curve does both (@der:req-one-solution).

::: figure fig:tim-washout-curve {fig=t1-10-washout-curve width=1}
The curve of the tank. If the salt kept leaving as fast as in the first moment, it would all be gone after one mean time, at the foot of the straight line. In truth 37 percent are still there.
:::

::: example ex:tim-washout (When is the tank clean?)
*How much salt is left after 20 minutes?* This is one mean time: $\mathrm{e}^{-1} = 0.368$. Of the 2000 g there are still 736 g in the tank. Your friend would have been surprised.

*And after an hour?* Three mean times: $\mathrm{e}^{-3} = 0.050$, so 100 g.

*When is only 1 percent left?* Ask for the time:
$$ t = \tau \ln 100 = \qty{20}{min} \times \qty{4.61}{} = \qty{92}{min} . $$

*What does it cost in water?* $92 \times 5 = 460$ L. That is more than four and a half times the tank.

*Check with an account that we have not used.* After 92 minutes 1980 g of salt must have left in 460 L. That makes 4.3 g in one litre on average. At first it was 20 g/L, at the end 0.2. A mean of 4.3 is a sensible number between them.
:::

Learn two pairs by heart, and you can do most of these sums in your head: *after one mean time 37 percent are left, after three mean times 5 percent*. For half of it you need 0.69 mean times, here 14 minutes.

::: figure fig:tim-washout-slider {fig=t1-10-washout-slider width=1 interactive=tim-washout-slider}
You set the volume and the flow. A larger tank makes the curve longer, and a larger flow makes it shorter. What happens if you double both?
:::

On paper with a logarithmic scale the curve turns into a straight line (@fig:tim-straight-on-log-paper). This is the best test when you have measured numbers. If they lie on a straight line there, the tank is stirred well. If they do not, then something else is going on.

::: figure fig:tim-straight-on-log-paper {fig=t1-10-straight-on-log-paper width=1}
The same tank with a logarithmic scale on the left. Each step down is a tenth of the step before, and each one takes 46 minutes.
:::

## Steps or a smooth flow {#sec:tim-steps-or-smooth}

::: example ex:tim-steps-or-smooth (Ten buckets or one hose)
You want to rinse the same tank, and you have 200 L of clean water. There are two ways.

*(a) In steps.* You take 20 L out, fill 20 L of clean water in and stir. You do this ten times.

*(b) With a flow.* The 200 L run in slowly while 200 L run off.

*In steps:* each time four fifths of the salt stay. After ten times
$$ \qty{0.8}{}^{10} = \qty{0.107}{} , $$
so 10.7 percent.

*With the flow:* 200 L are two mean times:
$$ \mathrm{e}^{-2} = \qty{0.135}{} , $$
so 13.5 percent.

The buckets win, with the same water. Why? The first bucket that you take out has no new water in it. In the flow some new water leaves at once.

*And a check.* Take smaller and smaller steps, for example 100 times 2 L: $0.98^{100} = 0.133$. So the steps go over into the flow, as they should.
:::

You have met the first way before. In Chapter 5 a loop throws a fifth of its water away in each round, and then the old salt gets less in just this way. The loop and the tank are cousins.

And what if you could empty the tank completely before you fill it again? Then one filling would do nearly all. A dishwasher does it like this, and so does a person who rinses a glass three times with little water and not once with much. When you want to wash something out, a stirrer does not help you.

## When the stirrer does not reach everywhere {#sec:tim-dead-corner}

Real tanks have corners. In @fig:tim-not-stirred a fifth of the tank lies behind a wall, and the stirrer hardly reaches it. What does the curve of the outflow do?

::: figure fig:tim-not-stirred {fig=t1-10-not-stirred width=1}
A tank with a dead corner of 20 L. On the logarithmic scale the outflow falls *faster* than in the good tank at first, and then it does not want to end.
:::

At first the salt falls faster than you expect, because the flow washes only 80 L and not 100. After half an hour you would think: "good, soon it is over." But the corner gives its salt back slowly, a little in each minute. In our sum the outflow after an hour is at 6 percent, and it looks nearly like the good tank with its 5 percent. But look inside: 13 percent of the salt are still in the tank, because they sit in the corner. The person who measures only at the outlet does not see them.

Such a curve with a long tail is a letter from the inside of the tank. Volume T6 shows how you read it. Here you only need the warning: *$\mathrm{e}^{-t/\tau}$ is true for a stirred tank, and nobody has promised you that yours is one*.

::: figure fig:tim-check-mean-time {fig=t1-10-check-mean-time width=1}
Check question. A dye is washed out of a pool, and its concentration is measured. How large is the mean time? Find it in two ways.
:::

::: check chk:tim-washout
1. Answer the question of @fig:tim-check-mean-time.
2. The pool in the figure has 60 m³. How large is the flow through its filter?
3. A tank has a mean time of 2 h. How long does it take until a thousandth of the salt is left?
4. You double the volume *and* the flow. What happens to the curve, and what happens to the bill for the water?
:::
