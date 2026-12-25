---
title: One partner at a time
---

Two people carry a sofa up the stairs, and it goes slowly. Which of the two is the slow one? As long as both change their speed, you cannot tell. So you ask one of them to stay the same. That is the oldest trick in the study of rates, and in this chapter each experiment begins with it.

## Make one partner boring {#sec:hid-excess}

Let the rate be $r = k_2[\ce{A}][\ce{B}]$. Both partners fade during a run, and both fade together. Now take twenty times as much B as A. When all of A is gone, B has lost one part in twenty. It is nearly as it was. From the point of view of A nothing changes but A.

::: figure fig:hid-in-large-excess {fig=o3-05-in-large-excess width=1}
The start, the middle and the end of a run with a large excess of B. The number of A falls from four to zero. The number of B goes from eighty to seventy-six.
:::

Count the two kinds in @fig:hid-in-large-excess. The dark ones fade, and the open ones look the same in all three boxes. So $k_2[\ce{B}]$ is nearly a constant, and the rate is
$$ r = k_\mathrm{obs}[\ce{A}], \qquad k_\mathrm{obs} = k_2[\ce{B}]. $$ {#eq:hid-kobs}

One run now gives a clean first-order curve and one number, $k_\mathrm{obs}$. The sign means "the constant that is observed". Volume P4 has this method with its price list (@def:fad-isolation, @sec:fad-how-large). What is new here is what we do with *many* such runs. Each run has another amount of B, and each gives one point. The points make a drawing, and the shape of that drawing is what this chapter reads.

::: example ex:hid-excess (How boring is boring enough?)
B is present in twenty times the amount of A. By how much does $k_\mathrm{obs}$ change during a run, if one A takes one B?

*Solution.* Call the start of A one part. Then B is 20 parts at the beginning and 19 parts at the end. The constant of the last molecules is $19/20 = 0.95$ of that of the first ones. So it changes by 5 % at most.

In practice you lose less. You follow a run for perhaps three half-lives, and 88 % of A has reacted by then. B has gone from 20 to 19.1 parts, and that is 4.4 %. A curve through all the points finds a constant between the two ends.

*Look back.* With ten times as much B the change is 10 %, with a hundred times it is 1 %. The excess and the error are each other's reciprocal. @fig:hid-five-percent has the whole line.
:::

::: figure fig:hid-five-percent {fig=o3-05-five-percent-of-the-partner width=1}
How much the partner in excess loses by the end of a run, against the excess. Both axes go in powers of ten, and the line is computed.
:::

Why not always take a thousand times as much? Three things stand against it. B may not dissolve so well. The reaction may get too fast for your clock. And so much of a second substance changes the liquid itself: salts and alcohols move a rate without being partners in it. Chapter 11 has much to say about that.

## The drawing of many runs {#sec:hid-many-runs}

Here are six runs of a model. A is at 0.0010 mol/L in each of them, and B goes from 0.020 to 0.120 mol/L.

::: figure fig:hid-many-runs {fig=o3-05-many-runs-one-line width=1}
Model. On the left, three of the six runs on a logarithmic scale: each is a straight line with its own slope. On the right each run is one point, and the points lie on a line through zero.
:::

Read @fig:hid-many-runs from left to right. The slope of a run is $k_\mathrm{obs}$. On the right, the slope of the line through the points is $k_2$, and here it is 0.040 L/(mol s). The order in A comes from the *shape* of one run. The order in B comes from the *comparison* of runs. If you fit only one run, you have learned nothing about B.

What would prove @eq:hid-kobs wrong? A line that does not go through zero, or a line that is no line. Both happen, and both tell more than the simple case does.

## What an intercept says {#sec:hid-intercept}

::: figure fig:hid-intercept {fig=o3-05-what-an-intercept-says width=1}
Model. The points lie on a line, but the line meets the axis at $\qty{1.5e-3}{s^{-1}}$. Without any B the reaction still goes.
:::

In @fig:hid-intercept the line is straight, and it does not begin at zero. Go to the point where $[\ce{B}] = 0$. There is no B in the flask, and A still fades. So there is a second way that does not need B:
$$ k_\mathrm{obs} = k_0 + k_2[\ce{B}]. $$ {#eq:hid-two-ways}

The solvent is the usual suspect. It is always there, and in such an amount that nobody notices it getting less. A step by A itself is the other one. The line cannot tell these two apart, because both are first order in A and have no B in them. You met the two ways side by side in @sec:sub-streams: a bromide that goes with its partner and with the solvent at the same time.

Before you believe an intercept, ask about its error. The intercept in the figure is $(1.5 \pm 0.1)\times 10^{-3}$ per second, so it is fifteen times its error. An intercept of $0.1 \pm 0.1$ is no message. And there is one more trap: a bend that starts far to the left. If your smallest B lies already in the bend, a line through the points misses zero, and you invent a second way that does not exist. The cure is a run with no B at all. It costs an hour, and it is a point that no fit has to guess.

::: check chk:one-partner-at-a-time
1. You take 0.0020 mol/L of A and 0.030 mol/L of B. By how much can $k_\mathrm{obs}$ change until all of A is gone?
2. @fig:hid-check-which has two runs of the same reaction. Which one was made with a large excess of B? How can you see it?
3. A line of $k_\mathrm{obs}$ against $[\ce{B}]$ has the slope 0.25 L/(mol s) and the intercept 0.0050 per second. At which $[\ce{B}]$ do the two ways carry equal shares?
4. What do you learn about the order in B from one run in which B is in large excess?
:::

::: figure fig:hid-check-which {fig=o3-05-check-which-in-excess width=1}
For check question 2. Two runs of one reaction, on a logarithmic scale. Model.
:::

So far each line was straight. In the next section it bends, and there is no way to blame the ruler.
