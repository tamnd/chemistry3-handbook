---
title: One page of the big exam
---

**A lab with stored numbers.** You need squared paper and a calculator. It takes about an hour, and less if you share the work with a friend.

## The question

Four programs computed the same six crystals. One of the four does not go with the others. Which one is it? And are the other three right?

::: lab lab:aga-one-page-of-2016 (Four programs without names) {kind=data data=fifteen-programs}

The table has the room for one atom at the lowest place of the curve, in Å³. All four programs used the functional PBE. We took their names away, so that you do not judge them by what you have heard.

| Crystal | A | B | C | D | $f$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| magnesium | 22.93 | 23.06 | 23.10 | 22.94 | 8 |
| aluminium | 16.46 | 16.45 | 16.36 | 16.48 | 17 |
| silicon | 20.46 | 20.40 | 20.52 | 20.45 | 19 |
| copper | 11.97 | 12.31 | 12.06 | 11.95 | 30 |
| silver | 17.83 | 17.74 | 17.98 | 17.85 | 20 |
| gold | 17.98 | 18.23 | 18.05 | 17.97 | 30 |

The last column makes a gap in energy out of a gap in volume. If two curves have the same bend, and their lowest places are $|V_1 - V_2|$ apart, then
$$ \Delta \approx f \, |V_1 - V_2| . $$ {#eq:aga-lab-factor}
The factor $f$, in meV/Å³, is large for a stiff crystal. You can derive it in @exr:aga-delta-from-size.

**Your work.**

1. **Guess.** Look at the table for one minute. Which program is the odd one, and in which crystal do you see it best?
2. *Compute* $\Delta$ with @eq:aga-lab-factor for the pair A and D, for each of the six crystals. Take the mean.
3. *Do the same* for the five other pairs. That makes 36 small products.
4. *Make a table of pairs* like the one in @fig:aga-pairs, with four lines. Shade it with your pencil.
5. **Decide.** Which program stands apart? Would you have found it with magnesium and aluminium only?
6. *Think of C.* It lies between. Is it a bad program, or is something else possible?
7. **Now turn the page to nature.** The measured values, in the same order, are 22.65, 16.27, 19.82, 11.65, 16.85 and 16.82 Å³. Make the means of the four programs against them.
8. *Draw* both results on one axis: the six pairs, and the four distances to the measurement.

:::

::: figure fig:aga-lab-page {fig=q2-13-lab-one-page-of-2016 width=1}
The result of the lab on one axis. Look at it after your own drawing.
:::

## Compare

Do your own work first. These are our numbers.

| Pair | Mg | Al | Si | Cu | Ag | Au | Mean, meV |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A and D | 0.1 | 0.3 | 0.2 | 0.6 | 0.4 | 0.3 | 0.3 |
| A and C | 1.4 | 1.7 | 1.1 | 2.7 | 3.0 | 2.1 | 2.0 |
| C and D | 1.3 | 2.0 | 1.3 | 3.3 | 2.6 | 2.4 | 2.2 |
| A and B | 1.0 | 0.2 | 1.1 | 10.2 | 1.8 | 7.5 | 3.6 |
| B and C | 0.3 | 1.5 | 2.3 | 7.5 | 4.8 | 5.4 | 3.6 |
| B and D | 1.0 | 0.5 | 1.0 | 10.8 | 2.2 | 7.8 | 3.9 |

*The odd one is B.* You see it in copper and in gold. With magnesium and aluminium you would have pointed at C. So the choice of the crystals decides what an exam can find, and this is one reason why the real one had 71 of them.

*The names.* A is VASP, B is DACAPO, C is OpenMX, and D is WIEN2k.

*What about C?* It is about 2 meV from A and D, a small and steady distance. The entry in the public folder is one program with *one* set of functions. Another set can bring it nearer. You saw it at CASTEP in @fig:aga-old-and-new.

*Against the measurement* A gives 13.6, B 16.2, C 15.0 and D 13.6 meV. The best program and the worst one of our four are nearly equally far from nature. The distance between A and D is more than forty times smaller than the distance of both from the measured crystals.

*How good is the short formula?* We did the same with the full curves, which do not all have the same bend. For A and D the mean is 0.2 in place of 0.3, for B and D it is 3.8 in place of 3.9, and for D and the measurement it is 14.8 in place of 13.6 meV. The short way is good enough to find the odd one.
