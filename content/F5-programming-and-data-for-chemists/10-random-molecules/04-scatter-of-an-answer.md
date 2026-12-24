---
title: The scatter of an answer
---

Run a program with random numbers twice with two seeds, and you get two answers. Which one do you believe? You cannot say before you know how far the answers of such a program usually lie apart. So an answer from random trials has two parts: the number, and its scatter.

## Points in a circle {#sec:rnd-pi}

We take a question whose answer we know, so that we can see how the method does. Draw a square with the side 1 and a quarter of a circle in it with the radius 1. The square has the area 1, and the quarter circle has the area $\pi/4$. Now throw points into the square without aiming. The share that lands in the quarter circle is about $\pi/4$, and four times this share is about $\pi$.

::: figure fig:rnd-circle {fig=f5-10-points-in-a-circle width=1}
400 points of the good dice with the seed 10. The filled ones lie inside the quarter circle, and the open ones outside. The filled ones are counted.
:::

By hand it goes like this. The first two numbers of the seed 10 are 0.7850 and 0.0593. The point lies at 0.785 to the right and 0.059 upwards. Its distance from the corner is less than 1, because $0.785^2 + 0.059^2 = 0.62$. It counts. The next point has 0.1476 and 0.8311, and $0.148^2 + 0.831^2 = 0.71$. It counts too.

```go file=examples/F5/dice/dice.go region=inside
// Inside throws points into a square with the side 1 and gives the share that lies
// in the quarter circle.
func Inside(points int, r *rand.Rand) float64 {
    inside := 0
    for i := 0; i < points; i++ {
        x, y := r.Float64(), r.Float64()
        if x*x+y*y < 1 {
            inside++
        }
    }
    return float64(inside) / float64(points)
}
```

The next program throws 100 points, then 400, then 1600, and so on. Each time it takes four times as many, and begins again with the seed 10. It prints the answer and the scatter `u`, whose formula comes in a moment.

```go file=examples/F5/cmd/10-pi/main.go region=pi
    for points := 100; points <= 102400; points = points * 4 {
        share := dice.Inside(points, dice.New(seed))
        u := math.Sqrt(share * (1 - share) / float64(points))
        fmt.Printf("%6d points: %.3f, scatter %.3f\n", points, 4*share, 4*u)
    }
```

```text
$ go run ./F5/cmd/10-pi
seed 10
   100 points: 3.200, scatter 0.160
   400 points: 3.150, scatter 0.082
  1600 points: 3.170, scatter 0.041
  6400 points: 3.178, scatter 0.020
 25600 points: 3.149, scatter 0.010
102400 points: 3.145, scatter 0.005
```

Go down the last column. Four times the points, half the scatter. Then again four times the points, and again half. Now look at the answers. They do not come nearer to 3.1416 step by step. The answer with 400 points is better than the one with 6400. That was luck, and you can see that it was luck only because you know $\pi$. In a real question you do not know it. Then the scatter is all that you have.

::: figure fig:rnd-fan {fig=f5-10-fan-of-answers width=1}
Fifty runs with fifty seeds. Each line is one answer for $\pi$ that changes while points are added. The band shows the scatter, on both sides of the true value. About two thirds of the lines are inside it at any place.
:::

## The law of the root {#sec:rnd-root}

::: law law:rnd-root-n (Four times the trials, half the scatter) {lean="none: the general law stands in S1, and here it is used for trials of a program"}
If an answer is the mean of $n$ trials that do not depend on one another, and one trial has the spread $s$, then the answer has the scatter

$$ u = \frac{s}{\sqrt n}. $$

For a share $q$ that is counted in $n$ trials, the spread of one trial is $\sqrt{q(1-q)}$, so $u = \sqrt{q(1-q)/n}$.
:::

You know this law from repeated weighings (@law:sca-mean-of-many). A trial of a program is a kind of weighing. The answer lies within one $u$ of the true value in about two of three runs, and within $2u$ in about 19 of 20.

The law needs one thing: the trials must not know of one another. The next section has a random walk in which each trial is a neighbour of the last one. There the law promises too much.

::: example ex:rnd-pi (How many points for two decimals?)
You want $\pi$ with a scatter of 0.01. The share is $q = \pi/4 = 0.785$, and one point has the spread $\sqrt{0.785 \times 0.215} = 0.411$. The answer is four times the share, so its scatter is $4 \times 0.411/\sqrt n = 1.64/\sqrt n$. Set this equal to 0.01:

$$ n = \left(\frac{\qty{1.64}{}}{\qty{0.01}{}}\right)^2 \approx \qty{27000}{}. $$

One more decimal, a scatter of 0.001, costs a hundred times as much: 2.7 million points. As a way to $\pi$ this is a poor one. Archimedes had two decimals without any dice.
:::

::: figure fig:rnd-more-trials {fig=f5-10-add-more-trials width=1 interactive=add-more-trials}
The scatter of $\pi$ against the number of points. The curve falls fast at first and then hardly at all. On the site you add points and see the answer and its band.
:::

Why does anybody use the method, then? Because the law of the root does not ask how hard the question is. To count molecules in a cell with ten kinds of messages, or to find the pressure of a liquid of many molecules, there is no formula. The random trials still work, and they still tell how good they are.

## How to say it {#sec:rnd-say-it}

::: figure fig:rnd-answer {fig=f5-10-answer-with-scatter width=1}
Two ways to print the same run of 1600 points. The upper one has seven digits after the point, and five of them are noise. The lower one can be checked by a stranger.
:::

An answer from random trials is complete when it has four things: the number, its scatter, the number of trials, and the seed. For our run with 1600 points write: 3.17 ± 0.04 (1600 points, seed 10). The digits after that belong to these dice and not to $\pi$.

::: pitfall pit:rnd-seed-shopping (Shopping for a seed)
You run a program with the seeds 1, 2 and 3, and the third gives the number that you hoped for. If you now report "seed 3", every word in your report is true, and the report misleads. Choose the seed and the number of trials before you look. If you run several seeds, report them all, and take their mean.
:::

::: misconception mis:rnd-even (Random means even)
*The idea:* if 30 molecules move by chance through 30 equal boxes, there will be about one in each box. Perhaps a box or two will be empty.

*What is true:* on average 10.8 of the 30 boxes are empty (@sec:rnd-say-it). A certain box is missed by one molecule with the chance 29/30, and by all thirty with the chance $(29/30)^{30} = 0.362$. That is more than one box of three. A picture in which each box has one molecule looks random to many eyes, and it is a crystal. We looked for no study on this idea, so take it as an easy slip. In @exr:rnd-boxes you count the boxes yourself.
:::

::: check chk:scatter-of-an-answer
1. In @fig:rnd-check-trials the scatter with 100 trials is 0.4. How many trials bring it down to 0.1?
2. A program answers 0.52 ± 0.03, and a second one 0.47 ± 0.04. Do they disagree?
3. Somebody writes "$\pi$ = 3.1700000, computed by random points". What is missing?
4. A run takes 10 minutes and has a scatter of 4 percent. How long does it take to get 0.4 percent?
:::

::: figure fig:rnd-check-trials {fig=f5-10-check-trials width=0.9}
For the first question. The scatter of an answer against the number of trials.
:::

So far the molecules were gone or not gone. Now one of them gets a choice between two levels.
