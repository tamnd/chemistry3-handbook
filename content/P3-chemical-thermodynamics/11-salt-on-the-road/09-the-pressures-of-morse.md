---
title: The Pressures of Morse
---

**A lab on paper.** You need a pencil and a pocket calculator with $\ln$. The pressures are from the book that Harmon Northrop Morse published in 1914 [@morse1914]. No person has done the lab yet.

## The question

Three formulas compute an osmotic pressure. The first one takes the moles in a litre of *solution*, the second one the moles in a kilogram of *water*, and the third one the freezing point. Which of them can you trust, and up to which strength?

Before you start, write down a guess. For 1 mol of sugar in 1 kg of water at 25 °C the formula $cRT$ is wrong by about ______ percent.

::: lab lab:osm-morse (Thirty strengths and three formulas) {kind=data data=P3/morse-1914 materials=none}

@fig:osm-lab-morse is a page of his table, for three of his twelve temperatures. At 80 °C he has values for the three strongest solutions only.

::: figure fig:osm-lab-morse {fig=p3-11-lab-morse-page width=1}
Osmotic pressures of cane sugar in atm. The first column has the moles of sugar in 1 kg of water. The second has the volume of the solution for 1 kg of water at 0 °C. The third has the lowering of the freezing point. Data: [@morse1914].
:::

**Your work.**

1. Compute $c$ for 0.1, 0.5 and 1.0 mol/kg from the volumes in the second column.
2. Compute $\Pi = cRT$ in atm for these three at 0 and 25 °C. Use $R = 0.08206$ L atm/(mol K).
3. Compute the second formula, $\Pi = b\,RT$ with $b$ in the place of $c$. It takes 1 kg of water as if it were 1 L of solution.
4. Compute the third one from the freezing points. For small lowerings $-\ln a_\mathrm{w} = 0.00969\,\Delta T/\mathrm{K}$, and $\Pi = -\frac{RT}{V_\mathrm{m}}\ln a_\mathrm{w}$ with $V_\mathrm{m} = 0.01807$ L/mol.
5. Divide each measured value by $bRT$. Do it for 0.8, 0.9 and 1.0 mol/kg at all three temperatures. What happens at 80 °C?

:::

## Compare

- **Step 1.** 0.0980, 0.4533 and 0.8287 mol/L.
- **Step 2 and 3.** The table has all values in atm.

| $b$, mol/kg | 0.1 | 0.5 | 1.0 |
| --- | --- | --- | --- |
| 0 °C: $cRT$ | 2.20 | 10.16 | 18.57 |
| 0 °C: $bRT$ | 2.24 | 11.21 | 22.41 |
| 0 °C: from the ice | 2.34 | 11.8 | 24.8 |
| 0 °C: measured | 2.462 | 11.895 | 24.826 |
| 25 °C: $cRT$ | 2.40 | 11.09 | 20.27 |
| 25 °C: $bRT$ | 2.45 | 12.23 | 24.47 |
| 25 °C: from the ice | 2.56 | 12.9 | 27.1 |
| 25 °C: measured | 2.634 | 12.943 | 27.053 |

- **Step 4.** The rows "from the ice" are within 1 percent of the measured ones for 0.5 and 1.0 mol/kg. At 0.1 mol/kg they are 3 to 5 percent lower.
- **Step 5.** The ratios:

| $b$, mol/kg | 0.8 | 0.9 | 1.0 |
| --- | --- | --- | --- |
| 0 °C | 1.086 | 1.096 | 1.108 |
| 25 °C | 1.086 | 1.096 | 1.106 |
| 80 °C | 0.995 | 0.994 | 0.994 |

The formula with $c$ is the worst one, and it is the one in most books. The formula with $b$ is better, by luck more than by reason: it leaves out one correction and gets another one for nothing. The freezing point needs no rule for thin solutions at all.

Why does 0.1 mol/kg not agree with the ice? A lowering of 0.195 K is hard to read, and one hundredth of a kelvin is already 5 percent. The pressure at 0 °C is doubtful too. Morse put this one number into brackets, because it does not fit the others [@morse1914]. So the gap does not tell you which side is wrong.

The third table has the surprise. From 0 to 25 °C the ratio stays. So the pressure grows with $T$ as that of a gas does, and Morse says this in his book. Then the ratio falls, and at 80 °C all three strengths have a ratio of nearly 1. He thought that sugar holds water in a hydrate, which falls apart on warming [@morse1914]. In our words: at 80 °C the corrections cancel. We do not know whether the cells had a share in it.

## Change one thing

- Compute $cRT$ for 1.0 mol/kg at 80 °C. By how many percent does it miss the measured 28.818 atm?
- Someone reads "0.8287 mol in a litre" and mixes 283.7 g of sugar with 1 L of water. Which molality is this, and is the pressure higher or lower than wanted?

The answers. $cRT$ is 24.0 atm, 17 percent too low. The mixture has 0.829 mol/kg and not 1.0, so its pressure is about a fifth lower, near 22 atm at 25 °C.
