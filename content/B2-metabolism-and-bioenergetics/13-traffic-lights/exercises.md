---
title: Problems
---

Unless the text says something else, the state is steady and the temperature is 37 °C, with $RT = 2.579$ kJ/mol. Cells and fluxes that have no source are invented. All work here is on paper.

## Short ones {#sec:trf-short-ones}

::: exercise exr:trf-rise-of-a-product {level=1 kind=computation}
Cells in a closed glass turn glucose into lactate. The lactate rises from 0.40 to 1.60 mmol/L in 30 minutes. What is the flux in mmol of glucose for each litre and hour? How often do steps 3 and 10 run, in the same unit?
:::

::: exercise exr:trf-two-gates {level=1 kind=computation}
Two gates stand in a row. Their resistances are 8 and 4, and the start stands at 120. Compute the flux and the two coefficients. Then make each gate twice as wide, one at a time. Which change brings more?
:::

::: exercise exr:trf-which-step-is-far {level=1 kind=data}
Three steps of a row have these numbers:

| Step | $K'$ | $Q$ in the cell |
| --- | --- | --- |
| A | 20 | 15 |
| B | 2000 | 0.50 |
| C | 0.010 | 0.0080 |

Compute $Q/K'$ and $\Delta G$ for each step. Which one could have a gate? The amount of the product of each step doubles, and nothing else changes. Which steps turn round?
:::

::: exercise exr:trf-what-amp-does {level=1 kind=context}
A muscle works hard for some seconds. Its AMP rises to five times the amount, and its ATP falls by some percent. What does this do to step 3 of glycolysis, and what does it do to the enzyme that cuts glycogen? Why is it good that both have a place for AMP and not only one of them?
:::

## Two ideas in each {#sec:trf-two-ideas}

::: exercise exr:trf-change-one-gate {level=2 kind=computation}
**The shares move.** Three gates have the resistances 10, 6 and 4, and the start stands at 200. Compute the flux and the three coefficients. Now there is 2.5 times as much of the first enzyme. Compute the flux and the coefficients again. Which gate has most of the control now?
:::

::: exercise exr:trf-branch {level=2 kind=computation views=true}
**Two products and one start.** @fig:trf-problem-branch shows a road that divides. The start stands at 100, and both ends stand at 0. Gate 1 has the resistance 5, and gates 2 and 3 have 10 each.

1. Find the amount at the fork and the three fluxes.
2. Gate 2 gets twice as wide. Find the four numbers again.
3. Draw both states with arrows whose width shows the flux. What does the wider gate 2 do to the flux through gate 3? What sign has the coefficient of gate 2 for this flux?
:::

::: figure fig:trf-problem-branch {fig=b2-13-problem-branch width=1}
One start, a fork and two products. The numbers are resistances.
:::

::: exercise exr:trf-before-and-after {level=2 kind=data}
**Where did it close?** The table has the amounts between the steps of a row and the flux, in three states of an invented cell.

| | S₁ | S₂ | S₃ | S₄ | Flux |
| --- | --- | --- | --- | --- | --- |
| State 1 | 5.0 | 4.0 | 3.0 | 2.0 | 6 |
| State 2 | 8.0 | 7.0 | 1.0 | 0.7 | 2 |
| State 3 | 3.0 | 2.0 | 4.5 | 3.0 | 9 |

At which step did a gate change from state 1 to state 2? And from state 1 to state 3? Did it open or close? Name the rule that you used.
:::

::: exercise exr:trf-price-of-idling {level=2 kind=estimation}
**The price of idling.** Suppose both roads of a liver ran at once, and 1 mmol of glucose went round in each minute. This flow is invented. How many moles of phosphate would be split in a day for nothing? How much Gibbs energy is that, with 47 kJ for each mole? What part is it of the 10,000 kJ of an example day? First guess: more or less than a tenth?
:::

::: exercise exr:trf-no-double-bond {level=2 kind=context views=true}
**Change one atom group.** Draw pyruvate, $\ce{CH3-CO-COO-}$, and propanoate, $\ce{CH3-CH2-COO-}$. An enzyme joins CO₂ to the $\ce{CH3}$ of pyruvate. Show with arrows where a pair of electrons of a bond from C to H in this $\ce{CH3}$ can go in pyruvate. Why does the same idea fail for propanoate? And why could propanoate not become a partner with a phosphate on an enol?
:::

::: exercise exr:trf-can-both-be-true {level=2 kind=data}
**Can both be true?** Two students give numbers for the middle of the road in one cell at one moment. Anna: step 3 has −19.8 kJ/mol, and the enzyme of the way up has −27.6 kJ/mol. Ben: that is impossible, since the way up is the way down backwards, and the two must add up to zero.

1. Write both reactions and add them. What is the sum?
2. Splitting ATP gives −47.4 kJ/mol in this cell. Who is right?
3. Cem reads −19.8 and −35 kJ/mol for the same cell. What do you tell him?
:::

::: exercise exr:trf-from-two-alanine {level=2 kind=computation}
**From an amino acid.** Alanine gives its amino group away and becomes pyruvate. This costs no phosphate. Two alanine make one glucose. Write the books: carbon, phosphates and NADH. The two amino groups leave the body as one molecule of urea, and making it costs 4 phosphates (Chapter 9). How many phosphates does one glucose from alanine cost in all?
:::

::: exercise exr:trf-more-of-one {level=2 kind=computation}
**Ten times as much.** A yeast cell gets ten times as much of one enzyme, and its flux rises by 22 percent. Use the row of gates. What was the coefficient of this enzyme before? What is the largest flux that this enzyme could bring? What is its coefficient now?
:::

## Longer ones {#sec:trf-longer-ones}

::: exercise exr:trf-derive-sum {level=3 kind=derivation}
**The sum of the shares.** A row has $n$ steps with the resistances $R_1$ to $R_n$. One percent more of enzyme $i$ divides $R_i$ by 1.01.

1. Show that $C_i = R_i/(R_1 + \dots + R_n)$ for a small change.
2. Show that the coefficients add up to 1.
3. Now give the argument without any resistances. All enzymes grow by the factor 1.01 at the same time. What happens to each rate, to the amounts and to the flux? What does this say about the sum?
4. Where does the argument of part 3 use that the rates are in proportion to the enzymes? Name a case in which they are not.
:::

::: exercise exr:trf-derive-amp {level=3 kind=derivation}
**Why AMP shouts.** Take $K = 1$ in @eq:trf-adenylate. Write $T$, $D$ and $M$ for ATP, ADP and AMP. The store $N = T + D + M$ is fixed.

1. Show that $M = D^2/T$.
2. ADP grows by the factor $a$, and ATP falls to the share $b$ of its value. By which factor does $M$ grow? Test it with the numbers of @ex:trf-alarm.
3. When $D$ is small beside $T$, nearly all of the store is ATP. Show that $M$ is about $D^2/N$. How large is $M$ when $D$ is a tenth of $N$?
4. Can AMP ever be larger than ADP while $T$ is still larger than $D$? Give a reason from part 1.
:::

::: exercise exr:trf-twenty-steps {level=3 kind=derivation}
**Twenty equal steps.** A row has 20 steps with equal resistances.

1. How large is each coefficient? What can the best change of *one* enzyme bring?
2. A gene technologist gives the cell ten times as much of $k$ of the enzymes. Find the flux as a function of $k$, in units of the flux before.
3. How many enzymes need this for twice the flux?
4. Seven enzymes of the lower part of glycolysis were raised together in yeast, and the flux rose by 21 percent. What sum of their coefficients fits this, if each had been raised ten times? Say what you had to assume.
:::
