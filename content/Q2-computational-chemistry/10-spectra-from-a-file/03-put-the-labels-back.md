---
title: Put the labels back
---

We have a way to turn a file into a forecast. Now the two bottles. What do the two candidates look like for the computer? @fig:irn-candidates shows them.

## Two candidates, three shapes {#sec:irn-candidates}

::: figure fig:irn-candidates {fig=q2-10-ethanol-or-ether width=1}
Dimethyl ether and two shapes of ethanol at the lowest points of B3LYP/6-31G*. In the anti shape the hydrogen atom on oxygen points away from the CH₃ group. In the gauche shape it is turned to the side.
:::

There are three models and not two. The OH group of ethanol can turn, and it rests at three angles: one anti, and two gauche that are mirror images of each other. Their energies lie close together. In our run gauche is @gauchekj kJ/mol @gaucheword anti, and that is much less than such a run can be wrong. So we must reckon with both shapes. Which of them freezes into a film near 10 K? The calculation cannot say, so we compare with each of them.

Before you look at any curve, make a forecast from the structure. Only ethanol has an O-H bond. Its band should stand high up, where dimethyl ether has nothing. Is this all we need?

It would be enough for a chemist, and a book on spectra says so (@sec:ifr-crowd). But our question is another one: how far does the *calculation* get? And here the O-H band is the worst witness of all. The computed line of a single molecule of ethanol is sharp and stands at @ohscaled cm⁻¹ after the factor. The hump of bottle B has its middle near 3300 and is 300 wide. If you did not know about hydrogen bonds, you would call this a failure.

So leave the part above 2700 cm⁻¹ aside for a moment, and see if the rest can decide.

## Two curves on two curves {#sec:irn-two-on-two}

We scale the waves by 0.960, give each line a width, and lay the computed curves under the measured ones (@fig:irn-labels).

::: figure fig:irn-labels {fig=q2-10-labels-by-the-factor width=1}
The two measured curves (black) and the computed curves of the two candidates (blue), B3LYP/6-31G* with the factor 0.960 and a width of 40 cm⁻¹. Ethanol is drawn as one part anti and two parts gauche.
:::

Look at bottle A first. It has two tall bands of nearly the same height, at 1164 and 1092 cm⁻¹, and one more at 920. The computed ether has its three strongest lines of this part at @etherthree after the factor. Ethanol has @ethanolthree. Bottle B has its tallest band at 1050, a small one at 1090 and one at 880.

@fitwords

Not every band helps. @fig:irn-decide shows where to look.

::: figure fig:irn-decide {fig=q2-10-bands-that-decide width=1}
Where the two candidates differ most. The line is the computed curve of dimethyl ether minus that of ethanol. The dots are the six tallest bands of the bottles below 1600 cm⁻¹.
:::

Near 1450 both candidates have bands, because both have CH₃ groups. A band there says nothing. The places that decide are @decideplaces. *Before you compare, ask where the candidates differ, and look only there.*

## One number for the likeness {#sec:irn-score}

We see what we hope to see. (You hoped that bottle A was the ether, did you not?) A number does not know the hope. So we need a rule that turns two curves into one number, and we fix the rule before we look at the result.

::: definition def:irn-likeness (Likeness of two curves) {lean="none: a definition"}
Read both curves at the same places. Call the heights $a_i$ and $b_i$. Their *likeness* is
$$ L = \frac{\sum_i a_ib_i}{\sqrt{\sum_i a_i^2}\,\sqrt{\sum_i b_i^2}} . $$ {#eq:irn-likeness}
It is 1 for two curves of the same form and 0 for two curves that never overlap. The heights as a whole do not matter.
:::

```go file=examples/Q2/spectrum/spectrum.go region=likeness
// Likeness is 1 for two curves of the same shape and 0 for two that never overlap.
// The heights do not matter, because each curve is divided by its own size.
func Likeness(a, b []float64) float64 {
    var ab, aa, bb float64
    for i := range a {
        ab += a[i] * b[i]
        aa += a[i] * a[i]
        bb += b[i] * b[i]
    }
    return ab / math.Sqrt(aa*bb)
}
```

The program `10-labels` reads the two films and the computed lines, makes the curves from 700 to 1600 cm⁻¹, and prints the likeness of each pair:

```text
@labelsout
```

@scorewords

## How much is the number worth? {#sec:irn-score-limits}

We chose a factor and a width. Did we also choose the result? The honest test is to change both. @fig:irn-score has the likeness for widths from 5 to 150 cm⁻¹.

::: figure fig:irn-score {fig=q2-10-score-of-a-pair width=1}
The likeness of each bottle and each candidate for many widths, with the factor 0.960. For ethanol the mean of the three shapes is taken.
:::

@widthwords

Three more limits, and you should write them beside each score:

- *The range.* We left out everything above 1600. With the hump of the O-H band in the range, the right pair would lose.
- *The candidates.* The number compares two candidates that we named. If the bottle held a third substance, the program would still print a largest number. *A score picks the best one of a list. It cannot say that the list is complete.*
- *The sample.* The films are cold and solid, and our molecules have no neighbours.

What would change your mind? Ask this before you sign the label. For us it would be a tall band of bottle A at a place where neither the ether nor an overtone has anything. Or a second method that turns the order round.

::: check chk:irn-change-mind
@fig:irn-check-mind has five things that somebody might find after you have put the labels back. For each of them: does it make you surer, does it make you doubt, or does it say nothing?
:::

::: figure fig:irn-check-mind {fig=q2-10-check-what-would-change width=1}
Five findings.
:::
