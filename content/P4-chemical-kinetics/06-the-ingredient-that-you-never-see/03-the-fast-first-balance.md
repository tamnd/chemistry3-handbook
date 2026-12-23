---
title: The fast first balance
---

Stand at the door of a shop and watch. A hundred people go in, ninety-nine come out again with empty hands, and one goes to the till. If you count at the till, what limits the sales? It is not the door. And would it help to make the door wider?

Molecules of B often do the same. They come from A, and most of them go back to A before anything else happens. @fig:nev-way-back-wins shows 20 openings with a way back that is 19 times as fast as the way on.

::: figure fig:nev-way-back-wins {fig=p4-06-way-back-wins width=1}
Twenty molecules of A open to B. Nineteen go back, and one goes on to C. A drawing for $k_{-1}/k_2$ = 19.
:::

## Two ends of one formula {#sec:nev-two-ends}

Take the whole constant of @eq:nev-whole,
$$ k = \frac{k_1k_2}{k_{-1} + k_2}, $$
and ask which of the two terms below the line is large.

*The way on is much faster than the way back.* Then $k_{-1}$ does not count, $k_2$ cancels, and $k = k_1$. Every B goes on, and the reaction is as fast as the first step. This is the chain of the last section.

*The way back is much faster than the way on.* Then $k_2$ does not count below the line, and $k = k_1k_2/k_{-1}$. The first two constants stand there as a quotient, and a quotient of a step and its way back is an equilibrium constant, $K = k_1/k_{-1}$. So $k = K k_2$.

::: definition def:nev-pre-equilibrium (Pre-equilibrium) {lean="none: a definition, with nothing to prove"}
A **pre-equilibrium** is a first step that goes back and forth much more often than the hidden substance goes on. The hidden substance then stands nearly at its equilibrium with the reactants, and the rate is that of the next step.
:::

::: law law:nev-both-limits (The whole constant and its two ends)
For $\ce{A <=> B}$, $\mathrm{B} \longrightarrow \mathrm{C}$ with little B, the rate is $k\,[\mathrm{A}]$ with
$$ k = \frac{k_1k_2}{k_{-1} + k_2}, \qquad k \to k_1 \text{ for } k_{-1} \ll k_2, \qquad k \to K k_2 \text{ for } k_{-1} \gg k_2. $$ {#eq:nev-both-limits}
The whole constant is always below both ends. It misses $K k_2$ by the factor $1 + k_2/k_{-1}$, and it misses $k_1$ by the factor $1 + k_{-1}/k_2$.
:::

You know the second end from P2. There we said that the first step of the $\ce{N2O5}$ runs back and forth many times (@der:fas-n2o5-order), and that pairs of $\ce{NO}$ form and part again (@der:fas-fast-equilibrium). Now you see what this short way leaves out. It takes the balance of the first step as exact, and it forgets that some B leave.

::: figure fig:nev-one-formula {fig=p4-06-one-formula-two-ends width=1}
The whole constant against the way back, for $k_1$ = 1 and $k_2$ = 10 per second, on logarithmic axes. On the left it is $k_1$, on the right it is $Kk_2$. Near the corner neither end is right: there it is half of both. Computed.
:::

::: example ex:nev-when-fair (Three mechanisms and two formulas)
Three mechanisms have $k_1 = 1$ and $k_2 = 10$ per second. The way back has 1000, 0.01 and 10 per second. *What are the whole constant, the short way $Kk_2$ and the exact constant?*

For the first, $k = 1 \times 10/1010 = 0.0099$ per second, and $Kk_2 = 0.001 \times 10 = 0.010$. The exact number comes from a program that follows all three substances and reads how fast A and B fade together, late in the run.

| $k_{-1}$, 1/s | Exact, 1/s | Steady state, 1/s | Short way, 1/s |
| --- | --- | --- | --- |
| 1000 | 0.00989 | 0.0099 | 0.010 |
| 0.01 | 0.9989 | 0.9990 | 1000 |
| 10 | 0.488 | 0.500 | 1.0 |

The steady state is good in all three, to 0.1, 0.01 and 2.6 percent. The short way is good in the first, wrong by a factor of two in the third, and wrong by a factor of a thousand in the second.
:::

A factor of a thousand, from a formula that stands in many notebooks. The short way itself gives no warning. It says 1000 per second, although no B can form faster than with $k_1 = 1$ per second. That is a test which costs you nothing: if the short way gives more than $k_1$, it is wrong.

::: figure fig:nev-balance-or-steady {fig=p4-06-balance-or-steady width=1 interactive=balance-or-steady}
Move the way back from slow to fast. The width of each arrow is a flow. The point runs along the curve from one end to the other.
:::

## A map of what is allowed {#sec:nev-map}

Two numbers decide everything. The first is $q = k_1/(k_{-1} + k_2)$, the hidden substance as a part of A. The second is $k_{-1}/k_2$, how many go back for each one that goes on. Each mechanism of this kind is a point in @fig:nev-map-of-fairness.

::: figure fig:nev-map-of-fairness {fig=p4-06-map-of-fairness width=1}
The map of fairness. In the lower part the steady state gives the constant to 5 percent. In the darker corner the short way does so too. In the upper part B is not small, and neither formula is good. The three points are the mechanisms of @ex:nev-when-fair. Computed.
:::

The area of the short way lies *inside* the area of the steady state. So there is no case in this family in which the short way for a rare B is right and the steady state is wrong. Why then does anybody use the short way? Because it needs less. You do not have to know $k_1$ and $k_{-1}$ each by itself, only their quotient, and a quotient like this can be measured on a mixture at rest.

What if B is not small, in the upper part of the map? Then A and B together are the store, and you solve the equations as in F1. If the back and forth is fast, the store stays in balance all the time, and a changed short formula is right again. We do not need it here, because then B is not hidden.

## A hill made of three hills {#sec:nev-composite}

The short way $k = k_1k_2/k_{-1}$ has a consequence for the temperature. Each constant follows the law of Arrhenius with its own activation energy. The logarithm turns the product into a sum, so the slopes add with their signs:
$$ E_\mathrm{a} = E_1 - E_{-1} + E_2. $$ {#eq:nev-composite}

::: figure fig:nev-composite-again {fig=p4-06-composite-again width=1}
A profile with two passes and a valley between them. Up 80, down 20, up 30: the second pass is 90 above A, and a pre-equilibrium has this height as its activation energy. In kJ/mol, invented.
:::

In @fig:nev-composite-again you can read this sum with a finger. Go up the first side, down into the valley and up to the second pass. You end at the height of the second pass above A. No single step has this height as its climb. So a measured activation energy need not belong to a step at all. And when the first step goes downhill by more than the second climbs, the sum is negative. Then the reaction gets slower in the warm, as with $\ce{NO}$ and oxygen in P2.

## The gas of 1921, with nothing left out {#sec:nev-n2o5}

Now the real mechanism. $\ce{N2O5}$ has two hidden substances, $\ce{NO3}$ and $\ce{NO}$, so there are two balances.

::: figure fig:nev-n2o5-three-steps {fig=p4-06-n2o5-three-steps width=1}
Three steps with their constants. The first one opens and closes. The second is rare and makes the oxygen. The third takes the $\ce{NO}$ away at once and uses a second $\ce{NO3}$.
:::

::: derivation der:nev-n2o5-law (The law of N2O5 from its steps) {lean="none: two balances of flows, and algebra"}
*NO.* It forms in step 2 and leaves in step 3:
$$ k_2\,[\ce{NO2}][\ce{NO3}] = k_3\,[\ce{NO}][\ce{NO3}]. $$
*$\ce{NO3}$.* It forms when an $\ce{N2O5}$ opens. It leaves in three ways, and the last of them is as fast as step 2, as the line above says:
$$ k_1[\ce{N2O5}] = k_{-1}[\ce{NO2}][\ce{NO3}] + k_2[\ce{NO2}][\ce{NO3}] + k_3[\ce{NO}][\ce{NO3}] = (k_{-1} + 2k_2)\,[\ce{NO2}][\ce{NO3}]. $$
*The loss.* $\ce{N2O5}$ goes with step 1 and comes back with its way back. What remains is $2k_2[\ce{NO2}][\ce{NO3}]$. Put the product of the two in:
$$ -\frac{\mathrm{d}[\ce{N2O5}]}{\mathrm{d}t} = \frac{2k_1k_2}{k_{-1} + 2k_2}\,[\ce{N2O5}]. $$ {#eq:nev-n2o5-law}
Order one, with three steps and four constants, and $k_3$ is not among those that are left.
:::

This is @eq:nev-whole again, with $2k_2$ in the place of $k_2$. The 2 is there because each $\ce{NO3}$ that goes the third way sends an $\ce{NO}$ after a second one. And look at $\ce{NO2}$. It helps the closing and it helps step 2 by the same factor, so it cancels. More $\ce{NO2}$ does not change the rate, says the law.

::: example ex:nev-n2o5 (Is a steady state fair for this gas?)
At 25 °C the measured constant for $\ce{N2O5 -> 2NO2 + 1/2 O2}$ is $\qty{3.38e-5}{1/s}$ [@daniels1921]. The opening has $k_1$ = 0.044 per second in nitrogen at 1 bar, computed from [@atkinson2004, page 1591]. *Which end of the law is this, and is $\ce{NO3}$ small enough?*

*Which end.* The whole constant is smaller than $k_1$ by the factor $0.044/3.38 \times 10^{-5} = 1300$. So $1 + k_{-1}/2k_2 = 1300$. Nearly every opening closes again, and this is the end of the pre-equilibrium. The short way is good to one part in 1300.

*How small.* @ex:nev-no3-stay found one $\ce{NO3}$ for 17 million $\ce{N2O5}$, with 1 mmol/L of $\ce{NO2}$. So $q$ is $6 \times 10^{-8}$, and the steady state is as good as anyone could want.

*A prediction.* With $k_{-1} = \qty{7.5e8}{L/(mol s)}$ the third way must have $k_2 = k_{-1}/2600 = \qty{2.9e5}{L/(mol s)}$.
:::

::: figure fig:nev-n2o5-inside {fig=p4-06-n2o5-inside width=1}
Three times of one gas at 25 °C and 1 bar, on one axis of powers of ten: the stay of an $\ce{NO3}$ beside 1 mmol/L of $\ce{NO2}$, the mean time until an $\ce{N2O5}$ opens, and the mean time until it is gone for good. From [@daniels1921] and [@atkinson2004].
:::

The last line of the example is worth a second look. Nobody measured $k_2$ there. The rate of a whole reaction, from 1921, and the two directions of one step, from modern instruments, together *foretell* a constant for a step that is too rare to be seen in that flask. The mechanism takes a risk with this number. Somebody can go and measure the step in another way, and if the number is far off, the mechanism is wrong.

::: check chk:the-fast-first-balance
1. A mechanism has $k_1 = 0.02$, $k_{-1} = 50$ and $k_2 = 0.5$ per second. How much too large is the short way?
2. The short way gives 40 per second and $k_1$ is 3 per second. What do you say?
3. In @eq:nev-composite, let $E_1 = 60$, $E_{-1} = 75$ and $E_2 = 10$ kJ/mol. What happens to the rate when it gets warmer?
4. @fig:nev-check-short-way shows three mechanisms with arrows as wide as their constants. For which of them may you use the short way?
:::

::: figure fig:nev-check-short-way {fig=p4-06-check-short-way width=1}
For the check question 4. The numbers are constants in 1/s, invented.
:::

At one end the first step decides, at the other end the second one does, with help from the first. Between the two, both do. So the question "which step is the slow one?" is a poor question. What would be a better one?
