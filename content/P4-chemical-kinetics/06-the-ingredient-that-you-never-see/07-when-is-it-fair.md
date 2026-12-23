---
title: When is it fair?
---

**A lab on paper.** You need the table below and a calculator, or a spreadsheet. The exact constants were computed for this book by a program, and nothing here was measured.

## The question

You have nine mechanisms of the kind $\ce{A <=> B}$, $\mathrm{B} \longrightarrow \mathrm{C}$. In how many of them may you use the steady state? In how many the short way $Kk_2$? And could you have known it before you had the exact answer?

::: lab lab:nev-when-is-it-fair (When is it fair?) {kind=activity materials=none}

For each set of constants a program followed A, B and C from the start, with nothing left out. After some time A and B fade together, and the table has the constant of this common fading. This is what a patient chemist would measure.

::: figure fig:nev-data-lab-grid {fig=p4-06-data-lab-grid width=1}
The nine sets, and the empty columns for you. All constants are in 1/s.
:::

**Your work.**

1. **Two formulas.** Compute for each set the constant of the steady state, $k_1k_2/(k_{-1} + k_2)$, and the short way, $k_1k_2/k_{-1}$.
2. **Two errors.** By how many percent does each of them miss the exact constant? Mark all that are good to 5 percent.
3. **Two numbers for a map.** Compute $k_{-1}/k_2$ and $q = k_1/(k_{-1} + k_2)$. Put the nine sets as points on a map with these axes, both logarithmic, and give each point one of three signs: both good, only the steady state good, neither good.
4. **A border.** Draw a line between "good" and "neither". At which $q$ does it lie on the right side of the map? What does it do on the left?
5. **A better warning.** The text says that the error of the constant is about $q\,k_{-1}/(k_{-1} + k_2)$ when it is small. Test this on your nine errors. Where does it fail?

:::

## Compare

Do your own work first. These are our numbers.

| Set | Steady | Error | Short | Error | $k_{-1}/k_2$ | $q$ |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.00488 | +0.5 % | 0.0050 | +3 % | 40 | 0.0049 |
| 2 | 0.980 | +0.04 % | 50 | × 51 | 0.02 | 0.020 |
| 3 | 0.250 | +1.3 % | 0.50 | × 2.0 | 1 | 0.025 |
| 4 | 0.323 | +10 % | 0.333 | +14 % | 30 | 0.11 |
| 5 | 3.95 | +0.1 % | 320 | × 81 | 0.013 | 0.099 |
| 6 | 4.00 | +31 % | 8.0 | × 2.6 | 1 | 0.50 |
| 7 | 0.588 | +29 % | 0.60 | +32 % | 50 | 0.29 |
| 8 | 5.45 | +25 % | 60 | × 14 | 0.10 | 0.91 |
| 9 | 0.0300 | +0.4 % | 0.075 | × 2.5 | 0.67 | 0.010 |

::: figure fig:nev-answer-map {fig=p4-06-answer-map width=1}
The nine sets on the map of fairness. A square: both formulas are good to 5 percent. A dot: only the steady state is. A cross: neither is. Computed.
:::

@fig:nev-answer-map is our map for the third part of your work.

- **How many?** The steady state is good to 5 percent in five of the nine sets: 1, 2, 3, 5 and 9. The short way is good in one, the first.
- **Could you have known?** Yes. On the right side of the map the border lies near $q = 0.05$. On the left it climbs, because there nearly every B goes on, and the constant is $k_1$ with or without a rest. Set 5 shows it: $q$ is 0.10, and the constant is right to a part in a thousand.
- **All errors have the same sign.** Both formulas are too high in all nine sets. The steady state forgets that some of the material sits in B.
- **The better warning** foretells 0.5, 0.04, 1.3, 10 and 0.1 percent for the first five sets, and this agrees. For set 7 it says 29, and that is right too. For set 6 it says 25 and for set 8 it says 8, and the true errors are 31 and 25. It was made for a small $q$, and there $q$ is 0.5 and 0.9.

Sets 4 and 7 are the ones to remember. Their way back is 30 and 50 times as fast as the way on, so many people would say "a fast first balance" and take the short way. It misses by 14 and 32 percent, and the steady state hardly does better. The trouble is not the balance. B is no longer rare: at balance it is a tenth of A in set 4 and three tenths in set 7.

**What the data rule out.** The rule "a fast way back is enough for the short way". Sets 4 and 7 have one, and they fail.

**What they cannot tell.** If a real reaction belongs to this family. The table was made with three steps, so it must agree with three steps. A mechanism with a fourth one could give the same constants.
