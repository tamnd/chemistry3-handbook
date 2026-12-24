---
title: Four ways to an order
---

You have a flask, a clock and an instrument, and a reaction that nobody has studied. What do you do first?

There are four ways, and you have met all of them by now. No way is the best one. Each asks its own question, and each is blind in its own corner.

::: figure fig:fad-four-ways-map {fig=p4-02-four-ways-map width=1}
Four ways to an order, what each of them asks of you, and where each one is blind.
:::

- **Initial rates.** Mix, take the first slope, change one partner, mix again (@sec:the-first-minutes). You know everything that is in the flask. But each point costs a run, and you never see what a product does later.
- **Half-lives.** Read two times from one run. No fit, no unit, no knowledge of $k$. But you must follow the run to a quarter, and only one partner may fade.
- **The whole run.** Lay each integrated law on all the points and look at what is left over. This uses everything that you measured. But two laws can look the same if the run is short.
- **Isolation.** Put all partners but one in excess, and undo it later. It turns a hard case into an easy one. But one run says nothing about the partners in excess.

In practice you put them together. Isolation makes the run simple. The whole run gives $k'$. A second and a third run with other amounts give the rest. And the initial rate stands by as a witness: if it does not agree with the end of the run, a product has joined the game.

## What a first slope can tell {#sec:fad-what-a-slope-tells}

Say that you can measure an initial rate to 5 percent. You double the concentration, and the rate goes up by a factor of 2.0. So the order is one. How sure are you?

The quotient of two rates is good to 7 percent, and $0.07/\ln 2$ is 0.10. So the order is $1.0 \pm 0.1$. Now do not double it. Make it ten times as large. The same 7 percent are now divided by $\ln 10$, and you have the order to 0.03. The work is the same, and the answer is three times as good.

::: figure fig:fad-initial-rates-on-logs {fig=p4-02-initial-rates-on-logs width=1}
The same error of 5 percent on each rate. Left, two concentrations with a factor of two between them. Right, with a factor of ten. The slope is the order, and the grey fan holds the slopes that the errors allow.
:::

It is the lesson of the two distant points again (@sec:rat-near-and-far). For an order, distance means a *factor*. So spread your concentrations like 1, 3 and 10, and not like 8, 9 and 10.

## How far must you go? {#sec:fad-how-far}

The opening said that the first half of the curve does not give the law away. Let us put a number on it.

::: example ex:fad-how-far (The largest gap)
A substance follows order two, and we do not know it. We lay the best curve of order one on it, from the same start, and choose its $k$ so that the largest gap is as small as it can be. How large is this gap, in percent of the start?

| The run goes on until this much has reacted | Truth is order 2 | Truth is order 3/2 | Truth is order 0 |
| --- | --- | --- | --- |
| 10 percent | 0.1 | 0.05 | 0.1 |
| 30 percent | 0.9 | 0.4 | 0.9 |
| 50 percent | 2.9 | 1.4 | 2.6 |
| 80 percent | 9.2 | 4.6 | 8.0 |

If your points jump by 1 percent, a run to 30 percent cannot tell one from two. At 50 percent you see it if you look with care. At 80 percent anybody sees it.
:::

::: figure fig:fad-how-far-to-follow {fig=p4-02-how-far-to-follow width=1}
The largest gap between the best curve of order one and the truth, against the part that has reacted. The line across is a scatter of 1 percent. A run that stops on the left of the crossing cannot decide.
:::

::: figure fig:fad-follow-longer {fig=p4-02-follow-longer width=1 interactive=follow-longer}
The same invented points with the best curves of order one and order two. Move the end of the run. On the left both curves go through all points. The bars show the mean miss, and the table has the largest gap. When do you begin to believe one of them?
:::

So an answer such as "order one, by a run to 40 percent" is no answer. It is a wish. Before you stop a run, ask which other law you want to rule out, and go on until it *must* show. Two half-lives, or 75 percent, are a good habit. Chapter 3 shows how to look at the points when they do not all lie on the curve.

::: pitfall pit:fad-straight-enough (A plot that looks straight)
A person draws $\ln c$ and says "nearly straight". Nearly everything is nearly straight over a short piece. Draw the other views too, with the same points, side by side. The question is never "is this one straight?" The question is "is it straighter than the others, by more than my points jump?"
:::

## The dye that fades {#sec:fad-dye}

Now a real story, and one in which careful people came to a conclusion that we cannot follow.

Crystal violet is a dye. Its ion has a positive charge spread over three rings, and that makes it violet. Hydroxide can sit down on the carbon in the middle. Then the three rings no longer work together, and the colour is gone. So a photometer sees the reaction by its fading.

::: figure fig:fad-dye-that-fades {fig=p4-02-dye-that-fades width=1}
The violet ion, $\ce{C25H30N3+}$, takes up a hydroxide on the carbon in the middle, and the violet is gone.
:::

Nurudeen Salahudeen and Adamu Rasheed published such runs in 2020, with their numbers and free for everybody to read [@salahudeen2020]. The dye had $\qty{2.6e-5}{mol/L}$ at the start. The hydroxide had 0.008, 0.016 or 0.024 mol/L. That is 300 to 900 times as much, so this is isolation at its best. The error from the excess is below 0.2 percent. The logarithm of the colour fell on straight lines, and the half-life did not change during a run. So the order in the dye is one. At 21 °C they found these constants.

| $[\ce{OH-}]_0$, mol/L | 0.008 | 0.016 | 0.024 |
| --- | --- | --- | --- |
| $k'$, 1/min | 0.146 | 0.230 | 0.313 |

Then they asked for the order in hydroxide. From the two upper runs it is
$$ m = \frac{\ln(\qty{0.313}{}/\qty{0.230}{})}{\ln(\qty{0.024}{}/\qty{0.016}{})} = \qty{0.76}{}. $$

::: figure fig:fad-dye-with-hydroxide {fig=p4-02-dye-with-hydroxide width=1}
The three constants at 21 °C against the hydroxide [@salahudeen2020], with a straight line and with a power. Both go through the points. They part where nobody has measured.
:::

And now comes the step to look at. The paper takes the *constant half-life* as a sign that the *whole* reaction has order one. If the sum is one and the hydroxide has 0.76, then the dye gets what is left, $1 - 0.76 = 0.24$. (The abstract of the paper has these two numbers the other way round. We follow its calculation and its rate law.)

Do you see it? A constant half-life in a large excess speaks of the dye only. The hydroxide does not move in a run, so it cannot show itself in the half-life. The straight lines say that the dye has the order one. With this and the 0.76 the sum is about 1.8.

Can the dye have the order 0.24 all the same? The paper's own data answer. With that order the second half-life would be $2^{-0.76} = 0.59$ of the first. They found it equal. The curve itself, looked at with @eq:fad-order-from-halves, rules it out.

::: figure fig:fad-two-orders-for-one-dye {fig=p4-02-two-orders-for-one-dye width=1}
How the dye would fade with order one and with order 0.24, from one start and with one first half-life. With 0.24 the second half-life is shorter and the colour is gone at an end. On the axis of logarithms only one of them is straight. Computed.
:::

This is no reason to laugh at anybody. The measurements are good, and the authors printed what others need to look again. The slip is an easy one, and it stands in this chapter's list of traps. You can make it on any afternoon with the words "it is of order one", when you leave out the words "in the dye, in this mixture".

And the 0.76? Is the order in hydroxide a broken number? Look at @fig:fad-dye-with-hydroxide once more. A straight line with a foot goes through the three points as well. You will ask these three points yourself in @lab:fad-three-points.

::: check chk:four-ways-to-an-order
1. You have 20 minutes for one run, and the half-life is 15 minutes. Which of the four ways can you use, and which not?
2. A rate triples when the concentration triples, and each rate is good to 5 percent. How well do you know the order?
3. Which of the four ways can tell you that a product slows the reaction down?
4. Why do the runs with the dye say nothing about the hydroxide until you compare them with each other?
:::

Enough paper for now. There is a bottle with a hole that waits for you.
