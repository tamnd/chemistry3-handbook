---
title: Watch the digits die
---

**A lab on paper.** You need this page, a pencil, half an hour, and any calculator with a button for $\mathrm{e}^x$. A telephone or a spreadsheet will do as well. No person has tested the lab yet. The numbers under "Compare" come from a program that copies calculators with 10 and with 12 digits, and from a computer.

How many digits does your calculator hold? The display shows some, and most calculators keep a few more that they do not show. You will find the number without the manual. You need a formula that kills one digit at each step, and you count how long it lives.

## Guess first {#sec:apx-lab-guess}

The formula is $(\mathrm{e}^x - 1)/x$. By @eq:apx-exp-series it is nearly $1 + x/2$ for a small $x$. So with smaller and smaller $x$ it must go to 1. You will take $x = \tfrac13$, then a tenth of it, then a tenth of that, and so on. What will your calculator show after 5 steps, after 10 and after 17? Write down three guesses.

::: lab lab:apx-digits (How many digits does it hold?) {kind=activity materials=none}

1. **Draw the sheet.** Copy the table of @fig:apx-digit-sheet, with 18 rows for $n = 0$ to 17.
2. **First column.** In row $n$ take $x = 1 \div 3 \div 10^n$ and store it in the memory. Compute $(\mathrm{e}^x - 1) \div x$. Do not type a rounded $x$. Write down all digits that you see.
3. **Second column.** With the same $x$ compute $1 + x/2 + x^2/6$.
4. **Mark.** In each row compare the two numbers from the left, and draw a line after the last digit that agrees.
5. **Look for the best row.** In which row do the most digits agree?
6. **Look for the end.** In which row does the first column show 0 for the first time? Call it $N$. Your calculator works with about $N + 1$ digits.
7. **Once more with round steps.** Take $x = 0.1$, 0.01, 0.001 and so on. Compare the first column with the one before.

If two of you have different calculators, do the same rows and compare the ends.

:::

::: figure fig:apx-digit-sheet {fig=f1-12-digit-sheet width=0.95}
The sheet with its first two rows. The numbers in them are from a calculator with ten digits. The line stands after the last digit that agrees.
:::

## Compare {#sec:apx-lab-compare}

Did the first column do what you guessed? @fig:apx-nines shows three machines.

::: figure fig:apx-nines {fig=f1-12-dying-nines width=1}
The first column for a calculator with 10 digits, one with 12 digits, and a computer. In rows 3 to 17 the second column is 1.000, with more zeros in each row. Red-brown: digits that are wrong.
:::

**The nines.** A calculator with ten digits shows 0.9999 in row 5, then 0.999, 0.99, 0.9, and then 0. One nine dies in each row. The reason is in $\mathrm{e}^x$. In row 7 the exact value begins 1.0000000333333, and ten digits keep only 1.000000033. The subtraction leaves 0.000000033, two digits. Divide by 0.0000000333333, and you get 0.99.

**The end.** In row 9 the threes start behind the last digit. The calculator has $\mathrm{e}^x = 1$, and the answer is 0. So the row of the first 0 tells how many digits there are. A calculator with 12 digits reaches row 11. A usual computer reaches row 16. It counts in twos and not in tens, so its last rows do not show nines but numbers like 1.33.

**The best row.** For small $n$ the two columns differ because the second one leaves out $x^3/24$. For large $n$ they differ because the digits die in the first one. In between lies a best row, as in the valley of @fig:apx-valley.

**No zero at all?** Some calculators on telephones do not round before the end. They keep as many digits as the answer needs. Then your first column goes to 1 like the second one. Try a spreadsheet as well.

**The round steps.** Take $x = 0.1$, 0.01 and so on. From the fifth row on a calculator with ten digits gives 1.0000, 1.000, 1.00, and this still looks right. Then it drops to 0 in one step. Nothing warned you. The number $10^{-7}$ fits into the last digits without a rest, so by luck nothing is rounded. A test with round numbers can hide a fault. Take crooked ones.

## Change one thing

- Use $\ln(1 + x)/x$ in place of the first column. Where does it end? What is the second column now?
- Compute $\sqrt{1 + x} - 1$ and divide by $x$. Then use the trick of @der:apx-conjugate: it becomes $1/(\sqrt{1 + x} + 1)$. Which of the two survives?
- Find the row where your calculator is best for a slope from two points. How many good digits do you have there, and how many does the calculator hold?
