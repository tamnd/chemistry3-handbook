---
title: Put the labels back
---

We have a way to turn a file into a forecast. Now the two bottles. Which lines should the two candidates have?

## Two candidates, three shapes {#sec:irn-candidates}

There are three models and not two. Dimethyl ether has one shape at rest. But the OH group of ethanol can turn, and it rests at three angles. In the *anti* shape the hydrogen atom on oxygen points away from the CH₃ group. In the two *gauche* shapes it is turned to one side or to the other, and these two are mirror images. Their energies lie close together. So we must reckon with all three. Which of them freezes into a film near 10 K? A calculation of a single molecule cannot say, so we compare with each of them.

Before you look at any curve, make a forecast from the structure. Only ethanol has an O-H bond. Its band should stand high up, where dimethyl ether has nothing. Is this all we need?

It would be enough for a chemist, and a book on spectra says so (@sec:ifr-crowd). But our question is another one: how far does a *calculation* get? And here the O-H band is the worst witness of all. One molecule of ethanol by itself has a sharp O-H line. It was measured at 3653 cm⁻¹, with single molecules held in a cold solid gas [@cccbdbethanol2022]. The hump of bottle B has its middle near 3300 and is 300 wide. If you did not know about hydrogen bonds, you would call this a failure.

So leave the part above 2700 cm⁻¹ aside for a moment, and see if the rest can decide.

::: remark rem:irn-pair-to-come (Numbers that are still to come)
Our own runs for dimethyl ether and for the shapes of ethanol have not ended yet. When they have, this section will show the three computed molecules, their curves under the two measured ones, and one number for the likeness of each pair. Until then you find no number of ours for this pair. We leave the place open and put nothing into it. The rule for the comparison is already fixed, and it stands at the end of this section.
:::

## The perfect program {#sec:irn-two-on-two}

What would a perfect program give for these two molecules? The bands of the lone molecule, with no neighbours. These have been measured, so we can play the perfect program ourselves. The table has all of them between 800 and 1300 cm⁻¹.

| molecule | bands in cm⁻¹ |
| --- | --- |
| dimethyl ether | 928, 1102, 1150, 1179, 1227, 1244 |
| ethanol | 812, 888, 1028, 1091, 1161, 1256, 1275 |

Table: Measured bands of single molecules, taken from [@cccbdbmethoxymethane2022] and [@cccbdbethanol2022].

Now go back to @fig:irn-opening. In this part bottle A has its tall bands at 1164, 1092 and 920 cm⁻¹. Each of them has a partner in the row of dimethyl ether, at 1179, 1102 and 928. The distances are 15, 10 and 8 cm⁻¹. Bottle B has 1050, 1088 and 880. Ethanol has 1028, 1091 and 888, so the distances are 22, 3 and 8.

Try it the other way round. The band of bottle A at 920 is 32 cm⁻¹ away from the nearest band of ethanol, and that of bottle B at 1050 is 52 away from the nearest band of the ether. So bottle A holds the ether, and bottle B the ethanol.

Not every band helps. Near 1450 both candidates have bands, because both have CH₃ groups. A band there says nothing. And the ether has bands at 1150 and 1179, close to that of ethanol at 1161. The places that decide are the gap of the ether between 928 and 1102, where ethanol has its band at 1028, and the band of the ether at 928. *Before you compare, ask where the candidates differ, and look only there.*

Notice what even the perfect program cannot do. Its lines miss the bands by up to 22 cm⁻¹, because the film is cold and solid and its molecules touch. A real program adds its own error to this. After the factor it was up to 26 cm⁻¹ for formaldehyde. The two candidates differ by 30 to 50 at the places that decide. That is enough, but not by much.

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

We have not used this rule on the two bottles yet, because the computed curves are still to come (@rem:irn-pair-to-come). That is a good moment to write down how we shall use it. Nobody can then say that we chose the rule to fit the answer:

- the method is B3LYP/6-31G*, and the factor is 0.960;
- the range goes from 700 to 1600 cm⁻¹;
- each line gets the bell of @eq:irn-curve with a width of 40 cm⁻¹;
- each shape of ethanol is compared by itself;
- each bottle gets the name of the candidate with the larger likeness.

## How much is the number worth? {#sec:irn-score-limits}

Somebody has chosen a factor and a width. Was the result chosen with them? The honest test is to change both, and to see if the order stays. If the right pair wins only for widths near 40 cm⁻¹, the width has won.

Three more limits, and you should write them beside each score:

- *The range.* We leave out everything above 1600. With the hump of the O-H band in the range, the right pair would get a much smaller number.
- *The candidates.* The number compares two candidates that we named. If the bottle held a third substance, the program would still print a largest number. *A score picks the best one of a list. It cannot say that the list is complete.*
- *The sample.* The films are cold and solid, and our molecules have no neighbours.

What would change your mind? Ask this before you sign the label. For us it would be a tall band of bottle A at a place where neither the ether nor an overtone has anything. Or a second method that turns the order round.

::: check chk:irn-change-mind
Suppose that a program has printed four numbers, the likeness of each bottle with each candidate, and that they agree with the labels. @fig:irn-check-mind has five things that somebody might find after that. For each of them: does it make you surer, does it make you doubt, or does it say nothing?
:::

::: figure fig:irn-check-mind {fig=q2-10-check-what-would-change width=1}
Five findings.
:::
