---
title: Downhill with a pencil
---

A real molecule is a poor place to learn walking. Water already has nine numbers, and nobody can draw a land with nine directions. So we take a land with two. It fits on a page, each of its heights is a short sum, and you can walk on it with a pencil. You learn the oldest rule for going down, and you see where it gets stuck.

## A land for practice {#sec:min-test-surface}

In 1979 K. Müller and L. D. Brown made up a surface to try out their method [@pal2024]. It is no molecule. The two coordinates $x$ and $y$ have no unit, and the height has none either. But it has what a real surface has: valleys, passes and slopes that run aslant. Four pieces are added up:
$$ E(x, y) = \sum_{k=1}^{4} A_k\, \mathrm{e}^{a_k (x-x_k)^2 + b_k (x-x_k)(y-y_k) + c_k (y-y_k)^2}. $$ {#eq:min-muller-brown}

| Piece | $A$ | $a$ | $b$ | $c$ | $x_k$ | $y_k$ | What it is |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | −200 | −1 | 0 | −10 | 1 | 0 | a hollow at the lower right |
| 2 | −100 | −1 | 0 | −10 | 0 | 0.5 | a hollow in the middle |
| 3 | −170 | −6.5 | 11 | −6.5 | −0.5 | 1.5 | a long hollow, aslant, at the upper left |
| 4 | 15 | 0.7 | 0.6 | 0.7 | −1 | 1 | a wall that rises to the outside |

::: figure fig:min-map {fig=q2-04-map-of-the-test-surface width=1}
The test surface as a map. Lines join places of equal height. There are three valleys and, between them, two passes.
:::

::: example ex:min-three-valleys (Three valleys, two passes)
*Where are the flat places of the surface of @fig:min-map, and which valley is the lowest?*

We let a program find them, with the slopes zero to eight digits.

| Place | $x$ | $y$ | Height |
| --- | ---: | ---: | ---: |
| left valley | −0.558 | 1.442 | −146.70 |
| right valley | 0.623 | 0.028 | −108.17 |
| middle valley | −0.050 | 0.467 | −80.77 |
| high pass, left to middle | −0.822 | 0.624 | −40.66 |
| low pass, middle to right | 0.212 | 0.293 | −72.25 |

*Check one with a calculator.* In the left valley the pieces 1 and 2 are nearly zero, because they lie far away. Piece 3 has $x - x_3 = -0.058$ and $y - y_3 = -0.058$, so its exponent is $-6.5 \times 0.0034 + 11 \times 0.0034 - 6.5 \times 0.0034 = -0.007$. It gives $-170 \times 0.993 = -168.8$. Piece 4 gives about $+22$. The sum is near −147.

*Compare.* The left valley is the lowest. The middle one is separated from the right one by a pass that is only 8.5 higher. Remember this small hill. It will send walkers to the wrong side.
:::

You see the whole map at one glance. The walker does not. On each place she gets three numbers: the height, the slope along $x$ and the slope along $y$.

::: figure fig:min-surface-in-space {fig=q2-04-test-surface-in-space width=1 interactive=test-surface-in-space}
The same surface in space. On a screen you can turn it and look into the valleys from all sides.
:::

## One step by hand {#sec:min-one-step}

The slope is a small arrow on the map. It points to where the ground rises fastest. So the opposite direction goes down fastest, and the first rule writes itself.

::: law law:min-steepest (The step along the slope) {lean="none: a rule for a walk; that its first small piece goes down follows from the slope"}
Go against the slope. Make the step as long as the slope, times a factor $t$ that you choose:
$$ \mathbf s = -t\,\mathbf g. $$ {#eq:min-steepest}
Where the ground is steep the step is long, and where it is flat the step is short.
:::

::: example ex:min-pencil (Three steps with a pencil)
*Start at (−1.00, 0.80) with the factor 0.0002. Where are you after three steps?*

*The slope at the start.* The program gives the height −64.63 and the slopes $g_x = 46.3$ and $g_y = -148.8$. The ground rises with $x$ and falls with $y$.

*Guess.* Which way will the step go: to the left and up on the map, or to the right and down?

*Step 1.* Multiply both slopes by −0.0002:
$$ s_x = \qty{-0.0002}{} \times \qty{46.3}{} = \qty{-0.0093}{}, \qquad s_y = \qty{-0.0002}{} \times (\qty{-148.8}{}) = +\qty{0.0298}{}. $$
You stand at (−1.0093, 0.8298). It is up on the map and down on the land.

*What should happen to the height?* For a small step the change of the height is slope times step, added over both directions: $46.3 \times (-0.0093) + (-148.8) \times 0.0298 = -4.9$. The program gives −69.43 for the new place, which is 4.8 lower. The rule kept its promise almost in full.

*Steps 2 and 3.* Go on in the same way with the slopes of each new place.

| Step | $x$ | $y$ | Height | $g_x$ | $g_y$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | −1.0000 | 0.8000 | −64.63 | 46.3 | −148.8 |
| 1 | −1.0093 | 0.8298 | −69.43 | 28.2 | −149.2 |
| 2 | −1.0149 | 0.8596 | −73.93 | 6.3 | −143.8 |
| 3 | −1.0162 | 0.8884 | −77.94 | −15.9 | −135.0 |

*Look at it.* Three steps, and you are 13 lower. The valley is 69 lower still. If you go on like this, how many steps will it take? Write down a number. The program will tell you in a moment.
:::

::: figure fig:min-three-steps {fig=q2-04-three-steps-by-hand width=1}
The three steps of @ex:min-pencil on an enlarged piece of the map. Each step stands at a right angle to the line of equal height on which it begins.
:::

## The rule as a program {#sec:min-fixed-program}

Now give the work away. In words the rule is short.

::: algorithm alg:min-steepest (Downhill with a fixed factor)
1. Compute the height and the slope where you stand.
2. If the slope is smaller than a mark that you have set, stop. You are at a flat place.
3. Go by $-t\,\mathbf g$.
4. Begin again with rule 1. After a fixed number of steps give up and say so.
:::

The program needs a land and a walker. The land is @eq:min-muller-brown with its slopes. `At` goes through the four pieces and adds what each of them gives.

```go file=examples/Q2/surface/surface.go region=surface
// A hill is height * exp(a*u*u + b*u*v + c*v*v), with u = x - x0 and v = y - y0.
// With a height below zero it is a hollow.
type hill struct{ height, a, b, c, x0, y0 float64 }

var hills = []hill{
    {-200, -1, 0, -10, 1, 0},
    {-100, -1, 0, -10, 0, 0.5},
    {-170, -6.5, 11, -6.5, -0.5, 1.5},
    {15, 0.7, 0.6, 0.7, -1, 1},
}

// At gives the height of the land at a place, and the two slopes there.
func At(p Place) (height float64, slope Place) {
    for _, h := range hills {
        u, v := p.X-h.x0, p.Y-h.y0
        part := h.height * math.Exp(h.a*u*u+h.b*u*v+h.c*v*v)
        height += part
        slope.X += part * (2*h.a*u + h.b*v)
        slope.Y += part * (h.b*u + 2*h.c*v)
    }
    return height, slope
}
```

Compare `slope.X` with your calculus. The slope of $\mathrm{e}^{q}$ is $\mathrm{e}^{q}$ times the slope of $q$, and here the slope of the exponent along $x$ is $2au + bv$. A `Place` holds two numbers, and the same kind of pair also serves for a slope and for a step.

The walker is @alg:min-steepest line by line. `Small` is 0.001.

```go file=examples/Q2/walk/walk.go region=fixed
// Fixed goes downhill. Each step is the slope times a factor that never changes.
func Fixed(p place, factor float64, most int) (path []place, settled bool) {
    path = append(path, p)
    for len(path) <= most {
        _, slope := surface.At(p)
        if slope.Long() < Small {
            return path, true
        }
        p = p.Plus(slope.Times(-factor))
        path = append(path, p)
    }
    return path, false
}
```

The whole program is in the folders `examples/Q2/surface`, `examples/Q2/walk` and `examples/Q2/cmd/04-three-walks` of the repository of this book. It begins with your three steps.

```text
$ go run ./Q2/cmd/04-three-walks
Fixed factor 0.0002 from (-1.00, 0.80)
step       x       y   height  slope x  slope y
   0 -1.0000  0.8000   -64.63     46.3   -148.8
   1 -1.0093  0.8298   -69.43     28.2   -149.2
   2 -1.0149  0.8596   -73.93      6.3   -143.8
   3 -1.0162  0.8884   -77.94    -15.9   -135.0
```

Your table and the table of the program should agree. And the answer to the question at the end of @ex:min-pencil is 160. If you wrote down 20, you are in good company. Most of these 160 steps are tiny. Near the valley the slope is small, so the rule makes small steps where a hurried walker would like to be done.

## How long may a step be? {#sec:min-how-long}

So why not take a larger factor? Try it from another place, (−0.75, 0.80), with eight factors. Guess first: what happens if 0.0002 becomes 0.0004, and what at 0.0008?

```text
Fixed factor from (-0.75, 0.80), at most 1000 steps
0.00010  319 steps
0.00020  157 steps
0.00030  103 steps
0.00040   76 steps
0.00045   67 steps
0.00050  not settled
0.00060  not settled
0.00080  not settled
```

At first it goes as one hopes: twice the factor, half the steps. Then comes a wall. Between 0.00045 and 0.00050 the walk stops coming to an end at all (@fig:min-steps-against-factor).

::: figure fig:min-steps-against-factor {fig=q2-04-steps-against-factor width=1}
Number of steps against the factor, from (−0.75, 0.80). At the dashed line it is over. To the right of it no walk settles.
:::

Where does the wall come from? Stand near the bottom of a valley that has the form of a parabola. If its curvature is $b$ and you are off by $u$, the slope is $bu$. The rule sends you to
$$ u_\text{new} = u - t\,b\,u = (1 - tb)\,u. $$ {#eq:min-one-factor}
Each step multiplies your distance by the same number, $1 - tb$. If it is 0.5, you halve the distance each time. If it is −0.5, you land on the other side, but at half the distance. And if it is −1.1, you jump to the other side and stand *farther* away than before.

::: example ex:min-step-too-long (Where is the wall?)
*The left valley has the curvature 4068 across and 410 along. Which factor is too large? And why does the walk need so many steps?*

*Across the valley.* The number $1 - tb$ must lie between −1 and 1, so $tb$ must be below 2:
$$ t < \frac{2}{4068} = \qty{0.00049}{}. $$
This is the wall. The factor 0.00045 lies a little below it and 0.00050 a little above.

*Along the valley.* Take $t = 0.0002$. Here each step multiplies the distance by $1 - 0.0002 \times 410 = 0.918$. You lose 8 percent of the way in each step.

*How many steps is that?* The slope has to fall from about 130 to 0.001, by a factor of 130,000. From $0.918^n = 1/130{,}000$ follows $n = \ln 130{,}000 / 0.0856 = 138$. The program counted 157, because the beginning of the way is not yet a parabola.

*Compare.* The steep side sets the largest factor, and the flat side needs a large one. You cannot please both. The ratio of the two curvatures, here ten, decides how long the walk is.
:::

::: figure fig:min-to-and-fro {fig=q2-04-to-and-fro width=1}
The end of two walks in the left valley, enlarged. With 0.0002 the walk creeps along the bottom and arrives. With 0.0006 it jumps from side to side, and the jumps grow until they stay the same.
:::

::: figure fig:min-choose-the-step {fig=q2-04-choose-the-step width=1 interactive=choose-the-step}
Three walks from the same start with the factors 0.0001, 0.0004 and 0.0006. On a screen you choose the factor yourself.
:::

Ten is a mild ratio. In a real molecule a stretched bond pushes back hundreds of times harder than a twisted one. Then the walk with one fixed factor takes thousands of steps, and each step costs a full calculation.

## Look along the line {#sec:min-search}

One repair needs no new idea. Do not trust the factor, test it. Take a long step and compute the height there. If you did not go down, halve the step and test again (@fig:min-search).

::: figure fig:min-search {fig=q2-04-search-along-the-line width=1}
The height along the direction of the slope from (−0.74, 1.17), where the walk from (−1.00, 0.80) stands after four steps. The first try goes too far and ends higher than the start. The second try, half as long, is taken.
:::

From (−1.00, 0.80) this walk needs 53 steps in place of 160, and it does not run into the wall. But it is not free. Each test on the way costs a calculation too, and in the long valley it still goes to and fro. The direction is the trouble, and no length can repair a bad direction. The slope points *across* the valley, and the village lies *along* it.

::: check chk:min-downhill
1. You stand at a place with the slopes $g_x = -20$ and $g_y = 5$. Where does the rule send you with the factor 0.001?
2. In which direction does the ground rise fastest there, and in which direction does it not rise at all?
3. A bowl has the curvature 500 in all directions. Which factor brings you to the bottom in one step? From which factor on do you never arrive?
4. @fig:min-check-crawl shows three walks with the factors 0.0001, 0.0004 and 0.0006. Which is which?
:::

::: figure fig:min-check-crawl {fig=q2-04-check-crawl-or-jump width=1}
Three walks from the same start. Only the factor is different.
:::
