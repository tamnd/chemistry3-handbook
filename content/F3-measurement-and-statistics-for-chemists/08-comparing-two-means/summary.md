---
title: Summary
---

One globe, two kinds of nitrogen, and a gap of half a percent. You can now say how sure that gap is, and what the certainty does not tell.

- *The gap and its uncertainty.* A gap is judged by its own $u$ and not by its size in percent (@law:two-gap). The two scatters add as squares.
- *The shuffle.* If the labels made no difference, each way to deal them would be as likely as each other. The part of the ways with a gap at least as large as yours is the p-value (@def:two-p-value).
- *Student's curve.* For few readings the ratio $t$ goes past 2 or 3 more often than the bell says (@law:two-student). The curve depends on the degrees of freedom.
- *Two groups.* Give each group its own scatter (@def:two-t-test). The range of the gap says all that the test says, and it also says how large the gap can be.
- *Pairs.* When two readings share a patient, a sample or a day, take their difference first. What they share drops out (@def:two-paired). Decide this before you measure.
- *What $P$ is not.* It is not the chance that there is no gap, not the chance that you are wrong, and not the size of the gap. A large $P$ does not show that two things are equal.
- *How many readings?* Three numbers fix $N$: the gap that matters, the scatter, and the risk that you accept. Half the gap costs four times the readings. Fix $N$ first, and test once.

And Rayleigh's gap? It is $10.6 \pm 1.2$ mg with 95 percent, and one way in 6435 to deal the cards gives as much. No $P$ told him what the gap was. Argon did.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $u = \sqrt{\frac{s_1^2}{N_1} + \frac{s_2^2}{N_2}}$ | @eq:two-gap-uncertainty | no error of one reading knows of another |
| $t = \frac{\bar{x}_2 - \bar{x}_1}{u}$ | @eq:two-t | always; it is a definition |
| $\nu = N_1 + N_2 - 2$ | @eq:two-nu | the two true scatters are the same |
| $\nu = \frac{(u_1^2 + u_2^2)^2}{u_1^4/(N_1-1) + u_2^4/(N_2-1)}$ | @eq:two-welch | each scatter is a bell; the two may differ |
| $\bar{x}_2 - \bar{x}_1 \pm t_{95}\,u$ | @eq:two-range | the same |
| $s_\mathrm{p}^2 = \frac{(N_1-1)s_1^2 + (N_2-1)s_2^2}{N_1+N_2-2}$ | @eq:two-pooled | the two true scatters are the same; you do not need it |
| $F = \frac{s_1^2}{s_2^2}$ | @eq:two-f | each scatter is a bell; it asks about scatter and not about means |
| $s_\mathrm{diff}^2 = 2 s_e^2$ | @eq:two-pairs | what the pair shares is the same in both halves |
| $N \approx 16\left(\frac{s}{\text{gap}}\right)^2$ in each group | @eq:two-plan | a limit of 5 percent, and 80 of 100 real gaps found; $N$ above about 15 |
| $N \approx 8\left(\frac{s_\mathrm{diff}}{\text{gap}}\right)^2$ pairs | @eq:two-plan-pairs | the same |

None of these formulas can see an error that sits in one group only. It goes into the gap, and $u$ does not contain it (@sec:two-what-u-leaves-out).

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $N_1$, $N_2$ | numbers of readings in the two groups | @sec:a-gap-and-its-uncertainty |
| $s_1$, $s_2$ | their standard deviations, unit of the reading | @sec:a-gap-and-its-uncertainty |
| $u$ | standard uncertainty of the gap, unit of the reading | @sec:a-gap-and-its-uncertainty |
| $t$ | the gap counted in uncertainties, no unit | @sec:a-gap-and-its-uncertainty |
| $P$ | p-value, a chance between 0 and 1 | @sec:shuffle-the-labels |
| $\nu$ | degrees of freedom, no unit | @sec:a-brewer-with-few-readings |
| $u_1$, $u_2$ | standard uncertainties of the two means | @sec:two-groups |
| $t_{95}$ | the $t$ that chance passes in 5 of 100 cases | @sec:two-groups |
| $s_\mathrm{p}$ | one common $s$ for both groups | @sec:two-groups |
| $F$ | ratio of two squared standard deviations, no unit | @sec:two-groups |
| $s_\mathrm{diff}$ | standard deviation of the differences of the pairs | @sec:pairs |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Two gaps are both 1 percent. Why can one be certain and the other nothing? (@sec:a-gap-and-its-uncertainty)
2. What does the word "if" do in the definition of $P$? (@sec:shuffle-the-labels)
3. Why does a $t$ of 2.5 mean less with 4 readings than with 40? (@sec:a-brewer-with-few-readings)
4. What goes wrong when you put two unequal scatters into one $s$? (@sec:two-groups)
5. When do pairs help, and when do they not help? (@sec:pairs)
6. A friend measures until $P$ is below 0.05. What do you tell him? (@sec:how-many-readings)
