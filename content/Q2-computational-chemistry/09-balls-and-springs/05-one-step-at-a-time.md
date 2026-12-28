---
title: One step at a time
---

So far nothing has moved. We have a formula for the energy of any arrangement. How does it make a crystal melt?

## From a slope to a motion {#sec:spr-loop}

The slope of the energy gives the force on each ball. A force changes the speed of a ball, and the speed changes its place. At the new place the force is another one. This is the whole of mechanics, and it is a circle: to know the force of the next moment you need the place of the next moment, and for the place you need the force.

A computer cuts the circle open with a short time $\Delta t$. For this short time it takes the force as known (@fig:spr-loop).

::: figure fig:spr-loop {fig=q2-09-loop-of-a-run width=0.95}
One turn of a run. The first run of this chapter goes round 1000 times.
:::

::: definition def:spr-molecular-dynamics (Molecular dynamics) {concept=molecular-dynamics lean="none: a name for a way to compute"}
**Molecular dynamics** moves the atoms of a model by the laws of mechanics. From the places it computes the forces, from the forces the places a short time later, and so on. A list of the places at many moments is called a *trajectory*.
:::

::: definition def:spr-time-step (Time step) {concept=time-step lean="none: a name"}
The **time step** $\Delta t$ is the time between one computation of the forces and the next.
:::

Here is a set of units that makes the numbers small: nanometres, picoseconds, grams per mole, and kilojoules per mole. They fit together without a factor, because 1 g/mol times (1 nm/ps)² is 1 kJ/mol. A speed of 1 nm/ps is 1000 m/s.

## Two balls with a pencil {#sec:spr-by-hand}

Two argon atoms rest at a distance of 0.45 nm. The lowest point of their energy is at 0.391 nm, so they pull each other. Where are they after two steps of 0.1 ps?

::: example ex:spr-two-balls (Two steps for two balls)
We follow only the distance $r$. A push that drives the balls apart counts as positive. From the slope of @eq:spr-pair the push is
<!-- chb:allow U003 F is a force here, and the energies are for one mole -->
$$ F(r) = \frac{24\varepsilon_\mathrm{LJ}}{r}\left[2\left(\frac{\sigma_\mathrm{LJ}}{r}\right)^{12} - \left(\frac{\sigma_\mathrm{LJ}}{r}\right)^{6}\right]. $$ {#eq:spr-push}
<!-- chb:allow U003 F is a force and a the change of a speed in a time, with m in g/mol -->
Each ball feels it, one to the left and one to the right. So the speed of the *distance* changes by $a = 2F/m$ in each picosecond, with $m = 39.95$ g/mol.

*Start.* At 0.4500 nm the push is −6.42 kJ/mol for each nanometre, so $a = -0.321$ nm/ps². The speed is zero.

*The first step.* The new distance is $0.4500 + 0 - \tfrac12\times0.321\times0.1^2 = 0.4484$ nm. There the push is −6.47, and $a = -0.324$. For the speed we take the mean of the old and the new $a$: $0 - 0.323\times0.1 = -0.0323$ nm/ps.

*The second step.* The distance is $0.4484 - 0.0323\times0.1 - \tfrac12\times0.324\times0.1^2 = 0.4435$ nm. The push there is −6.61, so $a = -0.331$, and the speed becomes $-0.0323 - 0.328\times0.1 = -0.0650$ nm/ps.

*Look back.* The balls come nearer, faster and faster, as they should. After two steps the speed of the distance is 65 m/s. The energy tells you if the steps were good: at the start it was −0.665 kJ/mol, and now it is the same to the third decimal. In the paper lab you go on until the balls meet and bounce.
:::

@fig:spr-by-hand holds all that a run ever writes down. A run of a big program does the same with more balls.

::: figure fig:spr-by-hand {fig=q2-09-two-balls-by-hand width=1}
The two steps of the example, with all numbers.
:::

## Why the mean of two pushes? {#sec:spr-mean}

In the example we took the *mean* of the old and the new push for the speed. The simple rule of F1 (@sec:num-one-step) takes the old push for the whole step. It would save us nothing, since the new push is needed for the next step anyway. But what do we gain?

The change of the speed is the area under the push. The simple rule draws a block, and the better rule a block with a sloping top (@fig:spr-mean-push). The second area is nearer to the true one. In a single short step the difference is small. Over many steps it is all that matters, as @fig:spr-valley shows.

::: figure fig:spr-mean-push {fig=q2-09-leap-with-the-mean-force width=1}
A ball in a valley, with one step that is much too long. The black line is the true push during the step. The red area is what a rule takes for it.
:::

::: figure fig:spr-valley {fig=q2-09-ball-in-a-valley-energy width=1}
A ball that swings in a valley, computed with 40 steps for each swing. The energy should stay at 1.
:::

With the simple rule the ball gains energy in each step, for no reason in the world. After two swings it has seven times what it had. With the better rule the energy stays within one percent.

::: law law:spr-verlet (The step of Verlet) {evidence=lab:spr-two-balls lean="none: a rule for a program; what it keeps is derived for one valley"}
For a ball with the mass $m$, the place $x$, the speed $v$ and the force $F$, one step of the time $\Delta t$ is
<!-- chb:allow U003 x is a place, v a speed and F a force here -->
$$ x_\mathrm{new} = x + v\,\Delta t + \frac{F}{2m}\Delta t^2, \qquad v_\mathrm{new} = v + \frac{F + F_\mathrm{new}}{2m}\,\Delta t . $$ {#eq:spr-verlet}
$F_\mathrm{new}$ is the force at the new places. All balls get their new places before any new force is computed.
:::

The rule has the name of Verlet, who used a form of it for argon in 1967 [@verlet1967].

::: derivation der:spr-second-order (The error goes with the square of the step) {lean="none: two lines of algebra for one valley"}
Take a ball in a valley $\tfrac12k_\mathrm{s}x^2$. Measure $x$ and $v$ so that its energy is $x^2 + v^2$, and the time so that the force changes the speed by $-x$. A swing then takes the time $2\pi$. Call the step $h$.

<!-- chb:allow U003 x, v and h are pure numbers in this derivation -->
1. *The simple rule.* $x_\mathrm{new} = x + hv$ and $v_\mathrm{new} = v - hx$. Square both and add. The mixed terms cancel, and
<!-- chb:allow U003 x, v and h are pure numbers in this derivation -->
$$ x_\mathrm{new}^2 + v_\mathrm{new}^2 = (1 + h^2)(x^2 + v^2). $$ {#eq:spr-simple-grows}
Each step makes the energy larger by the same factor. It can only grow.

2. *The better rule.* Put the force $-x$ into @eq:spr-verlet:
<!-- chb:allow U003 x, v and h are pure numbers in this derivation -->
$$ x_\mathrm{new} = (1 - \tfrac12h^2)\,x + hv, \qquad v_\mathrm{new} = (1-\tfrac12h^2)\,v - h(1-\tfrac14h^2)\,x. $$
<!-- chb:allow U003 x, v and h are pure numbers in this derivation -->
Square both, multiply the first square by $(1-\tfrac14h^2)$, and add. The mixed terms cancel again. The factor in front of both squares is $(1-\tfrac12h^2)^2 + h^2(1-\tfrac14h^2) = 1$. So
$$ v^2 + (1-\tfrac14h^2)\,x^2 \ \text{ stays the same in each step.} $$ {#eq:spr-kept}

3. This is nearly the energy, and the difference is $\tfrac14h^2x^2$. So the energy goes up and down with the swing by at most $h^2/4$ of itself, and it comes back. The step twice as long makes this error four times as large.
:::

Step 1 explains the 7 of @fig:spr-valley. With 40 steps in a swing $h = 2\pi/40 = 0.157$, and $(1 + 0.157^2)^{80} = 7.0$. Step 3 explains the flat line: $h^2/4$ is 0.6 %.

@eq:spr-kept has one more message. If $h$ is 2 or larger, the bracket is zero or less, and then $x$ can grow without a limit. In plain time this is a step of a third of a swing. So there is an edge, and behind it the balls fly away. You know this kind of edge from @der:mny-longest-step.

## A box without walls {#sec:spr-copies}

Now 108 balls. If the box had hard walls, four of five balls would sit beside a wall, and we would learn about walls (@sec:spr-small). There is a trick against it. Put copies of the box on all sides, all with the same balls in the same places (@fig:spr-copies). When a ball leaves at the right, its copy comes in at the left.

::: figure fig:spr-copies {fig=q2-09-copies-at-the-walls width=1}
A flat box and its eight copies, drawn. The red ball crosses the right wall. In each copy the same thing happens, so a red ball comes in at the left.
:::

::: definition def:spr-periodic (Periodic boundary condition) {concept=periodic-boundary-condition lean="none: a rule for the edge of a box"}
Under a **periodic boundary condition** the box is surrounded by copies of itself. What goes out on one side comes in on the opposite one. The box has no wall and no centre.
:::

How far apart are two balls now? There is one distance inside the box, and there are others through the walls (@fig:spr-nearest). We take the shortest.

::: figure fig:spr-nearest {fig=q2-09-nearest-copy width=1}
Two balls, drawn in a flat box. Inside the box they are 0.7 of the side apart. Through the wall it is only 0.3.
:::

::: algorithm alg:spr-nearest-copy (The nearest copy)
1. Take the difference of the two places along the first side of the box.
2. Divide it by the side and round to the nearest whole number.
3. Take away this number of sides from the difference.
4. Do the same for the other two sides.
:::

Try it with @fig:spr-nearest. The difference of B and A is 0.7 sides. The nearest whole number is 1, and 0.7 − 1 is −0.3. The minus sign says that the nearest copy lies on the other side.

The rule has a limit. A ball may meet only *one* copy of each other ball. So the reach of the pair must not be longer than half the side. Our box has a side of 1.72 nm, and we cut the pair at 0.8 nm.

## The program {#sec:spr-program}

The program needs a place to keep the balls, a rule for a gap, a loop over the pairs, and the step. The whole of it is in the folder `examples/Q2/balls` of the repository of this book. Here are its four parts.

```go file=examples/Q2/balls/balls.go region=box
// Box holds the balls: the places X in nm, the speeds V in nm/ps, and the forces F in
// kJ/(mol nm). Size and Depth are the two numbers of the pair, and Cut is its reach.
type Box struct {
    Side, Mass, Size, Depth, Cut float64
    X, V, F                      [][3]float64
}
```

Each place has three numbers, one for each side of the box. The gap is @alg:spr-nearest-copy, and the loop goes over the three sides.

```go file=examples/Q2/balls/balls.go region=gap
// Gap gives the arrow from the ball j to the nearest copy of the ball i, and its length.
func (b *Box) Gap(i, j int) (d [3]float64, r float64) {
    for c := range d {
        d[c] = b.X[i][c] - b.X[j][c]
        d[c] -= b.Side * math.Round(d[c]/b.Side)
    }
    return d, math.Sqrt(d[0]*d[0] + d[1]*d[1] + d[2]*d[2])
}
```

The forces take the most time. In words: set all forces to zero. Go through all pairs once. If a pair is nearer than the reach, add its push to the first ball, and take the same push away from the second one.

```go file=examples/Q2/balls/balls.go region=forces
// Forces sets the force on each ball and gives the energy of all pairs. A small
// straight term makes the energy and the push of a pair zero at the cut.
func (b *Box) Forces() float64 {
    energyAtCut, pushAtCut := b.pair(b.Cut)
    sum := 0.0
    for i := range b.F {
        b.F[i] = [3]float64{}
    }
    for i := range b.X {
        for j := 0; j < i; j++ {
            d, r := b.Gap(i, j)
            if r >= b.Cut {
                continue
            }
            energy, push := b.pair(r)
            sum += energy - energyAtCut + pushAtCut*(r-b.Cut)
            for c := range d {
                f := (push - pushAtCut) * d[c] / r
                b.F[i][c] += f
                b.F[j][c] -= f
            }
        }
    }
    return sum
}
```

The part `j < i` counts each pair once (@ex:spr-count-pairs). The function `b.pair` gives @eq:spr-pair and @eq:spr-push. Why the small straight term? At 0.8 nm the energy of a pair is not yet zero, but −0.027 kJ/mol. A ball that crosses this distance would lose or win this energy in one moment, and the total energy would jump. The term lets both curves end at zero without a jump. It changes the model a little, so a report must name it.

```go file=examples/Q2/balls/balls.go region=step
// Step moves all balls through the time dt and gives the new energy of the pairs.
// The forces of the old places must be there.
func (b *Box) Step(dt float64) float64 {
    old := append([][3]float64{}, b.F...)
    for i := range b.X {
        for c := range b.X[i] {
            b.X[i][c] += b.V[i][c]*dt + old[i][c]*dt*dt/(2*b.Mass)
        }
    }
    energy := b.Forces()
    for i := range b.V {
        for c := range b.V[i] {
            b.V[i][c] += (old[i][c] + b.F[i][c]) * dt / (2 * b.Mass)
        }
    }
    return energy
}
```

This is @eq:spr-verlet: places, forces, speeds, in this order. The first line keeps a copy of the old forces, because `Forces` writes over them.

## The first run {#sec:spr-first-run}

The balls begin on the places of a crystal, with the density of liquid argon at 85 K. Each gets a push by chance, from a program with a seed (@def:rnd-seed). Then all speeds are multiplied by one number, so that together they belong to 400 K. (Section 6 says what this means.) The loop of the run is short.

```go file=examples/Q2/cmd/09-first-run/main.go region=run
func run(seed uint64, fs float64) *balls.Box {
    b := balls.Argon()
    b.Push(400, seed)
    pairs := b.Forces()
    steps := int(math.Round(10000 / fs))
    fmt.Println("time/ps    pairs   motion    total  T/K  order")
    for k := 0; ; k++ {
        motion, kelvin := b.Motion()
        if k%(steps/10) == 0 {
            fmt.Printf("%7.1f %8.1f %8.1f %8.1f %4.0f %6.2f\n", float64(k)*fs/1000,
                pairs, motion, pairs+motion, kelvin, b.Order())
        }
        if !(math.Abs(pairs+motion) < 1e6) { // also true for NaN
            fmt.Printf("%d steps: the balls flew apart at %.2f ps\n", k, float64(k)*fs/1000)
            os.Exit(1)
        }
        if k == steps {
            return b
        }
        pairs = b.Step(fs / 1000)
    }
}
```

The seed is 1 and the step is 10 fs:

```text
$ go run ./Q2/cmd/09-first-run 1 10
time/ps    pairs   motion    total  T/K  order
    0.0   -598.0    533.8    -64.2  400   1.00
    1.0   -329.5    265.4    -64.1  199   0.23
    2.0   -333.0    268.8    -64.2  201   0.15
    3.0   -348.1    283.8    -64.3  213   0.04
    4.0   -324.1    259.8    -64.3  195  -0.08
    5.0   -335.7    271.4    -64.3  203  -0.04
    6.0   -344.4    280.0    -64.3  210   0.02
    7.0   -349.0    284.8    -64.3  213  -0.02
    8.0   -325.0    260.9    -64.1  196  -0.01
    9.0   -344.5    280.4    -64.2  210   0.02
   10.0   -353.5    289.1    -64.4  217   0.01
```

The energies are in kJ for a mole of boxes. Read the columns one by one. The energy of the pairs goes *up*, from −598 to about −340, because the good places are lost. The energy of the motion goes down by the same amount. So the box cools itself from 400 to about 200 K. And the total stays at −64, to 0.2. Nobody told the program to keep it. This is the best sign that we have.

The last column is the order. It is 1 when each ball sits on a place of the crystal, and near zero when the places are anywhere. After three picoseconds nothing is left of it. @fig:spr-motion shows the same run as pictures.

::: figure fig:spr-motion {fig=q2-09-box-in-motion width=1 interactive=box-in-motion}
The box of the first run at three moments, computed. On the web page you turn the box and go from the start to 10 ps.
:::

## How long may a step be? {#sec:spr-step}

A long step is cheap, for you need fewer of them. A short step is safe. We let the same box run for 10 ps with several steps, and we look only at the total energy (@fig:spr-choose).

::: figure fig:spr-choose {fig=q2-09-choose-the-time-step width=1 interactive=choose-the-time-step}
The total energy of the 108 balls, less its value at the start, for four steps. On the web page you choose the step.
:::

With 10 fs the line is flat. With 40 fs it shakes, and stays. With 60 fs it shakes and climbs. With 80 fs the balls are gone after 1.2 ps.

::: example ex:spr-half-the-step (Half the step, a quarter of the error)
How large is the shaking? Take the spread of the total energy for one ball, over 10 ps.

| step in fs | 1.25 | 2.5 | 5 | 10 | 20 | 40 | 60 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| spread in J/mol | 0.0024 | 0.0099 | 0.039 | 0.15 | 0.71 | 2.8 | 18.5 |

Table: The error of the total energy with the step of Verlet, own runs with 108 balls.

From 2.5 to 5 fs the error becomes 4.0 times as large, and from 5 to 10 fs 3.9 times. This is the answer to the question at the start of the chapter: *four times*.

*Look back.* From 40 to 60 fs the square would give a factor of 2.3, and we see 6.6. So the rule of the square is at its end there. This is how you prove that a step is short enough: make it half as long, and look if the error falls to a quarter.
:::

@fig:spr-square has the simple rule, too. At 1.25 fs it is worse than the better rule at 40 fs. The two rules cost the same.

::: figure fig:spr-square {fig=q2-09-error-falls-as-the-square width=1}
The error of the total energy against the step, both axes in powers of ten, own runs. For the simple rule it is the growth over 1 ps, for the better rule the spread over 10 ps.
:::

Must you try steps for each new system? A first guess comes from the fastest motion in it.

::: algorithm alg:spr-shortest-wave (A first guess for the step)
1. Find the fastest vibration of the system, for example from a measured spectrum.
2. Work out its period, one divided by the speed of light and by the wavenumber.
3. Take a tenth of the period, or less.
4. Run a short time, then once more with half the step. Compare the error of the total energy.
:::

::: example ex:spr-fastest-wave (Three waves and their periods)
An OH bond stretches at about 3700 cm⁻¹, a CC bond at about 1000, and a twist at about 100. What are the periods?

<!-- chb:allow U003, U008 the unit s stands after the number, and four digits are enough here -->
$1/(2.998\times10^{10}\ \mathrm{cm/s}\times3700\ \mathrm{cm^{-1}}) = 9.0\times10^{-15}$ s. This is 9.0 fs. The CC bond has 33 fs and the twist 334 fs.

So a molecule with a hydrogen atom needs a step of less than 1 fs. All the slow twists have to wait for the one bond that shakes fastest.

<!-- chb:allow U003 h is the step here, and not the constant of Planck -->
*Look back.* A tenth of a period is $h = 0.63$ in @der:spr-second-order. The energy of this vibration then goes up and down by up to 10 % of itself. With a twentieth it is 2.5 %. A tenth is an upper end, and not a comfortable place. If the bonds are stiff, as in TIP3P, the fastest wave is gone and the step can be longer.
:::

For argon there is no bond. Two balls that swing at the floor of their valley need 1.3 ps. A tenth of it would be 130 fs, but our balls flew away at 80. Why? The balls do not only swing. They hit each other, and the wall of the curve is much steeper than its floor. *The fastest thing in argon is a collision.* So the first guess is a guess, and point 4 of the rule decides.

## Break it {#sec:spr-break}

Now a step of 100 fs, with the same seed:

```text
$ go run ./Q2/cmd/09-first-run 1 100
time/ps    pairs   motion    total  T/K  order
    0.0   -598.0    533.8    -64.2  400   1.00
3 steps: the balls flew apart at 0.30 ps
```

In 0.1 ps a fast ball goes 0.05 nm, straight into its neighbour. There the wall is so steep that the next push throws it out of the box. You will see the same with two balls in the paper lab. The program stops because we asked it to look at the total energy. Without this line it would go on and print numbers.

::: check chk:spr-step
1. @fig:spr-check-step has three runs of the same box with three steps. Which has the longest step, and which the shortest?
2. A program for a protein has a step of 2 fs. What must have happened to the OH and CH bonds?
3. The total energy of your run is flat. Is the model of the liquid then right?
:::

::: figure fig:spr-check-step {fig=q2-09-check-too-long-a-step width=1}
Three runs of the box of 108 balls. The total energy is in kJ/mol for each ball, less its value at the start.
:::
