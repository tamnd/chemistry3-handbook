---
title: One partner in excess
---

Three children look for dancing partners in a hall with three hundred dancers. Each child who finds one goes out with the partner. After a while all three are gone. How many dancers are in the hall now? Two hundred and ninety-seven. For the children the hall was as full at the end as at the start.

Kinetics lives from this trick. Take the reaction $\ce{A + B -> P}$ with $r = k[\ce{A}][\ce{B}]$. Put in a hundred times as much B as A. While A goes from all to nothing, B goes from 100 to 99. So $[\ce{B}]$ is nearly a constant, and you may put it together with $k$.

::: definition def:fad-isolation (The isolation method) {lean="none: a method, not a theorem"}
In the **isolation method** all partners but one are there in large excess, so that only one concentration changes in a run. For $r = k[\ce{A}][\ce{B}]^m$ the scarce partner A then follows
$$ r = k'\,[\ce{A}], \qquad k' = k\,[\ce{B}]_0^{\,m}. $$ {#eq:fad-k-prime}
The constant $k'$ belongs to this mixture. The constant $k$ belongs to the reaction.
:::

People call this *pseudo first order*, "falsely of order one". The falling curve is honest. Only the constant is a mixture of two things.

::: figure fig:fad-lonely-among-many {fig=p4-02-lonely-among-many width=1}
Four A among forty B, at the start and at the end. The A are gone. The B have hardly noticed. A drawing.
:::

The trick is as old as kinetics itself. In 1850 Wilhelmy watched cane sugar fall apart in water with an acid (@sec:req-wilhelmy). Water is a partner in that reaction, and there was so much of it that its amount did not change. The acid is in the law too, but for another reason: it is not used up at all. Both sat quietly in his constant, and he found a clean order one for the sugar.

## How large is large enough? {#sec:fad-how-large}

A rule says "ten times is enough". Enough for what? Let us not believe it but compute it.

Say that B starts with $m$ times as much as A. When all A is gone, B has fallen from $m$ to $m - 1$. On the way it was on average close to $m - \tfrac{1}{2}$. So the constant that you read is too small by about a half in $m$:
$$ \frac{k'_\mathrm{read}}{k\,[\ce{B}]_0} \approx 1 - \frac{1}{2m}. $$ {#eq:fad-excess-error}

::: example ex:fad-excess (The price of a small excess)
We let a computer make perfect runs with $r = k[\ce{A}][\ce{B}]$. Then we did what everybody does: the logarithm of A, a straight line, its slope.

| B over A, $m$ | $k'$ from the line, over $k[\ce{B}]_0$ | $1 - 1/(2m)$ |
| --- | --- | --- |
| 5 | 0.903 | 0.900 |
| 10 | 0.952 | 0.950 |
| 20 | 0.976 | 0.975 |
| 50 | 0.990 | 0.990 |
| 100 | 0.995 | 0.995 |

Here each run went on until 75 percent of A were gone. If you follow it to 90 percent, the first number is 0.870, and if you stop at 50 percent it is 0.942. So "ten times" costs 5 percent. If your points are good to 1 percent, take fifty times.
:::

The error does not show itself. With ten times as much B the line of the logarithm still looks straight, and the constant is 5 percent too small. A longer run does not help and a second run with the same mixture gives the same wrong number.

But you know the size of the error, so take it away. Do not divide by the $[\ce{B}]$ of the start. Divide by the one in the middle of the run, $[\ce{B}]_0 - \tfrac{1}{2}[\ce{A}]_0$. This is the same trick as with the chord in Chapter 1 (@sec:rat-chord): a mean belongs to the middle. For $m = 5$ it leaves an error of 0.3 percent, where you had ten.

::: figure fig:fad-excess-is-enough {fig=p4-02-excess-is-enough width=1}
Left, the logarithm of A with three excesses, in units of the time $1/(k[\ce{B}]_0)$. Right, how much the constant is too small, against the excess. The dots come from the computed runs, and the line is @eq:fad-excess-error.
:::

::: figure fig:fad-excess-slider {fig=p4-02-excess-slider width=1 interactive=excess-slider}
Choose how many B there are for each A. The thick curve is A, and the thin one is a true order one. The bar shows what is left of B at the end.
:::

## Undo it {#sec:fad-undo}

Many reports stop at $k'$. That is a pity, because $k'$ is only the way to the thing you want. Make the same run again with *other* amounts of B, and draw $k'$ against $[\ce{B}]_0$. What can you see?

- **A line through zero.** Then $k' = k[\ce{B}]_0$. The order in B is one, and the slope is the true $k$.
- **A line that does not go through zero.** At zero B there is still a rate. So A has a second way out that needs no B.
- **A curve.** Then the order in B is not one. Draw the logarithms of both, and the slope is the order (@sec:fas-order-is-a-slope).

::: figure fig:fad-k-prime-against-b {fig=p4-02-k-prime-against-b width=1}
Three answers to the same question. Left, a line through zero. Middle, a line with a foot: a second way without B. Right, a curve that gets flat: some place is getting full. Computed with invented numbers.
:::

::: example ex:fad-undo (From three constants to the true one)
Three runs with little A gave this.

| $[\ce{B}]_0$, mol/L | 0.100 | 0.200 | 0.300 |
| --- | --- | --- | --- |
| $k'$, 1/s | 0.0120 | 0.0240 | 0.0360 |

Twice the B gives twice the $k'$, and three times gives three times. The line goes through zero, so $k = 0.0120/0.100 = 0.120$ L/(mol s). Look at the unit. $k'$ had 1/s, and $k$ has the unit of order two. The total order is two, and none of the three runs told you so. Each of them was a perfect order one.
:::

## What the excess hides {#sec:fad-excess-hides}

A thing that stands still cannot be seen in one run. So the excess hides the whole part of B. If you make only one run, you know nothing of the order in B. A straight line of the logarithm says "order one in A, in this mixture", and not one word more.

The large amount of B can also do things of its own. If B is a salt, it changes the water around the molecules, and in Chapter 12 you see how this moves a rate. If B has 0.1 percent of something that reacts faster than B, then with a thousand times as much B there is as much of the dirt as of A. And the $k'$ at a high excess may be so large that your sensor is too slow for it (@sec:rat-late-sensor).

::: pitfall pit:fad-order-one-is-not-the-order (A straight line in excess is not the order of the reaction)
"The logarithm falls on a line, so the reaction has order one." With B in excess the logarithm falls on a line for *every* order in B. What you found is the order in A. The order of the reaction is the sum, and for this you must change B from run to run.
:::

::: check chk:one-partner-in-excess
1. A starts at 0.002 mol/L and B at 0.050 mol/L. How large is the excess, and how much is $k'/[\ce{B}]_0$ too small?
2. $k'$ is 0.030 1/s at 0.10 mol/L of B and 0.042 1/s at 0.20 mol/L. What does this say, if all points lie on one line?
3. In @fig:fad-check-undo-the-excess, which of the three reactions does not need B at all?
4. Water has 55 mol/L in water. Is there any run in water that could show the order in water?
:::

::: figure fig:fad-check-undo-the-excess {fig=p4-02-check-undo-the-excess width=0.9}
For the check question 3. The constant $k'$ of three reactions against the amount of B.
:::

What if you cannot have an excess? Perhaps B is too dear, or too dark for your lamp, or the run with an excess is over before you look. Then both partners fall, and you must take them as they are.
