---
title: Draw the Hill
---

**Not yet tested by a person.** You need squared paper, a ruler and two colours. We have done the sums, and no class has.

A computer draws the curve in no time, and you learn nothing by it. Draw it once with your own hand, stick by stick, and you will never forget where the hill comes from.

::: lab lab:dlv-draw-the-hill (Two salts, two curves) {kind=data data=latex-stability materials=none}

Two model grains ($r = 100$ nm, $A_\mathrm{H} = 10^{-20}$ J, 30 mV) stand in table salt with 100 mmol/L and then with 300 mmol/L. All energies are in $k_\mathrm{B}T$, computed with @eq:dlv-sum. You need about 30 minutes.

| Gap in nm | 0.3 | 0.5 | 0.7 | 1.0 | 1.5 | 2.0 | 3.0 | 5.0 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Push, 100 mmol/L | 66.0 | 53.6 | 43.5 | 31.9 | 18.9 | 11.3 | 4.0 | 0.5 | 0.0 |
| Push, 300 mmol/L | 52.5 | 36.6 | 25.6 | 14.9 | 6.0 | 2.5 | 0.4 | 0.0 | 0.0 |
| Pull, both | −67.5 | −40.5 | −28.9 | −20.2 | −13.5 | −10.1 | −6.7 | −4.0 | −2.0 |

1. *Guess first.* In which of the two waters do the grains stay apart? Mark your guess at the edge of the paper.
2. Draw the axes: the gap from 0 to 10 nm, and the energy from −70 to 70.
3. For 100 mmol/L draw at each gap a stick up for the push and a stick down for the pull, in two colours.
4. Add each pair and put a point at the sum. Join the points with a smooth line.
5. Where is the top, and how high is it? Where does the curve go through zero? Where is the second hole, and how deep is it?
6. Do the same for 300 mmol/L. What is missing now?
7. Your friend has grains with twice the radius. Which numbers in the table change, and how? Where does her top stand?
8. Your friend's grains have twice the Hamaker constant and are otherwise like ours. Take 100 mmol/L. Is there still a hill?
9. Our grain keeps its 30 mV in every salt. Real balls do not. Open `amidine.csv` and take the `mobility` for NaCl at 0.10 and at 0.35 mol/L, in units of $10^{-8}\ \mathrm{m^2/(V\,s)}$ [@galli2020data]. What is zeta in both waters? What does the change do to the push?

:::

## What the two curves say {#sec:dlv-what-two-curves-say}

| Gap in nm | 0.3 | 0.5 | 0.7 | 1.0 | 1.5 | 2.0 | 3.0 | 5.0 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sum, 100 mmol/L | −1.5 | 13.1 | 14.6 | 11.6 | 5.5 | 1.1 | −2.8 | −3.6 | −2.0 |
| Sum, 300 mmol/L | −14.9 | −3.8 | −3.4 | −5.4 | −7.4 | −7.7 | −6.3 | −4.0 | −2.0 |

In 100 mmol/L there is a hill of about $15\,k_\mathrm{B}T$ near 0.7 nm. The curve goes through zero near 0.3 nm and near 2.2 nm, and the second hole is $-3.7\,k_\mathrm{B}T$ deep at a little more than 4 nm. In 300 mmol/L the curve still has a small bump near 0.6 nm, but the bump lies *below* the zero line. A grain that comes from outside goes downhill to 2 nm, climbs less than $5\,k_\mathrm{B}T$ and falls. That does not stop anything for long.

With twice the radius all numbers double, and the top stands at the same gap. With twice the Hamaker constant only the pull doubles. The sums at 0.5, 0.7 and 1.0 nm are −27, −14 and −8.5: no hill is left.

The real balls go from 34 mV to 18 mV. The push goes with the square of the potential, so it shrinks to 30 percent, and the shorter reach comes on top of this. In a real liquid the salt takes the hill away in two ways at once.

::: check chk:dlv-draw (Check yourself)
1. Which row of the table does not know the salt?
2. At which gap would the points for 100 mmol/L be closest to a level line, and what does that mean for the force?
3. A program shows no hill for your grains, because its first gap is 5 nm. What went wrong?
:::
