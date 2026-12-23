---
title: The calm reaction that broke
---

We have slopes now, and a slope is all that a step of Euler needs. So let us start with one A for each second of patience and walk to 40 seconds. How long shall a step be? A waits 25 seconds, on average, so a tenth of a second seems careful. We are more careful still, and take a thousandth.

## Nine good seconds {#sec:mny-nine-seconds}

The step itself is short. Each amount moves by the length of the step times its slope:

```go file=examples/F5/network/step.go region=euler
// Euler takes one step of h seconds with the slope at its beginning.
func (n Network) Euler(c []float64, h float64) []float64 {
    next := make([]float64, len(c))
    for i, slope := range n.Slopes(c) {
        next[i] = c[i] + h*slope
    }
    return next
}
```

The program `08-steps` repeats this. You tell it the method, the length of a step and the end, all in seconds. First we stop at 9 seconds, and then we ask for 40:

```text
go run ./F5/cmd/08-steps beginning 0.001 9
go run ./F5/cmd/08-steps beginning 0.001 40
```

```text
9000 steps, at 9 s: A 0.7877694  B 3.918907e-05  C 0.2121914
an amount was below zero for the first time at 3.442 s
9388 steps: the run broke at 9.388 s
an amount was below zero for the first time at 3.442 s
```

The first line looks fine. There is less A, there is more C, there is a trace of B, and the three add up to 1. But we have asked the program to look for amounts below zero, and it found one at 3.4 seconds. And 0.39 seconds after our good-looking line the run breaks. We call it broken when an amount passes a million, since the next few steps would print only `NaN`.

Even the good-looking line was wrong. The right value of A at 9 seconds is 0.8496, and the program said 0.788. Nothing in the output told you so.

::: figure fig:mny-three-sizes {fig=f5-08-three-sizes width=1}
The right curves, over nine powers of ten in time. B is there from the first moment, and it is always small.
:::

In @fig:mny-three-sizes you see what should have come out. Each of the three curves is smooth. B climbs in the first thousandths of a second, and then it goes down for days. There is no corner and no jump. So where does the storm come from?

## Two speeds in one glass {#sec:mny-two-speeds}

Give B a small push. Put a millionth more B into the glass at 40 seconds, and watch what happens to this extra. Steps 2 and 3 take it away again. How fast? The rate of step 2 is $3 \times 10^7 b^2$. For a small extra $\delta$ it grows by $2 \times 3 \times 10^7 b\,\delta$. The rate of step 3 grows by $10^4 c\,\delta$. At 40 seconds $b = 9.19 \times 10^{-6}$ and $c = 0.284$. The two numbers in front of $\delta$ are 551 and 2842 per second. Together they are 3393 per second.

So the extra B is a decay with a rate constant of 3393 per second. It is gone after a few thousandths of a second. And A? A second push, on A and C, dies out with 0.021 per second and needs minutes for it. We call such numbers the *speeds* of the network, and write $\lambda$ for them, as for any decay. The fast one and the slow one are a factor of 160,000 apart (@fig:mny-two-speeds).

::: figure fig:mny-two-speeds {fig=f5-08-fast-and-slow-numbers width=1}
The two speeds of the list, from the first thousandth of a second to the end. As C grows, step 3 gets faster, and so does the upper line.
:::

Such equations are called *stiff*. You met the word with two decays in a row, where the fast one is over and still rules the step (@sec:num-still-rules). Here nobody wrote the number 3393 into the list. It comes from the constants *and* the amounts, and it changes while the reaction runs.

What about your friend from the start, who wants to leave B out? B is hardly there, but all that ever becomes C has gone through B. Without B, steps 2 and 3 have nothing to take. A would fall and never come back, and no C would ever form. What is hardly there can still be the only road. There is a clever way to spare the program the fast part, and you will find it in @exr:mny-steady. It does not leave B out. It computes B in another way.

## The longest step {#sec:mny-longest}

::: derivation der:mny-longest-step (How long may a step be?) {lean="none: two lines of algebra and a statement about the powers of a number"}
A small push $\delta$ on a calm network decays with the speed $\lambda$. Its slope is $-\lambda\delta$, and so one step of Euler makes of it
$$ \delta_{\text{new}} = \delta - h\lambda\,\delta = (1 - \lambda h)\,\delta. $$ {#eq:mny-push}
This is the computation of @der:num-stable, and only the names are new. The push dies out if the number in the bracket lies between −1 and 1. It is always below 1. It is above −1 as long as
$$ h < \frac{2}{\lambda}. $$ {#eq:mny-longest}
A network has several speeds, one for each way in which it can be pushed. Each of them must obey. So $\lambda$ in @eq:mny-longest is the *largest* speed.
:::

::: figure fig:mny-jump-over {fig=f5-08-jump-over width=1}
A push of 1, and what the next steps make of it. In both pictures the point jumps over the calm line each time.
:::

@fig:mny-jump-over has the two cases. For $\lambda h = 1.6$ the bracket is −0.6. The point jumps to the other side of the calm line, but it lands nearer. For $\lambda h = 2.4$ the bracket is −1.4, and it lands further away. The next slope is then larger, and it throws the point back over the line with more force. That is the whole storm. No molecule does this. The slope was right at the beginning of the step, and nobody asked it again before the end.

::: example ex:mny-longest-step (How many steps do we need for forty seconds?)
At 40 seconds the largest speed is 3393 per second. The longest safe step is $2/3393 = 5.9 \times 10^{-4}$ s.

*Our step.* $10^{-3}$ s is too long there. In fact it was too long almost from the start. B needs two thousandths of a second to climb, and from then on the speed is above 2000 per second. As C grows, the speed grows, and our step gets further and further over the line.

*The number of steps.* Take the longest safe step at each moment. Added up over 40 seconds, this gives 57,000 steps. With steps of one length we need a little more, since the last moment decides for all: $40/(5.9 \times 10^{-4}) = 68{,}000$.

*Three lengths.* With 0.001 s the run broke at 9.4 s, and with 0.0007 s it breaks at about 27 s. With 0.0005 s it arrives, after 80,000 steps, and A is 0.7158253 there. The right value is 0.7158271.
:::

::: figure fig:mny-lengthen {fig=f5-08-lengthen-the-step width=1 interactive=lengthen-the-step}
A push on B at 40 seconds, with steps of 0.0005 s. On the website you change the length of the step. Find the length at which the ringing becomes a storm.
:::

And how much do we gain for these 57,000 steps? Look at @fig:mny-for-nothing. The curve hardly bends. With a pencil you would draw it through five points. The steps are not short because the curve needs it. They are short because something that has long been over would come back if they were longer.

::: figure fig:mny-for-nothing {fig=f5-08-steps-for-nothing width=1}
A falls from 1 to 0.72. Below stands one red line for each thousand steps.
:::

## Why it did not break at once {#sec:mny-why-so-late}

Something is still strange. With 0.001 s the limit of @eq:mny-longest is crossed after two thousandths of a second. The run broke at 9.4 seconds. Why so late?

Because the storm of B is not free to grow. When B jumps up, it meets more B, and the step $\ce{2 B}$ pulls it down harder. So B swings in a band of a certain width, and for seconds the band grows slowly. This is the dark band of @fig:mny-opening. You can see its lower edge sink. At 3.4 seconds it goes below zero.

A negative amount is nonsense, but the program does not know this. It multiplies $b \times b$, and the product of two negative numbers is positive. For small negative values step 1 still brings enough new B to lift it. There is an edge, though. A little below −0.00009 the three steps together pull B further *down*, and each round pulls harder than the last. Beyond the edge the amounts square themselves in each step. $10^{-4}$, $10^{-3}$, 1, 1000: a few steps later the machine has no number left. It writes `NaN`.

::: figure fig:mny-when-it-breaks {fig=f5-08-when-it-breaks width=1}
Four lengths of the step, and where each run ends. The last one is below the limit all the way.
:::

The exact moment depends on the last digits. Another machine that rounds in another way may break a few thousandths of a second earlier or later. A storm is no place for precise numbers.

::: example ex:mny-sum (The test that saw nothing)
Before each run you decide on a test. Yours is: A + B + C must be 1.

Add the numbers of the run at 9 seconds: $0.7877694 + 0.0000392 + 0.2121914 = 1.0000000$. The test is passed, to seven digits. A was wrong by 7 percent at that moment, and B had been below zero in more than two thousand steps.

Can this be? @law:mny-atoms-stay says that the sum stays for *any* rates. In a storm the rates are nonsense, but they are taken from one tank and given to the next with full honesty. So the sum is right until the last moment, when the numbers grow so large that rounding eats the 1.
:::

::: figure fig:mny-sum {fig=f5-08-sum-is-one-in-the-storm width=1}
The storm above, and the sum of all three below, at the same times.
:::

So take the sum as a test of your *list*. For the steps you need other tests. Is an amount negative? Does the answer stay when you halve the step? The second one is the test that you know from @rem:num-two-runs, and we shall build it into the program itself.

::: misconception mis:mny-wild (A wild curve means a wild reaction)
A plot swings up and down, faster and faster, and then shoots out of the frame. It is natural to think that something violent goes on in the glass. In @sec:mny-longest the glass was calm. What swings is the step.

::: figure fig:mny-wild {fig=f5-08-error-wild-is-chemistry width=1}
The same three rate laws and the same ten seconds.
:::

Three questions help you. Does the swing change when you halve the step? A real one stays. Does it go up and down with each single step? Molecules do not know your steps. Is something below zero? No amount can be. There are reactions that truly swing, and a volume on kinetics has a chapter about them (@sec:osc-one-makes-two). Their swings take many steps, and they look the same with half the step.

We know of no study that asked people about this idea. It is our guess that you may meet it.
:::

::: figure fig:mny-check-storm {fig=f5-08-check-storm width=1}
For the check: a push of 1, and five steps.
:::

::: check chk:the-calm-reaction-that-broke
1. In @fig:mny-check-storm each step took 0.010 s. What is the speed $\lambda$ of this push? What is the longest safe step?
2. The speeds of a network are 0.3, 40 and 5000 per second. You want to follow one minute with steps of Euler. How many steps do you need at least?
3. A run gives a smooth curve, and all sums stay. Which test have you not done yet?
4. Your friend doubles all the constants of the list. What happens to the longest safe step?
:::
