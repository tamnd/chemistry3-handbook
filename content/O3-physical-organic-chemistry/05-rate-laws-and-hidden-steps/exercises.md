---
title: Problems
---

One star is a first step. Two stars need two ideas, or a drawing. Three stars can take an evening, and each of them has a hint in the solutions. Begin each problem with a sketch of the curve that you expect. Numbers without a source are those of a model.

## First steps

::: exercise exr:hid-half-and-ceiling {level=1 kind=computation}
A bend has the ceiling 2.4 per second. At 0.010 mol/L of B, $k_\mathrm{obs}$ is 0.80 per second.

- *(a)* What share of A is in pairs at 0.010 mol/L?
- *(b)* Find $K$ and the half point.
- *(c)* What is $k_\mathrm{obs}$ at 0.060 mol/L?
- *(d)* Sketch the curve with its two straight ends. What is the slope of the first one?
:::

::: exercise exr:hid-two-for-one {level=1 kind=computation}
Each A takes *two* B. You begin with 0.0010 mol/L of A and 0.015 mol/L of B.

- *(a)* By what percentage has B fallen when all of A is gone?
- *(b)* The rate is of order one in B. How much B do you need, so that $k_\mathrm{obs}$ changes by 2 % at most?
- *(c)* The liquid cannot take that much B. What else could you change?
:::

::: exercise exr:hid-share-of-pairs {level=1 kind=computation}
A pair forms with $K$ = 150 L/mol, in a fast balance.

- *(a)* What share of A is in pairs at 0.0020 and at 0.020 mol/L of B?
- *(b)* At which concentration are 90 % in pairs?
- *(c)* What is the order in B at the two concentrations of *(a)*, if only pairs react?
:::

::: exercise exr:hid-which-salt {level=1 kind=context views=true}
A chloride RCl reacts with the solvent. @fig:hid-problem-two-salts has the first slope with two salts, P and Q. One of them is sodium chloride.

- *What you see:* which one is it, and how do you know?
- *Particles:* draw what a chloride ion from the salt does in the flask. Draw what the other anion does.
- *Symbols:* at 0.040 mol/L compare Q with P, and not Q with the empty flask. Which factor is left? Which value of $k_{-1}/k_2$ belongs to it?
:::

::: figure fig:hid-problem-two-salts {fig=o3-05-problem-salt-and-chloride width=1}
First slopes with two salts, each divided by the first slope without any salt. Model.
:::

## Two ideas at once

::: exercise exr:hid-three-laws {level=2 kind=data}
**Before you look.** Three mechanisms lead from A and B to a product. B is in large excess.

1. A and B react in one step.
2. A and B form a pair in a fast balance, and the pair reacts.
3. A opens in a slow step to a cation, and B catches the cation at once.

- *(a)* Sketch $k_\mathrm{obs}$ against $[\ce{B}]$ for each of them. Write beside each sketch what would rule it out.
- *(b)* Now look at @fig:hid-problem-three-laws. Which curve agrees with which mechanism?
- *(c)* Read from each curve the constants that it gives.
- *(d)* Which other mechanism agrees with the middle one of the three laws as well?
:::

::: figure fig:hid-problem-three-laws {fig=o3-05-problem-three-laws width=1}
Three sets of runs, U, V and W, with B in large excess. Model.
:::

::: exercise exr:hid-the-run-that-slows {level=2 kind=data}
A chloride RCl, 0.010 mol/L, reacts with the solvent and sets chloride free. No salt was added. These are the readings of a model run.

| RCl left | 100 % | 90 % | 75 % | 50 % | 25 % | 10 % |
| --- | --- | --- | --- | --- | --- | --- |
| Time, s | 0 | 55 | 163 | 443 | 1011 | 1853 |

- *(a)* How long did the first half take, and how long the next quarter? What would a plain first-order run do?
- *(b)* Compute $k_\mathrm{obs}$ for the first stretch, 100 to 90 %, and for the last one, 25 to 10 %.
- *(c)* How much chloride is in the flask in the middle of the last stretch? Find $k_{-1}/k_2$.
- *(d)* A friend says: "The solvent is used up, that is why it slows." Which run would rule this out?
:::

::: exercise exr:hid-what-it-does-not-say {level=2 kind=context views=true}
**What does it not say?** A bromide loses its bromide at 1.0 × 10⁻³ per second. With 0.020 mol/L of a trap the number is the same within 3 %, and 40 % of the product carries the trap.

- *Symbols:* which mechanism is ruled out? Compute $k_\mathrm{T}/k_2$.
- *Particles:* of ten molecules that open, how many meet the trap first?
- *What you see:* somebody claims: "So the *free* cation is proved, far away from its bromide." Write two sentences that say what the experiment leaves open.
- And what would you see with 0.060 mol/L of the trap?
:::

::: exercise exr:hid-the-line-that-misses-zero {level=2 kind=data}
| B, mol/L | 0.020 | 0.040 | 0.060 | 0.080 |
| --- | --- | --- | --- | --- |
| $k_\mathrm{obs}$, 10⁻³ per second | 3.1 | 4.2 | 5.4 | 6.5 |

Each constant is good to 0.1 × 10⁻³ per second. Model.

- *(a)* Find the slope and the intercept of the best line.
- *(b)* What do the two numbers mean? At which concentration of B do both ways carry the same?
- *(c)* A friend says: "It is one way with a bend that starts early." Which single run would decide, and what does each of you foretell for it?
:::

::: exercise exr:hid-another-cation {level=2 kind=computation}
In 80 % ethanol at 20 °C the numbers of the reactivity database are $N$ = 6.68 and $s_\mathrm{N}$ = 0.85 for the solvent, which gives a constant per second. For chloride they are $N$ = 13.00 and $s_\mathrm{N}$ = 0.60 [@mayrdatabase2026]. The rule is $\lg k = s_\mathrm{N}(N + E)$.

- *(a)* The cation with two diphenylamino groups has $E = -4.72$. Compute both constants.
- *(b)* Which chloride concentration halves the speed of an SN1 reaction that goes through this cation?
- *(c)* Show that $\lg([\ce{Cl-}]_{1/2}) = -2.12 + 0.25E$ for each cation in this solvent. What does the plus sign before the 0.25 say in words?
- *(d)* For which $E$ does the brake need 1 mol/L? Why should you not trust the formula much beyond that?
:::

## Find the way

::: exercise exr:hid-trap-lifts-the-brake {level=3 kind=derivation}
A cation from RX has *three* ways out: back with $k_{-1}[\ce{X-}]$, on to the solvent with $k_2$, and on to a trap with $k_\mathrm{T}[\ce{T}]$.

- *(a)* Derive $k_\mathrm{obs}$ for the loss of RX.
- *(b)* What becomes of it when there is a great deal of the trap?
- *(c)* A run is slowed to a third by the common ion. How much of the trap brings it back to two thirds of $k_1$? Give $k_\mathrm{T}[\ce{T}]$ in units of $k_2$.
- *(d)* So a trap can make a reaction *faster* without touching RX. How do you tell this from a trap that attacks RX directly?
:::

::: exercise exr:hid-two-pairs-at-once {level=3 kind=derivation}
A and B form two different pairs in fast balances. The pair Y, with the constant $K_\mathrm{Y}$, goes on to the product with $k$. The pair Z, with the constant $K_\mathrm{Z}$, leads nowhere.

- *(a)* Derive $k_\mathrm{obs}$ against $[\ce{B}]$.
- *(b)* What do you read as the half point, and what as the ceiling?
- *(c)* A colour measurement without any reaction gives the binding constant of A and B. With which of the constants does it agree?
- *(d)* Is there a measurement of rates at equal excess that gives $K_\mathrm{Y}$ and nothing else?
:::

::: exercise exr:hid-could-you-see-it {level=3 kind=estimation}
Your instrument sees an absorbance of 0.001 at best, in a cell of 1 cm. The cation takes in light with $5\times 10^4$ L/(mol cm), if it is a good dye. RX is at 0.020 mol/L and opens with 0.010 per second.

- *(a)* Which concentration of the cation can you just see?
- *(b)* How long must a cation live for that?
- *(c)* Look at the table in @sec:hid-no-brake and at the cation of @exr:hid-another-cation. Which of the five would you see in this way?
- *(d)* You see nothing. Write the sentence for your report.
:::

::: exercise exr:hid-late-or-early {level=3 kind=data}
**The next experiment.** A and B give a bend with $K$ = 40 L/mol. In a stopped-flow machine, with 0.025 mol/L of B, the share of A that has become product is

| Time, ms | 40 | 60 | 80 |
| --- | --- | --- | --- |
| Product, % of A | 3.0 | 4.2 | 5.4 |

The pair forms with 2000 L/(mol s) and falls apart with 50 per second. Model.

- *(a)* Draw a straight line through the points, and extend it to the left. Where does it meet the time axis?
- *(b)* Compute the time in which the balance is reached. Which of the two models of @fig:hid-way-and-dead-end agrees?
- *(c)* Plan the next run, with 0.100 mol/L of B. What does each model foretell for the crossing with the product axis?
- *(d)* An enemy says: "Your clock starts 20 ms late." Show that model A with this clock fits both runs. Which experiment do you need now?
:::

::: exercise exr:hid-the-missing-brake {level=3 kind=context}
Two groups quarrel. Group 1 has a chloride RCl that reacts with 80 % ethanol. The rate is of order one in RCl and does not change with 0.050 mol/L of sodium chloride. "So there is no cation," they write. Group 2 answers: "Your chloride opens to a cation as eager as diphenylmethyl."

- *(a)* What should group 1 have measured beside sodium chloride, and why?
- *(b)* Compute what group 2 foretells for 0.050 mol/L. How exact must the rates be to see it?
- *(c)* Propose two experiments on which the groups must disagree *before* they look.
- *(d)* Could both be wrong? Describe a third possibility.
:::

::: exercise exr:hid-without-the-reciprocal {level=3 kind=data}
| B, mol/L | 0.010 | 0.020 | 0.040 | 0.080 | 0.160 |
| --- | --- | --- | --- | --- | --- |
| $k_\mathrm{obs}$, per second | 0.62 | 0.98 | 1.52 | 1.98 | 2.41 |

Model. Find the ceiling and the half point without a double reciprocal, in two ways.

- *(a)* *By trying.* Choose a half point $h$. Compute the share $[\ce{B}]/(h + [\ce{B}])$ for each run and divide $k_\mathrm{obs}$ by it. If $h$ is right, what must the five results have in common? Try 0.030, 0.040 and 0.050 mol/L.
- *(b)* *By a kinder line.* Show that $[\ce{B}]/k_\mathrm{obs}$ against $[\ce{B}]$ is a straight line, and say what its slope and its intercept are. Use it.
- *(c)* Why does the smallest rate do less harm in *(b)* than in a double reciprocal?
- *(d)* Name a check of your $K$ that uses no rate at all.
:::
