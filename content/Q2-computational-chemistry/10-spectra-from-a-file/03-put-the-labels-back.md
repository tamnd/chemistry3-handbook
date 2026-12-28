---
title: Put the labels back
---

We have a way to turn a file into a forecast. Now the two bottles. What do the two candidates look like for the computer? @fig:irn-candidates shows them.

## Two candidates, three shapes {#sec:irn-candidates}

::: figure fig:irn-candidates {fig=q2-10-ethanol-or-ether width=1}
Dimethyl ether and two shapes of ethanol at the lowest points of the energy, computed by others [@cccbdbwaves2022]. Dimethyl ether and anti ethanol: B3LYP/6-31G*. Gauche ethanol: HF/6-31G*.
:::

There are three models and not two. Dimethyl ether has one shape at rest. But the OH group of ethanol can turn, and it rests at three angles. In the *anti* shape the hydrogen atom on oxygen points away from the CH₃ group. In the two *gauche* shapes it is turned to one side or to the other, and these two are mirror images. Their energies lie close together: gauche stands 0.4 kJ/mol above anti with HF/6-31G*, 0.3 with MP2/cc-pVTZ and 0.7 with B2PLYP/aug-cc-pVTZ [@cccbdbenergy2022]. (B2PLYP is a functional that takes a part of its energy from MP2.) That is less than such methods can be wrong. So we must reckon with all three. Which of them freezes into a film near 10 K? A calculation of a single molecule cannot say, so we compare with each of them.

Before you look at any curve, make a forecast from the structure. Only ethanol has an O-H bond. Its band should stand high up, where dimethyl ether has nothing. Is this all we need?

It would be enough for a chemist, and a book on spectra says so (@sec:ifr-crowd). But our question is another one: how far does a *calculation* get? And here the O-H band is the worst witness of all. One molecule of ethanol by itself has a sharp O-H line. It was measured at 3653 cm⁻¹, with single molecules held in a cold solid gas [@cccbdbethanol2022]. The hump of bottle B has its middle near 3300 and is 300 wide. If you did not know about hydrogen bonds, you would call this a failure.

So leave the part above 2700 cm⁻¹ aside for a moment, and see if the rest can decide.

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

A rule also needs its settings. We wrote these down before we had a single computed curve of the two molecules, so nobody can say that we chose them to fit the answer:

- the method is B3LYP/6-31G*, and the factor is 0.960;
- the range goes from 700 to 1600 cm⁻¹;
- each line gets the bell of @eq:irn-curve with a width of 40 cm⁻¹;
- each shape of ethanol is compared by itself;
- each bottle gets the name of the candidate with the larger likeness.

## Two curves on two curves {#sec:irn-two-curves}

Now the computed lines. We scale the waves by 0.960, give each line its width, and lay the curves under the measured ones (@fig:irn-labels). One of the three shapes is missing. The source of the waves has gauche ethanol with HF/6-31G*, but not with B3LYP/6-31G*.

::: remark rem:irn-pair-to-come (One shape that is still to come)
Our own run for gauche ethanol with B3LYP/6-31G* has not ended yet. We put no number in its place. Where you read "ethanol" beside "B3LYP" in this section, it is the anti shape only.
:::

::: figure fig:irn-labels {fig=q2-10-labels-by-the-factor width=1}
The two measured films and the computed curves of dimethyl ether and of anti ethanol. The curves are from B3LYP/6-31G* waves computed by others [@cccbdbwaves2022], with the factor 0.960 and a width of 40 cm⁻¹.
:::

Look at bottle A first. Its three tall bands stand at 1164, 1092 and 920 cm⁻¹. The three strongest lines of the computed ether in this range stand at 1166, 1091 and 920 after the factor. No misfit is larger than 2 cm⁻¹. That is better than we had a right to expect, for with formaldehyde the same factor left up to 32.

Bottle B is not so kind. It has 1050, 1088 and 880. Anti ethanol has lines at 1079 and 876, but its strongest one stands at 1240, where the film has no tall band. And the tallest band of the film, at 1050, is 49 cm⁻¹ from the nearest strong line, at 1001. By eye you would not sign this label.

Now the rule. The program `10-labels` reads the films and the computed lines, and prints the likeness of each pair. Its words are the folder, the method, the factor and the width.

```text
$ go run ./Q2/cmd/10-labels ../data/Q2 B3LYP 0.96 40
bottle  dimethyl-ether  ethanol-anti
A                 0.68          0.20
B                 0.29          0.32
```

By the rule, bottle A gets the name dimethyl ether, and bottle B the name ethanol. Both labels agree with the table of measured bands. But look at the two distances. In the first row 0.68 stands against 0.20. In the second row 0.32 stands against 0.29, and that is almost a tie. *A rule always gives a name. How far ahead the winner is, you must say yourself.*

## How much is the number worth? {#sec:irn-score-limits}

Somebody has chosen a factor and a width. Was the result chosen with them? The honest test is to change both, and to see if the order stays. @fig:irn-score has the likeness for widths from 5 to 150 cm⁻¹.

::: figure fig:irn-score {fig=q2-10-score-of-a-pair width=1}
The likeness of each bottle and each candidate for many widths. Left: B3LYP/6-31G* with the factor 0.960. Right: HF/6-31G* with the factor 0.899. The dotted line marks the width of the rule, 40 cm⁻¹. All waves were computed by others [@cccbdbwaves2022].
:::

*The width.* With B3LYP, bottle A is the ether for every width. Bottle B is ethanol only for widths of more than about 27 cm⁻¹. With narrower lines the ether wins there. See also what wide bells do: they overlap with everything, so the wrong pairs gain with each step.

*The factor.* At the width 40, bottle A stays the ether for every factor from 0.92 to 1.00. Bottle B is ethanol from 0.960 to 1.00, and with 0.955 or less it turns to the ether. So we can stand by the name of bottle A. For bottle B the rule has said "ethanol", but the settings have helped.

*The method.* Take HF/6-31G* with its own factor 0.899. For this method the source has all three shapes:

```text
$ go run ./Q2/cmd/10-labels ../data/Q2 HF 0.899 40
bottle  dimethyl-ether  ethanol-anti  ethanol-gauche
A                 0.26          0.23            0.30
B                 0.16          0.33            0.65
```

Now bottle B is ethanol by a wide margin, and the gauche shape fits it twice as well as the anti shape. But bottle A gets the *wrong* name. Hartree-Fock puts the strongest line of the ether at 1213 cm⁻¹ after the factor, 49 above the band at 1164. Two bells of width 40 that stand 49 apart hardly overlap. So the right pair loses to a wrong one, and all three numbers are small.

Which method do you believe? Do not choose the one with the answer that you like. Ask a molecule that is known. After its own best factor, Hartree-Fock leaves up to 37 cm⁻¹ on formaldehyde and B3LYP up to 26 (@fig:irn-misfit). That is a small lead for B3LYP, on one molecule. A better sign is the size of the best number. 0.68 says that the curves are alike. 0.30 says that *no* candidate fits, and then the largest number is no name.

So this is where the calculation stands. For bottle A the name is safe within our list. For bottle B we have a narrow win with one method and a wide one with another. Together with the measured bands of @sec:irn-two-on-two that is enough for the label. The calculation with B3LYP has not earned it by itself yet. The gauche shape may change this, and we do not know in which direction.

Three more limits, and you should write them beside each score:

- *The range.* We leave out everything above 1600. With the hump of the O-H band in the range, the right pair would get a much smaller number.
- *The candidates.* The number compares two candidates that we named. If the bottle held a third substance, the program would still print a largest number. *A score picks the best one of a list. It cannot say that the list is complete.*
- *The sample.* The films are cold and solid, and our molecules have no neighbours.

What would change your mind? Ask this before you sign the label. For us it would be a tall band of bottle A at a place where neither the ether nor an overtone has anything. A second method that turns the order round is a warning too. We have met one, and we had to say why we do not follow it.

::: check chk:irn-change-mind
@fig:irn-check-mind has five things that somebody might find after you have put the labels back. For each of them: does it make you surer, does it make you doubt, or does it say nothing?
:::

::: figure fig:irn-check-mind {fig=q2-10-check-what-would-change width=1}
Five findings.
:::
