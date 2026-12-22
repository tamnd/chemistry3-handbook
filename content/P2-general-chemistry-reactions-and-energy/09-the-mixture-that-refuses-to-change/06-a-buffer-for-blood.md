---
title: A buffer for blood
---

**A lab on paper.** You need the tables below and a calculator with $\log_{10}$, and then graph paper or a spreadsheet. Two programs typed the tables from images of the pages, one after the other, and they agree. No person has compared them with the papers yet.

## The question

A hospital measures the pH of blood with an instrument. Such an instrument must first read a liquid whose pH is known. That liquid should have a pH near 7.4, and it should be as warm as a person. Can you write its recipe at a desk, with nothing but the equation of @sec:ratio-sets-ph?

The equation needs an acid with a $\mathrm{p}K_\mathrm{a}$ near 7.4, and in @fig:buf-pick-a-partner you find one: $\ce{H2PO4-}$ with its base $\ce{HPO4^2-}$. Roger Bates and S. F. Acree measured this pair in 1943 [@bates1943]. In 1961 Bates and two others made a standard for blood from it [@bower1961]. So you can plan with the older paper, and then open the younger one and see how well you did.

::: lab lab:buf-phosphate (Plan with 1943, test with 1961) {kind=data data=phosphate-buffers-nbs}

All the work is with numbers. You need no phosphate.

**Is it safe to forget the temperature?** @fig:buf-phosphate-pk2 shows the $\mathrm{p}K_\mathrm{a}$ of $\ce{H2PO4-}$ from 0 to 60 °C. It falls, stops near 45 °C, and climbs again. At 25 °C it is 7.198, at 35 °C 7.185, and at 40 °C 7.182. The number after the ± is 0.001 or 0.002 for each.

::: figure fig:buf-phosphate-pk2 {fig=p2-09-phosphate-pk2 width=1}
(a) The $\mathrm{p}K_\mathrm{a}$ of $\ce{H2PO4-}$ [@bates1943, Table 5]. The uncertainty is smaller than a dot. (b) How far it moves from its value at 25 °C, beside the ammonium ion of Chapter 8 [@bates1949, Table 3].
:::

**The mixtures.** Each kilogram of water holds $m_1$ of $\ce{NaH2PO4}$, the same amount of $\ce{NaCl}$, and $m_2$ of $\ce{Na2HPO4}$ [@bates1943, Table 8]. We chose eight of the sixteen.

| Mixture | $m_1$, mol/kg | $m_2$, mol/kg | pH at 25 °C | pH at 40 °C |
| --- | --- | --- | --- | --- |
| A1 | 0.09079 | 0.08961 | 6.634 | 6.603 |
| A3 | 0.05507 | 0.05435 | 6.711 | 6.680 |
| A4 | 0.03726 | 0.03678 | 6.766 | 6.735 |
| A5 | 0.03017 | 0.02977 | 6.793 | 6.766 |
| A11 | 0.018456 | 0.018122 | 6.854 | 6.832 |
| A6 | 0.010491 | 0.010354 | 6.921 | 6.808 |
| A14 | 0.008598 | 0.008442 | 6.940 | 6.918 |
| A16 | 0.004213 | 0.004137 | 7.003 | 6.982 |

**Your work.**

1. **The simple equation.** Which pH does it give for each mixture at 25 °C? How far is it from the measured one, at the top of the table and at the bottom?
2. **A constant that bends.** Turn the equation round, and compute $\mathrm{p}K' = \mathrm{pH} - \log_{10}(m_2/m_1)$ for each row. This is the $\mathrm{p}K_\mathrm{a}$ that the mixture seems to have.
3. **Count the crowd.** The ionic strength $I$ says how crowded a solution is with charge. For each kind of ion, multiply the molality by the square of its charge. Add these up, and take half of the sum. Show that here $I = 2m_1 + 3m_2$. Plot $\mathrm{p}K'$ against $\sqrt I$, and lay a line through the points. Do they lie on it?
4. **A better axis.** Compute $x = \sqrt I/(1 + 1.25\sqrt I)$ with four decimals, and plot $\mathrm{p}K'$ against $x$. Where does the line meet the axis?
5. **The warm column.** Do step 4 for 40 °C. One point does not belong to the others. Which one, and what do you do with it?
6. **The recipe.** The standard of 1961 holds \qty{0.008695}{mol} of $\ce{KH2PO4}$ and \qty{0.03043}{mol} of $\ce{Na2HPO4}$ in a kilogram of water, and no other salt. Write down the pH that you expect at 25 °C and at 38 °C. Between 25 and 40 °C take the way in proportion. Only then read on.

:::

## Where the two axes come from

An ion in a salt solution does not swim among equal neighbours. Around a minus ion there are a few more plus ions than minus ions. This cloud holds it a little lower in energy, and it holds an ion with two charges much more than an ion with one. When $\ce{H2PO4-}$ gives its proton away, its one charge becomes two. So the crowd helps it to give, and the acid gets stronger. A stronger acid has a lower $\mathrm{p}K'$. @fig:buf-ion-cloud shows the two clouds.

::: figure fig:buf-ion-cloud {fig=p2-09-ion-cloud width=1}
An ion with one charge and an ion with two, each in its cloud. A scheme, not to scale: the real cloud has no edge, it moves all the time, and the charge that it holds in all is the opposite of the charge of the ion. Water is left out.
:::

Peter Debye and Erich Hückel calculated how much. In a thin solution the shift grows with $\sqrt I$. In a thicker one the ions cannot come as near to each other as the thin formula believes, so the shift grows more slowly, and that is the work of the $1 + 1.25\sqrt I$. Bates and Acree took the 1.25 from a size that they gave to the ions [@bates1943, Table 4]. We do not derive it here, because it needs the electric energy of a cloud and the motion of its ions. You can test it with the ruler.

## Compare

Do your own work first. We computed these numbers from the printed tables with a small script. `fetch.py` in the folder of the data tests the tables against the formulas of the two papers.

- **The simple equation** says 7.19 for each of the eight, because the ratio is nearly one in all of them. The measured pH is lower by 0.19 at the bottom and by 0.56 at the top. An error of 0.56 means 3.6 times more $\ce{H3O+}$ than you planned.
- **A constant that bends.** $\mathrm{p}K'$ is 6.640 for A1 and 7.011 for A16.
- **Count the crowd.** Sodium counts $2m_1 + 2m_2$, chloride $m_1$, $\ce{H2PO4-}$ $m_1$, and $\ce{HPO4^2-}$ four times $m_2$. Half of this is $2m_1 + 3m_2$. Against $\sqrt I$ the points bend. The ends lie above the line and the middle lies below it, by up to 0.024. The line meets the axis at 7.088, and that is not the constant.
- **A better axis.** The points lie on a line within 0.002. It meets the axis at $7.198 \pm 0.001$, with the slope $-1.526$ (@fig:buf-phosphate-crowd). So eight mixtures, none of which has a pH near 7.19, tell you the constant of an empty solution. This is no independent test, because the authors found their 7.198 with cells of the same kind.
- **The warm column.** A6 lies 0.09 below the others. Its neighbours stand at 6.832 and 6.918, and 6.808 does not fit between them. At 25 °C the same mixture is on the line. With 6.898 it would fit, so we think that somebody wrote a 0 for a 9. But we cannot know. Leave the point out, and say so. Without it the axis gives 7.184, and the table of the constants has 7.182. With it you would get 7.145.

::: figure fig:buf-phosphate-crowd {fig=p2-09-phosphate-crowd width=1}
The $\mathrm{p}K_\mathrm{a}$ that eight mixtures seem to have at 25 °C, computed from [@bates1943, Table 8]. The numbers show where each line meets the axis. The open circle is the buffer for blood [@bower1961, Table 3].
:::

**The recipe.** Here is the test of all your work. The ratio is $0.03043/0.008695 = 3.500$, and its logarithm is 0.544. The ionic strength is $0.008695 + 3\times0.03043 = 0.1000$, so $x = 0.2266$. @fig:buf-count-the-crowd shows who makes the crowd.

::: figure fig:buf-count-the-crowd {fig=p2-09-count-the-crowd width=1}
The ions of the standard of 1961. The two charges of $\ce{HPO4^2-}$ count four times, so 28 percent of the ions give 61 percent of the ionic strength.
:::

| | 25 °C | 38 °C |
| --- | --- | --- |
| the simple equation | 7.742 | 7.728 |
| with the crowd of ions | 7.396 | 7.374 |
| measured in 1961 | 7.413 | 7.382 |

The simple equation misses by a third of a step (@fig:buf-recipe-test). For a doctor this would be useless, since healthy blood moves within a tenth of a step. The line of 1943 misses by 0.02 and by 0.01.

::: figure fig:buf-recipe-test {fig=p2-09-recipe-test width=1}
The table as a picture. The band is the healthy range of the blood, a tenth of a step.
:::

**Is a miss of 0.02 good or bad?** The authors promise 0.003, but only for a ratio between 0.5 and 2 [@bates1943]. You used it at 3.5, outside of their promise. And the two papers do not turn a voltage into a pH in the same way: to do that one needs a number for the chloride that nobody can measure by itself, and in 1961 they took another formula for it. They write that all reasonable formulas put a phosphate buffer with this ionic strength within 0.01 of the same pH [@bower1961, page 268]. So a part of the miss may come from there, and we cannot say how large it is.

**What your data rule out.** The book value 7.20 is not the pH of a mixture of equal parts. Not one of the sixteen mixtures has it. A $\mathrm{p}K_\mathrm{a}$ from a table is the constant of a solution with no crowd, and each real buffer stands to one side of it.

## Change one thing

- You want exactly 7.40 at 38 °C with the same ionic strength. Which ratio do you need? (We get 3.7. The simple equation says 1.6.)
- The same recipe with ammonia and ammonium: how far would its pH move from 25 to 38 °C? Read it off @fig:buf-phosphate-pk2 (b). Why is phosphate the better choice for a standard that has to work in a cold room and in a warm one?
- Somebody adds table salt to your finished buffer. No proton comes in and none goes out. Does the pH change, and in which direction?
