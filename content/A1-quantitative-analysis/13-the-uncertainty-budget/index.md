---
title: The Uncertainty Budget
---

::: figure fig:ubg-opening {fig=a1-13-opening-salesman width=1}
A balance with one more digit, its price, and the four doubts of the laboratory. The length of each bar is one standard uncertainty in percent. The numbers are invented.
:::

A small laboratory measures the vitamin C in tablets. Its result is good to about 0.8 percent, and its customers would like to have it better. There are 1,000 dollars in the box for this year.

A salesman comes in with a balance. It has a glass door and a green display, and it shows one more digit than the old one. "One more digit," he says, "is ten times better." It costs 1,000 dollars. The old balance is twelve years old, and somebody has scratched it. Who would not say yes?

The laboratory says yes in one version of this story. The balance comes, everybody admires it, and the tablets are measured again. The result now has a doubt of 0.78 percent. Before it was 0.79.

The money is gone, and the bar of the result did not get shorter by the width of a pencil line. Nobody lied. The balance *is* ten times better. What went wrong?

The salesman answered the question "which tool can be made better?" The laboratory should have asked something else: "which step makes the doubt?" For twelve chapters you have made one step after the other better. Now all the steps go on one page, and there they look different. @fig:ubg-look-here shows the only thing that you must not lose sight of: count the *areas* and not the lengths.

::: figure fig:ubg-look-here {fig=a1-13-look-here-first width=1}
Look here first. The four doubts of the opening, once as lengths and once as squares. The third one is short as a bar. As a square it is almost nothing.
:::

The verb of this chapter is *tell* (@fig:ubg-field). But before you can tell how sure you are, you have to walk back over all the others.

::: figure fig:ubg-field {fig=a1-13-field-tell width=1}
The seven verbs of an analysis. This chapter and the next one are about the last of them.
:::

## Goals

After this chapter you can:

- walk along the strip of seven verbs and write down one source of doubt after the other, also the ones that no instrument shows;
- give each source a number, from repeats, from a certificate or from a limit, and give it only once;
- combine the numbers, state the result with $U$ and $k$, and name the largest source;
- decide which step is worth your money, and say what a better step will bring before you pay for it;
- say when a source is in two results and goes out of their ratio;
- take the readings of a whole analysis and make a result of them that somebody else can use.

## Are you ready?

You need the budget from Volume F3, in three sentences. Each input gets a standard uncertainty $u_i$. When the result is a product or a quotient, the squares of the *relative* uncertainties add, and the part of each in the total is its share (@eq:bud-shares). For a reader you multiply the total by a factor $k$, mostly 2, and call it the expanded uncertainty $U$ (@def:rep-coverage).

You also need two chains of this volume: the standard with its certificate (@sec:std-budget), and iodine as the middleman between two solutions (@sec:rdx-triiodide).

1. Two independent sources have 3 and 4 percent. How large is the total? Which share has the larger one?
2. A certificate says: 99.9954 percent, $U = 0.0044$ percent, $k = 2.00$. How large is $u$?
3. The maker of a flask of 100 mL allows an error of 0.08 mL. How large is the standard uncertainty in percent, if every value inside is as likely as the next?
4. Vitamin C needs one molecule of iodine, and one iodine needs two thiosulfates. How many millimoles of thiosulfate stand for 1 mmol of vitamin C?

The answers are: 5 percent, and 64 percent of the area; 0.0022 percent; $0.08/\sqrt{3} = 0.046$ mL, or 0.046 percent; 2 mmol.

## Predict

Four sources give 0.30, 0.60, 0.10 and 0.40 percent. You find a way to halve the largest one, so that it has 0.30. What happens to the total?

- It falls by half.
- It falls by about a quarter.
- You cannot see any difference.

Write down your choice, and add the reason. @sec:ubg-salesman has the answer. Then write a second number beside it: by how much does the total fall if you make the smallest one ten times better?
