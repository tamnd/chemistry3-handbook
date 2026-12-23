---
title: Solutions
---

## Check yourself

::: answer chk:chance-from-a-rule
1. 0, 1, 6. First $5 \times 3 + 1 = 16$, and the rest by 8 is 0. Then $0 + 1 = 1$, then $5 + 1 = 6$.
2. At most $m$. As soon as one number comes for the second time, the whole row comes again.
3. The two did not run the same program, or not with the same seed. With both equal, all numbers are equal. The version of the library belongs to the program.
4. Only the start is taken from outside, and it is one number. After it every number follows from the rule. If he has not written the seed down, nobody can repeat the run, and he himself cannot do it either.
:::

::: answer chk:thirty-copies
1. Exactly 20 has the chance 2.8 percent. For 20 or more add the bars from 20 on: $2.8 + 1.3 + 0.5 + 0.2 + 0.1 = 4.9$ percent.
2. Twenty minutes are two half-lives, so one quarter is left, and the copy goes with the chance 0.75. The quick formula gives 1.39, which can be no chance.
3. The counts are too even. The spread should be about 2.7. Ask where the dice are, and whether each copy draws its own number. Perhaps the program rounds the smooth law.
4. No. With 300 copies the share scatters by 2.9 percent. For 1 percent you need $(0.5/0.01)^2 = 2500$ copies.
:::

::: answer chk:the-next-one-goes
1. At 5, because $14.4/5 = 2.9$ minutes.
2. In the two cells there are 60 copies together, and any of them may be the first. The mean wait is $14.4/60 = 0.24$ minutes.
3. Yes. The chance that none of 30 copies goes in 3 minutes is $\mathrm{e}^{-3 \times 30 \times 0.0693} = 0.002$. It happens in one cell of 500.
4. The curve is the mean of many cells. When it stands at 0.94, many cells are empty, and others still have two or three copies. The last copy of a cell may be one of those that last long.
:::

::: answer chk:scatter-of-an-answer
1. 1600. The scatter must become a quarter, so you need 16 times the trials.
2. No. The difference is 0.05, and the scatter of the difference is $\sqrt{0.03^2 + 0.04^2} = 0.05$. Two honest programs often differ by this much.
3. The scatter, the number of points and the seed. With 1600 points only 3.17 ± 0.04 is known, and the five zeros say nothing.
4. A tenth of the scatter costs a hundred times the trials. That is 1000 minutes, or nearly 17 hours.
:::

::: answer chk:up-and-down-two-levels
1. A and C. Both go down. B and D go up, and they need the dice.
2. A move up is kept with the chance $\mathrm{e}^{-2} = 0.135$. The share is $1/(1 + \mathrm{e}^{2}) = 0.119$.
3. One half. Moves that were kept take turns: up, down, up, down.
4. No. The rule gives the right shares after many moves, but a move is not a time. How fast a molecule climbs depends on the barrier and on its neighbours, and nothing of that is in the rule.
:::

## First steps

::: answer exr:rnd-eight-numbers
(a) 1, 12, 3, 6, 5, 0, 7, 10. (b) 0.0625, 0.75, 0.1875, 0.375, 0.3125, 0, 0.4375, 0.625. (c) It is the same row, from the second number on.
:::

::: solution exr:rnd-eight-numbers
(a) $5 \times 2 + 7 = 17$ leaves 1. $5 + 7 = 12$. $60 + 7 = 67$ leaves 3. $15 + 7 = 22$ leaves 6. $37$ leaves 5. $32$ leaves 0. $0 + 7 = 7$. $35 + 7 = 42$ leaves 10.

(b) Divide each by 16.

(c) The rule knows only the last number. Your row passes through 12, and from there on both go the same way: 3, 6, 5, 0 and so on. On one wheel there is only one row. The seed chooses where you step on.
:::

::: answer exr:rnd-read-the-bars
(a) 14.4 percent. (b) About 41.5 percent. (c) 10 percent. More than 18 copies are left.
:::

::: solution exr:rnd-read-the-bars
(b) $13.5 + 14.4 + 13.5$ is 41.4 from the rounded bars, and 41.5 with more digits.

(c) After one half-life a copy is left or gone with the same chance. So "fewer than 12 left" and "fewer than 12 gone" are equally likely, and fewer than 12 gone means more than 18 left. The bars from 19 to 24 are drawn, and they add up to $5.1 + 2.8 + 1.3 + 0.5 + 0.2 + 0.1 = 10.0$ percent.
:::

::: answer exr:rnd-twelve-left
(a) 1.2 minutes. (b) 4.8 minutes. (c) 1.1 minutes.
:::

::: solution exr:rnd-twelve-left
(a) $14.4/12 = 1.20$ min.

(b) $14.4/3 = 4.81$ min. A quarter of the copies, four times the wait.

(c) $-\ln(1 - 0.60) = 0.916$, and $0.916 \times \qty{1.20}{min} = \qty{1.10}{min}$. This wait is a little shorter than the mean one.
:::

::: answer exr:rnd-read-a-run
(a) 13, 8, 7, 1, 0, 1. (b) Dots 30, 17, 9. (c) With 12 the same, with 13 another story. (d) The curve is the mean of many cells, and one cell may differ from it by a few copies.
:::

::: solution exr:rnd-read-a-run
(a) $30 - 17 = 13$, $17 - 9 = 8$, $9 - 2 = 7$, $2 - 1 = 1$, then 0 and 1. Together they are 30.

(b) The stairs go 30, 17, 9 and the curve 30, 15, 7.5. Both cells of the picture and the curve begin at 30.

(c) The seed 12 gives this output again, line by line. The seed 13 is one of the five stairs in @fig:rnd-stairs, and it has 13 copies after 10 minutes.

(d) After one half-life the spread is 2.7 copies. A difference of 2 is less than that. The curve would be in trouble if the *mean of a thousand cells* were 17.
:::

## One more idea

::: answer exr:rnd-five-minutes
(a) 0.293 and 0.347. (b) $0.707^2 = 0.500$. (c) 0.427.
:::

::: solution exr:rnd-five-minutes
(a) $k\,\Delta t = 0.0693 \times 5 = 0.347$. The right chance is $1 - \mathrm{e}^{-0.347} = 0.293$. Or without the $k$: five minutes are half a half-life, so the share $1/\sqrt2 = 0.707$ is left.

(b) After two steps the share $0.707 \times 0.707 = 0.500$ is left. In letters, $\mathrm{e}^{-k\Delta t} \times \mathrm{e}^{-k\Delta t} = \mathrm{e}^{-2k\Delta t}$. This is why the right chance does not care how you cut the time.

(c) $(1 - 0.347)^2 = 0.427$. The program would lose too much.
:::

::: answer exr:rnd-three-digits
(a) 2.7 million. (b) 31 days, without sleep. (c) Six.
:::

::: solution exr:rnd-three-digits
(a) $n = (1.64/0.001)^2 = 2.7 \times 10^6$.

(b) $2.7 \times 10^6\ \mathrm{s}$ divided by 86,400 s for a day is 31 days.

(c) A day has $50 \times 10^6 \times 86{,}400 = 4.3 \times 10^{12}$ points. The scatter is $1.64/\sqrt{4.3 \times 10^{12}} = 8 \times 10^{-7}$. So six decimals are fairly sure. A person with a pencil and a good formula has them in an hour. The speed of 50 million is a guess for one computer, and with ten times the speed you win only half a decimal.
:::

::: answer exr:rnd-one-third
(a) One third; 20 on average, with a spread of 2.6. (b) 1.7 throws. (c) No, but it is rare.
:::

::: solution exr:rnd-one-third
(a) Two sides of six are 1/3. So $30 \times 2/3 = 20$ stay, and the spread is $\sqrt{30 \times 1/3 \times 2/3} = 2.6$.

(b) After $s$ throws the share $(2/3)^s$ is left. It is one half when $s = \ln 2/\ln 1.5 = 1.71$. There is no throw number 1.71. The number says that after two throws a little less than half are left.

(c) 25 is 5 more than expected, or 1.9 spreads. This many or more are left in about 3.5 percent of all first throws. In a class with 30 tables it will happen at one of them. Throw again before you blame the dice.
:::

::: answer exr:rnd-boxes
(a) 11 empty, 11 with one molecule, and 4 in the fullest box. (b) 10.8. (c) It is a crystal, and no picture of chance.
:::

:::: solution exr:rnd-boxes
(a) The other eight boxes have two, three or four molecules: $11 \times 1 + 6 \times 2 + 1 \times 3 + 1 \times 4 = 30$.

(b) $(29/30)^{30} = 0.3617$, and 30 times this is 10.85. The 11 empty boxes are as near to it as a count can be.

(c) A gas has gaps and crowds. All 30 boxes with one molecule each are possible, but it happens in less than one of $10^{11}$ throws. @fig:rnd-answer-boxes shows what does happen.

::: figure fig:rnd-answer-boxes {fig=f5-10-answer-boxes width=1}
The chance of each number of empty boxes, for 30 molecules in 30 boxes. In 86 of 100 throws between 9 and 13 boxes are empty.
:::
::::

::: answer exr:rnd-fewer-than-ten
(a) About two. (b) 11.5 percent. (c) One is normal. Ten are not.
:::

::: solution exr:rnd-fewer-than-ten
(a) $100 \times 0.0214 = 2.1$.

(b) Each cell is not such a cell with the chance 0.9786. For all hundred this is $0.9786^{100} = 0.115$.

(c) Among a hundred healthy cells you expect two that look like this. Whoever points at the lowest cell after looking at all of them will always find something. Ten such cells would come by chance in fewer than one of 10,000 pictures. Then it is time to ask what these cells have in common.
:::

::: answer exr:rnd-heads-in-a-story
(a) One half. (b) In about six of the ten. (c) Look at the longest pieces, and count how often the side changes.
:::

::: solution exr:rnd-heads-in-a-story
(a) The coin has no memory. If anything, five heads are a small reason to ask whether the coin is fair, and that would speak for heads.

(b) $10 \times 0.626 = 6.3$.

(c) In a row of 30 fair throws a piece of four or more comes in 90 percent of all rows. The made-up row has no piece longer than two. A second test: a fair coin changes its side in about half of the 29 places between two throws. The made-up row does it 21 times, the wheel at all 29 places, and the good dice 12 times.
:::

::: answer exr:rnd-two-temperatures
(a) 0.269. (b) 0.378 at 600 K, and 0.119 at 150 K. (c) See the solution.
:::

::: solution exr:rnd-two-temperatures
(a) The gap is one $k_\mathrm{B}T$, so $q = 1/(1 + \mathrm{e}) = 0.269$.

(b) At 600 K the gap is worth $0.5\,k_\mathrm{B}T$, and $q = 1/(1 + \mathrm{e}^{0.5}) = 0.378$. At 150 K it is worth 2, and $q = 1/(1 + \mathrm{e}^{2}) = 0.119$.

(c) The gap is positive, so $\Delta E/k_\mathrm{B}T$ is positive at each temperature, and $\mathrm{e}^{\Delta E/k_\mathrm{B}T}$ is larger than 1. So $q$ is smaller than $1/(1 + 1)$. In words: at best, every push up succeeds, and then up and down are the same.
:::

## All together

::: hint exr:rnd-time-of-the-last
(a) Cut the time into waits. How many copies are left during each of them? (d) The logarithm of a product is the sum of the logarithms, and $\ln 10 = 2.303$.
:::

::: answer exr:rnd-time-of-the-last
(a) See the solution. (b) $2.083/k$, or 3.0 half-lives. (c) $\ln(2n) - \ln n = \ln 2$. (d) After about 80 half-lives.
:::

::: solution exr:rnd-time-of-the-last
(a) While $j$ copies are left, the mean wait is $1/(jk)$. The last copy goes after all these waits, one after the other, with $j = n$, $n - 1$, down to 1. The mean of a sum is the sum of the means.

(b) $1/4 + 1/3 + 1/2 + 1 = 25/12 = 2.083$. In minutes the four waits are 3.6, 4.8, 7.2 and 14.4. The last piece is nearly half of the line.

(c) With $\ln n + 0.577$ for $n$ copies and $\ln(2n) + 0.577$ for twice as many, the difference is $\ln 2$. In words: it takes one half-life until the larger cell has become as small as the smaller one.

(d) $\ln(6.0 \times 10^{23}) + 0.577 = 55.3$, and $55.3/\ln 2 = 80$ half-lives. A substance with a half-life of 10 minutes would be gone to the last molecule in about 13 hours.
:::

::: hint exr:rnd-a-rule-that-sticks
(a) Put 15 into the rule and divide by 16. (b) What is left of $16x$ when you divide by 16? (c) Begin at 0 and write the row down until a number comes back.
:::

::: answer exr:rnd-a-rule-that-sticks
(a) $4 \times 15 + 3 = 63 = 3 \times 16 + 15$. (b) Two steps give $16x + 15$, and the rest is 15 for each $x$. (c) 1, 5, 9 and 13. All are one more than a multiple of 4.
:::

::: solution exr:rnd-a-rule-that-sticks
(b) $4(4x + 3) + 3 = 16x + 12 + 3 = 16x + 15$. The part $16x$ is whole rounds of the wheel and vanishes. What the start was is forgotten. A factor that has a common divisor with the size of the wheel always throws away something about the start.

(c) With the factor 1 the wheel goes 0, 3, 6, 9, 12, 15, 2 and so on through all places. It is complete, and nobody would call it chance. So a full round is needed, and it is not enough. The four factors are 1, 5, 9 and 13. For a wheel with 16 places and an odd number to add, the factor must be one more than a multiple of 4.
:::

::: hint exr:rnd-forty-marked
(b) The spread is $\sqrt{N \times 0.5 \times 0.5}$. (c) Ask how many of the molecules counted at hour 3 were already counted at hour 2. (d) Divide the spread by the count.
:::

::: answer exr:rnd-forty-marked
(a) Between 3 and 4 hours. (b) 20, with a spread of 3.2. The count of 22 agrees. (c) The later counts come from the same molecules. (d) With 10,000.
:::

::: solution exr:rnd-forty-marked
(a) After 3 hours 22 are left and after 4 hours 19, and half would be 20. From this row you would guess about 3.7 hours, and the true value is 3.00. With 40 molecules you can be off by this much.

(b) $\sqrt{40 \times 0.5 \times 0.5} = 3.2$. The count is 2 too high, and this is less than one spread. In about one of three such experiments 22 or more are left.

(c) Once two molecules too many are there at hour 2, they do not vanish at hour 3. A cell that is late stays late for a while. The counts at hours 3, 4, 5 and 6 mostly repeat the same piece of luck. If you want five separate reasons, you need five separate groups of molecules.

(d) After one half-life the spread is $0.5\sqrt N$ and the count is $0.5\,N$. The one divided by the other is $1/\sqrt N$, and it is 0.01 for $N = 10{,}000$.
:::

::: hint exr:rnd-three-levels
(a) A refused move leaves the molecule where it is, and that place is counted once more. A down needs no second number. (c) Give level 0 the weight 1, level 1 the weight 0.368, and find the weight of level 2.
:::

::: answer exr:rnd-three-levels
(a) 1, 1, 0, 1, 2, 1, 1, 0. (b) 0.25, 0.625, 0.125. (c) 0.665, 0.245, 0.090.
:::

::: solution exr:rnd-three-levels
(a) Up with 0.21 is kept: 1. Up with 0.77 is refused: 1 again. Down: 0. Up with 0.05: 1. Up with 0.30: 2. Down: 1. Up with 0.52 is refused: 1. Down: 0.

(b) Level 0 has two counts of eight, level 1 has five, and level 2 has one.

(c) The three levels stand to one another as $1 : \mathrm{e}^{-1} : \mathrm{e}^{-2}$, or $1 : 0.368 : 0.135$. The sum is 1.503, and this gives 0.665, 0.245 and 0.090. Eight moves are few, and neighbours in a walk are alike. The coin also said "up" five times of eight. On level 0 a "down" is refused and counts for level 0 once more. In these eight moves that did not happen even once, and in a long walk it happens often.
:::

::: hint exr:rnd-refused-move
(b) Write the start in front of the row. Then compare each number with the one before it, and strike it out if the two are the same. (c) Which places can follow each other when no refused move is left?
:::

::: answer exr:rnd-refused-move
(a) 3 of 20, or 0.15. (b) 3 of 6, or 0.5. (c) No. A refused move is the time that the molecule spends where it is.
:::

::: solution exr:rnd-refused-move
(a) There are three 1 in the row. The long run gives 0.269. Twenty moves scatter widely.

(b) The molecule begins at 0, so the first move, which ends at 0, was refused. The moves that changed something end at 1, 0, 1, 0, 1, 0. Up and down take turns, so the share is one half.

(c) With a larger gap the moves that are kept still take turns, and the answer is still one half. A larger gap means longer rows of zeros between two visits to the upper level. Those zeros are the refused moves. Strike them out, and you strike out the gap.
:::
