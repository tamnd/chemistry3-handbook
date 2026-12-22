---
title: Twenty-five readings from 1662
---

**A lab on paper.** You need the two tables below, a calculator and graph paper, or a spreadsheet. A program typed the numbers of 1662 from pictures of the page. A second typing, also by a program, was compared with it. The four places where they differed were settled with another copy of the book. No person has compared the table with the book yet, and no person has done the lab.

## The question

In @sec:the-spring-of-the-air you took our word for Boyle's numbers. Now you get all of them. Do they carry the law? How well can they tell $1/V$ from something near it? And would the law have come out if the tube had held another gas?

First comes some work for a detective. The page of 1662 has faults. Some digits did not print, and some are wrong. The table holds enough to find them, because its columns depend on each other.

::: lab lab:gas-boyle (The table of 1662) {kind=data data=boyle-1662}

Do not repeat the experiment. It needs a tall glass tube full of mercury, and nobody should breathe the vapour of mercury. All the work here is with numbers.

**The table.** Column A is the room of the air, in spaces of a quarter of an inch. B is how much higher the mercury stands in the long leg, in inches. D is the whole pressure on the air, so it should be B + 29 2/16. E is the pressure that the rule asks for, so it should be 48 × 29 2/16 ÷ A. A question mark stands for a digit that is lost in one or both of the copies that were read [@boyle1662, p. 60].

| A | B | D | E | A | B | D | E |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 48 | 0 | 29 2/16 | 29 2/16 | 23 | 32 3/1? | 61 5/16 | 60 18/23 |
| 46 | 1 7/16 | 30 9/16 | 30 6/16 | 22 | 34 15/16 | 64 1/16 | 63 6/11 |
| 44 | 2 13/16 | 31 15/16 | 31 12/16 | 21 | 37 15/16 | 67 1/16 | 66 4/7 |
| 42 | 4 6/16 | 33 8/16 | 33 1/7 | 20 | 41 9/16 | 70 11/16 | 70 |
| 40 | 6 3/16 | 35 5/16 | 35 | 19 | 45 | 74 2/16 | 73 11/19 |
| 38 | 7 14/16 | 37 | 36 15/19 | 18 | 48 12/16 | 77 14/16 | 77 2/3 |
| 36 | 10 2/16 | 39 ?/16 | 38 7/8 | 17 | 53 11/16 | 82 12/16 | 82 4/17 |
| 34 | 12 8/16 | 41 10/16 | 41 2/17 | 16 | 58 2/16 | 87 14/16 | 87 3/8 |
| 32 | 15 1/16 | 44 3/16 | 43 11/16 | 15 | 63 15/16 | 93 1/16 | 93 1/5 |
| 30 | 17 15/16 | 47 1/16 | 46 3/5 | 14 | 71 5/16 | 100 7/16 | 99 6/7 |
| 28 | 21 3/16 | 50 5/16 | 50 | 13 | 78 11/16 | 107 13/16 | 107 7/13 |
| 26 | 25 3/16 | 54 5/16 | 53 10/13 | 12 | 88 7/16 | 117 9/16 | 116 4/8 |
| 24 | 29 11/16 | 58 13/16 | 58 2/8 |  | | |  |

**Two gases of today.** This is the volume $V_\mathrm{m}$ of one mole at 300 K. The values come from equations that were fitted to many measurements [@webbook2026, isotherms at 300 K].

| $p$, bar | Nitrogen, L/mol | $p$, bar | Carbon dioxide, L/mol |
| --- | --- | --- | --- |
| 1 | 24.9390 | 1 | 24.8219 |
| 2 | 12.4673 | 2 | 12.3497 |
| 50 | 0.497182 | 10 | 2.36874 |
| 100 | 0.250735 | 20 | 1.11643 |
| 200 | 0.131805 | 40 | 0.478550 |
| 400 | 0.0778612 | 60 | 0.241400 |

**Your work.**

1. **The hunt in the sums.** Check B + 29 2/16 = D in every row. Fill in the two question marks. Two more rows do not fit. Which ones, and what single change would repair each?
2. **The hunt in the rule.** Compute 48 × 29 2/16 ÷ A and compare it with E. Boyle rounded some values by up to a tenth of an inch. One row is off by more. Which one?
3. **The products.** Compute $D \times A$ for all rows, with D as it is printed and your digit in place of its question mark. Find the mean and the standard deviation.
4. **The power.** Suppose that the pressure goes as $V^{\,n}$. Then $\ln p$ against $\ln V$ is a straight line with the slope $n$. Fit it. In a spreadsheet, the function LINEST gives the slope and its standard error. Is $-1$ inside?
5. **A barometer for nothing.** Forget the 29 2/16 inches. Plot B, the mercury that was added, against $1/A$ and fit a line. Where does it meet the axis at $1/A = 0$, and what is this number?
6. **The signs.** Write a plus for each product above the mean and a minus for each one below, in the order of the rows. Does it look like the tosses of a coin?
7. **Two other gases.** Compute $pV_\mathrm{m}$ for the twelve values, and divide each by the value of the same gas at 1 bar. Up to which pressure in the table does each gas keep its product to 1 percent?
8. **A prediction.** Boyle went from 1 bar to 4 bar. Suppose that his tube had held carbon dioxide at 300 K. From its first two values, estimate how far $pV$ would have moved. Would his table have shown it?

:::

## Compare

Finish your own work first. A small program found the numbers below from the same tables.

- **The sums.** The question marks are 3/16 at 23 spaces and 4/16 at 36. The other two rows are 16 and 17. At 17 spaces the sum is off by one sixteenth of an inch, and the fault can be in B or in D. At 16 spaces it is off by ten sixteenths. On the page the 2 of this 2/16 stands to the right, with an empty place before it. Put a 1 there, and the fraction is 12/16 and the sum fits. @fig:gas-lost-digits has all five cases.
- **The rule.** The row with 42 spaces has 33 1/7, and the rule gives 33 2/7.

::: figure fig:gas-lost-digits {fig=p1-13-lost-digits width=1}
The five places on the page that do not fit [@boyle1662, p. 60]. The shaded number is the one in doubt, and the number at the right would repair the row. This is an argument from the other columns. We have no notes of Boyle that settle it.
:::

- **The products.** The mean is 1408 and the standard deviation is 4.9, or 0.35 percent. The mean itself is known better: 4.9 divided by the root of 25 is about 1.
- **The power.** The slope is $-0.9986 \pm 0.0017$, so $-1$ is inside. The power $-1.01$ would already be outside, by more than six standard errors.
- **The barometer.** The line meets the axis at $-28.9 \pm 0.1$ inches. At $1/A = 0$ the closed air has room without limit, and it presses with nothing. For that you would have to take away the whole pressure of the outside air. So the air in the tube has measured the air of the room. Boyle's own value was 29.1 inches, and the two agree to one percent.
- **The signs.** The first four rows are all minus. From 36 spaces to 19 there are twelve plus signs in a row, and after them come six minus signs. Toss a coin 25 times, and see how often you get such a thing.
- **Two gases.** Nitrogen keeps its product to 1 percent up to 100 bar, and at 200 bar it is 5.7 percent too high. Carbon dioxide is 0.5 percent low at 2 bar and 4.6 percent low at 10. At 60 bar 42 percent is missing. @fig:gas-window-of-1662 shows both.
- **The prediction.** From 1 to 2 bar carbon dioxide loses 0.5 percent. Three such steps lead to 4 bar and make 1.5 percent. The scatter of the table is 0.35 percent, so a paper scale could have caught it. With nitrogen the loss is 0.05 percent, and nobody would have seen it.

::: figure fig:gas-window-of-1662 {fig=p1-13-window-of-1662 width=1}
(a) What Boyle could see. Grey: his 25 products, divided by their mean [@boyle1662, p. 60]. Blue and orange: two gases at 300 K, divided by their values at 1 bar [@webbook2026, isotherms at 300 K]. The dotted line carries the first step of carbon dioxide on to 4 bar. (b) The same two gases up to 400 bar.
:::

So the simple law had some luck. Air is mostly nitrogen, and 4 bar is not much. @fig:gas-window-of-1662 shows how small the window of 1662 was. Inside it the law is as good as the readings. Outside it each gas goes its own way, and @sec:real-gases says why.

**Which uncertainty is honest?** The fit gives $\pm 0.0017$ for the power. This number takes each miss for an accident of its own, and the signs say that it is not. Neighbours miss on the same side, so something drifted slowly while the mercury rose. It may have been the warmth of the room: one degree moves the product by 0.3 percent, nearly as much as the whole scatter. Or the tube may have been a little wider in one place. The table cannot tell. When the signs come in long runs, take the error of the fit as the smallest that it can be. The same holds for the error of the mean, which we gave as 1.

There is one more lesson in the row with 16 spaces. Take B as it is printed and add the air of the room. The product is then 1396. With the printed D it is 1406. Both lie among the other products, so the *law* cannot say which number is right. The ink could, because somebody went back to the page.

## Change one thing

- Suppose that the paper scale began in the wrong place, and add a quarter of a space to each A. That is 1.6 mm of air. What happens to the products at the two ends, and to the power?
- Fit the power to the first twelve rows, and then to the last thirteen. Each half misses $-1$ by two or three of its standard errors, on opposite sides. What does this say about the honest error?
- Between 50 and 100 bar the product of nitrogen comes back to its value at 1 bar. At that pressure the simple law is right for nitrogen. Is it an ideal gas there? Say what the pull and the size of the molecules do.
