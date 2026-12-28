---
title: Two rows of lines
---

The program has finished with formaldehyde. (The gas is poisonous and can cause cancer [@nciformaldehyde2024].) We need it only as six numbers, because it is small and well measured. At the end of the file there is a short table, and it looks like nothing you know from an infrared instrument. Where is the curve?

## What the file holds {#sec:irn-file}

For each motion in which the atoms swing against each other the file has two numbers. The first is the *wave*: how many times the motion swings, written as a wavenumber in cm⁻¹. The program gets it from the curvatures at the lowest point and from the masses, as for two balls on a spring (@sec:ifr-spring). The second is the *strength*: how much infrared light the motion takes up.

| motion | computed wave in cm⁻¹ | computed strength in km/mol | measured strength |
| --- | ---: | ---: | ---: |
| CH bonds, one long and one short | 2968.2 | 165.3 | 87.6 |
| CH bonds, both together | 2917.0 | 56.3 | 75.5 |
| C=O stretch | 1851.6 | 99.3 | 74.0 |
| scissors of the two H | 1561.7 | 6.4 | 11.2 |
| H atoms rock in the plane | 1277.7 | 12.8 | 9.9 |
| H atoms leave the plane | 1197.7 | 1.4 | 6.5 |

Table: Formaldehyde with B3LYP/6-31G*, our own run, and the measured strengths of the gas (Nakanaga and others, 1982, taken from [@cccbdbmethanal2022]).

There are $3\times4-6 = 6$ motions, so there are six rows. The table has no peaks and no shapes. It is a list of six *lines*.

What makes a line strong? Light pulls on charges. A motion takes up light when the dipole moment of the molecule changes as the atoms swing (@sec:ifr-silent). The program moves the atoms a little along the motion and works out how much the dipole moment changes. The strength is the square of this change, in units that suit a chemist. @fig:irn-strength has two of the six motions.

::: figure fig:irn-strength {fig=q2-10-strength-from-a-dipole width=1}
Two motions of formaldehyde, computed with B3LYP/6-31G*. The arrows show where the atoms go, much enlarged. Left: the C=O bond gets shorter, half a swing later it gets longer, and the charge on oxygen goes along. Right: the hydrogen atoms rise out of the plane while the carbon atom sinks a little.
:::

Compare the last two columns of the table. The order is right in the large: the three strong bands are strong, and the three others are not. The single numbers are poor. The strongest line has 165 km/mol instead of 88, and the weakest 1.4 instead of 6.5. Strengths are harder to compute than waves, and they are also harder to measure: the paper gives an uncertainty of 5 to 8 km/mol for the three strong bands. So use strengths for the question "strong, middle or weak?", and do not argue about ten per cent.

## From lines to a curve {#sec:irn-curve}

A real band has a width. Molecules turn, meet each other and sit in different surroundings, and P5, Chapter 10 tells how each of these makes a line wide. The file knows nothing about it, because it holds one molecule at rest in empty space. If you want a curve, *you* must give each line a width.

The usual way is a bell with long feet around each line, all with the same width:

<!-- chb:allow U003 the omega here is a computed wavenumber in 1/cm, the units are those of the text -->
$$ \varepsilon(\tilde\nu) = \sum_k \frac{100}{\ln 10}\,\frac{2S_k}{\pi w}\,\frac{1}{1+\left(\dfrac{\tilde\nu-\omega_k}{w/2}\right)^2}. $$ {#eq:irn-curve}

Here $\omega_k$ is the computed wave of the motion $k$ and $S_k$ its strength in km/mol. The width $w$ is that of a band at half its height, in cm⁻¹. The result $\varepsilon$ is the molar absorption in L/(mol cm), the number that you know from the law of Lambert and Beer. The factor $100/\ln10 = 43.43$ turns the units of the strength into those of $\varepsilon$.

::: example ex:irn-height (How high is a band?)
The measured strength of the C=O band of formaldehyde is 74.0 km/mol. How high is the band for a width of 20 cm⁻¹, and how high for 40?

<!-- chb:allow U003 the omega here is a computed wavenumber in 1/cm, the units are those of the text -->
*Put it in.* At the top $\tilde\nu = \omega_k$, and the last fraction of @eq:irn-curve is 1. So
<!-- chb:allow U003 43.43 carries the units, as the text says -->
$$ \varepsilon_\mathrm{top} = \qty{43.43}{}\times\frac{2\times\qty{74.0}{}}{\pi\times20} = 102 \text{ L/(mol cm)}. $$

*With twice the width* the height is half as large, 51 L/(mol cm).

*Look back.* The area under the band stays the same. So the strength belongs to the molecule, and the height belongs to the width that you have chosen. *Never compare a computed height with a measured one before you have compared the widths.*
:::

```go file=examples/Q2/spectrum/spectrum.go region=curve
// Line is one computed motion: its wavenumber in 1/cm and its strength in km/mol.
type Line struct{ Wave, Strength float64 }

// Curve gives the molar absorption in L/(mol cm) at the places at. Each line gets the
// same shape, with the full width at half height in 1/cm. You choose the width.
func Curve(lines []Line, factor, width float64, at []float64) []float64 {
    y := make([]float64, len(at))
    for i, v := range at {
        for _, l := range lines {
            d := (v - factor*l.Wave) / (width / 2)
            top := 100 / math.Ln10 * l.Strength / (math.Pi * width / 2)
            y[i] += top / (1 + d*d)
        }
    }
    return y
}
```

The listing has one line of code for each step: how far away is the line, how high is its top, how much is left at this distance. The number `factor` moves all lines together. Leave it at 1 for now. Section 2 needs it.

@fig:irn-lines-to-curve shows what the width does. With 10 cm⁻¹ each line has its own band. With 100 cm⁻¹ two neighbours melt into one, and a careless eye counts four bands where six lines stand.

::: figure fig:irn-lines-to-curve {fig=q2-10-lines-to-curve width=1 interactive=lines-to-curve}
The six computed lines of formaldehyde (B3LYP/6-31G*) and the curve that comes from them with a width of 10 and of 100 cm⁻¹. On the web page you choose the width.
:::

## What was put in by hand? {#sec:irn-by-hand}

A computed curve in a paper looks like a measured one. It may even have the same colours. Before you compare the two, ask which parts of it came from the calculation (@fig:irn-put-in).

::: figure fig:irn-put-in {fig=q2-10-what-was-put-in width=1}
What is computed in a computed curve, what somebody has chosen, and what is missing.
:::

The third column is the longest one in practice. One entry deserves a name.

::: law law:irn-no-band (Bands that no file of this kind has) {evidence=xp:irn-bands-without-a-line lean="none: it says what the model leaves out"}
The program takes the valley of the energy as a perfect bowl. In such a bowl each motion swings on its own, and light can only take it one step up. So the file never has an overtone, a sum of two motions, or a pair of bands that have shared their strength.
:::

You know these three from P5: the overtone (@def:shk-overtone), the sum, and the Fermi pair (@def:nmd-fermi-pair). *A measured band without a computed partner is therefore no proof of an impurity.* The weak band of acetone near 3400 cm⁻¹ is an overtone. It stands at about twice the C=O band.

::: experiment xp:irn-bands-without-a-line (A band at twice the wave)
Hudson and others measured a film of solid acetone near 10 K [@hudson2018acetone]. Its C=O band stands at 1712 cm⁻¹, with a height of 0.548. A clean, weak band stands at 3400 cm⁻¹, with a height of 0.0071, which is 1/77 of the first. Twice 1712 is 3424, so the weak band lies 24 cm⁻¹ under the double. (We read the numbers from the authors' data file, Q2/frozen-films.)
:::

## A molecule on its own {#sec:irn-alone}

The sample is the other half of the comparison. The computed molecule has no neighbours. How much do neighbours change? @fig:irn-gas-liquid gives measured answers for two bands.

::: figure fig:irn-gas-liquid {fig=q2-10-gas-against-liquid width=1}
Four measured bands in the gas and in the liquid [@shimanouchi1972]. The three upper ones move by a few cm⁻¹ or by some tens. The band of the O-H bond moves by 353.
:::

The C=O band of acetone stands at 1731 cm⁻¹ in the gas and at 1710.5 in the liquid. This is one part in a hundred. The O-H band of methanol falls from 3681 to 3328 cm⁻¹, and it gets several times broader. The reason is the hydrogen bond, which pulls at the proton and makes its own bond softer (@sec:ifr-crowd). (Methanol is a poison that can blind and kill [@njmethanol2016].)

So a computed O-H band of a single molecule must miss the band of a liquid by some hundreds of cm⁻¹. No better method repairs this. The error is not in the method but in the question: you asked about one molecule, and the sample is a crowd.

::: check chk:irn-which-lines
Three rows of bands, measured in the gas [@shimanouchi1972]. Each row has the bands above 1300 cm⁻¹ that take up infrared light.

| row | bands in cm⁻¹ |
| :-: | --- |
| A | 3681, 3000, 2960, 2844, 1477, 1455, 1345 |
| B | 2843, 2783, 1746, 1500 |
| C | 2985, 2896, 1469, 1379 |

1. Which row belongs to ethane, which to methanol and which to formaldehyde?
2. Suppose that you measure the three substances as cold liquids. In which row does a band move farthest, and which band is it?
3. A friend shows you a computed curve with bands 15 cm⁻¹ wide. How did the program find the width?
:::
