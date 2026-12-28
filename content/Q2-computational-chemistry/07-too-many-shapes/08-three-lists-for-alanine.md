---
title: Three lists for alanine
---

**A lab with stored data.** You need a table program or a calculator. It takes about an hour. If you like, the program at the end does the arithmetic.

## The question

Three methods give three lists of energies for the same molecule. Which sentences about alanine are true with each of the three lists?

::: lab lab:cnf-alanine-by-three (What survives the change of the method?) {kind=data data=alanine-shapes}

The table has the shapes of @sec:cnf-three-lists in six families. The first column of numbers has energies by the force field MMFF94. The second has Gibbs energies at 298 K by GFN2-xTB. Both are computed here. The third has the Gibbs energies of the study of 2023 [@barone2023]. The study has more small twists than our list, so some families have more numbers there.

| Family | MMFF94, $E$ | GFN2-xTB, $G$ | Study, $G$ |
| --- | --- | --- | --- |
| I | 17.3 | 0.0 | 0.0 |
| II, with IIa | 0.0, 0.1 | 11.7, 13.7 | 2.9, 3.3 |
| III | 16.7 | 5.2 | 5.0 |
| I′ | 27.0 | 5.4 | 5.1, 5.5 |
| III′ | 21.4, 26.2 | 9.3, 12.6 | 7.6, 9.6 |
| far side, not held | 41.7, 43.0 | 24.5, 32.4 | 20.1, 22.0, 24.4, 24.6 |

In the last family the hydrogen of the acid group is on the far side, and no nitrogen holds it. All numbers are in kJ/mol above the lowest shape of the same list. Alanine has no mirror pairs among its shapes, so each number counts once.

**Your work.**

1. *Guess.* Which family has the largest share in each list?
2. *Compute* the share of each family at 298 K. $RT$ is 2.479 kJ/mol. Add the shares of all numbers of a family.
3. *Do it again* for 20 K, where $RT$ is 0.166 kJ/mol. Use the same energies.
4. *Judge* these five sentences with each list: true or false?

   - *(a)* The shapes in which the hydrogen of the acid group is on the far side and no nitrogen holds it are absent.
   - *(b)* At 298 K more than half of the molecules are in family I.
   - *(c)* At 298 K family III is more common than family II.
   - *(d)* At 298 K no single shape has more than 90 percent.
   - *(e)* At 20 K only one family is left.
5. *Compare* with the measurement: two shapes were seen in the cold beam, I and IIa.

:::

## Compare

Do your own work first. The shares are in percent.

| Family | MMFF94 | GFN2-xTB | Study |
| --- | --- | --- | --- |
| I | 0.0 | 78.4 | 49.7 |
| II, with IIa | 99.8 | 1.0 | 28.7 |
| III | 0.1 | 9.6 | 6.7 |
| I′ | 0.0 | 8.7 | 11.6 |
| III′ | 0.0 | 2.3 | 3.3 |
| far side, not held | 0.0 | 0.0 | 0.0 |

At 20 K the first list has only family II, and the two others have only shape I.

Sentence (a) is true with each list. So is (d). Sentence (b) is true for GFN2-xTB, false for MMFF94, and with the study nobody can say: 49.7 is so near to half that a small error of one energy decides. Sentence (c) is true for GFN2-xTB and false for the two others.

And (e) is true with each list, but the beam has two shapes. **Three lists agree, and the measurement does not.** All three lists assume that the molecules reach equilibrium at 20 K. They do not, because the pass between I and IIa is closed (@sec:cnf-went). An agreement of methods says nothing about an assumption that they share.

One more step brings you near the measurement. Let the families III, I′ and III′ slide into I, as the study says. With its numbers I then has 71 percent, and II has 29. The estimate from the measured signals is about 80 percent for I.

## The same with a program

These lines do the arithmetic. Each shape has an energy and its copies. The program first looks for the lowest energy, so that no exponent becomes too large.

```go file=examples/Q2/shapes/shapes.go region=shares
// Shape has an energy in kJ/mol and the number of its equal copies.
type Shape struct {
    Energy float64
    Copies float64
}

// Shares gives the share of each shape at the temperature t in kelvin.
func Shares(list []Shape, t float64) []float64 {
    lowest := math.Inf(1)
    for _, s := range list {
        lowest = math.Min(lowest, s.Energy)
    }
    total := 0.0
    shares := make([]float64, len(list))
    for i, s := range list {
        shares[i] = s.Copies * math.Exp(-(s.Energy-lowest)/(R*t))
        total += shares[i]
    }
    for i := range shares {
        shares[i] /= total
    }
    return shares
}
```

It reads our list and prints the shares of the nine shapes.

```text
$ go run ./Q2/cmd/07-shares
shape   MMFF94: 298 K   20 K   GFN2-xTB: 298 K   20 K
    1           51.1%  67.3%              0.7%   0.0%
    2           48.7%  32.7%              0.3%   0.0%
    3            0.1%   0.0%              9.6%   0.0%
    4            0.0%   0.0%             78.4% 100.0%
    5            0.0%   0.0%              0.5%   0.0%
    7            0.0%   0.0%              1.8%   0.0%
    8            0.0%   0.0%              8.7%   0.0%
    9            0.0%   0.0%              0.0%   0.0%
   10            0.0%   0.0%              0.0%   0.0%
```

Shape 4 is shape I, and shapes 1 and 2 are the family II. The force field has shape 4 so high that it does not appear at all.
