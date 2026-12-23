---
title: Look from the end
---

A step of Euler asks for the slope once, at its beginning, and then it runs. When the step is long, it runs past the place where the slope has changed, and nobody calls it back. Could a step ask at the *end* instead?

## The slope at the place where you land {#sec:mny-from-the-end}

::: figure fig:mny-slope-end {fig=f5-08-slope-at-the-end width=1}
One decay, one length of the step, and two ways to choose the slope. The thick piece shows where the slope was taken.
:::

In @fig:mny-slope-end both steps start at 1. The left one takes the steep slope of the start, and it lands at −0.5. The right one takes the slope that the curve would have at the place *where it lands*. This place is lower, so the slope is flatter. It lands at 0.4.

This is the backward step of Euler (@sec:num-backward-step). An **implicit method** is one in which the end of the step stands on both sides of the equation. You cannot simply compute it from left to right. You have to solve for it.

::: derivation der:mny-implicit (One step from the end, for a decay) {lean="none: two lines of algebra"}
A decay has the slope $-ky$. We want the end $y_{n+1}$ to be the start plus $h$ times the slope *there*:
$$ y_{n+1} = y_n - kh\,y_{n+1}. $$
The unknown stands twice. Bring both to one side, $(1 + kh)\,y_{n+1} = y_n$, and divide:
$$ y_{n+1} = \frac{y_n}{1 + kh}. $$ {#eq:mny-implicit}
Below the line there is a number larger than 1, for any $h$. So the amount gets smaller in each step, and it never goes below zero.
:::

::: figure fig:mny-never-negative {fig=f5-08-never-negative width=1}
What one step leaves of 1. Up to about 0.2 the three lines agree. After that they are three different stories.
:::

@fig:mny-never-negative puts the two steps beside the right answer. For a short step it does not matter which one you take. For a long step the red line leaves the world of possible amounts at $kh = 1$, and at $kh = 2$ the storm begins. The green curve comes down slowly and stays above zero for ever. It is too high, though. At $kh = 3$ it leaves 0.25, and the right value is 0.05.

::: figure fig:mny-two-methods {fig=f5-08-two-methods width=1}
Ten steps on the same decay, with $kh = 2.2$.
:::

## An equation in each step {#sec:mny-newton}

For a decay we could solve the equation once and for all. What about `2 B -> B + C`? Its rate has $b$ twice. Let one step begin at $b = 1$, and let $h$ times the constant be 1. Then the end $x$ must obey
$$ x = 1 - x^2. $$ {#eq:mny-one-meets-two}

You can solve this one with the formula for quadratic equations. But the network has three such equations, tangled into each other, and the air will have twenty-three. So we take a way that works for all of them. Guess. See how wrong the guess is. Then use the slope of "how wrong" to make a better guess. It is the jump along the tangent (@der:num-newton), and it is due to Newton.

::: figure fig:mny-guess {fig=f5-08-equation-in-each-step width=1}
Three guesses for the end of one step. "Wrong by" is $1 - x - x^2$, and it should be zero.
:::

Do the first card of @fig:mny-guess yourself. The guess is what we have at the beginning, $x = 1$. It is wrong by $1 - 1 - 1 = -1$. If $x$ grows a little, $1 - x - x^2$ falls by $1 + 2x$ times as much, and here this is 3. So we must go down by a third: 0.6667. The second card is wrong by −0.1111 and falls 2.3333 times as fast, and we get to 0.6190. The third gives 0.6180. The fourth guess would be 0.618034, and the fifth is the same. We stop when a guess no longer moves.

Here is the step for a whole network:

```go file=examples/F5/network/step.go region=end
// End takes one step of h seconds with the slope at its end.
func (n Network) End(c []float64, h float64) ([]float64, error) {
    guess := append([]float64{}, c...) // begin with what is there now
    for range 20 {
        slopes := n.Slopes(guess)
        wrong := make([]float64, len(c))
        for i := range c {
            wrong[i] = c[i] + h*slopes[i] - guess[i]
        }
        better, err := solve(n.Bends(guess), h, wrong)
        if err != nil {
            return nil, err
        }
        settled := true
        for i := range guess {
            guess[i] = guess[i] + better[i]
            settled = settled && math.Abs(better[i]) <= 1e-10*math.Abs(guess[i])+tiny
        }
        if settled {
            return guess, nil
        }
    }
    return nil, errGuess
}
```

You find the cards again. `guess` begins with what is there now. `wrong` is what @eq:mny-one-meets-two calls the difference of the two sides, for each substance. Then `solve` says by how much each guess must move. For one unknown this was a division by 3. For three unknowns it is three equations of the simple kind that you know from school, and the function `solve` takes one unknown after the other out of them. `n.Bends` makes the table for it: how much does each slope change when there is a little more of each substance? The program computes this from the list too, so again nobody writes a formula.

At the end of a round we ask whether all guesses have settled. If this has not happened after twenty rounds, the function returns an error. It does not return its last guess as if it were an answer. A program that says "I do not know" is worth more than one that is polite.

## Forty calm steps {#sec:mny-forty}

::: example ex:mny-forty-steps (Forty steps instead of fifty-seven thousand)
We walk to 40 seconds again, now with `end` in place of `beginning`. A step may be a whole second.

```text
go run ./F5/cmd/08-steps end 1 40
go run ./F5/cmd/08-steps end 0.1 40
```

```text
40 steps, at 40 s: A 0.7191924  B 9.317483e-06  C 0.2807983
400 steps, at 40 s: A 0.716175  B 9.199068e-06  C 0.2838158
```

No line speaks of an amount below zero, and nothing broke. A step of 1 s has $\lambda h = 3393$. For Euler this is 1700 times too long.

*How good are they?* The right value is 0.7158271. With forty steps A is wrong by 0.0034, which is half a percent. With 400 steps it is wrong by 0.00035. Ten times the steps, a tenth of the error.
:::

Each of these steps costs more. It tries about four guesses, and for each guess it builds a table and solves three equations. But you need a thousand times fewer steps. For a reaction without a fast part the bargain goes the other way, and there you should stay with a method that only looks forward (@sec:num-price).

## Calm is not exact {#sec:mny-calm}

Compare the two answers again. The run with 40 steps looks as smooth as the run with 400. In @fig:mny-calm you see what no single run can show you: how far each of them is from the right curve.

::: figure fig:mny-calm {fig=f5-08-calm-is-not-exact width=1}
The error of A along the way, in thousandths. Nothing shakes, and yet the upper curve is wrong by 6.6 thousandths after 5 seconds.
:::

The storm of the last section had one good side. You could not overlook it. The step from the end has taken this warning away from you. It gives a calm curve for any length of the step, even for a silly one. So you must ask yourself, each time, whether the step is short enough. In a laboratory book you would write down the two numbers above, side by side, and say: "They agree to 0.003." Could the program ask itself?

::: figure fig:mny-check-implicit {fig=f5-08-check-implicit width=1}
For the check: two runs, P and Q, for the same decay and with the same step.
:::

::: check chk:look-from-the-end
1. Which method made the points P in @fig:mny-check-implicit, and which one made Q? How long was the step, as a value of $kh$?
2. A decay has 0.5 per minute, and one step from the end is 6 minutes long. How much of 1 is left? The right answer is 0.050. What does this tell you?
3. Do one more round of guesses: the step begins at 1, and the end must obey $x = 1 - 2x^2$. Start with $x = 1$, and make two better guesses.
4. A friend says: "The step from the end is stable, so I need no second run." What do you answer?
:::
