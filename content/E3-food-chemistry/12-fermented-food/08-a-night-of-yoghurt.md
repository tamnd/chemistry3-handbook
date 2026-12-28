---
title: A Night of Yoghurt
---

A pen draws a line on paper while everybody sleeps. In the morning there is a curve and a vat of yoghurt. When did the milk set? And why did the pen go steeply down at three o'clock and hardly at all at seven?

::: lab lab:mbc-a-night-of-yoghurt (Read the night from a curve) {kind=data data=none}

**What was done.** Nothing was done. We looked for an open record of the milk of cows and did not find one. So this one is invented, with small steps up and down as a real pen has them. Its form follows the three points of @fig:mbc-ph-of-setting-milk. The page does not say how warm the milk was or how much of the starter was put in, because this is a record to read and no recipe.

**The record.**

| Hours | pH | | Hours | pH |
| ------------ | ------------ | --- | ------------ | ------------ |
| 0 | 6.60 | | 4.5 | 4.84 |
| 1 | 6.55 | | 5 | 4.62 |
| 2 | 6.31 | | 5.5 | 4.49 |
| 3 | 5.78 | | 6 | 4.40 |
| 3.5 | 5.45 | | 7 | 4.30 |
| 4 | 5.12 | | 8 | 4.26 |

**A second table.** It says how much lactic acid is in the milk at four of these hours. The numbers come from the model of @fig:mbc-buffer and are not measured.

| Hours | 3 | 4 | 5 | 8 |
| -------------------- | ------ | ------ | ------ | ------ |
| Lactic acid, mmol/L | 36 | 67 | 100 | 141 |

**Your work.**

1. **Guess.** Look at the first table only. In which hour did the bacteria make the most acid?
2. **Draw.** Put the twelve points on squared paper, the hours to the right and the pH up. Draw a smooth line through them.
3. **Find the hour.** Heated milk begins to set near pH 5.13 [@ahmadi2024]. At pH 4.6 the casein has no charge in total. Read the two times from your line.
4. **Compute.** Which share of the lactic acid is unsplit at 3, 4, 5 and 8 hours? Use @eq:mbc-unsplit with $\mathrm{p}K_\mathrm{a} = 3.86$.
5. **Multiply.** Take each share times the lactic acid of the second table. How many mmol/L are unsplit?
6. **Look at the end.** By how much does the pH fall from hour 3 to hour 4, and from hour 7 to hour 8? Give two reasons why the curve gets flat. The second table and your answer to step 5 have one each.

:::

## Compare

Do your own work first. These are our numbers.

- **The steepest part** is from hour 3 to hour 4. The pH falls by 0.66 there. But this is not the hour with the most acid. The second table has 31 mmol/L more from hour 3 to hour 4, and 33 mmol/L more from hour 4 to hour 5, when the pH falls by only 0.50. So the pH is no even ruler for acid. If you guessed from the first table that hour 3 to 4 made the most, you were near, but not right.
- **The setting.** Between 3.5 and 4 hours the line goes through 5.13. We read 4.0 hours. It goes through 4.6 between 5 and 5.5 hours, and we read 5.1 hours. So the milk took about one hour to get from the first weak net to the point without charge.
- **The unsplit share** is 1.2 % at 3 hours, 5.2 % at 4 hours, 15 % at 5 hours and 28 % at 8 hours.
- **The unsplit acid** is 0.43, 3.5, 15 and 40 mmol/L. All of the lactic acid grew four times from hour 3 to hour 8. The unsplit part grew more than ninety times.
- **The end.** From hour 7 to hour 8 the pH falls by 0.04 only. One reason is the bacteria. The unsplit acid gets into them, and they make less: from hour 3 to hour 4 there were 31 mmol/L more, and from 5 to 8 there were 41 in three hours, or 14 in each. The other reason is the acid itself. Near its $\mathrm{p}K_\mathrm{a}$ more of it stays unsplit, so each new molecule sets less H⁺ free.

**What the data rule out.** They rule out that the acid came at an even pace. And they rule out that the milk set only when the work was over, because the pH went on falling for hours after 5.13.

**What they cannot tell.** They cannot tell whether the sugar was used up, for a flat curve looks the same in both cases. @sec:mbc-how-much-acid needs another measurement for that, the lactose that is left. And no pH tells which bacteria were at work. That is why a dairy also counts them.

No person has done this lab with the chapter in hand yet. A program made the record, and it computed the numbers above.
