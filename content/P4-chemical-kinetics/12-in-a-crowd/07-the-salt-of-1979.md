---
title: The salt of 1979
---

**A lab on paper.** You need a calculator or a spreadsheet, and squared paper. A program took the numbers from the text of a scanned page, and it compared them with the picture of the page. No person has done so yet.

## The question

Persulfate ions and iodide ions react in water:
$$ \ce{S2O8^2- + 2I- -> 2SO4^2- + I2}. $$
The slow step is one between one persulfate and one iodide ion. So the product of the charges is $(-2)(-1) = +2$, and salt should make it faster, with a slope that you know. In 1979 Ahmed, Uddin and Jafri printed a table with potassium chloride as the salt. They found a straight line, and they wrote that this *proved* the law [@ahmed1979, page 128]. The slope of the line is not in their paper. *Do you agree with them?*

::: lab lab:cro-salt-of-1979 (A straight line with the wrong slope) {kind=data data=salt-1979}

All the work here is with numbers.

**The table.** $I$ is the ionic strength in mol/L. The constant $k$ is in $10^{-3}$ per minute, as the paper has it. Iodide was there with 0.2 mol/L, forty times as much as persulfate, so the order is one. The first row is without added salt.

| $I$ | 25 °C | 30 °C | 35 °C | 40 °C |
| ----- | ----- | ----- | ----- | ----- |
| 0.215 | 1.08 | 1.51 | 1.97 | 2.71 |
| 0.27 | 1.30 | 1.80 | 2.40 | 3.31 |
| 0.37 | 1.64 | 2.19 | 2.85 | 3.85 |
| 0.47 | 2.11 | 2.75 | 3.47 | 4.47 |
| 0.57 | 2.51 | 3.23 | 3.93 | 5.01 |
| 0.70 | 2.88 | 3.55 | 4.36 | 5.31 |
| 0.85 | 3.94 | 4.67 | 5.49 | 6.46 |
| 1.05 | 5.43 | 6.16 | 6.92 | 7.94 |

**Your work.**

1. **A guess first.** The law has the slope $1.02 \times 2 = 2.04$. Will the points have a larger slope, a smaller one, or none?
2. **The line.** For 25 °C compute $\sqrt I$ and $\lg k$ for the eight points. Draw them. Is it a line? Take its slope.
3. **The uncertainty.** Estimate the scatter of the points round your line. Can the slope be 2.04?
4. **The other form.** Draw $\lg k$ against $\sqrt I/(1 + \sqrt I)$. Is this line straighter or less straight? What is its slope now?
5. **The other temperatures.** Do step 2 for 40 °C. A law of charges should hardly change over 15 degrees. Does this slope change?
6. **The hill.** Take the first row and the last row. Draw $\ln k$ against $1/T$ for both, and get two activation energies.
7. **Your verdict.** Write three sentences. What do these points show? What do they not show? What would you measure next?

:::

## Compare

Do your own work first. These are our numbers.

- **The line.** At 25 °C it is a good one. The slope is $1.22 \pm 0.03$, and the points scatter by about 0.02 in $\lg k$, which is 4 percent in $k$. The farthest one lies 0.03 off. For the line itself, no number is out of place (@fig:cro-salt-1979).
- **The uncertainty.** The law says 2.04, and the measured slope is 25 standard uncertainties away from it. No scatter explains this.
- **The other form.** Against $\sqrt I/(1 + \sqrt I)$ the slope is 3.6, now *above* 2.04, and the points scatter nearly twice as much. So one form is too steep and the other too flat, and between the two you could get any answer that you wish.
- **The other temperatures.** The slopes are 1.22, 1.05, 0.93 and 0.77 at 25, 30, 35 and 40 °C. In 15 degrees a third of the slope is gone. The 1.02 in the law grows a little with the temperature, by a few percent. So charges on thin clouds do not do this.
- **The hill.** In the first row $E_\mathrm{a}$ = 47 kJ/mol, and in the last row 20 kJ/mol. (The paper prints 51.4 and 20.3. We do not get the 51.4 from its own table.) Potassium chloride that "takes no part" has taken away more than half of the activation energy.

**What the data rule out.** That the law of thin solutions holds here. They also rule out that potassium chloride is idle.

**What they cannot tell.** They do not contradict the law, because the law is for $I$ up to 0.1 and the smallest $I$ here is twice that. They do not tell you what the salt does. A potassium ion may stand between the two minus ions and hold them together. In 1964 another group found for the same reaction that the *kind* of the added ion counts at high concentrations [@perlmutter1964]. The table of 1979 has one salt only, so it cannot say.

::: pitfall pit:cro-straight-line (A line that is straight is not a law that holds)
Eight points, four temperatures, four straight lines. Whoever looks only at the straightness says "the law is proved", and that is what the paper says. Two more questions help. Is the *slope* the one that the law gives? And do the points lie in the *range* where the law is meant? A straight line passes the first look, because over a short range nearly each smooth curve is one.
:::

What would you measure next? The same reaction at 0.002 to 0.05 mol/L, where the law must hold or fall. And then the same $I$ with sodium chloride in place of potassium chloride. If the charges do it, nothing changes. If the potassium ion does it, you see it at once.
