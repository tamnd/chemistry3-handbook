---
title: A to B to C again
---

Chapter 7 had to undo the loss of B with a factor that grows (@sec:req-undo). The trick is good, and it has a limit. It needs an A that does not depend on B. Give B a way back to A, and the trick fails, because then each of the two rules contains the other substance.

You know this trouble from the pendulums. There it went away when we stopped following the first and the second pendulum and followed two *motions* instead. So let us try the same with a flask. Which mixtures of A, B and C keep their form while they react?

## The rules in a table {#sec:eig-rate-table}

Take the chain A → B → C with $k_1 = 0.20$ and $k_2 = 0.050$ per minute. Give each substance a column, and write into it what one unit of this substance does to all three in a minute. A takes 0.20 from itself and gives it to B. B takes 0.050 from itself and gives it to C. And C does nothing. @fig:eig-chain-as-matrix builds the table from the boxes of @fig:req-chain-boxes.

::: figure fig:eig-chain-as-matrix {fig=f1-09-chain-as-matrix width=1}
From boxes to a table. Each arrow of the chain gives two numbers in one column: a minus for the substance that goes and a plus for the one that comes.
:::

With letters it is
$$ \frac{\mathrm{d}}{\mathrm{d}t}\begin{pmatrix} [\mathrm{A}] \\ [\mathrm{B}] \\ [\mathrm{C}] \end{pmatrix} = \begin{pmatrix} -k_1 & 0 & 0 \\ k_1 & -k_2 & 0 \\ 0 & k_2 & 0 \end{pmatrix}\begin{pmatrix} [\mathrm{A}] \\ [\mathrm{B}] \\ [\mathrm{C}] \end{pmatrix}. $$ {#eq:eig-rate-matrix}
Read the middle row aloud, and you hear the rule for B. In the table of the glucose each column had the sum 1. Here each column has the sum 0. Both say that no molecule is lost, but the tables answer different questions. The old one gave the mixture after a quarter of an hour. This one gives the *slopes*, now.

What does an arrow that stays do here? Suppose that the matrix turns a mixture into −0.050 times the same mixture. Then the slope of each of its parts is −0.050 times this part. That is the rule of first order (@der:req-first), three times with the same constant. So the whole mixture shrinks like $\mathrm{e}^{-0.050t}$ and keeps its form. If the number is 0, it stands still. One eigenvector is one exponential, and no new integral is needed.

## Three directions {#sec:eig-chain}

::: derivation der:eig-chain (The chain without an integral)
We look for three arrows that stay. The matrix has many zeros, so we can ask the chemistry.

*Step 1. Only C.* The third column is zero. So (0, 0, 1) stays with the eigenvalue 0. A flask full of C is at rest.

*Step 2. No A.* What B loses, C gains. Try a surplus of B that is missing in C, (0, 1, −1). The matrix gives $(0, -k_2, k_2)$, and this is $-k_2$ times the arrow.

*Step 3. With A.* The first row says that A always changes by $-k_1$ times itself. So an arrow with some A in it can only have the eigenvalue $-k_1$. Call it $(1, b, c)$. The second row says
<!-- chb:allow U003 b and c are pure numbers here, the parts of an arrow -->
$$ k_1 - k_2\,b = -k_1\,b, \qquad\text{so}\qquad b = -\frac{k_1}{k_1 - k_2}, $$
<!-- chb:allow U003 b and c are pure numbers here, the parts of an arrow -->
if the two constants are different. For $c$ use the sum. No molecule is lost, so the sum of the three numbers cannot change. But the arrow shrinks, and its sum shrinks with it. Both are possible only if the sum is zero. So $c = -1 - b = k_2/(k_1 - k_2)$.

*Step 4. The start.* Build a flask of pure A from the three arrows:
$$ \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 1 \\ b \\ c \end{pmatrix} - b\begin{pmatrix} 0 \\ 1 \\ -1 \end{pmatrix} + \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}. $$ {#eq:eig-chain-start}
<!-- chb:allow U003 b and c are pure numbers here, the parts of an arrow -->
Check the last line: $c + b + 1 = 0$, as we found.

*Step 5. Let the time run.* The first arrow gets the factor $\mathrm{e}^{-k_1t}$, the second one $\mathrm{e}^{-k_2t}$, and the third one stays. The middle line is then
$$ [\mathrm{B}] = [\mathrm{A}]_0\,\frac{k_1}{k_1 - k_2}\left(\mathrm{e}^{-k_2t} - \mathrm{e}^{-k_1t}\right). $$ {#eq:eig-chain-b}
:::

Compare this with @eq:req-chain. There the bracket and the fraction are both turned round, so it is the same formula. The time of the top is the same too. And we get C with no more work, from the last line:
$$ [\mathrm{C}] = [\mathrm{A}]_0\left(1 - \frac{k_1}{k_1 - k_2}\,\mathrm{e}^{-k_2t} + \frac{k_2}{k_1 - k_2}\,\mathrm{e}^{-k_1t}\right). $$ {#eq:eig-chain-c}

::: lean der:eig-chain
**A computer checked this.** Lean checked that this matrix has no eigenvalue except 0, $-k_1$ and $-k_2$. It also checked that the amounts of A, B and C can follow no other curves than the three parts give, which are @eq:eig-chain-b and @eq:eig-chain-c for B and C. These things went in as they are: only A is there at the start, both steps are of first order, neither of them runs back, and the two constants are different.
:::

The eigenvalues are the rate constants with a minus sign, and a zero for the end. You can see them in the table before you calculate: they are the three numbers on the diagonal. This is so because nothing in this chain comes back, and all numbers above the diagonal are zero.

::: example ex:eig-rates (A hundred of A)
<!-- chb:allow U003 b and c are pure numbers here, the parts of an arrow -->
*The numbers.* The eigenvalues are 0, −0.050 and −0.20 per minute. In step 3 $b = -0.20/0.15 = -4/3$ and $c = 0.050/0.15 = 1/3$. The three arrows are (0, 0, 1), (0, 1, −1) and (3, −4, 1), if you multiply the last one by 3.

*The start.* With 100 units of A
$$ \begin{pmatrix} 100 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 100 \\ -\qty{133.3}{} \\ \qty{33.3}{} \end{pmatrix} + \begin{pmatrix} 0 \\ \qty{133.3}{} \\ -\qty{133.3}{} \end{pmatrix} + \begin{pmatrix} 0 \\ 0 \\ 100 \end{pmatrix}. $$

*After 10 minutes.* The factors are $\mathrm{e}^{-2.0} = 0.135$, $\mathrm{e}^{-0.50} = 0.607$ and 1. So A is 13.5. B is 80.87 − 18.04 = 62.83. C is 100 − 80.9 + 4.5 = 23.6. The sum is 99.9, and the missing 0.1 is rounding.

*The top.* By @eq:req-tmax B is highest after $\ln 4/0.15 = 9.2$ minutes, with 63.0 units.
:::

@fig:eig-three-directions has this calculation as a picture. Look at the row of 10 minutes. The fast part is nearly gone, the slow part has lost two fifths, and the part at rest is what it was.

::: figure fig:eig-three-directions {fig=f1-09-three-directions width=1}
A flask of pure A as a sum of three parts, at the start and after 10 minutes. The bars down are negative amounts. No part is a flask that you could fill, and the sum always is.
:::

What does all this look like in a flask? In @fig:eig-chain-three-views A is colourless, B is yellow, and C is colourless again.

::: figure fig:eig-chain-three-views {fig=f1-09-chain-three-views width=1}
The same chain in three views. The colour comes and goes with B. The dots are the expected numbers for 100 molecules, rounded. The table on the right is all that you need for the other two.
:::

## The fast part dies first {#sec:eig-fast-dies}

Chapter 7 made a surprising remark about the technetium: after some days it falls with the half-life of the molybdenum (@sec:req-follows). Now you can see why, and that it must be so for every chain. @fig:eig-modes-in-time draws C as the sum of its three parts. After 15 minutes the fast part has 5 percent of its size left. From then on there is one exponential, the slow one, on top of what stays.

::: figure fig:eig-modes-in-time {fig=f1-09-modes-in-time width=1}
C and its three parts. One part stays at 100, the slow part comes up from −133, and the fast part is over after a quarter of an hour. At the start the three cancel, so C begins at zero, and it begins flat.
:::

So whatever you put into the flask, the end looks the same. @fig:eig-fast-dies-first shows this with four starts. Each path first turns towards the direction that dies last, and then it goes home along this line.

::: figure fig:eig-fast-dies-first {fig=f1-09-fast-dies-first width=0.85}
The amounts of A and B for four starts, with a point for every 5 minutes. All paths end along the line of the slow direction, where there is only B. The way there goes along the fast one.
:::

The number that rules the end is the eigenvalue nearest to zero, without zero itself. In a big network, with ten substances and twenty arrows, you can read only a few things from the drawing. But this one number tells you how long to wait. After $5/0.050 = 100$ minutes the exponent of the slow part is −5, and 0.7 percent of this part is left.

::: pitfall pit:eig-which-constant (Two constants, but whose?)
You measure the colour of B, fit two exponentials, and find 0.20 and 0.050 per minute. "So the first step has 0.20." Do you know that? Let the two constants change places in @eq:eig-chain-b. The bracket turns its sign and so does the fraction, and the curve has the same form. Only its height is different: $1/3$ stands in front and no longer $4/3$. If you do not know how strongly B is coloured, you cannot say which constant belongs to which step. The curve gives you the eigenvalues. Which arrow they come from is another question, and it needs another experiment.
:::

## Two tables for one flask {#sec:eig-two-tables}

At the beginning of this chapter a table told what a quarter of an hour does to glucose. Can we have such a table for the chain? Yes, and the columns are ready. After 5 minutes 100 A have become 36.8 A, 54.8 B and 8.4 C, by our formulas. Of 100 B there are 77.9 left, and 22.1 are C. So the table for 5 minutes is
$$ \begin{pmatrix} \qty{0.368}{} & 0 & 0 \\ \qty{0.548}{} & \qty{0.779}{} & 0 \\ \qty{0.084}{} & \qty{0.221}{} & 1 \end{pmatrix}. $$ {#eq:eig-five-minutes}
Use it again and again, and you walk along the curve of Chapter 7 in steps of 5 minutes (@fig:eig-same-curve-twice).

::: figure fig:eig-same-curve-twice {fig=f1-09-same-curve-twice width=0.9}
B from two calculations. The line is the formula of Chapter 7. For the points a flask of 100 A went through the table for 5 minutes up to 12 times.
:::

The two tables have the same eigenvectors. A part that shrinks like $\mathrm{e}^{-0.050t}$ has the factor $\mathrm{e}^{-0.25} = 0.779$ in 5 minutes, and that is its eigenvalue in the second table. The other two are $\mathrm{e}^{-1.0} = 0.368$ and 1. So a zero in the table of slopes is a one in the table of steps. For the glucose this works backwards too: a surplus that has the factor 0.69 in 15 minutes shrinks with $-\ln 0.69/15 = 0.025$ per minute.

## Now let B go back {#sec:eig-way-back}

We come to the flask that Chapter 7 could not do. B turns into C with 0.050 per minute as before, but it also turns back into A, with 0.10 per minute. C still does nothing to the others, so two rows are enough:
$$ \frac{\mathrm{d}}{\mathrm{d}t}\begin{pmatrix} [\mathrm{A}] \\ [\mathrm{B}] \end{pmatrix} = \begin{pmatrix} -\qty{0.20}{} & \qty{0.10}{} \\ \qty{0.20}{} & -\qty{0.15}{} \end{pmatrix}\begin{pmatrix} [\mathrm{A}] \\ [\mathrm{B}] \end{pmatrix}. $$ {#eq:eig-way-back}
The sum of the diagonal is −0.35, and the determinant is 0.030 − 0.020 = 0.010. The formula of @rem:eig-new gives
$$ -\qty{0.175}{} \pm \sqrt{\qty{0.175}{}^2 - \qty{0.010}{}} = -\qty{0.031}{} \quad\text{and}\quad -\qty{0.319}{} \quad\text{per minute.} $$

Look for these two numbers in @fig:eig-way-back. There is no arrow with 0.031, and none with 0.319. The constants of the three arrows are 0.20, 0.10 and 0.050. In carbon dioxide neither wavenumber belonged to a bond. Here, too, the eigenvalues belong to the *whole network*. The slow one is even slower than the slowest arrow. Its half-life is 22 minutes and not 14, because two of three molecules of B go back to A and have to start again.

::: figure fig:eig-way-back {fig=f1-09-way-back width=1}
The chain with a way back. Left: the three arrows and their constants. Right: A and B against the time, and the slow part of B as a dashed line. After about 10 minutes there is little else.
:::

This is the reason why chemists who work with many steps like matrices. The recipe does not change when you add an arrow. You write one more number into the table, and somebody or some program finds the eigenvalues.

::: check chk:eig-chain
1. Write the table of slopes for A ⇌ B, with $k_\mathrm{f}$ and $k_\mathrm{r}$. Which eigenvalue do you know without a calculation?
2. The 64 molecules of @ex:req-chain have the constants 0.10 and 0.15 per minute. What are the three eigenvalues? Which part is the last to go?
3. A flask starts with 100 B and nothing else. Which of the three arrows of @ex:eig-rates are in it?
4. Why must the three numbers of the arrow (3, −4, 1) add up to zero, and those of (0, 0, 1) not?
5. In a closed flask five substances turn into each other. The eigenvalue nearest to zero, without zero itself, is −0.0020 per second. After what time is less than 1 percent of this slowest part left?
:::

In a chain each eigenvalue is a pace, and in the pendulums it was the square of a frequency. In the next section it is an energy, and the two things that couple are orbitals.
