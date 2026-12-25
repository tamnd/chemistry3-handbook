---
title: Read the ring
---

This lab is on paper. Two energies, four masses and two circles are all that you need to find out how much energy a molecule has kept.

## From a circle to an energy {#sec:dyn-circle-to-energy}

::: lab lab:dyn-read-the-ring (How much stays inside?) {kind=data data=iodide-ring}

No person has done this lab yet. The results below are from our own computation. You need a calculator, a pencil and three quarters of an hour. The table is typed from the paper of the group that built the machine [@mikosch2010]. The camera measured the bright parts only. The circles are lines that the authors *computed* from the energies and drew on the pictures. Their radius, and the edge of the bright part, are our reading of the print. The files are in `data/O3/iodide-ring`.

| | Slow meeting | Fast meeting |
| --- | ---: | ---: |
| energy of the meeting | 0.39 eV | 1.90 eV |
| energy that the reaction sets free | 0.55 eV | 0.55 eV |
| outer circle, read from the picture | 640 ± 20 m/s | 1,040 ± 20 m/s |
| edge of the bright part | 450 ± 50 m/s | |

The masses in g/mol are 35.45 for Cl, 126.90 for I, 141.94 for $\ce{CH3I}$ and 50.49 for $\ce{CH3Cl}$. One electronvolt for each particle is 96.5 kJ/mol.

1. **Predict.** The energy of the fast meeting is five times the one of the slow meeting. Is its circle five times as large? Write down your guess for the ratio.
2. **The reduced masses.** Compute $\mu$ for the two partners and $\mu'$ for the two products.
3. **The circles.** Compute the largest speed of the iodide for both meetings with @eq:dyn-largest. Compare with the circles that we have read.
4. **Go back.** Now forget the 0.55 eV. Take the radius of each circle and its error, and compute the energy that the reaction sets free. This is the way of the authors backwards. What does it test, and what does it not test?
5. **The bright edge.** In the slow meeting most ions are slower than 450 m/s. How much energy stays in the chloromethane when the iodide has this speed?
6. **The spot.** In the fast meeting most ions have about 1,000 m/s. How much energy stays in the chloromethane?
7. **The verdict.** Which of the two models of @sec:dyn-two-models does each number rule out?

:::

## What we found {#sec:dyn-ring-results}

These are our own results. Do yours first.

- *The guess.* The ratio of the circles is 1.6. The speed goes with the root of the energy, and the energy set free is added to both. The root of 2.45/0.94 is 1.61.
- *The masses.* $\mu = \qty{28.37}{g/mol}$ and $\mu' = \qty{36.12}{g/mol}$.
- *The circles.* 638 and 1,030 m/s. Our reading was 640 and 1,040, with an error of 20.
- *Back to the energy.* The slow picture gives 0.56 ± 0.06 eV, and the fast one gives 0.60 ± 0.10 eV. Both agree with 0.55. This is *no* second measurement of the energy: the authors drew the circles from it. It tests our reading of the print and our formula. The slow picture gives the smaller error, because there the energy set free is the larger part of the whole.
- *The bright edge.* The ion has $(450/638)^2 = 0.50$ of the energy as motion. So a half stays inside, 0.47 eV or 46 kJ/mol. For all slower ions it is more.
- *The spot.* The ion has $(1000/1030)^2 = 0.94$, so 6 percent stay inside, 0.14 eV.
- *The verdict.* A half or more of the energy inside, and all directions alike: this rules out the straight hit for the slow meeting. Nearly all the energy in the motion, and one direction: this rules out the sticky pair for most of the fast meetings.

**What the data do not tell.** Only the bright parts are measured, and the circle is computed. The data do not say *how* the energy is kept, as a turn or as a swing. They do not show the atoms. And they do not say what happens in a warm flask with a solvent, where nobody has a direction.

*How good are the numbers?* We have read the circles with a ruler from a picture, and the bright edge has no sharp border. If you put it at 400 or at 500 m/s, the part that stays inside is 61 or 39 percent. Would this change your verdict?
