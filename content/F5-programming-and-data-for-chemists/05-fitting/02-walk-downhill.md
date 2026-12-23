---
title: Walk downhill
---

You stand on a hill in thick fog, and you want to go down to the lake. You cannot see the lake. But you can feel with your feet which way the ground falls. So you take a step in that direction, feel again, and take the next step. This is all that a program for fitting does. First we have to give it a hill.

## One number for a whole plot {#sec:cur-one-number}

Four readings of a dye that fades: 1.0, 0.6, 0.4 and 0.2, after 0, 1, 2 and 3 minutes. They are invented, and they are round so that you can work with them by hand. We hold the start fixed at 1, so the model has one unknown number: $f(t) = \mathrm{e}^{-kt}$.

Suppose that $k = 0.3$ per minute. Then the curve has the heights 1, 0.741, 0.549 and 0.407. All four are too high or right. Measure how far each point lies above the curve: 0, −0.141, −0.149, −0.207. Square these misses and add them up. The minus signs go, a large miss counts much more than a small one, and the sum is 0.0846. It is one number for the whole plot.

::: figure fig:cur-squares {fig=f5-05-squares-to-a-number width=1}
From four points and a curve to one number. Each square has a side as long as the miss, and $S$ is the area of all squares together.
:::

::: definition def:cur-sum-of-squares (The sum of squares) {lean="none: a definition, with nothing to prove"}
For points $(t_i, y_i)$ and a model $f$ with the number $k$, the miss of a point is $r_i = y_i - f(t_i)$, and the *sum of squares* is

$$ S(k) = \sum_i r_i^2 . $$

The best $k$ is the one with the smallest $S$. If the model has several numbers, $S$ depends on all of them.
:::

P4 has the same sum and says why squares are a good choice (@def:hon-sum-of-squares). In F3 it was used for a straight line. Now do it for other values of $k$:

| $k$ in 1/min | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.8 | 1.0 |
| -- | --: | --: | --: | --: | --: | --: | --: |
| $S$ | 0.243 | 0.085 | 0.018 | 0.002 | 0.014 | 0.074 | 0.146 |

There is the hill, and there is the lake, near 0.5.

::: figure fig:cur-sum-against-k {fig=f5-05-sum-against-k width=1}
The sum of squares for each $k$. The seven dots are the table. The valley is steep on the left and gentle on the right.
:::

Why do we not compute the whole table each time and take the smallest number? With one unknown this works well, and nobody should be ashamed of it. With two unknowns the table has two directions, and 100 values for each make 10,000 sums. With four unknowns there are a hundred million. A walk needs five steps.

## One step {#sec:cur-one-step}

You stand at $k = 0.3$. In which direction do you go, and how far?

Ask each point what it would like. The point at $t = 3$ lies 0.207 below the curve, so it wishes the curve lower. If $k$ grows, does the curve go down there? Yes, and we know how fast. The slope of $\mathrm{e}^{-kt}$ with respect to $k$ is $-t\,\mathrm{e}^{-kt}$, and at $t = 3$ this is $-3 \times 0.407 = -1.220$. We call it $J_i$, one for each point. Now pretend that the slope stays the same for the whole step. Then a step of $\Delta k = -0.207/{-1.220} = 0.17$ would bring the curve down to this point.

The point at $t = 1$ has another wish: $-0.141/{-0.741} = 0.19$. The point at $t = 2$ asks for 0.14. And the point at $t = 0$ asks for nothing, because the curve is 1 there for every $k$. All wishes cannot be granted, so we look for the step that leaves the smallest sum of squares.

::: derivation der:cur-one-step (The step when k is the only unknown) {lean="none: the same completed square as in the derivation of the best line in F3"}
After a step $\Delta$ the curve has moved by about $J_i \Delta$ at the point $i$. The miss was $r_i$ and is now $r_i - J_i\Delta$. The new sum of squares is

$$ S(\Delta) = \sum_i (r_i - J_i \Delta)^2 = \sum_i r_i^2 - 2\Delta \sum_i J_i r_i + \Delta^2 \sum_i J_i^2 . $$

This is a parabola in $\Delta$. The number in front of $\Delta^2$ is a sum of squares, so the parabola opens upwards, and its slope is $-2\sum J_i r_i + 2\Delta \sum J_i^2$. At the lowest point the slope is zero. So

$$ \Delta = \frac{\sum_i J_i r_i}{\sum_i J_i^2}. $$ {#eq:cur-step}

The step is right for a model that is a straight line in $k$. For a curve it is only a good guess, and so we look again after each step.
:::

Read the fraction from the outside. Above, each point votes with its miss, and its vote is large if the curve can do something about it. Below stands how much the curve can do in all. If the curve cannot do anything at the points, the number below is close to zero. Keep this in mind. It will cause trouble.

::: figure fig:cur-slope-at-the-place {fig=f5-05-slope-at-the-place width=1}
The valley and the parabola that the program believes in, when it stands at 0.3. It jumps to the lowest point of the parabola and looks again.
:::

## Two steps by hand {#sec:cur-two-steps}

You need a pencil and a calculator, and about ten minutes. Make five columns.

| $t$ | curve | miss $r$ | slope $J$ | $J r$ | $J^2$ |
| --: | --: | --: | --: | --: | --: |
| 0 | 1.000 | 0 | 0 | 0 | 0 |
| 1 | 0.741 | −0.141 | −0.741 | 0.104 | 0.549 |
| 2 | 0.549 | −0.149 | −1.098 | 0.163 | 1.205 |
| 3 | 0.407 | −0.207 | −1.220 | 0.252 | 1.488 |
| sum | | | | 0.520 | 3.241 |

The step is $0.520/3.241 = 0.160$, and the new place is $k = 0.460$. The sum of squares falls from 0.0846 to 0.0036. Do it again at the new place.

| $t$ | curve | miss $r$ | slope $J$ | $J r$ | $J^2$ |
| --: | --: | --: | --: | --: | --: |
| 0 | 1.000 | 0 | 0 | 0 | 0 |
| 1 | 0.631 | −0.031 | −0.631 | 0.020 | 0.398 |
| 2 | 0.398 | 0.002 | −0.797 | −0.001 | 0.635 |
| 3 | 0.251 | −0.051 | −0.754 | 0.039 | 0.569 |
| sum | | | | 0.057 | 1.601 |

This step is $0.057/1.601 = 0.036$, and you are at $k = 0.496$. A third step moves by 0.001. You have arrived.

::: figure fig:cur-two-steps {fig=f5-05-two-steps-by-hand width=1}
The two steps in one picture: the curve before, after the first step and after the second. The arrows are the misses.
:::

Now look at the first table once more and forget the chemistry. There is a list of slopes and a list of misses. You multiplied them pair by pair, added, and divided by the sum of the squares. A machine can do that.

::: algorithm alg:cur-fit (A fit by steps downhill)
1. Start at the numbers that the person gives you. Compute the misses and their sum of squares $S$.
2. For each number of the model, find how fast the curve rises at each point when this number grows. These are the slopes.
3. Find the step for each number: slopes times misses, over slopes times slopes. Use only that part of the slopes that the other numbers cannot do as well.
4. Take the step. If $S$ is larger there than before, go back and take half of the step, then a quarter, and so on.
5. Begin again with rule 2 at the new place.
6. Stop when $S$ does not get smaller any more, or after 200 steps with a message.
:::

A *non-linear fit* carries out such rules. It is called so because the curve is no straight line *in its numbers*, and that is the reason why one step is not enough. The curve may look as bent as you like. A model such as $a + bt + ct^2$ is still linear in $a$, $b$ and $c$, and the first step brings it home.

::: definition def:cur-nonlinear-fit (Non-linear fit) {lean="none: a definition, with nothing to prove"}
A **non-linear fit** finds the numbers of a model step by step, because the model is no straight line in at least one of them. It needs a place to start, and each step uses the slopes of the curve at the place where it stands.
:::

## The step as a program {#sec:cur-the-step}

The function `Share` is the fraction of @eq:cur-step. It gets two lists of the same length and says how many times you must take the list `a` to come as close to the list `r` as it can.

```go file=examples/F5/fit/fit.go region=share
// Share says how often to take the list a to come as close to the list r as it can.
func Share(a, r []float64) float64 {
    above, below := 0.0, 0.0
    for i := range a {
        above = above + a[i]*r[i]
        below = below + a[i]*a[i]
    }
    if below == 0 {
        return 0 // no point feels this number
    }
    return above / below
}
```

Go through it with your first table. `a` has the slopes 0, −0.741, −1.098, −1.220, and `r` has the misses. After the last round `above` is 0.520 and `below` is 3.241, and the function gives back 0.160. The question before the last line is there because nobody can divide by zero.

Now the model. It is a function too, and it gets its numbers in a list `p`: in `p[0]` the height, in `p[1]` the constant $k$. The second function gives the slopes $-t\,\mathrm{e}^{-kt}$ for all times.

```go file=examples/F5/cmd/05-walk/main.go region=model
func fading(p []float64, t float64) float64 {
    return p[0] * math.Exp(-p[1]*t)
}

// slopeK says for each time how fast the curve rises when k grows.
func slopeK(p, t []float64) []float64 {
    slope := []float64{}
    for i := range t {
        slope = append(slope, -t[i]*fading(p, t[i]))
    }
    return slope
}
```

We want to fit many models and not only this one. So the package gets the model as an argument, like a number or a text. In Go a function can be handed over in this way, and a kind of function can have a name:

```go file=examples/F5/fit/fit.go region=model
// Model gives the height of a curve at x, when the numbers of the curve are p.
type Model func(p []float64, x float64) float64
```

Every function that takes a list and a number and gives back a number is now a `Model`, and `fading` is one. The two functions that need it are `Misses` and `Sum`. Inside them the model has the short name `f`, and `f(p, x[i])` asks it for its height at one point.

```go file=examples/F5/fit/fit.go region=sum
// Misses gives for each point how far it lies above the curve.
func Misses(f Model, p, x, y []float64) []float64 {
    r := []float64{}
    for i := range x {
        r = append(r, y[i]-f(p, x[i]))
    }
    return r
}

// Sum gives the sum of the squares of all misses.
func Sum(f Model, p, x, y []float64) float64 {
    s := 0.0
    for _, r := range Misses(f, p, x, y) {
        s = s + r*r
    }
    return s
}
```

And here is the walk itself, for $k$ and nothing else. It is as plain as can be. It takes every step in full, and it stops when $k$ moves by less than 0.0005.

```go file=examples/F5/cmd/05-walk/main.go region=one
// walkK changes only k. It stops when k does not move any more.
func walkK(t, y []float64, k float64) {
    for n := 1; n <= 60; n++ {
        p := []float64{1, k}
        step := fit.Share(slopeK(p, t), fit.Misses(fading, p, t, y))
        if math.Abs(step) < 0.0005 {
            return
        }
        k = k + step
        fmt.Printf("%2d  k %.3f\n", n, k)
    }
}
```

The whole program is in the folders `examples/F5/fit` and `examples/F5/cmd/05-walk` of the repository of this book. It begins with your four points.

```text
$ go run ./F5/cmd/05-walk
four points, only k, from 0.3
 1  k 0.460
 2  k 0.496
 3  k 0.497
```

These are the numbers from your paper. The program has no idea that you did not need it.

## The same walk from three places {#sec:cur-three-places}

Now we break it. The points are the 21 readings of the opening, $\mathrm{e}^{-t}$ from 0 to 4 minutes in steps of 0.2, without any error. So the right answer is 1, and the walk has no excuse.

::: example ex:cur-three-starts (Three starts for k)
From 0.3 the walk goes to 0.635, 0.897, 0.992 and 1.000. Four steps, each one closer.

From 3 the first step leads to −0.766. A negative $k$ means a dye that grows out of nothing. Then the walk climbs back: −0.486, −0.194, 0.117, 0.450, 0.769, 0.959, 0.999, 1.000. Nine steps, and it is home.

From 6 the first step leads to −6.336. The next ones are −6.085, −5.834, −5.582, always a quarter of a unit. It takes 30 steps in all, and it comes home too.
:::

Why does it jump so far? Go to $k = 6$ and look at the points as the program sees them. The curve has fallen to 0.30 at the second reading and to 0.03 at the fourth. All the points lie far above it, and all vote for a much smaller $k$. But the curve hardly moves there when $k$ changes, because it is almost zero anyway. The slopes $J$ are tiny. So the program thinks: "I move so little with one unit of $k$, then I need many units." It divides a wish by a small number, and the step is −12.3. It has forgotten that the slopes will grow on the way.

And why does it come back in quarters? At $k = -6.3$ the curve is $\mathrm{e}^{6.3t}$, and at the last reading, after 4 minutes, it stands at about a hundred thousand million. This one point shouts so loudly that nobody hears the others. For it the best step is about $1/t$, and that is a quarter.

## Two numbers at the same time {#sec:cur-two-numbers}

In a real run the height at the start is not known for sure either. So the model has two numbers, the height and $k$. The ground is now a piece of land with two directions, and there are two lists of slopes. For the height the slope is $\mathrm{e}^{-kt}$, the same curve once more. For $k$ it is $-t$ times the height times $\mathrm{e}^{-kt}$, as before.

May each number compute its step by itself? Try it with the four points, at height 1 and $k = 0.3$. By itself the height would go down by 0.134, because the curve lies too high. By itself $k$ would go up by 0.160, for the same reason. If both do it, the curve sinks twice, and it is too low afterwards. It is as if two people each push a cart by the whole way that is missing. The cart ends up too far.

So each number may count only what *the other one cannot do*. Rule 3 of @alg:cur-fit says so, and `Share` can do this as well. It says how much of the height is in the slopes of $k$. We take this part out, and what is left belongs to $k$ and to nobody else.

```go file=examples/F5/fit/fit.go region=without
// without takes out of the list a all that the list b can do as well.
func without(a, b []float64) []float64 {
    n := Share(b, a)
    rest := []float64{}
    for i := range a {
        rest = append(rest, a[i]-n*b[i])
    }
    return rest
}
```

Here are the numbers for the four points. The first two rows are the slopes, and the last two are what each number has for itself.

| $t$ | 0 | 1 | 2 | 3 |
| -- | --: | --: | --: | --: |
| slope for the height | 1.000 | 0.741 | 0.549 | 0.407 |
| slope for $k$ | 0 | −0.741 | −1.098 | −1.220 |
| own slope of the height | 1.000 | 0.364 | −0.009 | −0.213 |
| own slope of $k$ | 0.817 | −0.135 | −0.649 | −0.887 |

With the own slopes, `Share` gives a step of −0.005 for the height and of 0.158 for $k$. Almost all the work belongs to $k$. That is what your eye would have said too: the first point sits on the curve, and only the fall is too slow.

A model with more numbers needs this for each of the others in turn. The function `own` does it, and it is in the same file. It gets the slopes of all numbers in a `map`, with the place of the number as its name. The step is then short:

```go file=examples/F5/fit/fit.go region=step
// Step gives the next step of each number, from all slopes and from the misses r.
func Step(all map[int][]float64, r []float64) []float64 {
    d := []float64{}
    for j := range len(all) {
        d = append(d, Share(own(all, j), r))
    }
    return d
}
```

::: figure fig:cur-code-step {fig=f5-05-code-of-the-step width=1}
One step on the table: slopes in, what the other number can do taken out, and the share of the misses that is left. The numbers are those of the four points.
:::

## The second bad start {#sec:cur-second-bad-start}

Now we send both numbers out together, on the 21 points without error. The height always starts at 1, which is the right value. Only the start of $k$ is bad.

::: example ex:cur-lost (The walk that does not come home)
From $k = 0.3$ the walk needs four steps. From 3 it falls to −0.960, climbs over −0.941, −0.653, 0.067 and 1.257, and is home after nine steps. And from 6:

```text
height from 1 and k from 6
 1  height 0.957  k -6.514
 2  height 1.19e-11  k -6.514
 3  height 1.19e-11  k -6.266
 4  height 3.13e-11  k -5.614
 5  height 3.95e-10  k -2.482
 6  height 0.000105  k 67084.103
 7  height 1  k 67084.103
```

Then it stops. This is the answer from the opening of the chapter.
:::

Follow it. After the first step the curve shoots up to 10¹¹ at the last point. In the second step the height repairs this in its own way, and shrinks to a hundredth of a thousand-millionth. Now the curve is flat on the floor, then it rises steeply at the end, and nothing fits any more. The steps get wilder. The sixth one throws $k$ up to 67,084. There the curve is 1 at $t = 0$ and zero at each later reading. Does it help to change $k$ a little? No. From 67,084 to 67,085 nothing moves at any of the points. All slopes are zero, so the step is zero. A step of zero looks like an arrival.

The number itself means nothing. It is made by rounding, in the last digits of numbers with sixteen of them, and another computer or another way of solving the same equations prints another one. This one comes from the slopes of @der:cur-one-step and our function `own`, with Go 1.26.5 on a server with a processor of the kind amd64. When we did the same sum with another program, it gave 66,214. Only the plot is always the same, and it is always bad.

::: figure fig:cur-walk {fig=f5-05-walk-of-the-fit width=1 interactive=walk-of-the-fit}
Two walks from $k = 6$ on the same points. With $k$ as the only unknown the walk comes home in quarters. With the height as a second unknown it is lost at the sixth step. On the site you set the start and count the steps.
:::

## A careful walk {#sec:cur-careful}

The plain walk made one mistake again and again. It believed in its parabola even when it had jumped far away. A careful person looks where the foot lands. If it is higher than before, the step was too long. So take half of it.

```go file=examples/F5/fit/fit.go region=lower
// lower makes one step. As long as the step leads uphill, it takes half of it.
func lower(f Model, p, x, y []float64, s float64) ([]float64, float64) {
    d := Step(allSlopes(f, p, x), Misses(f, p, x, y))
    for part := 1.0; part > 1e-9; part = part / 2 {
        q := []float64{}
        for j := range p {
            q = append(q, p[j]+part*d[j])
        }
        if sq := Sum(f, q, x, y); sq <= s {
            return q, sq
        }
    }
    return p, s // no part of the step leads lower
}
```

`s` is the sum of squares at the place where we stand. `part` is 1, then ½, then ¼. The first part that leads to a place not higher than `s` is taken. Do it with $k = 6$ as the only unknown. There $S$ is 1.48. The full step leads to −6.3, where $S$ has 23 digits. Half of it leads to −0.17, where $S$ is 35. A quarter leads to 2.9 with $S = 0.80$, and this is lower than 1.48. So the program goes there.

::: figure fig:cur-step-smaller {fig=f5-05-step-made-smaller width=1}
The first step from $k = 6$, in full, by half and by a quarter. The quarter is the first one that ends lower than the start. The axis of $S$ is logarithmic.
:::

`allSlopes` finds the slopes for any model without a formula for them. It changes one number by about a millionth, up and down, and looks how far the curve moves at each point. So you hand over the model and nothing else.

The function `Fit` in the same folder puts all six rules together. It stops when a step makes $S$ smaller by less than a tiny part of the size of the signal. It also asks two questions of its own. Before the walk: are there enough points, and does the start give a number at each of them? At each step: do the points still feel every number of the model? The result has the numbers in `P`, their uncertainties in `U`, the last sum of squares and the count of steps. Here is what the careful walk makes of the same points and of worse starts, with the height and $k$ both unknown:

```text
the careful walk
from  0.3  steps 5  height 1.0000  k 1.0000 ± 0
from    3  steps 4  height 1.0000  k 1.0000 ± 0
from    6  steps 5  height 1.0000  k 1.0000 ± 0
from   20  steps 6  height 1.0000  k 1.0000 ± 0
from  300  steps 0  height 1.0000  k 300.0000 ± 1.9e+26
number 2 of the model is 5000 now, and no point feels it; is there a better start?
```

From 6 it needs five steps now. Even 20 is good enough. The ± is zero because the points have no error. Then come the last two lines. From 300 the program makes no step at all and gives you your own guess back. But this time it also gives a warning. The uncertainty is a number with 27 digits, and it says: "I have no idea." From 5000 it refuses to print a number, and it asks you for a better start.

## When to stop {#sec:cur-when-to-stop}

When has a walk arrived? A good walk shows it by the size of its steps. In the run from 0.3 with $k$ as the only unknown the distance to the right answer was 0.36 after the first step, then 0.10, 0.008, 0.00005 and 0.0000000015. Near the lake each step does not take half of the way that is left. It takes nearly all of it, and the number of correct digits doubles each time, as with Newton.

::: figure fig:cur-when-to-stop {fig=f5-05-when-to-stop width=1}
How far $k$ still is from 1 after each step, on a logarithmic axis. The walk from 0.3 dives. The walk from 6 creeps for 25 steps and then dives as well.
:::

A creeping walk is no arrival. The walk from 6 moved by the same quarter twenty times, and a program with a limit of ten steps would have stopped at −4.1 with a straight face. So look at two things: how many steps there were, and why the walk ended. "It stopped" is not yet "it found".

## When two numbers pay for each other {#sec:cur-tied}

Look once more at the own slopes. The slope of $k$ lost something when we took out what the height can do. If two numbers do nearly the same to the curve, almost nothing is left. Then each of them can go far away from its best value, as long as the other one pays for it.

::: law law:cur-tied (Two numbers that are tied) {lean="none: the identity of a cleaned list and its correlation, not yet in the library"}
Let $\rho$ say how strongly two numbers of a fit are tied, from 0 for not at all to 1 or −1 for completely. What is left of the slopes of each number has the length $\sqrt{1-\rho^2}$ times the old length. So the uncertainty of each number is

$$ \frac{1}{\sqrt{1-\rho^2}} $$ {#eq:cur-tied}

times as large as it would be if the other number were known. On the ground of $S$ this is a long thin valley that runs across both directions.
:::

For the height and the $k$ of our 21 points, $\rho = 0.64$ and the factor is 1.3. That is harmless. For an enzyme in the next sections $\rho$ is 0.967, and the factor is 3.9. A valley can also be so long that the walk creeps along its floor. When $\rho$ comes near 1, you do not have two answers. You have one good answer for the two numbers together, and P4 shows how to report it (@law:hon-tied-numbers).

::: figure fig:cur-valley-of-two {fig=f5-05-valley-of-two width=1}
Lines of equal $S$ for two numbers of an enzyme, $K_\mathrm{M}$ and $V$, fitted to 18 runs. A larger $K_\mathrm{M}$ pays for a larger $V$. The dots are the steps of the walk. Data: Frère and others 2023 [@frere2023].
:::

::: figure fig:cur-check-walk {fig=f5-05-check-walk width=0.9}
For the check: a curve of $S$ with three places. Invented.
:::

::: check chk:walk-downhill
1. At which of the places A, B and C in @fig:cur-check-walk does the next step go to the right? At which one is the step close to zero, although the walk has not arrived?
2. Two points, $t = 1$ and $t = 2$, with $y = 0.4$ and $0.1$. The model is $\mathrm{e}^{-kt}$, and you stand at $k = 0$. Compute the misses, the slopes and the step.
3. Why does the point at $t = 0$ say nothing about $k$, but a lot about the height?
4. A program answers: height 2.1 ± 0.1, $k$ 0.55 ± 0.02, steps 0. What do you ask?
:::

The careful walk is hard to lose. But it goes only downhill, and it never asks whether there is a second valley behind the next ridge.
