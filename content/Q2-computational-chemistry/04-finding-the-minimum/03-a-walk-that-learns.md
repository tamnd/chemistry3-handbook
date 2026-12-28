---
title: A walk that learns
---

The slope says which way is down. It does not say how far. This section adds the missing number, the curvature, and with it a walk of 160 steps shrinks to nine. The surprise is that nobody has to compute the curvature. The walker already has it in her notes.

## Two slopes tell a bend {#sec:min-bend}

Take one direction only. You stand at a place and the slope is $g$. You go a step $s$, and there the slope is $g'$. The curvature is the change of the slope for each piece of the way:
$$ b = \frac{g' - g}{s}. $$ {#eq:min-two-slopes}
A soft valley has a small $b$, and its slope changes slowly. In a hard one it changes fast.

Now you know three things about the land near you: how high it is, how steep, and how bent. There is one parabola that has the same three numbers. Its lowest place is easy to find, and with some luck the lowest place of the land lies near it.

::: figure fig:min-parabola {fig=q2-04-parabola-that-fits width=1}
The energy of water while one $\ce{O-H}$ bond is pulled, and the parabola that has the same height, slope and bend at 100 pm. HF/cc-pVDZ, computed here. Its lowest place is at 93.5 pm, and that of the curve is at 94.6 pm.
:::

::: example ex:min-two-slopes (From two slopes to the bottom)
*One $\ce{O-H}$ bond of water is pulled, and the rest of the molecule stays. The program prints the slope at two lengths. Where is the lowest place?*

*The two slopes.* They are −0.0641 $E_\mathrm{h}$/bohr at 90 pm and +0.0527 $E_\mathrm{h}$/bohr at 100 pm. One goes down to the right and the other one up. So the bottom lies between them.

*The curvature.* The way is $10/52.918 = 0.1890$ bohr. From @eq:min-two-slopes:
$$ b = \frac{\qty{0.0527}{} - (\qty{-0.0641}{})}{\qty{0.1890}{}} = \qty{0.618}{}\,E_\mathrm{h}/\mathrm{bohr}^2. $$

*The bottom.* The slope at 100 pm has to fall by 0.0527 to become zero. This takes $0.0527/0.618 = 0.0853$ bohr, or 4.5 pm. So the bottom should be at 95.5 pm.

*Compare.* The curve has its lowest place at 94.6 pm. We began 5 pm away and are now 0.9 pm away, with two slopes and one division.
:::

::: derivation der:min-newton (The step of Newton)
*In one direction.* Near the place where you stand, the height is
$$ E(s) \approx E_0 + g\,s + \tfrac{1}{2} b\,s^2 . $$
It is lowest where its slope is zero, so $g + b s = 0$, and
$$ s = -\frac{g}{b}. $$ {#eq:min-newton-one}
The factor $t$ of @law:min-steepest is not free any more. It is $1/b$.

*In many directions.* Each direction has its own slope, and a step along $x$ can also change the slope along $y$. So the curvatures form a table. The number in row $i$ and column $k$ says how much the slope $i$ changes for a step along $k$. Write $\mathsf B$ for the table. The slope at the new place is $\mathbf g + \mathsf B\,\mathbf s$, and it should be zero:
$$ \mathsf B\,\mathbf s = -\mathbf g, \qquad \mathbf s = -\mathsf B^{-1}\mathbf g. $$ {#eq:min-newton}
:::

::: definition def:min-hessian (Hessian) {lean="none: a definition, with nothing to prove"}
The **Hessian** $\mathsf B$ of an energy is the table of all its second derivatives. The number in row $i$ and column $k$ tells how much the slope along $i$ changes for a small step along $k$. The table is symmetric, because the order of two derivatives does not matter (@thm:var-schwarz).
:::

It has its name from Ludwig Otto Hesse, who worked with such tables in the 19th century [@wikipediahessian2026]. A water molecule has nine coordinates, so its Hessian has 81 numbers (@fig:min-matrix). Alanine has 13 atoms and 1521 numbers.

::: figure fig:min-matrix {fig=q2-04-curvature-matrix-of-water width=1}
The Hessian of water at its best shape, as coloured squares. HF/cc-pVDZ, computed here. Blue is above zero, red is below, and white is zero. H1 lies on the $x$ axis, so its large square is the one for $x$ with $x$. The rows for $z$ are white, because a move out of the plane begins as a turn of the whole molecule.
:::

::: example ex:min-newton (One jump in the left valley)
*You stand at (−0.60, 1.40) on the test surface. The slopes are $g_x = -16.83$ and $g_y = -16.42$, and the curvatures are $b_{xx} = 2202$, $b_{xy} = -1814$ and $b_{yy} = 2195$. Where does the step of Newton lead?*

*Two equations.* From @eq:min-newton:
$$ 2202\,s_x - 1814\,s_y = \qty{16.83}{}, \qquad -1814\,s_x + 2195\,s_y = \qty{16.42}{}. $$

*Solve them.* Add the two. This gives $388\,s_x + 381\,s_y = 33.25$. The two numbers in front are nearly equal, and so are the two equations, so try $s_x = s_y$. Then $s = 33.25/769 = 0.0432$.

*Check in the first equation.* $(2202 - 1814) \times 0.0432 = 16.8$. It fits.

*Compare.* The new place is (−0.5568, 1.4432). The bottom lies at (−0.5582, 1.4417). You were 0.059 away, and now it is 0.002. A step along the slope with the best factor would have left you with more than half of the way.
:::

::: figure fig:min-one-jump {fig=q2-04-one-jump-if-it-is-a-bowl width=1}
Two steps from (−0.60, 1.40) in the left valley. The green one goes along the slope with the factor 0.0002, and the blue one is the step of Newton.
:::

## A step that goes uphill {#sec:min-uphill}

This sounds like the end of all trouble. It is not. Look again at the derivation. We asked for the place where the slope is *zero*, and nobody said that it should be low. On a ridge the parabola is bent downwards, and its flat place is a top.

Start at (−0.75, 0.55) and follow Newton without a question (@fig:min-newton-wrong). The heights are −43.52, −41.26, −40.69, −40.66, −40.66. The walk goes *up*, and it settles on the high pass to four decimals. It did what was written. There the slope is zero.

::: figure fig:min-newton-wrong {fig=q2-04-where-newton-goes-wrong width=1}
Two walks from (−0.75, 0.55). The step of Newton climbs to the pass and stays there. The walk that learns goes down into the middle valley.
:::

Programs for molecules therefore put two reins on the step.

- *It looks at the curvatures first.* If the parabola bends down in some direction, the program treats it there as if it bent up.
- *It limits the length.* The parabola is good near you and useless far away. So the program trusts it only inside a circle. After each step it compares what the parabola promised with what the energy did. A good promise makes the circle larger, and a bad one makes it smaller. The program geomeTRIC, which we use, takes a larger circle when at least three quarters of the promise came true, and half of the circle when it was less than one quarter [@geometricdocs2026].

## Notes from the way {#sec:min-learned}

One problem is left, and it is the price. You can make the table of curvatures from differences of slopes. That takes two slopes for each coordinate, one a little to the left and one a little to the right. For a molecule of ten atoms these are 60 slopes, and one step of the walk needs a single one. So it would be odd to compute the table anew at each step.

But look at @eq:min-two-slopes again. A walker who has gone one step has two slopes and the way between them. So she knows the bend *in this direction*, and it has cost nothing. After the next step she knows it in another direction. If she writes everything down, she has the whole table after a while.

::: law law:min-learned (The guess must explain the last step) {lean="none: a condition that a rule is asked to fulfil"}
Let $\mathbf s$ be the last step and $\Delta\mathbf g$ the change of the slope along it. The new guess of the curvatures must fulfil
$$ \mathsf B\,\mathbf s = \Delta\mathbf g . $$ {#eq:min-secant}
In all directions that the last step has not tested, it stays as near as possible to the old guess.
:::

::: definition def:min-quasi-newton (Quasi-Newton method) {lean="none: a definition, with nothing to prove"}
A **quasi-Newton method** goes downhill with the step of Newton, but with a *guessed* table of curvatures. After each step it mends the guess, so that the guess explains how the slope has changed.
:::

There are several ways to mend the table. A widely used one was found by four people in the same year, 1970: Broyden, Fletcher, Goldfarb and Shanno [@wikipediabfgs2026]. It has the name BFGS. In words:

::: algorithm alg:min-learned (Downhill with a learned curvature)
1. Begin with a rough guess of the curvatures. The simplest one says that all directions are equally stiff.
2. Compute the height and the slope. If the slope is smaller than the mark, stop.
3. Take the step of Newton with the guess. If it is longer than you trust, shorten it. If the height did not fall enough, halve it.
4. Compute the slope at the new place. Mend the guess with @eq:min-secant.
5. Begin again with rule 2.
:::

Here is the walker. `guess` holds the curvatures upside down, as one divided by the curvature, because then no equation has to be solved for the step. The first guess, 0.001 in both directions, stands for a curvature of 1000 everywhere.

```go file=examples/Q2/walk/walk.go region=learned
// Learned goes downhill with a guess of the curvature, and mends the guess at each step.
func Learned(p place, most int) (path []place, settled bool) {
    path = append(path, p)
    guess := Guess{XX: 0.001, YY: 0.001}
    height, slope := surface.At(p)
    for len(path) <= most {
        if slope.Long() < Small {
            return path, true
        }
        step := guess.Of(slope).Times(-1)
        if step.Long() > 0.2 {
            step = step.Times(0.2 / step.Long())
        }
        step = shorter(p, step, slope, height)
        p = p.Plus(step)
        path = append(path, p)

        before := slope
        height, slope = surface.At(p)
        guess = guess.Learn(step, slope.Plus(before.Times(-1)))
    }
    return path, false
}
```

And this is the mending. `Of` multiplies the table with a pair. In `Learn` the number `fall` says how much the slope changed along the step. If it is not above zero, the land was bent downwards there, and the guess stays as it was. The three long lines are the rule BFGS for a table of two rows. Take them as they are. What you can check is their promise: after them, `Of(change)` gives back the last step.

```go file=examples/Q2/walk/walk.go region=guess
// Guess is one divided by the curvature, as a table of two rows. XY stands in it twice.
type Guess struct{ XX, XY, YY float64 }

// Of multiplies the table with a pair.
func (g Guess) Of(p place) place {
    return place{X: g.XX*p.X + g.XY*p.Y, Y: g.XY*p.X + g.YY*p.Y}
}

// Learn mends the guess, so that the last step belongs to the last change of the slope.
func (g Guess) Learn(step, change place) Guess {
    fall := change.Dot(step)
    if fall <= 1e-12 {
        return g
    }
    w := g.Of(change)
    k := (1 + change.Dot(w)/fall) / fall
    return Guess{
        XX: g.XX + k*step.X*step.X - 2*w.X*step.X/fall,
        XY: g.XY + k*step.X*step.Y - (w.X*step.Y+w.Y*step.X)/fall,
        YY: g.YY + k*step.Y*step.Y - 2*w.Y*step.Y/fall,
    }
}
```

Run it, with five starts and all three rules.

```text
Steps to the end, and the valley
start         fixed        search       learned
(-1.00, 0.80)  left    160  left     53  left      9
(-0.75, 0.55)  middle  278  middle   51  middle   10
( 0.00, 1.50)  left    141  left     86  left      7
( 0.50, 0.50)  middle  271  right    39  right    15
( 1.00, 1.00)  middle  268  middle   47  right    14
```

Read the numbers first. The walk that learns needs 7 to 15 steps, and the fixed factor needs 141 to 278. Now read the names. From (0.50, 0.50) two of the walks end in the right valley and one in the middle one. Same land, same start, another rule, another end. Keep this in mind until @sec:min-valley-of-the-start.

::: figure fig:min-race {fig=q2-04-three-walks-race width=1}
Height above the left valley against the step number for the three walks from (−1.00, 0.80). Each line of the grid is a factor of 100.
:::

::: example ex:min-learned (What did it learn?)
*After its eighth step from (−1.00, 0.80) the walker believes that the curvatures are 2225.2 along $x$, 2237.5 along $y$, and −1826.8 mixed. How good is this?*

*The two main directions.* For a symmetric table with nearly equal numbers $p$ in the corners and $q$ beside them, the main directions are the two diagonals, and their curvatures are $p + q$ and $p - q$. With the mean $p = 2231.4$ this gives
$$ \qty{2231.4}{} - \qty{1826.8}{} = \qty{404.6}{}, \qquad \qty{2231.4}{} + \qty{1826.8}{} = \qty{4058.2}{}. $$

*Compare with the truth.* A direct calculation at the bottom gives 410.5 and 4068.2. The guess is right to about one percent, and it began with 1000 for both.

*What it cost.* Nine slopes so far. The walker knows the form of the valley, and nobody has ever computed a curvature.
:::

::: figure fig:min-learn-the-bowl {fig=q2-04-learn-the-bowl width=1 interactive=learn-the-bowl}
The guessed valley and the true one, drawn as ellipses, after 1, 3, 5 and 8 steps of the walk that learns. On a screen you go through it step by step.
:::

@fig:min-learn-the-bowl shows how the picture in the notebook takes shape. At first the guess is a circle. The first steps pull it long in the direction of the walk, and then it turns until it lies in the valley.

The first guess can be better than a circle. A chemist knows before any calculation that a bond is stiff and a twist is soft. Programs use this knowledge, and the next section shows how.

::: check chk:min-learned
1. In @fig:min-check-two-slopes you have two slopes on one line. What is the curvature, and where is the lowest place of the parabola?
2. Why does the step of Newton from a ridge go up? Which of the two reins stops it?
3. A walker has gone three steps, all exactly along $x$. What does she know about the curvature along $y$?
4. One slope costs as much as three energies on your computer. A walk with a fixed factor takes 160 steps, and the learning walk takes 9 steps with one test of the energy each. What do both cost?
:::

::: figure fig:min-check-two-slopes {fig=q2-04-check-two-slopes-one-bend width=1}
Two places on a line and the slope at each.
:::
