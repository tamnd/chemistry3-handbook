---
title: Summary
---

Cover the right side of @fig:cta-summary-tree. Which number answers which question?

::: figure fig:cta-summary-tree {fig=t3-03-summary-tree-of-metrics width=1}
Five questions, five numbers. The last line has no number, and it is the reason for the rest of the volume.
:::

- *One account.* What goes in is product or waste, for each batch and each plant (@eq:cta-in-out).
- *A loss by the plan.* The atom economy is the share of the reagents that has a place in the product. It is computed and never measured (@def:cta-atom-economy).
- *One formula on the right side means 100 percent.* Additions and rearrangements are thrifty by birth (@sec:cta-four-kinds).
- *Three cuts.* Excess, atom economy and yield multiply to the reaction mass efficiency (@prop:cta-three-factors).
- *The heap.* E is the waste for one kilogram. Times the tonnes of a year it gives the heap (@def:cta-e-factor).
- *One more.* PMI is $E + 1$, when both count the same things (@thm:cta-pmi-is-e-plus-one).
- *Say what you counted.* One batch had an E of 1.2, 2.6, 27.6 and 40.2 (@ex:cta-one-batch).
- *Bins add.* First count each step for one kilogram of the last product (@thm:cta-steps-add).
- *Mass is blind.* It knows neither poison nor heat (@sec:cta-mass-is-blind).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------------------ | ------------ | ------------------------------ |
| $\mathrm{AE} = n_\mathrm{P} M_\mathrm{P}/\sum_i n_i M_i$ | @eq:cta-atom-economy | the equation is balanced; for a road add the equations first |
| $\mathrm{RME} = \frac{m_\mathrm{eq}}{m_\mathrm{in}} \times \mathrm{AE} \times Y$ | @eq:cta-three-factors | solvent and water are not counted |
| $E = m_\mathrm{waste}/m_\mathrm{P}$ | @eq:cta-e-factor | always; it is a definition, with its words |
| $E = 1/\mathrm{RME} - 1$ | @eq:cta-e-and-rme | one step, reagents only |
| $\mathrm{PMI} = E + 1$ | @eq:cta-pmi-e | both count the same things |
| $E = E_1 m_1 + \ldots + E_k m_k$ | @eq:cta-steps-add | each $m_i$ belongs to one kilogram of the last product |

## What goes wrong

| What one says | What is right |
| ------------------------------ | ------------------------------------------ |
| "95 percent yield, so nearly no waste." | It depends on the equation (@sec:cta-good-yield). |
| "We measured the atom economy." | It is computed (@sec:cta-share). |
| "E is 5 and 5, so 10." | Weigh each step for the last product (@ex:cta-two-steps). |
| "Our E is 3." | With or without solvent and water? (@sec:cta-one-day) |
| "A small E, so a clean process." | Little mass. What is it? (@sec:cta-mass-is-blind) |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| AE | atom economy, a share | @eq:cta-atom-economy |
| $Y$ | yield, a share | @def:yld-yield |
| RME | reaction mass efficiency, a share | @eq:cta-rme |
| $E$ | E factor, kg of waste for 1 kg of product; no energy | @eq:cta-e-factor |
| PMI | process mass intensity, kg that go in for 1 kg of product | @eq:cta-pmi |
| $m_i$ | kg of product $i$ that are made for 1 kg of the last one | @thm:cta-steps-add |
| $Q$ | unfriendliness, a proposal and no measurement; no heat | @sec:cta-mass-is-blind |

## Six questions for tomorrow

1. Which number can you compute before anybody has bought a flask?
2. Why does a perfect yield not empty the bin?
3. Two firms print 40.2 and 41.2 for one plant. Who is right?
4. Why does one add bins, and not what goes in?
5. How can a firm make its E smaller without a gram less waste?
6. Name a process with a small E that you would not want beside your house.
