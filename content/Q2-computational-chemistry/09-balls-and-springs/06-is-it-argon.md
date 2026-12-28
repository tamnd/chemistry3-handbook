---
title: Is it argon?
---

A thermometer in a glass of liquid argon touches a huge number of atoms and shows one number. Our box has 108 balls and no thermometer. What is its temperature?

## A temperature from the motion {#sec:spr-warm}

P6 found that the mean energy of the motion of an atom depends on nothing but the temperature (@law:stp-equipartition). We turn this around: we measure the motion, and call the result a temperature.

::: law law:spr-temperature (The temperature of a box) {lean="none: a definition with a sum, taken over from P6"}
Add up the energy of the motion of all $N$ balls. The *temperature* of the box is the $T$ of
<!-- chb:allow U003 v is a speed here -->
$$ \sum_i \tfrac12 m v_i^2 = \tfrac32\,(N-1)\,k_\mathrm{B}T . $$ {#eq:spr-temperature}
Per mole of boxes, $R$ stands in place of $k_\mathrm{B}$.
:::

Each ball has $\tfrac32k_\mathrm{B}T$. Why is it $N-1$, and not $N$? At the start we took away the common motion of all balls, so that the box does not fly off as a whole. The pushes never bring it back, since each push on one ball is taken from another. So the speed of the last ball is fixed by the others, and it does not count.

```go file=examples/Q2/balls/balls.go region=motion
// Motion gives the energy of the motion, and the temperature that belongs to it.
func (b *Box) Motion() (energy, kelvin float64) {
    for _, v := range b.V {
        energy += b.Mass / 2 * (v[0]*v[0] + v[1]*v[1] + v[2]*v[2])
    }
    return energy, 2 * energy / (3 * float64(len(b.V)-1) * R)
}
```

Check it with the first line of the run in Section 5. The motion has 533.8 kJ/mol. Then $T = 2\times533.8/(3\times107\times0.0083145) = 400$ K, as we asked for.

## From a crystal to a liquid {#sec:spr-order}

The box loses half its warmth in half a picosecond (@fig:spr-order). Where does it go? Into the pairs. In the crystal each ball sits at the floor of a valley, and the push throws all of them up the walls. From then on the energy is shared between motion and place. The order needs longer. A ball must first squeeze past its neighbours, and that takes some collisions.

::: figure fig:spr-order {fig=q2-09-order-is-lost width=1}
The first three picoseconds of the first run. Left: the order. Right: the temperature.
:::

Does each push make a liquid? We tried others. With 150 or 200 K the order stays near 0.7 for the whole 10 ps. With 300 K and more it is gone. With 250 K it depends on the seed: three seeds gave 0.02, 0.25 and 0.64. This does not say that argon melts at some temperature between them. A crystal without a surface, with only 108 balls and ten picoseconds, holds on for too long.

After the first run the box has about 200 K. This is far too hot for the liquid that was measured, which had 85 K. So we did a second run, the *quiet run*. For 10 ps we set all speeds back to 85 K at each half picosecond. This is a rough way to cool; Q5 has better ones. Then we left the box in peace for 20 ps, and only this part counts.

The temperature is not constant, although nobody touches the box (@fig:spr-shakes). It jumps between 73 and 98 K, with a spread of 4.6 K. For 108 balls this is no error. Energy goes back and forth between motion and place all the time. In a glass the same thing happens in each small corner, and the thermometer shows the mean over all corners.

::: figure fig:spr-shakes {fig=q2-09-temperature-shakes width=1}
The temperature of the 108 balls in the 20 ps of the quiet run. The band shows the spread on both sides of the mean.
:::

@fig:spr-speeds shows how the speeds are spread. The black curve is the rule of Maxwell from P1 (@eq:gas-maxwell). There it was a rule for a gas, and here are balls in a crowd. It fits, because the speeds do not care how near the neighbours are. Nobody put this curve into the program. The balls found it by hitting each other.

::: figure fig:spr-speeds {fig=q2-09-spread-of-speeds width=1}
The speeds of the balls at 40 moments of the quiet run, and the curve of Maxwell for 86.4 K.
:::

## Beside the measured liquid {#sec:spr-beside}

Now the question of this section. In P6 you met $g(r)$, the number of neighbours at a distance, divided by the number that chance would put there (@eq:rdf-g). To get it from the box, count the pairs in shells, and divide.

```go file=examples/Q2/balls/balls.go region=shells
// Shells counts the pairs in shells of the given width, up to half of the side.
func (b *Box) Shells(width float64) []int {
    n := make([]int, int(b.Side/2/width))
    for i := range b.X {
        for j := 0; j < i; j++ {
            _, r := b.Gap(i, j)
            if k := int(r / width); k < len(n) {
                n[k]++
            }
        }
    }
    return n
}

// Chance is the number of pairs that a shell would hold if the balls were anywhere.
func (b *Box) Chance(from, to float64) float64 {
    n := float64(len(b.X))
    room := 4 * math.Pi / 3 * (to*to*to - from*from*from)
    return n / 2 * n * room / (b.Side * b.Side * b.Side)
}
```

The shells end at half of the side, because farther out a ball would meet its own copies. The word `quiet` after the seed and the step starts the second run. Here are the first lines of what it prints:

```text
$ go run ./Q2/cmd/09-first-run 1 10 quiet
quiet run, 20 ps, mean temperature 83 K
shell/nm      pairs   chance  ratio
0.30-0.33       0.5     43.0   0.01
0.33-0.36      60.2     51.5   1.17
0.36-0.39     184.9     60.9   3.04
0.39-0.42     163.7     71.0   2.31
0.42-0.45     107.9     81.9   1.32
0.45-0.48      75.7     93.6   0.81
0.48-0.51      62.8    106.0   0.59
0.51-0.54      61.3    119.3   0.51
0.54-0.57      72.9    133.3   0.55
0.57-0.60      95.8    148.1   0.65
```

Read the third shell. Between 0.36 and 0.39 nm there are 185 pairs in the mean, and chance would give 61. The ratio is 3.0.

This program gives a mean of 83 K. Our longer study, from which the figures come, was written in another language. It had the same start and the same rule, and it gave 86 K. The two programs round their last digits in different ways. After ten or more picoseconds of collisions this small difference has grown, and no ball is where its partner is. Only the means are near each other. The 3 K between them are about the size of the spread between two runs. Now we lay the shells of the quiet run over the measured ones (@fig:spr-beside).

::: figure fig:spr-beside {fig=q2-09-box-beside-the-liquid width=1}
Black: $g(r)$ of liquid argon at 85 K, measured with neutrons (P6, Chapter 11). Open circles: the quiet run, computed with 108 balls.
:::

| | the run | measured |
| --- | ---: | ---: |
| place of the first peak in nm | 0.375 | 0.364 |
| height of the first peak | 3.2 | 3.1 |
| place of the valley in nm | 0.53 | 0.52 |
| place of the second peak in nm | 0.72 | 0.70 |
| neighbours up to 0.52 nm | 12.5 | 12.1 |

Table: The box and the liquid, both near 85 K. The run has shells of 0.01 nm.

A rule with two numbers has made the two shells of a real liquid. The peaks lie 2 to 3 % too far out. Is the box too small? P6 had a box of 500 balls with the same pair curve, and its first peak is at 0.376 nm (@sec:rdf-model-test). So the size of the box is not the reason. The pair curve is.

And now the cold shower. *The agreement of a peak is a weak test.* Balls that never pull at all have a first peak too. P6 found it by counting hard rods on a line (@fig:rdf-fuller). The peak says that the balls have a size and stand close together. It says little about the pull. A stronger test needs a number that depends on the pull, such as the heat of boiling (@sec:rdf-energy). P6 made this test with its 500 balls, and there the balls bind each other 8 to 10 % too strongly.

## What a small box leaves out {#sec:spr-small}

Suppose there were no copies, but hard walls. How many balls would sit in the first layer at a wall? The layer has the thickness of one neighbour distance, 0.37 nm. The room inside has a side of $1.72 - 2\times0.37 = 0.98$ nm. Its share of the volume is $(0.98/1.72)^3 = 0.18$. So 82 % of the balls would sit at a wall.

Even with a million balls 6 % of them would feel a wall (@fig:spr-small-box). With copies no ball feels one. But a small box with copies has its own faults. A ball sees at 1.72 nm not a stranger, but itself. Waves longer than the side cannot exist in it. And nothing rare will happen: if one atom in a million does something once in a nanosecond, our box will not show it in its 20 picoseconds.

::: figure fig:spr-small-box {fig=q2-09-small-box-small-truth width=1}
Left: a box of 108 balls, cut open, with its layer at the wall. Right: the share of balls at a wall for larger boxes, worked out as in the text.
:::

## Another seed, another run {#sec:spr-seeds}

In @fig:spr-two-seeds the same ball goes two different ways. So a single path is not a result. Nobody can say where the ball 17 of a real liquid is after 20 ps, and the run does not say it either.

::: figure fig:spr-two-seeds {fig=q2-09-two-seeds-two-runs width=1 interactive=two-seeds-two-runs}
The quiet run with two seeds, computed. Left: the way of the same ball, seen from above. Right: the mean of the temperature from the start up to each moment. On the web page you go forward in time.
:::

The means are a result, but look how well they agree: 86.4 and 87.8 K. Each line on the right is smooth at its end, and you could think that the last digit is safe. It is not. The second seed moves the mean by 1.4 K. *One run does not know its own error.* Do at least two, or better five, and give the spread between them.

A longer run helps against chance. It does not help against a wrong pair curve, a wrong charge or a reaction that the model cannot show. These errors stay the same after a microsecond.

## Three reasons {#sec:spr-reasons}

So this run is not a measurement of argon:

1. *We put the pair curve in.* The run shows what follows from the curve. If the curve is wrong, the run is wrong in good order.
2. *The box is small.* It has 108 balls and is its own neighbour.
3. *The time is short, and the start was chosen.* Two seeds differ by more than the last digit.

What is it good for? It joins a rule for two atoms to a liquid. If we change the depth of the curve, we see what happens to the peaks. No measurement on argon can do this. Rahman did the first such work on a liquid with a pair curve of this form in 1964, with 864 balls [@rahman1964]. His curve of neighbours agreed well with the measured one. The balls spread through the box about 15 % too slowly.

A box at a constant temperature, runs that are long enough, and free energies are the matter of Q5.

::: check chk:spr-run
1. @fig:spr-check-run has four sentences about our run. Which are fair?
2. A friend made the box twice as long in time and got the same first peak. She says: "So the pair curve is right." What do you answer?
:::

::: figure fig:spr-check-run {fig=q2-09-check-what-the-run-shows width=1}
Four sentences about the run.
:::
