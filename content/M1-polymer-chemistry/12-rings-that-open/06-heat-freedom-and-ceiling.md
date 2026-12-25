---
title: Five lactones and their ceilings
---

**A lab on paper.** You need this page, squared paper and a calculator. The numbers are from two reviews that everybody can read. A program copied them from the text of the pages and not from a picture.

## The question

A ring with more strain has a higher ceiling. This sounds right, and for rings with only carbon atoms it was a good rule. Is it a law? Take four rings of the same size and of the same kind and look.

All four are lactones with a ring of six. They differ only in what hangs on the ring: nothing, one CH₃ group in one of two places, or a tail of five carbon atoms. A fifth lactone, with a ring of five, stands beside them for comparison.

Before you begin, write down a guess. Which of the rings has the highest ceiling, the one that gives off the least heat or the one that gives off the most?

::: lab lab:rop-strain-and-ceiling (Five lactones and their ceilings) {kind=data data=rings-and-ceilings}

**The numbers.** All of them are for 1 mol/L. The first four rows are from a review of 2016 [@olsen2016thermodynamic], the last one from a review of 2025 [@monomerdesign2025].

| Lactone | On the ring | $-\Delta H$, kJ/mol | $-\Delta S$, J/(mol K) | ceiling, °C |
| ------------------------ | ------------ | ------------ | ------------ | ------------ |
| δ-valerolactone | nothing | 12.2 | 28.6 | 155 |
| δ-caprolactone | CH₃ beside the O | 13.8 | 41.3 | 62 |
| β-methyl-δ-valerolactone | CH₃ far from the O | 13.8 | not in the text | 34 |
| δ-decalactone | C₅H₁₁ beside the O | 20 | 62.5 | 46 |
| γ-butyrolactone (ring of five) | nothing | 5.4 | 39.6 | not in the text |

**Your work.**

1. **Look at the heat alone.** Plot the ceiling of the four lactones with a ring of six against $-\Delta H$ in @fig:rop-lab. Is there a rule?
2. **Compute.** Find $T_\mathrm{c} = \Delta H/\Delta S$ for the three rings that have both numbers. Do you get the ceilings of the table?
3. **The missing entropy.** Which $\Delta S$ must β-methyl-δ-valerolactone have?
4. **The missing ceiling.** Where is the ceiling of γ-butyrolactone at 1 mol/L?
5. **What if.** Give every ring the entropy of δ-valerolactone. Where would its ceiling be? How many degrees does the freedom take away?
6. **Judge.** What does a tail on the ring do to the heat, and what to the freedom? Which of the two wins?

:::

::: figure fig:rop-lab {fig=m1-12-datalab-square width=1}
The paper for your points. The heat stands below and the ceiling at the left.
:::

## Compare

Do your own work first. These are our numbers.

- **The heat alone.** There is no rule. The ring with the least heat has the highest ceiling. The ring with the most heat has one of the lowest.
- **Compute.** 427, 334 and 320 K, or 153, 61 and 47 °C. The table has 155, 62 and 46 °C. The small differences come from rounded numbers.
- **The missing entropy.** $13800/307.15 = 44.9$ J/(mol K), with a minus sign. This is a little more than for its sister with the CH₃ group beside the oxygen atom.
- **The missing ceiling.** $5400/39.6 = \qty{136}{K}$, or −137 °C. Nothing would move at this temperature. So nobody grows this ring from a solution of 1 mol/L. One takes it nearly pure.
- **What if.** The five ceilings would be 153, 209, 209, 426 and −84 °C. For δ-decalactone the extra loss of freedom costs 380 degrees.
- **The judgement.** A tail makes the ring more strained, and the heat goes up. But the loss of freedom goes up faster, and the freedom wins.

Why should a tail cost freedom? In the free ring the tail can swing in all directions. In the chain it stands beside other units and is in their way, and they are in its way. The authors of the review say it in this manner: the higher order in the chain finally outweighs the strain.

::: pitfall pit:rop-two-numbers (Two rings of eight)
The same thing happens with the cyclooctenes of @sec:double-bonds-change-partners. With a fused ring of four atoms the strain is 20.5 kJ/mol and the ceiling is 335 °C. With one of five atoms it is 22.2 kJ/mol and 614 °C. If strain were the whole heat, and the entropy were equal, then 8 percent more strain would give 8 percent more ceiling in kelvin. It is 46 percent. So never compute a ceiling from a strain alone.
:::

**What the data rule out.** That the strain orders the ceilings, even within one family of rings.

**What they cannot tell.** How good the numbers are. The review gives no errors in its text. Step 2 gives its ceilings back within two degrees, so they were probably computed from the same heats and entropies. Then this step tests our reading of the table and not nature. A real test would be a flask in which somebody looks for the last chain.
