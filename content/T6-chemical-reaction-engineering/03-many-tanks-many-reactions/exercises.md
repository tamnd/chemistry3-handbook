---
title: Problems
---

One star is one idea in a new case. Two stars need two ideas, or an idea and data. For three stars you find the way yourself, and there is a hint in the solutions. Write down a guess before you compute. All numbers are invented. If nothing else is said, B is wanted and C is not, and all steps are of first order.

## First steps

::: exercise exr:sel-three-equal {level=1 kind=computation}
Three equal tanks in a row have three chances in all, $k\tau = 3$.

- *(a)* Give the share of A that leaves each of them.
- *(b)* What is the conversion of the row? Compare it with one tank and with a tube of the same volume.
- *(c)* How many chances does the row need for 95 percent, and how many does a tube need?
- *(d)* Somebody puts a fourth tank of the same size behind the row. What is the conversion now?
:::

::: exercise exr:sel-best-time-half {level=1 kind=computation}
In A → B → C the constants are 0.20 and 0.10 per minute. The vessel is a batch.

- *(a)* When is there the most B?
- *(b)* How much A, B and C is there at this moment? Check it with @eq:sel-top.
- *(c)* Somebody forgets the batch, and it runs for 14 minutes. What is there now?
- *(d)* The same two steps run in a stirred tank. Which space time is best, and how much B does it give?
:::

::: exercise exr:sel-same-order {level=1 kind=context}
A goes to B and to C side by side. Both steps are of first order, and B is made three times as fast as C.

- *(a)* What is the selectivity in a tube, in a stirred tank and in a batch?
- *(b)* A colleague wants to change from a tube to a tank "to get more B". What do you tell him?
- *(c)* The step to B has an activation energy of 60 kJ/mol, and the step to C has 80 kJ/mol. Do you work warmer or colder? What do you pay?
- *(d)* What else could change the ratio of the two constants?
:::

::: exercise exr:sel-read-the-hill {level=1 kind=data}
Somebody followed A, B and C in a batch, and B is wanted.

::: figure fig:sel-problem-read-the-hill {fig=t6-03-problem-read-the-hill width=1}
Three levels in a batch over 40 minutes. The curves are computed from two constants that you will find.
:::

- *(a)* Read the time of the most B in @fig:sel-problem-read-the-hill, and the share of B at this time.
- *(b)* Read A at the same time. What is $k_2/k_1$?
- *(c)* Find $k_1$ from the curve of A.
- *(d)* A customer takes the product if B is at least 0.50. How long is the window for stopping?
:::

## A little more

::: exercise exr:sel-small-or-large-first {level=2 kind=computation}
Two tanks stand in a row. Does it matter which one comes first?

::: figure fig:sel-problem-which-row {fig=t6-03-problem-which-row width=1}
Three rows with the same volume in all. The numbers are the chances of each tank at the level of the feed.
:::

- *(a)* The reaction is of first order. Compute the conversion of the three rows in @fig:sel-problem-which-row.
- *(b)* Now it is of second order, and the numbers are $k_\mathrm{II}c_0\tau$ for each tank. Show that a tank with the feed $s_\mathrm{in}$ (as a share of $c_0$) has the outlet $s = \bigl(-1 + \sqrt{1 + 4Ks_\mathrm{in}}\,\bigr)/(2K)$, where $K$ is its number.
- *(c)* Compute the three rows for second order. Which is best, and by how much?
- *(d)* One large tank with 6 chances is on offer for less money. What does it reach for second order?
:::

::: exercise exr:sel-half-way {level=2 kind=computation}
You stop at half conversion, $X = 0.5$.

- *(a)* For $k_2/k_1 = 0.5$ compute B and the selectivity in a tube. In a tube B is $\bigl((1 - X)^{k_2/k_1} - (1 - X)\bigr)/(1 - k_2/k_1)$.
- *(b)* Do the same for a stirred tank.
- *(c)* Compare your four numbers with @fig:sel-selectivity-map. By how much does the tank lose, for this ratio and for a ratio of 0.1?
- *(d)* What does the selectivity become in both vessels if you stop earlier and earlier? Say why, without a formula.
:::

::: exercise exr:sel-loop-of-five {level=2 kind=computation views=true}
A tube with three chances, $k\tau = 3$, gets a loop with $R_\mathrm{b} = 5$.

- *(a)* Compute the conversion with the loop. Compare it with the tube and with a stirred tank.
- *(b)* What share of A enters the tube at its door, and what share leaves it? Check that one passage of the tube makes the one into the other.
- *(c)* How many chances does the tube need with this loop for 95 percent?
- *(d)* Tell the same thing three times: what you would *see* if A were red and B had no colour, what happens to a single *molecule*, and which *term* of @eq:sel-loop belongs to it.
:::

::: exercise exr:sel-toast-with-spread {level=2 kind=estimation}
A vessel for $k_2/k_1 = 0.1$ has the best mean time, but half of the molecules stay for a shorter time and half for a longer one. In a tube the share of B is 0.762 at 0.8 times the best time, 0.766 at 1.2 times, 0.669 at 0.5 times and 0.733 at 1.5 times. The top is 0.774.

- *(a)* The two halves stay for 0.8 and 1.2 times the best time. How much B comes out, and how much is lost against the top?
- *(b)* The same for 0.5 and 1.5 times.
- *(c)* The spread in (b) is 2.5 times that in (a). By which factor has the loss grown? Which rule do you suspect?
- *(d)* Estimate the loss for 0.9 and 1.1 times the best time. Then look at @fig:sel-toaster-with-a-tail and say which picture comes nearest to it.
:::

::: exercise exr:sel-c-sells-too {level=2 kind=context}
In the tube of @ex:sel-stop-at-the-top somebody finds a buyer for C. He pays a third of the price of B. A cannot be sent back.

- *(a)* Compute the income from one mole of fresh A for a stop at the top, with B = 0.774 and C = 0.148. The price of B is 1.
- *(b)* Compute it for a stop at 95 percent, with B = 0.768 and C = 0.182, and at 99 percent, with B = 0.690 and C = 0.300. Which of the three is best?
- *(c)* What do you do if C pays as much as B?
- *(d)* What if C costs money, because somebody has to burn it?
:::

::: exercise exr:sel-ninety-nine {level=2 kind=context}
**Check a sentence.** We made up this sentence, and it could stand in the yearly report of a works: *"With the new pump our reactor now reaches a conversion of 99 percent, so we make more product from each tonne than ever before."*

- *(a)* Which number is given, and which number does the sentence claim?
- *(b)* Give a case in which the sentence is right.
- *(c)* Give a case with numbers in which it is wrong.
- *(d)* A pump that pumps faster cannot raise the conversion of a tube. What must this one have done?
- *(e)* Which two numbers do you ask for?
:::

## Find the way yourself

::: exercise exr:sel-tank-as-good {level=3 kind=derivation}
A stirred tank is cheap, and it is easy to keep at one temperature. When is it nearly as good as a tube for the middle product?

- *(a)* Show that at the best point of the tank its conversion and its selectivity are the same number, and that B is the square of it.
- *(b)* Show that for a small ratio $\rho = k_2/k_1$ the tank loses about $2\sqrt{\rho}$ of B against the ideal of 1.
- *(c)* Show that the tube loses about $\rho\ln(1/\rho)$.
- *(d)* You allow the tank a loss of 2 percent. How small must $\rho$ be? What does the tube lose then?
- *(e)* For $\rho = 0.1$ the tube reaches the best B of the tank already at $X = 0.61$. Compute the chances of both vessels.
:::

::: exercise exr:sel-best-with-way-back {level=3 kind=derivation}
In a tube with a way back a mole of B costs $(1 + q/X)/S$ in units of the price of A. This is @eq:sel-price, and @fig:sel-two-plants shows the plant.

- *(a)* Derive this from a count of what is bought and what runs through the box.
- *(b)* Show that for small $X$ the selectivity of the tube is about $1 - \rho X/2$, with $\rho = k_2/k_1$.
- *(c)* Find the best $X$ for a cheap box, and the cost there.
- *(d)* Test your formula for $\rho = 0.1$. The exact best conversion is 0.129 for $q = 0.001$ and 0.56 for $q = 0.05$. Where does the formula stop being useful, and why?
:::

::: exercise exr:sel-three-in-a-row {level=3 kind=computation views=true}
Three steps in a row, A → B → C → D, have the same constant $k$. For once C is the product that we want.

- *(a)* In a batch let $x = kt$. Show by putting them into the balances that A is $\mathrm{e}^{-x}$, B is $x\,\mathrm{e}^{-x}$ and C is $\tfrac12x^2\,\mathrm{e}^{-x}$.
- *(b)* When is there the most C, how much is it, and how much of A, B and D is there then?
- *(c)* Find the share of C in a stirred tank with $x = k\tau$, and its best value.
- *(d)* Draw the four curves by hand. Then draw a line of twelve molecules at the best time, with the letters that they have.
- *(e)* The middle product after one step reached 0.368 in a tube. Why is it less after two steps?
:::

::: exercise exr:sel-slow-partner {level=3 kind=derivation}
Look at @fig:sel-level-of-the-scarce-one and at @ex:sel-drop-by-drop. The partner D comes in at the steady rate $f$, in mol/L per minute. The wanted rate is $k\,c_\mathrm{A}c_\mathrm{D}$, and the loss of D is $k'c_\mathrm{D}^2$.

- *(a)* Give the level of D while it is used up as fast as it comes.
- *(b)* Show that the share of D that is lost is about $k'f/(k^2c_\mathrm{A}^2)$ at each moment.
- *(c)* While A falls evenly from 2 to 1 mol/L, the mean of $1/c_\mathrm{A}^2$ is 0.5. Give the loss for a feed that takes $t_\mathrm{f}$ minutes, with $k = 1$ and $k' = 4$ L/(mol min). Compare with the table of the example.
- *(d)* How long must the feed take for a loss of 1 percent?
- *(e)* On a cold day $k$ is ten times smaller. What does (a) say about the level of D for a feed over 50 minutes? Can (b) still be right?
:::

::: exercise exr:sel-how-a-cell-stops {level=3 kind=context}
A cell makes many products in the middle of long rows of steps, and it has no tube with an end. Volume B2 shows one of its ways: the last product of a road sits down on the first enzyme and slows it (@sec:trf-first-door).

- *(a)* Why does "stop at the best time" not help something that must go on living?
- *(b)* What does the brake on the first enzyme keep steady, the time or the level? Compare it with a stirred tank and with slow feeding.
- *(c)* Name one more way to protect a middle product from the next step, and give an example of it from this chapter.
- *(d)* A plant could copy the brake. What would it have to measure, and what would it have to change?
:::

::: exercise exr:sel-fit-the-ratio {level=3 kind=data}
A batch was measured six times. Each reading has an error of about 0.005.

| $t$, min | 10 | 20 | 30 | 45 | 60 | 90 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A, share | 0.60 | 0.37 | 0.23 | 0.11 | 0.06 | 0.01 |
| B, share | 0.37 | 0.55 | 0.62 | 0.62 | 0.56 | 0.41 |

- *(a)* Find $k_1$. Which of the readings help you most, and which one hardly at all?
- *(b)* Between which two times is the top? Use @eq:sel-top to find $k_2/k_1$ from it.
- *(c)* Find the ratio a second time, from the height of the top and @eq:sel-height. Try 0.20, 0.25 and 0.30.
- *(d)* Give $k_2$ and the best time.
- *(e)* Why does the slope of $\ln c_\mathrm{B}$ between 60 and 90 minutes not give $k_2$ directly?
:::
