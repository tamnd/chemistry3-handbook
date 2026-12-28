---
title: Summary
---

An error is a computed number minus a reference, and to trust the next number you need a list of errors, a word for each of its numbers, and a border (@fig:err-summary).

::: figure fig:err-summary {fig=q2-12-summary-error-sentence width=1}
One sentence with five parts. Leave one out, and a question stays open.
:::

- *The judge.* A gap can come from the method, from the reference, from another quantity or from another molecule (@law:err-same-thing). The judge has an error bar as well.
- *Four numbers.* The mean error tells the direction, the mean absolute error the usual size, the root mean square warns of large ones, and the worst case finds the bad line (@def:err-me).
- *What goes away.* In a difference the errors of both sides cancel as far as they go together (@law:err-difference). Equal bonds on both sides are the best way to get there (@def:err-isodesmic).
- *Luck.* Errors with different causes can also cancel. If you cannot give the reason, do not count on it.
- *The list.* It speaks about molecules like its own. Sort by kind before you take a mean (@sec:err-lists-hide), and judge with another list than the one you chose with (@law:err-two-lists).
- *The next one.* Its interval is about twice the scatter of the old errors, however long the list is (@law:err-next).
- *The old paper.* Tables have wrong lines. Doubt them with a test that you wrote down before, and use it for the lines that please you as well (@law:err-same-test).

## The formulas and their limits

| Formula | Number | It holds when |
| --- | --- | --- |
| $d = \text{computed} - \text{reference}$ | @eq:err-d | both are the same quantity of the same molecule |
| ME, MAE, RMSE | @eq:err-four | always; for $n = 15$ the MAE is uncertain by a fifth |
| $\vert\mathrm{ME}\vert \le \mathrm{MAE} \le \mathrm{RMSE} \le \max\vert d_i\vert$ | @eq:err-order | always |
| $s^2 = s_1^2 + s_2^2 - 2rs_1s_2$ | @eq:err-difference | always, for standard deviations of errors |
| $\mathrm{ME} \pm t\,s\sqrt{1 + 1/n}$ | @eq:err-next | the new molecule comes from the same bag, and the errors form a bell |

## Symbols

| Symbol | Meaning and unit | Where |
| --- | --- | --- |
| $d$ | error, computed minus reference, kJ/mol | @eq:err-d |
| ME, MAE, RMSE | mean error, mean absolute error, root mean square error, kJ/mol | @def:err-me |
| $s$ | standard deviation of the errors around their mean, kJ/mol | @def:sca-standard-deviation |
| $r$ | correlation of two errors, no unit | @law:err-difference |
| $t$ | Student's factor for 95 of 100 cases, no unit | @law:err-next |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Name the four reasons for a gap between a computed and a tabulated number. (@sec:err-four-ways)
2. What do you tell somebody with one new molecule, and why not the mean absolute error? (@sec:err-tell-a-friend)
3. Why can two numbers that are wrong by 6.7 kJ/mol give a difference that is right? (@sec:err-two-wrong)
4. What makes the mean over many kinds of molecules a poor number? (@sec:err-lists-hide)
5. The list becomes a hundred times longer. What becomes smaller, and what does not? (@sec:err-next-one)
6. When may you doubt the measurement? (@sec:err-same-test)
