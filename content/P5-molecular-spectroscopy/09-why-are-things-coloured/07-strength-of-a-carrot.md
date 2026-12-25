---
title: The Strength of a Carrot
---

**Not yet tested by a person.** The numbers of this lab come from an open table. A program did the sums, and no reader has done the lab for us yet.

## The question

How strong is the band of beta-carotene, and how far does the charge swing in it? You need nine numbers, an addition and a square root.

::: lab lab:cfl-strength-of-a-carrot (Cut a band into strips) {kind=data data=carrot-and-leaf materials="none"}

You need squared paper and a simple calculator. The work takes about 40 minutes. The spectrum was measured in 1995 in a solution [@omlccarotene2026]. We have read it at nine wavenumbers. The file `data/P5/carrot-and-leaf` has a value for each second nanometre.

| Middle of the strip, cm⁻¹ | Wavelength, nm | ε, L/(mol cm) |
| ---: | ---: | ---: |
| 18,500 | 540.5 | 1,800 |
| 19,500 | 512.8 | 7,600 |
| 20,500 | 487.8 | 86,000 |
| 21,500 | 465.1 | 111,100 |
| 22,500 | 444.4 | 131,500 |
| 23,500 | 425.5 | 105,500 |
| 24,500 | 408.2 | 68,700 |
| 25,500 | 392.2 | 46,200 |
| 26,500 | 377.4 | 29,800 |

1. **Forecast.** The top is at 139,500. Is the strength $f$ smaller than 1, near 1 or larger than 1? Use the fast rule of @ex:cfl-as-strong-as-it-gets.
2. Draw the nine strips as bars. Each one is 1000 cm⁻¹ wide. The horizontal axis goes from 18,000 to 27,000 cm⁻¹.
3. **The area.** Add the nine heights and multiply the sum by the width.
4. **The strength.** Multiply the area by $4.32 \times 10^{-9}$.
5. **The middle.** Multiply each height by its wavenumber, add the nine products, and divide by the sum of the heights. This is the wavenumber at which the band has its balance.
6. **The swing.** Compute $\mu = \sqrt{f / (4.70 \times 10^{-7}\,\tilde\nu)}$ in debye, with the wavenumber of step 5.
7. **A length.** One electron that is moved by 1 pm makes 0.0480 D. How many picometres does your μ stand for?

:::

## Compare

Do your own work first. @fig:cfl-data-carotene has the whole curve, and @fig:cfl-data-strips has our strips.

::: figure fig:cfl-data-carotene {fig=p5-09-data-carotene width=1}
Beta-carotene in a solution, from 380 to 560 nm. Measured [@omlccarotene2026]. The axis goes with the wavelength, as the instrument gives it.
:::

::: figure fig:cfl-data-strips {fig=p5-09-data-area-in-strips width=1}
The same band against the wavenumber, with the nine strips of the lab. In this picture equal areas stand for equal strengths.
:::

| Step | Result |
| --- | ---: |
| Sum of the heights | 588,200 L/(mol cm) |
| Area | 5.88 × 10⁸ L/(mol cm²) |
| Strength $f$ | 2.54 |
| Middle of the band | 22,820 cm⁻¹ |
| Swing of the charge | 15.4 D |
| As a length for one charge | 320 pm |

**What the numbers say.** The strength is larger than 1. So more than one electron takes part. The charge swings as if one whole electron went to and fro over 320 pm, which is a little more than two bonds. The row of double bonds is 2583 pm long, eight times as much. So the electron does *not* run from one end of the molecule to the other.

**Compare with the free box.** In a free box of the length 2583 pm the same jump would have a swing of 739 pm (@exr:cfl-lycopene-in-a-box asks for it). The measured one is less than half of it. This is the second sign that the row is no free box. The first one was the energy.

**What the numbers do not say.** The band has no clean end. At 26,500 cm⁻¹ the height is still 29,800, and we have cut there. If you stop at 25,000 cm⁻¹, you get $f = 2.21$. If you go on, you add light that may belong to another jump. The file ends at 380 nm, a little before the end of our last strip. So all its points together give $f = 2.45$. So the strength is known to about 10 to 15 percent, and no calculator makes it better. We also took ε from the solution as it is. A correction for the refractive index of the solvent would change μ by some percent more.

**If your numbers differ.** If your $f$ is near 0.05, you have added the strips in nanometres. If your μ is near 237 D, you have forgotten the square root. If the length comes out at 0.7 pm, you have multiplied by 0.0480 and not divided.

**Change one thing.** Take strips of 2000 cm⁻¹: use only the rows with 18,500, 20,500, 22,500, 24,500 and 26,500. How much does $f$ change? What does this tell about the nine strips?
