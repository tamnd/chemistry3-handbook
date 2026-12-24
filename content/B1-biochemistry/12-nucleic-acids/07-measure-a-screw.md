---
title: Measure a screw
---

**A lab on paper.** You need a pencil and a pocket calculator with a root key. A sheet of graph paper helps with step 3.

## The question {#sec:dna-measure-question}

The entry 1BNA is a list of places of atoms. From two atoms of each pair you can find the width, the rise and the turn. Guess first. Are the twelve pairs like the steps of a good staircase, all turned by the same angle? I expect that the smallest and the largest angle differ by ______ degrees.

::: lab lab:dna-b-dodecamer (Measure a screw) {kind=data data=B1/dodecamer}

All numbers are in ångström. We turned the crystal so that the axis of the screw is $z$, and pair 1 lies near $z = 0$. Strand A is 5′-CGCGAATTCGCG-3′, and strand B has the same letters. The first table has the carbon atoms 1′ of the two sugars of each pair.

| Pair | Letters A, B | $x_\mathrm{A}$ | $y_\mathrm{A}$ | $z_\mathrm{A}$ | $x_\mathrm{B}$ | $y_\mathrm{B}$ | $z_\mathrm{B}$ |
| ---: | ------------ | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | C with G | 6.3 | 3.1 | 1.0 | −4.2 | 3.1 | −1.0 |
| 2 | G with C | 3.0 | 6.1 | 3.9 | −5.2 | −0.6 | 2.0 |
| 3 | C with G | −0.9 | 6.2 | 6.6 | −3.2 | −4.0 | 5.0 |
| 4 | G with C | −4.5 | 5.2 | 10.2 | −1.8 | −4.8 | 9.6 |
| 5 | A with T | −6.6 | 1.6 | 12.4 | 1.5 | −4.8 | 13.4 |
| 6 | A with T | −6.2 | −2.4 | 15.4 | 4.1 | −2.6 | 17.2 |
| 7 | T with A | −3.4 | −4.6 | 18.7 | 5.2 | 0.6 | 20.5 |
| 8 | T with A | −0.1 | −5.7 | 22.1 | 4.0 | 3.9 | 23.8 |
| 9 | C with G | 3.4 | −4.3 | 25.2 | 0.2 | 5.7 | 26.7 |
| 10 | G with C | 5.1 | −3.1 | 29.7 | −2.6 | 3.9 | 30.4 |
| 11 | C with G | 5.9 | 1.4 | 32.2 | −4.8 | 1.8 | 33.8 |
| 12 | G with C | 4.4 | 4.0 | 36.4 | −4.5 | −2.2 | 37.1 |

The second table has six phosphorus atoms, for the grooves.

| Atom | $x$ | $y$ | $z$ | Atom | $x$ | $y$ | $z$ |
| ---- | ---: | ---: | ---: | ---- | ---: | ---: | ---: |
| P at A7 | −8.3 | −5.8 | 16.8 | P at B14 | −8.4 | −1.2 | 35.5 |
| P at A9 | 2.1 | −9.0 | 23.6 | P at B20 | 6.3 | −5.9 | 15.3 |
| P at A10 | 7.4 | −5.9 | 26.2 | P at B19 | 8.7 | −0.8 | 19.0 |

**Your work.**

1. **The width.** Compute the distance between the two carbon atoms in the pairs 1, 4 and 12. The rule is $d = \sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}$.
2. **The rise.** The height of a pair is the mean of its two $z$. Compute it for the pairs 1 and 12. Divide the difference by the number of steps.
3. **The turn.** Draw for each pair the arrow from atom B to atom A, seen along the axis: $\Delta x = x_\mathrm{A} - x_\mathrm{B}$ to the right and $\Delta y = y_\mathrm{A} - y_\mathrm{B}$ upward. Measure or compute its angle for the pairs 1 to 6 and 12. In which direction do the arrows go around?
4. **Pairs in a turn.** Pair 12 is eleven steps after pair 1. Find the mean angle of a step, and the number of pairs in a turn. Mind that the arrow went around more than once.
5. **The grooves.** Compute the distances A7 to B14, A9 to B20 and A10 to B19.
:::

## Compare {#sec:dna-measure-compare}

1. The widths are 10.7, 10.4 and 10.9 Å.
2. Pair 1 is at 0.0 and pair 12 at 36.8 Å. Eleven steps give 3.34 Å for each. Did you divide by twelve? Twelve pairs have eleven steps.
3. The angles are 0°, 39°, 78°, 105°, 142° and 179°, and for pair 12 it is 35°. The arrows go against the clock while $z$ rises toward you. That is a right-handed screw.
4. Pair 12 stands at $360° + 35° = 395°$. Divided by 11 this is 35.9° for a step, and $360/35.9 = 10.0$ pairs in a turn.
5. The distances are 19.3, 9.8 and 8.9 Å. The first one goes over the wide groove, and the other two go over the narrow one.

*How even are the stairs?* From pair to pair the angle grows by 39, 38, 28, 36 and 37 degrees. Over all eleven steps the smallest is 28° and the largest 41°. So the staircase is uneven, and yet its mean is close to the one of the fibre. A photograph of a fibre gives only the mean, because each spot is made by all steps together. For the single step one needs a crystal.

*The grooves in numbers.* Phosphorus atoms are not points. Each phosphate group reaches about 2.9 Å from its phosphorus atom. If you take this off on both sides, the narrow groove in the middle of 1BNA has only 3 to 4 Å of free room. It is narrowest where the letters are A and T.

## What these numbers cannot do {#sec:dna-measure-limits}

*One crystal.* The strands lie side by side in it, and their ends touch. In water the same helix may be a little different, and it moves all the time.

*The axis is our choice.* We took the axis that fits best to all eleven steps together. The helix is slightly bent, so no straight line is right for each part.

*Rounding.* The table has one digit after the point, and so your distances can be off by up to 0.1 Å. The full data are in the folder of this lab.
