---
title: One Table of 1869
---

**A lab on paper.** You need a pencil, a ruler and a pocket calculator. The readings are Table I of Andrews [@andrews1869]. Programs typed them two times from the scan. No person has compared them with the page or done the lab yet.

## The question

Andrews had a glass tube, a screw and a scale. How well did he find the pressure at which carbon dioxide boils at 13 °C?

Before you start, write down a guess: he is wrong by about ______ percent.

::: lab lab:fug-andrews (The first corner of the line) {kind=data data=P3/andrews-1869 materials=none}

**What you know.** The volume has a unit of its own. The gas filled 17,000 parts at 0 °C and 1 atm, and there one mole has 22.26 L. The temperature is 13.1 °C. $R = 0.083145$ L bar/(mol K), and 1 atm is 1.01325 bar. The readings are in @fig:fug-andrews-table.

::: figure fig:fug-andrews-table {fig=p3-08-lab-andrews-table width=1}
Fourteen readings at 13.1 °C: the pressure on the air gauge and the volume of the carbon dioxide in parts.
:::

**Your work.**

1. Plot the readings, the volume to the right and the pressure up. Mark the two corners.
2. Read the pressure at the first corner. Turn it into bar.
3. Compute the molar volumes at the two corners. By which factor does the substance shrink on the flat piece?
4. Which volume would an ideal gas have at the first corner? Compute $pV_\mathrm{m}/(RT)$ of the real one.
5. The pressure was read from a tube with air, and Andrews took air for an ideal gas. At 11 °C and this pressure air takes only 0.985 of the ideal volume. In which direction is his pressure wrong? Correct it.

:::

## Compare

- **Step 1.** The first corner lies between 48.76 and 49.00 atm, at a volume of about 220. The second corner is near 38.5.
- **Step 2.** 48.89 atm is 49.54 bar.
- **Step 3.** $220.3/17{,}000 \times 22.26 = 0.2885$ L/mol, and $38.5/17{,}000 \times 22.26 = 0.0504$ L/mol. The factor is 5.7. The tables of today have 5.57 [@nistgas2026].
- **Step 4.** $RT = 0.083145 \times 286.25 = 23.80$ L bar/mol. An ideal gas would have $23.80/49.54 = 0.480$ L/mol. So the number is $0.2885/0.480 = 0.60$. The gas is 40 percent smaller than the law says, a moment before the first drop.
- **Step 5.** He wrote the pressure that an *ideal* gas would need for the volume of his air. Real air is smaller at the same pressure, so it needs less pressure for this volume. The true pressure is $0.985 \times 48.89 = 48.1$ atm.

The tables have 47.95 atm. So Andrews reads 2.0 percent too high, and after the correction for air only 0.4 percent. He knew of this error. He had no good numbers for air, so he left his pressures as they were and said so. That is how you help a reader who comes later: do not hide the raw number.

## Change one thing

- Along the flat piece his pressure climbs from 48.89 to 50.15 atm. The gas had one part of air in 500 parts. At the reading with the volume 46.3 most of the carbon dioxide is liquid. Use the lever to find the share of the carbon dioxide that is still gas. If all the air is in it, which share of this gas is air?
- At 21.5 °C the tables of today put the first corner at 59.3 bar and 0.213 L/mol. Compute $pV_\mathrm{m}/(RT)$ there. Is the gas nearer to ideal than at the first corner of 13.1 °C, or further away?

The first answer: $(46.3-38.5)/(220.3-38.5) = 0.043$ is gas, and $0.002/0.045$ of this gas is air. That is more than 4 percent, so the air adds a pressure of its own. The second answer: 0.52. It is further away from 1, because this corner lies closer to the critical point.
