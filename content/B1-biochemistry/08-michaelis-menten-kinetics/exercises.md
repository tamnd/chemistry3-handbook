---
title: Problems
---

One star is a first step. Two stars need two ideas, or a table. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it. In an estimate, a factor of three either way is a good result. Numbers marked as invented are made up for this page. All of this is work on paper.

## First steps

::: exercise exr:mmk-three-multiples {level=1 kind=computation}
An enzyme has $K_\mathrm{M}$ = 4 mmol/L, and in this tube $r_\mathrm{max}$ = 60 µmol/(L min). (Invented.)

- *(a)* How fast is it at 2, at 4, at 12 and at 36 mmol/L of substrate? Do it without a calculator.
- *(b)* At which substrate is the rate 40 µmol/(L min)?
- *(c)* A friend wants 60 µmol/(L min) and asks how much substrate that takes. What do you say?
:::

::: exercise exr:mmk-read-both {level=1 kind=data}
Somebody measures the rate at six amounts of substrate (computed from invented numbers).

| Substrate, mmol/L | 1 | 2 | 5 | 10 | 20 | 50 |
| ---------------------- | --- | --- | --- | --- | --- | --- |
| Rate, µmol/(L min) | 2.0 | 3.4 | 6.0 | 8.0 | 9.6 | 10.9 |

- *(a)* Draw the dots and a curve. Guess $r_\mathrm{max}$. Is it 11?
- *(b)* Read $K_\mathrm{M}$ at half of your $r_\mathrm{max}$.
- *(c)* Test your two numbers on the first dot and on the dot at 20 mmol/L.
:::

::: exercise exr:mmk-units {level=1 kind=computation}
For the scheme of @fig:mmk-scheme, $k_1 = 2 \times 10^7$ L/(mol s), $k_{-1}$ = 400 1/s and $k_\mathrm{cat}$ = 200 1/s. (Invented.)

- *(a)* Work out the unit of $(k_{-1} + k_\mathrm{cat})/k_1$ and then the number. Write it in µmol/L.
- *(b)* What are the units of $k_1[\mathrm{S}]$, of $k_\mathrm{cat}/K_\mathrm{M}$ and of $r_\mathrm{max}/[\mathrm{E}]_0$?
- *(c)* Which of the three rate constants of the scheme has a unit that differs from the unit of the others, and why?
:::

::: exercise exr:mmk-seats-at-three {level=1 kind=context views=true}
Twelve enzymes stand in a drop with substrate at three times $K_\mathrm{M}$.

- *(a)* Draw them as twelve pockets and fill the right number. Then mark the same moment on a curve like @fig:mmk-curve. Then write it as a fraction.
- *(b)* Now so much product is in the drop that $a[\mathrm{P}]$ = 1. How many pockets hold a substrate, how many a product, and how many are empty? Draw this too.
- *(c)* In which of the three views do you see why the enzyme became slower?
:::

## Two ideas at once

::: exercise exr:mmk-start-of-run {level=2 kind=data}
A run begins with 50 mmol/L of substrate (computed from invented numbers).

| Time, min | 4 | 8 | 12 | 20 | 30 | 40 |
| ----------------- | --- | --- | --- | --- | --- | --- |
| Product, mmol/L | 5.6 | 11.0 | 16.2 | 25.6 | 35.4 | 42.4 |

- *(a)* Compute the mean rate from zero to each sample.
- *(b)* Plot these means against the time and go back to time zero. What is the starting rate?
- *(c)* How large would your error be if you took the mean rate of the first sample? How large with the sample at 30 min?
- *(d)* The next run begins with 5 mmol/L. Would you take the first sample earlier or later?
:::

::: exercise exr:mmk-twice-the-enzyme {level=2 kind=data}
The grey curve in @fig:mmk-problem-twice belongs to one amount of an enzyme. *A*, *B* and *C* are three other experiments.

- *(a)* Which curve has twice as much of the same enzyme?
- *(b)* What is different in the other two? Read $r_\mathrm{max}$ and $K_\mathrm{M}$ from each.
- *(c)* The four curves make two pairs that begin with the same slope. Which pairs? What does each pair have in common?
- *(d)* Which curve could come from a changed enzyme whose pocket finds the substrate as before, and which works twice as fast?
:::

::: figure fig:mmk-problem-twice {fig=b1-08-problem-twice-the-enzyme width=0.97}
For @exr:mmk-twice-the-enzyme. Four curves with invented numbers.
:::

::: exercise exr:mmk-beet-juice {level=2 kind=computation}
How much sucrose is in the juice of a sugar beet? One can ask invertase. On paper you have the enzyme of 1913 with $K_\mathrm{M}$ = 16.4 mmol/L and $r_\mathrm{max}$ = 0.764 mmol/(L min), and the curve of @fig:mmk-problem-beet. (The juice is invented.)

- *(a)* The juice is diluted to 50 times its volume, and the starting rate is 0.29 mmol/(L min). How much sucrose was in the juice, in mmol/L and in g/L? The molar mass is 342 g/mol.
- *(b)* Another sample is diluted only to 5 times its volume and gives 0.66. Does it agree?
- *(c)* Each rate has a doubt of 0.02. How large is the doubt of the sucrose in *(a)* and in *(b)*?
- *(d)* Why does nobody use the juice without water?
:::

::: figure fig:mmk-problem-beet {fig=b1-08-problem-beet-juice width=0.97}
For @exr:mmk-beet-juice. The curve of the enzyme and the two rates. Follow each one to the right and down.
:::

::: exercise exr:mmk-time-to-ninety {level=2 kind=computation}
A solution has 100 mmol/L of substrate. For the enzyme in it $r_\mathrm{max}$ is 1.0 mmol/(L min) and $K_\mathrm{M}$ is 20 mmol/L. (Invented.)

- *(a)* How long would it take to use up 90 percent if all pockets were full to the end?
- *(b)* How long does it take by @eq:mmk-integrated-simple?
- *(c)* How long does it take if the products slow the enzyme with $a$ = 0.028 L/mmol?
- *(d)* Somebody wants 99 percent and not 90. Which of the three times grows most?
:::

::: exercise exr:mmk-one-atom {level=2 kind=computation views=true}
**Change one atom.** Substrate A is a sugar. In substrate B one OH group of it is replaced by H. So one oxygen atom is missing. Both are used by the same enzyme (invented numbers):

| | $K_\mathrm{M}$, mmol/L | $k_\mathrm{cat}$, 1/s |
| --- | --- | --- |
| A | 0.10 | 100 |
| B | 1.0 | 10 |

- *(a)* One tube has 10 mmol/L of A and another tube has 10 mmol/L of B. How many acts in a second does one enzyme make in each?
- *(b)* Now one tube has 10 mmol/L of both. What is the ratio of the two rates?
- *(c)* Draw twelve pockets for the tube of *(b)*. How many hold A, how many hold B?
- *(d)* The ratio in *(b)* is much larger than the one in *(a)*. Say why, with your drawing.
:::

::: exercise exr:mmk-one-bad-point {level=2 kind=data}
Five rates were measured (invented).

| Substrate, mmol/L | 1 | 2 | 4 | 8 | 16 |
| ---------------------- | --- | --- | --- | --- | --- |
| Rate, µmol/(L min) | 2.0 | 3.3 | 5.0 | 6.7 | 6.0 |

A fit with all five gives $K_\mathrm{M}$ = 2.3 mmol/L and $r_\mathrm{max}$ = 7.6 µmol/(L min).

- *(a)* Compute the five misses, measured minus computed. Is there an order in them?
- *(b)* Look at the first four dots by themselves and guess both numbers from the pairs 1 and 4, 2 and 8.
- *(c)* Give two reasons why the last rate could be low. One of them is a mistake, and one is not.
- *(d)* May you leave the last dot out? What do you do first?
:::

::: exercise exr:mmk-why-it-bends {level=2 kind=data}
An enzyme works in a solution with a large excess of substrate, 500 times $K_\mathrm{M}$. Two tubes have one part and two parts of it. The product is given in mmol/L (computed from invented numbers).

| One part, after | 10 min | 20 min | 40 min | 80 min |
| ---------------- | ------ | ------ | ------ | ------ |
| Product | 8.5 | 14.4 | 21.6 | 27.1 |

| Two parts, after | 5 min | 10 min | 20 min | 40 min |
| ---------------- | ------ | ------ | ------ | ------ |
| Product | 9.2 | 16.9 | 28.9 | 43.3 |

- *(a)* Make one table of the product against time multiplied by enzyme. Do the two tubes agree?
- *(b)* Which of the three reasons of @sec:mmk-three-bends is at work?
- *(c)* After how many minutes is the enzyme half as fast as at the start? Use the steps from 0 to 20 min and from 20 to 40 min.
- *(d)* The first tube stands for a whole day. How much product can it reach at most?
:::

::: exercise exr:mmk-two-for-glucose {level=2 kind=context}
Two enzymes put a phosphate on glucose. *H* stands for a hexokinase, with a $K_\mathrm{M}$ below 1 mmol/L [@wikipediahexokinase2026]. Take 0.1 mmol/L. *G* stands for glucokinase in the liver and the pancreas. It is half full at about 8 mmol/L [@wikipediaglucokinase2026]. Treat both with @eq:mmk-law, although the real curve of G is a weak S.

- *(a)* How many percent of its highest rate has each at 4, 5 and 10 mmol/L of glucose?
- *(b)* Which of the two could tell a cell how much glucose there is in the blood?
- *(c)* Which of the two is right for a brain cell that needs glucose at the same rate all day?
- *(d)* With a Hill number of 1.7 the share of G at 5 mmol/L is 31 percent. Does this change your answer in *(b)*?
:::

## An evening's work

::: exercise exr:mmk-way-back {level=3 kind=derivation}
In our scheme no product goes back. Let it go back: P can enter an empty pocket with $k_{-2}$ and become ES.

- *(a)* Write the steady state for ES and find its share.
- *(b)* Show that the rate of the whole reaction is
$$ r = [\mathrm{E}]_0\,\frac{k_1k_2[\mathrm{S}] - k_{-1}k_{-2}[\mathrm{P}]}{k_1[\mathrm{S}] + k_{-2}[\mathrm{P}] + k_{-1} + k_2}, $$
where $k_2$ is what we called $k_\mathrm{cat}$.
- *(c)* When does the reaction stand still? Compare with the equilibrium constant.
- *(d)* Can an enzyme be fast in one direction and do nothing in the other one, at the equilibrium?
:::

::: exercise exr:mmk-no-bend {level=3 kind=derivation}
A friend says that the curve of an enzyme "starts to bend at $K_\mathrm{M}$".

- *(a)* Show that the rate is half of $r_\mathrm{max}$ at $K_\mathrm{M}$.
- *(b)* Find the slope of the curve at each point. How large is it at $K_\mathrm{M}$, compared with the start?
- *(c)* Show that the curve bends from the first moment on, and always to the same side.
- *(d)* Where does the bend look strongest to the eye? Take $K_\mathrm{M}$ = 2 mmol/L and plot the same curve up to 5 and then up to 500 mmol/L. Does this place move?
:::

::: exercise exr:mmk-ceiling {level=3 kind=estimation}
How large can $k_\mathrm{cat}/K_\mathrm{M}$ be? A small molecule that wanders in water with the diffusion constant $D$ finds a ball that takes it up everywhere at the rate constant $4\pi D R N_\mathrm{A}$, with $R$ for the radius. It finds a small round hole of radius $s$ in a wall at the rate constant $4DsN_\mathrm{A}$.

- *(a)* Take $D = 6 \times 10^{-10}$ m²/s and $R$ = 2 nm. Compute the first constant in L/(mol s).
- *(b)* Take $s$ = 0.3 nm for the pocket. Compute the second one.
- *(c)* Compare with the best enzyme of @fig:mmk-speed-limit. What does this say about its pocket?
- *(d)* Could a change in the pocket make this enzyme a hundred times better in a thin solution?
:::

::: exercise exr:mmk-reciprocal {level=3 kind=data}
A program made five rates from a law with $K_\mathrm{M}$ = 2 mmol/L and $r_\mathrm{max}$ = 1, and then changed each by a small error (invented).

| Substrate, mmol/L | 0.5 | 1 | 2 | 5 | 10 |
| ---------------------- | --- | --- | --- | --- | --- |
| Rate | 0.15 | 0.34 | 0.51 | 0.70 | 0.84 |

- *(a)* How large is the error of each rate? Which one is the worst?
- *(b)* Compute $1/r$ and $1/[\mathrm{S}]$, and draw the line of least squares or a line by eye. Which $K_\mathrm{M}$ and $r_\mathrm{max}$ do you get?
- *(c)* The direct fit gives 2.2 and 1.02. Why is it so much better?
- *(d)* Which dot would you have to weigh less in the line, and by about what factor?
:::

::: exercise exr:mmk-gram-of-yeast {level=3 kind=estimation}
**How many?** One gram of fresh yeast in much sugar water splits 0.5 mmol of sucrose in a minute. One molecule of its invertase makes 4000 acts in a second when it is full. One gram has $10^{10}$ cells. (All three numbers are invented, with a likely size.)

- *(a)* First guess: how many molecules of invertase are there for each cell? A hundred, a hundred thousand, or a hundred million?
- *(b)* Compute the number for one gram and for one cell.
- *(c)* A unit of the enzyme with one pocket may have 60,000 g/mol. What is the mass of the invertase in the gram?
- *(d)* Which of your inputs has the largest doubt, and how does it change the answer?
:::

::: exercise exr:mmk-five-concentrations {level=3 kind=context}
A laboratory has a new enzyme. From similar ones it expects $K_\mathrm{M}$ to be about 2 mmol/L, but it could be three times smaller or larger. The substrate dissolves up to 20 mmol/L. There is enough enzyme for five rates.

- *(a)* Somebody proposes 4, 8, 12, 16 and 20 mmol/L, and somebody else 0.2, 0.4, 0.6, 0.8 and 1.0. What will each of them learn, and what not?
- *(b)* Propose five concentrations of your own.
- *(c)* Say how you would order the five runs, and why.
- *(d)* What could you do with a sixth rate?
:::
