---
title: Three Lists from a Laboratory
---

Three lists lie on your table, A, B and C. Each has a total of nearly 100 percent. The label on all three says "one crystal". One of the labels is wrong. Can a pencil find out which?

**Not yet tested by a person.** The lists are invented. We computed them from formulas and let each number scatter a little, as a real one would.

::: lab lab:gst-formula-of-a-crystal (Three lists from a laboratory) {kind=data data=E4/made-up-samples materials=none}

*The question.* What are the three crystals, and which of the lists does not belong to a single crystal?

*Before you start.* A formula of olivine has ______ seats for 4 oxygens, a feldspar has ______ seats for 8. Of the three lists I trust ______ the least, because ______ .

| Oxide, percent by mass | A | B | C |
| --- | ---: | ---: | ---: |
| \ce{SiO2} | 39.4 | 54.1 | 45.1 |
| \ce{Al2O3} | | 29.0 | |
| \ce{FeO} | 17.0 | | 9.0 |
| \ce{MgO} | 43.5 | | 45.4 |
| \ce{CaO} | | 11.3 | |
| \ce{Na2O} | | 4.9 | |
| \ce{K2O} | | 0.3 | |
| Total | 99.9 | 99.6 | 99.5 |

*What you do.*

1. Decide for each list if you will count against 4 or against 8 oxygens. Which oxide tells you?
2. Go through the four steps of @sec:gst-four-steps with a table like that of @fig:gst-percent-to-seats, one for each list. Keep four digits until the end.
3. Add up the seats.
4. For A and B compute $\mathrm{Fo}$ or $\mathrm{An}$. Count the potassium with the sodium and the calcium.
5. For C, look at each kind of seat by itself: is there one silicon, and are there two others?

*Questions.*

- *(a)* What are A and B?
- *(b)* Which kind of ion is there too much of in C, and which too little?
- *(c)* C lies between two minerals of @fig:gst-nine. Which two could the instrument have measured together?
- *(d)* Its total is 99.5 percent. Why does the total not help here?

*What we found with a program.*

| Seats | A, for 4 O | B, for 8 O | C, for 4 O |
| --- | ---: | ---: | ---: |
| Si | 0.998 | 2.452 | 1.091 |
| Al | | 1.549 | |
| Fe | 0.360 | | 0.182 |
| Mg | 1.643 | | 1.637 |
| Ca | | 0.549 | |
| Na | | 0.431 | |
| K | | 0.017 | |
| Sum | 3.002 | 4.998 | 2.909 |

*(a)* A is an olivine with $\mathrm{Fo} = 82$. B is a plagioclase. Its hole holds 0.549 + 0.431 + 0.017 = 0.997 ions, and $\mathrm{An} = 55$. Its tetrahedra hold 4.001. *(b)* In C there is 9 percent too much silicon, and only 1.82 others in place of 2. *(c)* Olivine has one silicon for two other metals, and pyroxene has one for one. C lies between them, nearer to olivine. We made it from three parts of olivine and one part of pyroxene by mass, both with the same share of iron. *(d)* Each of the two minerals has a total of 100, so each mixture of them has it as well.

*What it does not show.* We know that C is a mixture because we made it. From the numbers it might also be an olivine with a wrong value for silicon. A second point on the same grain would decide. A real laboratory measures ten.
:::
