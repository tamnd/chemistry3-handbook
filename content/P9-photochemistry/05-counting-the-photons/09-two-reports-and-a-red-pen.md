---
title: Two Reports and a Red Pen
---

Now you are the one who reads the paper before it is printed. Two reports lie on your table. In each of them somebody has worked with care and forgotten *one* thing. Nobody measured these numbers. We invented them for you, so that the truth is known. You need a pencil, better a red one, and a pocket calculator.

## The question {#sec:qyd-reports-question}

*Can you find the missing correction, repair the yield and write it so that nobody has to guess?*

**Report 1.** *We lit two cells of the same kind, one after the other, for ten minutes each, with light of 365 nm. The lamp did not change. The reference R has the yield 0.60 ± 0.03 at 365 nm. Afterwards we counted the molecules of product.*

| Cell | Absorbance at 365 nm | Product in µmol |
| --- | ---: | ---: |
| reference R | 2.00 | 3.00 ± 0.06 |
| substance S | 0.25 | 0.55 ± 0.01 |

Table: Report 1, invented.

*The yield of S is $0.60 \times 0.55/3.00 = 0.11$.*

**Report 2.** *A thick solution of the substance T takes all the light of 365 nm. The same reference R told us how many photons that is. We stopped three times and counted the product P. While T reacted, the solution turned from pale to deep yellow.*

| Time in minutes | Photons taken in µmol | Product P in µmol | P for each photon |
| ---: | ---: | ---: | ---: |
| 2 | 10.0 | 3.1 | 0.31 |
| 4 | 20.0 | 5.6 | 0.28 |
| 8 | 40.0 | 8.8 | 0.22 |

Table: Report 2, invented.

*The mean of the three is 0.27. This is the yield of T.*

No person has done this lab with the chapter in hand yet. A program has computed the numbers of both reports.

::: lab lab:qyd-a-paper-report (Read two reports) {kind=data data=two-reports}

1. *Four words.* Take a pencil and look for the event, the wavelength, "absorbed" and the reference in each report. Write down what you find and what is missing.
2. *Report 1.* Which share of the light did each cell take? Compute the yield again.
3. *Its doubt.* The reference has 5 percent. Each count of product has 2 percent. Put the three together.
4. *Report 2.* What do the three numbers in the last column do with time? Draw them against the time and lay a straight line through them.
5. *Repair.* Where on this line is the yield of T? Why is the mean the wrong number?
6. *In full.* Write one sentence for each report, with the event, the wavelength, the reference and the doubt.
7. *A letter.* Write three sentences to the authors of one report. Say what is good, what is missing, and what they should do.

:::

## Compare {#sec:qyd-reports-compare}

*Report 1.* The reference took $1 - 10^{-2.00} = 0.990$ of the light, and S took only $1 - 10^{-0.25} = 0.438$. So

$$ \Phi = \qty{0.60}{} \times \frac{\qty{0.55}{}/\qty{0.438}{}}{\qty{3.00}{}/\qty{0.990}{}} = \qty{0.25}{} . $$

More than half of the light went through S and out at the back, and the report has put it on the bill of S. The doubt is $\sqrt{5^2 + 2^2 + 2^2} = 5.7$ percent, and this is 0.014.

*In full:* "With light of 365 nm, 0.25 ± 0.01 molecules of product are formed for each photon that S absorbs, measured against R with 0.60 ± 0.03."

*Report 2.* The yield falls while the liquid turns yellow. So something yellow takes part of the light, and this is what the product does. At the start there is no product. The line through the points is $0.34 - 0.015\,t$ with $t$ in minutes, and at $t = 0$ it has 0.34. The mean of 0.27 belongs to no molecule. It would come out differently if somebody had stopped at other times.

*In full:* "With light of 365 nm, 0.34 molecules of P are formed at the start for each photon that T absorbs, measured against R with 0.60 ± 0.03." The report says nothing about the doubt of its counts, so you cannot write more than the 5 percent of the reference, about 0.02. This is a sentence for your letter.

Did your letter begin with something good? Report 2 has a real merit. Its authors stopped three times and printed all three numbers. If they had printed only the mean, nobody could have repaired it.

## Change one thing {#sec:qyd-reports-change}

Five years later R is measured again, and its yield is 0.66. Repair both sentences once more. How long did it take you? And how long would it take if the reports had not named their reference?
