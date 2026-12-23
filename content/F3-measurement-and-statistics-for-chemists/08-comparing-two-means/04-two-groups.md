---
title: Two groups
---

Two methods, two batches or two sources seldom scatter alike. One balance is older. One gas is harder to make. A test for real work has to live with that, and it does so by a change in one place: the degrees of freedom. The $t$ stays as it is.

::: definition def:two-t-test (t-test) {lean="none: a definition of words, with nothing to prove"}
A **t-test** divides a gap between means by its own uncertainty and reads from Student's curve how often scatter makes a ratio at least as large.
:::

## Step by step {#sec:two-step-by-step}

For two groups with their own scatter, the degrees of freedom are
$$ \nu = \frac{\left(u_1^2 + u_2^2\right)^2}{\dfrac{u_1^4}{N_1 - 1} + \dfrac{u_2^4}{N_2 - 1}}, \qquad u_1 = \frac{s_1}{\sqrt{N_1}}, \quad u_2 = \frac{s_2}{\sqrt{N_2}}. $$ {#eq:two-welch}
The formula carries the names of Welch and Satterthwaite. We take it from the handbook of NIST and do not derive it [@nistttest]. But you can see what it does. If both groups have the same $N$ and the same $s$, it gives $N_1 + N_2 - 2$, as before. If all the doubt comes from one group, it gives the $N - 1$ of that group. It is never below the smaller $N - 1$ and never above $N_1 + N_2 - 2$.

::: example ex:two-globe-test (The test for the globe)
Are the two kinds of nitrogen of the same weight? Use the table of @ex:two-rayleigh, and keep all the digits until the end (@fig:two-test-by-steps).

1. The uncertainties of the means: $u_1 = 0.488$ mg for the compounds and $u_2 = 0.054$ mg for the air.
2. The gap is 10.64 mg.
3. Its uncertainty is $u = \sqrt{0.488^2 + 0.054^2} = 0.491$ mg.
4. The ratio is $t = 10.64/0.491 = 21.7$.
5. The degrees of freedom:
$$ \nu = \frac{(\qty{0.488}{}^2 + \qty{0.054}{}^2)^2}{\qty{0.488}{}^4/7 + \qty{0.054}{}^4/6} = \qty{7.2}{}. $$
6. In the row for 7 the table ends at 4.79 for $P = 0.002$. So $P$ is far below 0.002.

The sum of both groups would have 13 free distances. The test uses only 7 of them, because the doubt is nearly all in the eight fillings from compounds.
:::

When $\nu$ is not a whole number, take the next smaller row. This makes the test a little more careful than it has to be.

::: figure fig:two-test-by-steps {fig=f3-08-test-by-steps width=0.95}
The test as a flow of numbers, for the globe. What you put in is above, and each box needs only the boxes that point at it.
:::

## A range for the gap {#sec:two-range-of-the-gap}

The chance $P$ answers a question that is rather poor: could it be nothing? More often you want to know how large the gap is. Chapter 7 gave a range for one mean, and the same recipe works for a gap:
$$ \bar{x}_2 - \bar{x}_1 \pm t_{95}\,u, $$ {#eq:two-range}
with $t_{95}$ from the column $P = 0.05$. For the globe it is $10.64 \pm 2.36 \cdot 0.491$, or $10.6 \pm 1.2$ mg with 95 percent. The true gap lies between 9.5 and 11.8 mg, unless this is one of the 5 cases in 100.

::: example ex:two-air-of-two-years (The air of two years)
In the summer of 1892 Rayleigh had weighed five other fillings with nitrogen from air. They are the older series from the start of this chapter. The five have the mean 2.31025 g and $s = 0.08$ mg. Those of the winter of 1893 are lighter by 0.14 mg. Did the air change, or the work?

1. $u_1 = 0.083/\sqrt{5} = 0.037$ mg, and $u_2 = 0.054$ mg as before. Together $u = 0.065$ mg.
2. $t = -0.139/0.065 = -2.1$.
3. @eq:two-welch gives $\nu = 9.7$, so we use the row for 9. There 2.1 lies between 1.83 and 2.26, and $P$ is between 0.10 and 0.05. A computer has 0.06.
4. The range is $-0.139 \pm 2.26 \cdot 0.065$, or from $-0.29$ to $+0.01$ mg.

Zero lies in the range, near its end. The weighings of the two years may agree, or they may differ by up to 0.3 mg. If they do, the test cannot say why. In 1892 hot copper took the oxygen out of the air, and later it was hot iron or a compound of iron. So the work had changed too. Whatever it is, it is small beside the 10.6 mg that we want to explain.
:::

@fig:two-two-ranges has both ranges on one axis. Compare step 3 with step 4. $P$ is above 0.05, and zero is inside the range. This is no accident, for both use the same $u$ and the same $t_{95}$. The range tells you all that the test tells you, and it also tells you how large the gap can be.

::: figure fig:two-two-ranges {fig=f3-08-two-ranges width=0.95}
Two gaps with their ranges for 95 percent. Top: air against compounds. Bottom: the air of the winter of 1893 against that of the summer of 1892. The bar at the bottom is not much longer than its dot. Data: [@rayleigh1894].
:::

## Do not mix the scatters {#sec:two-do-not-mix}

Many books teach another recipe first. It puts the scatter of both groups together into one $s$,
$$ s_\mathrm{p}^2 = \frac{(N_1 - 1)\,s_1^2 + (N_2 - 1)\,s_2^2}{N_1 + N_2 - 2}, $$ {#eq:two-pooled}
and uses $u = s_\mathrm{p}\sqrt{1/N_1 + 1/N_2}$ with $\nu = N_1 + N_2 - 2$. If the two scatters are the same in truth, this is right, and it uses each reading to the full. The danger is in the "if".

Suppose that a new method has been tried four times and scatters widely, while the old one has twelve good readings (@fig:two-unequal-scatter). The common $s$ is then ruled by the twelve. It makes the new mean look much better known than it is.

::: figure fig:two-unequal-scatter {fig=f3-08-unequal-scatter width=0.9}
Four readings with a large scatter and twelve with a small one, simulated from the same true value. The bars are one standard uncertainty of the gap: from the two scatters by themselves, and from one common $s$.
:::

How bad is it? We let a computer draw such groups 20,000 times, always from the same true value. A good test at the limit of 5 percent should cry "different" in 5 of 100 cases. @fig:two-one-s-for-all has the answer. With one common $s$ it cries in 32 of 100 when the scatter of the small group is ten times that of the large one. In the opposite case, with the large scatter in the large group, it almost never cries, so it would miss a real gap. The test with two scatters stays near 5 each time.

::: figure fig:two-one-s-for-all {fig=f3-08-one-s-for-all width=0.95}
False alarms in 100 comparisons of four readings with twelve, when there is no real difference. The numbers on the left compare the scatter of the four with that of the twelve. Simulated.
:::

So use the test with two scatters each time. If they are equal after all, you lose little. In a spreadsheet it is type 3 of the function `T.TEST`, and the common $s$ is type 2.

## Is one scatter larger? {#sec:two-is-one-scatter-larger}

Sometimes the scatter is the question. Is the new balance steadier than the old one? Is it an accident that the fillings from compounds scatter more? For this you compare the squares of the two standard deviations. Their ratio has the letter $F$,
$$ F = \frac{s_1^2}{s_2^2}, $$ {#eq:two-f}
with the larger one on top. If the true scatter is the same, $F$ is near 1, and tables say how far from 1 chance can bring it. Such a table needs two numbers, the degrees of freedom on top and below.

For the globe $F = 93$ with 7 on top and 6 below (@fig:two-squares-of-scatter). The table of NIST has 8.26 as the limit that chance passes in 1 of 100 cases [@nistftable], and our program finds the same 8.26. This is for someone who named the upper group before the first reading. If you look first and then put the larger one on top, count twice the chance. For the ratio 93 it is still only 1 in 47,000. So the larger scatter of the compounds is not an accident of these fifteen fillings.

::: figure fig:two-squares-of-scatter {fig=f3-08-squares-of-scatter width=0.8}
The squares of the two standard deviations, drawn as areas. The ratio of the areas is $F$. The dashed square is 8.26 times as large as the small one, the limit for 1 case in 100. Data: [@rayleigh1894].
:::

Do not use $F$ to choose between the two recipes for the gap. The test with two scatters is right in both cases, so there is nothing to choose.

::: check chk:two-groups
1. Method A gives 5.12, 5.18, 5.15 and 5.11 g/L, and method B gives 5.22, 5.25, 5.19 and 5.26 g/L. Find the gap, its $u$ and $t$. Use $\nu = 6$ to find the limits of $P$.
2. Give the range of that gap with 95 percent.
3. Nine readings have $u_1 = 0.50$ mg, and thirty others have $u_2 = 0.01$ mg. Guess $\nu$ without a computation.
4. The range of a gap goes from 0.2 to 1.4 mg with 95 percent. Is $P$ above or below 0.05?
:::

So far a reading of one group had no partner in the other. In the study of the sleeping drug each patient was in both lists. Should we not use that?
