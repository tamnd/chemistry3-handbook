---
title: Summary
---

A mixture can swing, and no law is hurt. It needs three things, and they are on one page.

::: figure fig:osc-summary {fig=p4-14-summary-swing width=1}
What a swing needs: a place far from rest, something that helps itself, and a brake that comes late.
:::

- A closed mixture never comes back to a composition that it has left, and it never swings through its state of rest (@law:osc-no-crossing). But the amounts of hidden substances may rise and fall many times on the way down (@fig:osc-down-the-hill).
- In an oscillating reaction (@def:osc-oscillating-reaction) the fuel falls in each round. In a closed vessel the swing ages and dies. In a tank that is fed it can go on.
- In autocatalysis a product makes its own reaction faster (@def:osc-autocatalysis). The curve is a long S, and it is steepest when there is as much fuel as helper (@law:osc-steepest). A trace less at the start means a longer wait, and not a softer curve.
- The equations of Lotka (@law:osc-lotka) swing, with a loop for each start. They forget no push, and so they are a poor picture of a real mixture.
- A limit cycle (@def:osc-limit-cycle) is a loop that all ways near it approach. One push tells the two apart (@alg:osc-push-test).
- The model of Field and Noyes has a helper, a brake and a signal. With too little brake it rests, with too much it rests, and between them it swings (@ex:osc-oregonator).
- In a thin layer that nobody stirs, the swing runs as a wave. The pattern moves, and the liquid does not.
- To count rounds, choose a level away from the peaks and shoulders, and count the gaps and not the crossings (@ex:osc-five-runs). Five runs of one mixture gave 5.7 ± 0.4 s.

## The formulas and their limits

| Formula | Number | It holds when |
| --- | --- | --- |
| $\mathrm{d}G/\mathrm{d}t < 0$ | @eq:osc-only-down | closed vessel, constant temperature and pressure, something reacts |
| $b/a = (b_0/a_0)\,\mathrm{e}^{kc_0t}$ | @eq:osc-s-curve | the one step $\ce{A + B -> 2B}$, well mixed |
| $t_\mathrm{s} = \ln(a_0/b_0)/(k c_0)$ | @eq:osc-steepest | the same, with less B than A at the start |
| $x - \ln x + y - \ln y$ stays | @eq:osc-loop-number | the equations of Lotka with $k_1a = k_3$; no real mixture |
| two equations of the model | @eq:osc-oregonator | a model with a fast brake; it gives the reason and not the numbers |

## Symbols

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $a$, $b$ | concentrations of fuel and helper | mol/L |
| $c_0$ | $a_0 + b_0$, the sum that stays | mol/L |
| $t_\mathrm{s}$ | the steepest moment | s |
| $x$, $y$ | two hidden substances, in parts of their place of rest | none |
| $x$, $z$ | helper and signal in the model of Field and Noyes | none |
| $\tau$ | time in the model | none |
| $f$ | how much new brake the signal makes | none |
| $\varepsilon$, $q$ | two small numbers of the model | none |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Why may a hidden substance swing, and a whole mixture not? (@sec:osc-read-again)
2. When is an autocatalytic reaction fastest? (@sec:osc-steepest)
3. What does a mixture of Lotka do after a push, and what does a limit cycle do? (@sec:osc-one-push)
4. Why must the brake come late? (@sec:osc-in-words)
5. Why do two rings in a dish put each other out? (@sec:osc-rings)
6. Twelve crossings of a level: how many rounds is that? (@sec:osc-record)
