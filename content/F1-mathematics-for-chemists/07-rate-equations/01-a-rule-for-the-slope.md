---
title: A rule for the slope
---

Begin with the bottle and leave the column for later. At eight o'clock it holds the technetium that has been washed out. Call this amount 100. From now on nothing comes in, and the technetium only goes. How much is left at two o'clock?

You know the formula from Chapter 4. Forget it for a while. Suppose that you know only what each nucleus does. It does not look at a clock, and it does not know the others. In every hour it has the same chance to drop. So in every hour a fixed share of what is there goes away, and @sec:slo-exp gave the share: $k = \ln 2/(\qty{6.0067}{h}) = 0.1154$ per hour. For the number $N$ this reads

$$ \frac{\mathrm{d}N}{\mathrm{d}t} = -k\,N. $$ {#eq:req-first}

What kind of thing is this line? It has an equals sign and an unknown. Can you solve it for $N$?

## An equation whose answer is a curve {#sec:req-answer-is-a-curve}

Compare it with an equation from school, $3x = 12$. Its answer is a number. Put in 4 and it is true, put in 5 and it is false.

Now put a number into @eq:req-first. Take $N = 50$. The right side is $-0.1154 \times 50 = -5.8$ per hour. And the left side? It asks how fast $N$ changes, and one number does not say that. To test the equation you need $N$ at all times: a whole curve. @fig:req-number-or-function puts the two side by side.

::: figure fig:req-number-or-function {fig=f1-07-number-or-function width=1}
Two equations and two kinds of answer. On the left a number makes the equation true. On the right it takes a curve, and at each time its slope must be $-k$ times its height.
:::

::: definition def:req-differential-equation (Differential equation) {lean="none: a definition, with nothing to prove"}
A **differential equation** is an equation that ties the slope of an unknown function to the function itself. A *solution* is a function that makes the equation true at every time.
:::

So the sign $=$ does not say "compute now". It says that two things are equal, and that they stay equal from one moment to the next: the slope of the curve, and $-k$ times its height.

In chemistry such an equation comes from a rate law. A rate law says how the rate depends on what is in the flask (@sec:how-an-order-is-found). Write the slope of one concentration on the left and the rate law on the right, with the right sign, and you have the [rate equation]{.idx} of this substance. Later in this chapter one equation will have two terms on the right, one for what comes and one for what goes.

## Read it before you solve it {#sec:req-read}

Many people see a differential equation and reach for a method. Read it first. Three questions tell you most of what will happen, and you need no method for them.

- *Which way?* $k$ and $N$ are positive, so the slope is negative. The curve falls, always.
- *How hard?* The slope is $k$ times the height. A high point has a steep curve and a low point a flat one. So the fall gets slower and slower.
- *Where does it rest?* The slope is zero when $N = 0$. There the curve would stay for ever.

The unit belongs to the reading too. On the left stands a number divided by a time. On the right $N$ is a number, so $k$ must have the unit 1/h. If somebody gives you $k$ in L/(mol s), the equation cannot be this one.

## Walk along the slopes {#sec:req-walk}

Now to two o'clock. The rule tells you the slope at the place where you stand. So do what a walker does in fog. Look at the ground under your feet, go a little way in this direction, and look again. @fig:req-follow-the-field shows the first steps.

::: figure fig:req-follow-the-field {fig=f1-07-follow-the-field width=1}
The walk from eight to two o'clock. One step of 6 hours, two of 3 hours, and six of 1 hour. The slope is read at the start of each step and kept until the next one. The grey curve is the goal.
:::

::: example ex:req-walk (From eight to two, with a ruler)
At eight o'clock $N = 100$, and the slope is $-0.1154 \times 100 = -11.54$ per hour.

*One step.* Keep this slope for all 6 hours. You lose $6 \times 11.54 = 69.2$, and 30.8 are left. That is too few. The bottle lost less and less in this time, and we did not look.

*Two steps.* After 3 hours you have lost 34.6, and 65.4 are left. Look again: the slope is now $-0.1154 \times 65.4 = -7.55$ per hour. In the next 3 hours you lose 22.6, and 42.7 are left. (With the rounded numbers you get 42.8. The table below keeps all digits until the end.)

*More steps.* The rest is patience, or a computer:

| Steps | 1 | 2 | 6 | 12 | 60 | 360 |
| --- | --- | --- | --- | --- | --- | --- |
| Length of a step | 6 h | 3 h | 1 h | 30 min | 6 min | 1 min |
| $N$ at two o'clock | 30.8 | 42.7 | 47.9 | 49.0 | 49.8 | 50.0 |
:::

The numbers creep up to 50, and they slow down on the way. The half-life of 6.0 hours says the same. We never used it, and we used no formula for the curve. All we had was a start and a rule.

This walk is called the [method of Euler]{.idx}, and it works for nearly every differential equation, also for those that nobody can solve with a formula. Chapter 13 makes it faster and says how far one may trust it. In this chapter we use it as an idea: *a rule for the slope and a starting point fix the whole curve.*

## A field of short lines {#sec:req-field}

The rule does not only speak about the curve that you are on. It gives a slope for every point of the paper. At the height 50 it asks for $-5.8$ per hour, no matter what the time is, and at the height 20 for $-2.3$ per hour. Draw a short line with this slope at many points, and you get @fig:req-slope-field.

::: figure fig:req-slope-field {fig=f1-07-slope-field width=1}
The rule $\mathrm{d}N/\mathrm{d}t = -kN$, drawn. Each short line has the slope that the rule asks for at its place. Three bottles start with 100, 70 and 30, and each curve follows the lines.
:::

This picture is called a [slope field]{.idx}. It shows all solutions at once. Put the tip of a pencil on the left side and let the lines lead it. Where you start decides where you go. The equation itself does not know the start. It is the same for a full bottle and for one that is nearly empty.

Look along a level line in the field. All its short lines are parallel, because the rule has $N$ in it and no $t$. A bottle with 50 behaves in the same way at eight o'clock and at midnight. So if you push one of the curves to the right, you get a solution again. The equal halves of @sec:the-shape-of-the-curve are nothing else.

## Where everything comes to rest {#sec:req-rest}

Here is a field that you know from the kitchen. A cup of tea of 85 °C and a glass of water of 5 °C from the refrigerator stand in a room of 20 °C. The tea cools and the water warms up. For both of them a simple model says: the change is proportional to the distance from the temperature of the room,

$$ \frac{\mathrm{d}T}{\mathrm{d}t} = -k\,(T - T_\mathrm{room}). $$ {#eq:req-cooling}

A difference of temperatures is the same in °C and in kelvin, so we stay with °C. Take $k = 0.030$ per minute for both, as if the two stood in cups of the same kind and size. A real cup may have another value.

Read it with the three questions. Above 20 °C the bracket is positive, so the slope is negative. Below 20 °C it is the other way round. And at 20 °C the slope is zero. At the start the tea loses $0.030 \times 65 = 1.95$ degrees per minute, and the water gains $0.030 \times 15 = 0.45$. One equation has two curves of different kinds, and both go to the same line in @fig:req-resting-line.

::: figure fig:req-resting-line {fig=f1-07-resting-line width=1}
Tea and cold water in a room of 20 °C, by the model of @eq:req-cooling with 0.030 per minute. The lines point down above 20 °C and up below it. At 20 °C they are level.
:::

A height at which the slope is zero is a [resting value]{.idx} of the equation. You find it by setting the right side to zero, and that is algebra from school. You will do this for every equation of the chapter, *before* you solve it. It tells you the end of the story, and it catches many mistakes: if your solution goes somewhere else, it is wrong.

## Put it back {#sec:req-put-back}

Where does a formula for the curve come from? The next section finds it in a clean way. But there is also a rough way, and you should know that it is allowed. Guess a function. Then test it.

::: example ex:req-put-back (Three guesses for the bottle)
Three friends suggest a formula for $N$. All three begin at $N_0$, with the right slope $-k\,N_0$. We take the slope of each one with the rules of @sec:slo-card and ask: is it $-k$ times the function, at every time?

*Guess 1*, $N = N_0\,(1 - kt)$. The slope is $-k\,N_0$, always the same. The rule asks for $-k\,N_0\,(1 - kt)$. The two agree at $t = 0$ and never again. Out.

*Guess 2*, $N = N_0/(1 + kt)$. By the chain rule the slope is $-k\,N_0/(1 + kt)^2$. The rule asks for $-k\,N_0/(1 + kt)$. There is one bracket too many below the line. Out.

*Guess 3*, $N = N_0\,\mathrm{e}^{-kt}$. The slope is $-k\,N_0\,\mathrm{e}^{-kt}$. The rule asks for $-k$ times $N_0\,\mathrm{e}^{-kt}$. That is the same, for every $t$. It is a solution.
:::

@fig:req-put-it-back shows the same test with a ruler. Each friend has drawn a curve. On the curve stand the short lines that the rule asks for at these points. A solution runs along its lines. The first two curves cut through them.

::: figure fig:req-put-it-back {fig=f1-07-put-it-back width=1}
Three guesses with the same start. The short lines have the slopes that the rule $-kN$ asks for at the marked points. Only the third curve follows them.
:::

Guess 2 is no nonsense, by the way. It is the solution of *another* equation, and we meet it in Section 7.3.

This test is the best thing in the whole subject. To find a solution can be hard, and a computer or a book may do it for you. To check it takes one slope and one comparison. So you never have to believe a solution. Put it back, and put in $t = 0$ to see whether the start is right.

::: check chk:a-rule-for-the-slope
1. A rate equation reads $\mathrm{d}c/\mathrm{d}t = -k$, with nothing else on the right. What do its curves look like? What is the unit of $k$ when $c$ is in mol/L and $t$ in minutes?
2. Walk with @eq:req-first from $N = 100$ for 6 hours in three steps of 2 hours. What do you get? Is it too much or too little, and why?
3. In a field all short lines at the same *time* are parallel, and at the same height they are not. What does the right side of the equation contain?
4. For $\mathrm{d}c/\mathrm{d}t = r_0 - k\,c$ with $r_0 = 0.6$ mol/(L h) and $k = 0.2$ per hour, find the resting value. Does a curve that starts at zero go up or down?
5. Test $T = 20 + 65\,\mathrm{e}^{-kt}$, in °C, in @eq:req-cooling with a room of 20 °C.
:::

Guess 3 works. But a fourth friend could come with a stranger formula that begins at the same point and passes the test as well. Then the hospital would have two answers for two o'clock. Can that happen?
