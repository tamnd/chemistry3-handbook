---
title: Uphill on purpose
---

For ammonia we were lucky. The symmetry told us where the pass is, and we had only to stay flat. Most passes have no symmetry. Then a program must search for a place that is lowest in most directions and highest in one. A walk downhill never ends there, and a walk uphill does not either. You need a walk that does both at once.

## Up or down is the wrong question {#sec:sad-up-or-down}

We go back to the test surface of Chapter 4 (@eq:min-muller-brown), because there you can check every step by hand (@fig:sad-map). It has three valleys, two passes and no peak. The heights have no unit, and it is no molecule.

::: figure fig:sad-map {fig=q2-05-map-of-the-test-surface width=1}
The test surface of Müller and Brown [@pal2024], with its three valleys and two passes. The short lines at the passes show the two main directions: solid where the ground falls, dashed where it rises.
:::

The first idea is to turn the rule of @law:min-steepest around. If the way against the slope leads into a valley, does the way *along* the slope lead to a pass? We tried it from twelve places close to the left valley. Six walks ran up to the far right corner of the map and six over the upper edge. None came to a pass, and none came near one. The slope points away from the axis of the valley and up the nearest wall. The road to the pass goes along the *bottom* of the valley, where the ground rises least.

So look at the other rule, the one of the walker in the fog. Go up where it is most gentle, and stay at the bottom in the other direction. For this you have to know the two directions. The Hessian gives them.

## Split the slope {#sec:sad-split}

::: figure fig:sad-two-frames {fig=q2-05-four-forces-in-two-frames width=1}
One slope, two ways to split it. Left, along the axes of the map. Right, along the soft and the stiff direction of the ground. The black arrow is the same in both pictures.
:::

At each place you can turn the axes until they lie along the main directions of the ground (@fig:sad-two-frames). Call them $\mathbf v_1$ and $\mathbf v_2$. They have the length 1, and $\mathbf v_1$ belongs to the smaller curvature $b_1$. The part of the slope along $\mathbf v_1$ is $\mathbf v_1\cdot\mathbf g$. Now each direction can get its own order. Along $\mathbf v_1$ go *up*, and along $\mathbf v_2$ go *down*. The length comes from the curvature, as in the step of Newton (@eq:min-newton-one).

::: law law:sad-step (Up along one, down along the others) {lean="none: a rule for a walk, with starts from which it fails"}
A step towards a pass is
$$ \mathbf s = +\frac{\mathbf v_1\cdot\mathbf g}{|b_1|}\,\mathbf v_1 - \sum_{i \ge 2} \frac{\mathbf v_i\cdot\mathbf g}{|b_i|}\,\mathbf v_i . $$ {#eq:sad-step}
Here $\mathbf v_1$ is the main direction with the smallest curvature. If the step is longer than the radius of trust, keep its direction and shorten it.
:::

Look what the plus does. The force pulls you back into the valley, and along one direction you turn it around (@fig:sad-turned). The pass is now the bottom of a hollow that exists only on your paper. And the bars around the $b_i$ see to it that no step goes the wrong way, even where the ground bends the wrong way.

::: figure fig:sad-turned {fig=q2-05-turn-the-push-around width=1}
The forces around the high pass. Left, as they are: along one direction they lead away from it. Right, with the part along the soft direction turned around: all lead to the pass.
:::

::: example ex:sad-one-step (One step by hand)
*You stand at (−1.00, 0.80), as in @ex:min-pencil. The slopes are $g_x = 46.3$ and $g_y = -148.8$. The curvatures are $b_{xx} = 744.3$, $b_{xy} = -245.2$ and $b_{yy} = -215.3$. Take one step towards a pass, with the radius 0.1.*

*The two curvatures.* As in @ex:sad-curvatures:
$$ b = \frac{744.3 - 215.3}{2} \pm \sqrt{479.8^2 + 245.2^2} = 264.5 \pm 538.8, $$
so $b_1 = -274.3$ and $b_2 = 803.3$.

*The two directions.* For $b_1$ the first row of the table asks for $(744.3 + 274.3)\,v_x = 245.2\,v_y$. So $v_x/v_y = 0.241$, and with the length 1 it is $\mathbf v_1 = (-0.234, -0.972)$. At a right angle to it stands $\mathbf v_2 = (0.972, -0.234)$. Whether you write a direction or its opposite does not matter.

*The parts of the slope.*
$$ \mathbf v_1\cdot\mathbf g = -10.8 + 144.6 = 133.8, \qquad \mathbf v_2\cdot\mathbf g = 45.0 + 34.8 = 79.8. $$

*The step.* Up along the first, $133.8/274.3 = 0.488$. Down along the second, $-79.8/803.3 = -0.099$. Together these make 0.498. That is five times more than you may go, so shorten it to 0.1:
$$ \mathbf s = 0.201 \times \big(0.488\,\mathbf v_1 - 0.099\,\mathbf v_2\big) = (-0.042, -0.091). $$

*Compare.* The new place is (−1.042, 0.709), and the height has gone from −64.6 up to −54.0. In Chapter 4 the walker went the other way from the same place, down into the left valley. Five more steps of the new kind bring her to the high pass.
:::

## How far can you trust a parabola? {#sec:sad-trust}

Why did we cut the step? The curvatures are true for the place where you stand. The formula behaves as if they were the same everywhere. At the high pass we can test how good that is (@fig:sad-trust). Go along the soft direction and compare the ground with the parabola that has the same curvature.

| Distance | Parabola | Ground, one side | Ground, other side |
| ---: | ---: | ---: | ---: |
| 0.1 | −3.8 | −4.2 | −2.9 |
| 0.2 | −15.0 | −15.9 | −8.0 |
| 0.3 | −33.8 | −27.7 | −10.6 |

At 0.1 the parabola is still useful. At 0.3 it promises three times too much on one side. So 0.1 is a fair *radius of trust* for this land. For molecules the numbers are smaller. The program geomeTRIC begins the search for a pass with a radius of 0.01 and never goes above 0.03, unless you ask for more [@geometrictransition2026].

::: figure fig:sad-trust {fig=q2-05-radius-of-trust width=1}
The ground along the soft direction of the high pass, and the parabola with the same curvature. The grey band has the radius 0.1.
:::

## The walk {#sec:sad-the-walk}

Here is the rule as a program. `Bend` and `Main` stand beside `At` in the folder `examples/Q2/surface` and give the curvatures. `Split` makes the two directions. The angle `turn` is the angle of the stiff direction.

```go file=examples/Q2/pass/pass.go region=split
// Split gives two directions at a place: along the first the land bends
// least, and the second is at a right angle to it.
func Split(p place) (soft, stiff place) {
    xx, xy, yy := surface.Bend(p)
    turn := math.Atan2(2*xy, xx-yy) / 2
    return place{X: -math.Sin(turn), Y: math.Cos(turn)},
        place{X: math.Cos(turn), Y: math.Sin(turn)}
}
```

```go file=examples/Q2/pass/pass.go region=step
// Step goes up along the soft direction and down along the stiff one,
// and never farther than the radius of trust.
func Step(p place, radius float64) place {
    _, slope := surface.At(p)
    soft, stiff := Split(p)
    low, high := surface.Main(p)
    up := slope.Dot(soft) / math.Abs(low)
    down := -slope.Dot(stiff) / math.Abs(high)
    step := soft.Times(up).Plus(stiff.Times(down))
    if step.Long() > radius {
        step = step.Times(radius / step.Long())
    }
    return step
}
```

Compare the two lines `up` and `down`. They differ by one sign, and this sign is the whole difference between a search for a valley and a search for a pass. The program repeats the step until the slope is below 0.001. From three starts it prints this:

```text
start (-0.70, 1.20)
  13 steps to (-0.8220, 0.6243), height -40.66
  curvatures -750.9 and 490.2
start (0.50, 0.00)
  11 steps to (0.2125, 0.2930), height -72.25
  curvatures -735.2 and 510.9
start (-0.50, 1.50)
  no pass in 200 steps
```

::: figure fig:sad-walk {fig=q2-05-walk-uphill width=1 interactive=walk-uphill}
Three walks uphill. Two of them end on a pass, and the third one goes to and fro on the outer wall. On a screen you go step by step and see the height.
:::

Look at the first walk in @fig:sad-walk. At one moment it stands at −33.9, which is *higher* than the pass where it ends, and then it comes down to −40.7. This is no mistake. The walk went up along one direction and later down along the other one. The energy along such a search is no way that a molecule takes, and you must not draw it as one.

Real programs work with the same idea. One direction is made as high as possible and all others as low as possible [@geometrictransition2026]. They write $b_i - \lambda$ in place of $|b_i|$, where the number $\lambda$ is chosen anew for each step. It shortens the steps smoothly and keeps the sign right. And they do not compute the Hessian at each step. They do it once at the start, by differences of slopes, and then mend it with the notes from the way, as in @law:min-learned.

## Starts that fail {#sec:sad-starts-that-fail}

At the beginning of the chapter you wrote down a letter. We let the walker begin at 2475 places of a grid and go 200 steps at most.

| End of the walk | Starts | Share |
| --- | ---: | ---: |
| high pass | 1200 | 48 % |
| low pass | 330 | 13 % |
| nowhere | 945 | 38 % |

The answer is C. She never comes to a peak, since this land has none. But more than a third of her walks end nowhere. She gets onto the steep outer wall, where the softest direction leads along the wall and up. Then the land bends, the soft and the stiff direction change their roles, and she steps back. So she goes to and fro for ever (@fig:sad-starts).

::: figure fig:sad-starts {fig=q2-05-starts-that-fail width=1}
Each small square is a start, and its colour shows where the walk ends. White starts never settle. The three black points are the valleys.
:::

Look at the ground around the deep left valley. It is almost all white. We tried six starts there, 0.07 and 0.14 from the bottom, and only one came to a pass. That is bad news, because the valley is just the place that you know. **From the bottom of a valley, nearly every search is lost.** The walker follows the softest direction, and the softest direction at the bottom need not lead to any pass.

::: misconception mis:sad-uphill (Start in the valley and go up)
"I have the minimum, so I start there and let the program climb to the transition state." It sounds natural, for a real molecule does begin in its valley. But the program has no goal. It takes the softest direction, and in a molecule that may be the turn of a methyl group. The search then ends at the pass of this turn, or nowhere. What helps is a guess near the pass (@sec:sad-where-to-begin). We have no study about this idea. The figure above is our own small test.
:::

## Where to begin {#sec:sad-where-to-begin}

A good start is near the pass, so you need a guess. The oldest one is a straight line. You know the two valleys. Go from one to the other in equal pieces, compute the energy at each piece and take the highest one (@fig:sad-straight).

::: figure fig:sad-straight {fig=q2-05-straight-line-guess width=1}
The straight line from the left valley to the middle one, and the heights along it. Its highest point is far above the pass. From there the walk needs nine steps to the pass.
:::

| Line | Highest point | Its height | The pass | Steps from there |
| --- | --- | ---: | ---: | ---: |
| left to middle | (−0.312, 0.969) | +3.4 | −40.7 | 9 |
| middle to right | (0.216, 0.294) | −72.2 | −72.2 | 2 |

In the second line the guess is almost the pass itself. In the first it is 0.62 away and 44 units too high. Both work, because the program walks on from there. The guess is not the answer. It only has to lie on the right side of the wall.

With molecules you do the same by hand. You ask which bonds or angles must change, and put them halfway. For ammonia that is the flat shape. For a chain that turns, it is the twist in which the groups stand one behind the other. A sketch of the pass before the calculation is half of the work, and no program does it for you.

::: check chk:sad-uphill
1. In which direction does the rule of @law:sad-step go up, and in which does it go down?
2. A walk uphill begins exactly at the bottom of a valley. How long is its first step?
3. Look at @fig:sad-check-step. Which arrow is the next step towards a pass?
4. A search goes from −64.6 over −33.9 to −40.7. A student writes, "The barrier is 30.7." What are his two mistakes?
:::

::: figure fig:sad-check-step {fig=q2-05-check-next-step width=1}
A place on the test surface with its soft and stiff direction, and four arrows A to D.
:::
