---
title: Where to spend an afternoon
---

You have the budget, and now you have a free afternoon. You would like to know the density of your water better than to 2.6 percent. What do you do with the time?

Many people fill the cup again and again, because that is what one does in a laboratory. Others look for a better scale. Before you do either, ask the budget. It can tell you what each change will bring, and it asks for no work at all.

## Try it on paper first {#sec:bud-ask-first}

Take a change, put its new number into the table, and add the squares again. The test at the beginning of the chapter was such a change. A balance that is ten times better makes the second line fall from 1.15 to 0.12 percent. The total goes from 2.62 to 2.35 percent. Hardly smaller at all: that was the right answer, and it belongs to an instrument that costs more than your bicycle.

Here are five ways to spend the afternoon. The minutes are our guesses.

| What you do | Minutes | The line that changes, percent | New total, percent |
| ---------------------------------------- | --- | ------------------ | ----- |
| measure the temperature of the water to 0.3 °C | 5 | temperature 0.04 to 0.003 | 2.62 |
| fill 20 times and not 5 times | 15 | hand 0.43 to 0.22, steps 0.08 to 0.02 | 2.59 |
| test the scale with ten coins | 10 | scale 1.15 to 0.15 | 2.36 |
| borrow a balance that is ten times better | 60 | scale 1.15 to 0.12 | 2.35 |
| take ten syringes of ten makers, one fill each | 60 | marks 2.31 to 0.73, hand 0.43 to 0.30 | 1.40 |

@fig:bud-cost-and-gain draws the same five as points. A change is good when its point lies low and on the left.

::: figure fig:bud-cost-and-gain {fig=f3-05-cost-and-gain width=0.9}
Five ways to spend an afternoon: the work, and the total that is left. The dashed line is the total of today. The three points at the top cost time and bring next to nothing. The minutes are guesses.
:::

The last row needs a word. Ten makers do not put their marks in the wrong place in the same way, or so we hope. Then their errors scatter, and the mean of ten has a tenth of the square. If they all buy their barrels from one factory, the line stays at 2.31, and you have bought nine syringes for nothing.

## Ten coins {#sec:bud-ten-coins}

Two rows of the table end at nearly the same place. One needs a balance that you do not have, and the other needs ten coins.

Ten new coins of one euro have a mass of 75.2 g (@sec:what-repeating-cannot-do). The 2000 coins of that section scatter by 0.03 g each, so ten of them are good to 0.1 g, or 0.14 percent. The steps of the display add 0.05 percent. Together that is 0.15 percent. This beats our guess of ±2 percent by far.

Now put them on the scale. In our simulated run it shows 76.3 g (@fig:bud-ten-coins). That is more than it should show, by the factor
<!-- chb:allow U003 a factor without a unit -->
$$ \frac{76.3}{75.21} = 1.0145. $$

::: figure fig:bud-ten-coins {fig=f3-05-ten-coins width=0.95}
Ten coins on the scale of the opening. The scale shows 1.45 percent more than is there. This is inside the limits of our guess (the flat block), and now we know the place. The display is simulated.
:::

So the scale does show too much, and the second answer of the vote was not wrong either. Divide by the factor, and the density of the water becomes
$$ \rho = \frac{\qty{1.015}{g/mL}}{1.0145} = \qty{1.001}{g/mL} \pm \qty{0.024}{g/mL}. $$

Look at what the ten minutes did. The number moved from 1.015 to 1.001, and that is most of the way to the table. The ± went from 0.027 to 0.024 and is hardly better. Both are right. You removed a large part of the error that you had, and you still cannot know this, because the marks may be off by 4 percent as before. If you did not have the table, the water could not tell you.

One more thing goes into this without a word. The coins have 75 g and the water had 51 g. We have assumed that the scale is wrong by the same factor at both. @sec:tru-offset-or-factor has the test for that.

## Let the largest line cancel {#sec:bud-cancel}

The marks have 2.31 percent, and no work on the scale can bring the total below that. Must you live with it?

Not if you change the question. Suppose you want to know the density of salt water. Take the same syringe, the same marks and the same scale, and do the five fills a second time. If the mark lets 2 percent too much water in, it lets 2 percent too much salt water in. Divide one display by the other, and the mark is gone:
<!-- chb:allow U003 the ratio of two displays has no unit -->
$$ \frac{\rho_\mathrm{salt}}{\rho_\mathrm{water}} = \frac{D_\mathrm{salt}}{D_\mathrm{water}}. $$ {#eq:bud-ratio}

The factor of the scale goes the same way, and so does the push of the air, nearly. What stays is what changes from one cup to the next: the hand and the steps, once for each cup. You see it in @fig:bud-salt-over-water.

::: figure fig:bud-salt-over-water {fig=f3-05-salt-over-water width=0.95}
Two cups, filled with one syringe on one scale. Whatever the marks and the scale do wrong, they do to both. Displays: simulated.
:::

::: example ex:bud-salt (Salt water in the same syringe)
A salt solution has been made from 50 g of table salt and 950 g of water. Five fills of the syringe show 52.5 g, where the water showed 50.7 g (both simulated). What is its density?

*The value.* The table gives 0.9982 g/mL for water at 20 °C, so
$$ \rho_\mathrm{salt} = \frac{52.5}{50.7} \times \qty{0.9982}{g/mL} = \qty{1.034}{g/mL}. $$

*The budget.* One cup has the hand with 0.43 percent and the steps with 0.08, together 0.44. There are two cups, and the squares add: $\sqrt{2} \times 0.44 = 0.62$ percent, or 0.006 g/mL. The marks do not appear.

*The test.* Measured values for salt water exist in long tables. Between two lines of such a table we find 1.0340 g/mL for this solution at 20 °C [@pitzer1984, Table A-15]. That we hit it so well is luck. With this budget we could have been off by 0.006.
:::

From 2.62 to 0.62 percent, with the same syringe, the same scale and a pinch of salt (@fig:bud-before-and-after). No row of the table above comes near this.

::: figure fig:bud-before-and-after {fig=f3-05-before-and-after width=0.9}
The budget of one density, and the budget of a comparison with water. Two lines have left the table, and the hand rules now.
:::

What did it cost? You no longer measure a density from nothing. You measure how much denser one liquid is than another, and somebody else has measured the water for you. This is how much of good chemistry is done: next to the unknown sample stands a known one, and both go through the same hands.

And what does *not* cancel? Whatever treats the two liquids in different ways. Oil clings to the wall of the syringe, and water does not cling as much. Warm salt water against cold water brings the temperature back. So the second liquid should be as similar to the first as you can get it, and it should be measured on the same day.

## Not only for syringes {#sec:bud-vinegar}

::: example ex:bud-vinegar (What to repair in a titration)
In Volume P2 you found 5.01 g of ethanoic acid in 100 mL of vinegar, with five lines in the budget (@sec:how-much-acid-is-in-the-vinegar). In percent they are: burette 0.24, pipette 0.24, vinegar 0.20, flask 0.10, and the label on the sodium hydroxide 0.50. Together this is 0.64 percent. What should the laboratory buy?

- *A burette that is twice as good.* The first line falls to 0.12, and the total to 0.61.
- *A flask that is twice as good.* The total stays at 0.64.
- *Sodium hydroxide that is known to 0.2 percent.* The total falls to 0.45.
:::

The burette is what everybody looks at during a titration. The bottle stands behind it on the shelf, and it has 60 percent of the whole. @fig:bud-vinegar-budget puts the three offers side by side.

::: figure fig:bud-vinegar-budget {fig=f3-05-vinegar-budget width=0.95}
The five lines of the titration in Volume P2, and the total after each of three improvements.
:::

There is a rule in all this, and it is short. *Work on the largest line, or change the question so that it cancels.* All other work is exercise.

::: check chk:where-to-spend-an-afternoon
1. A budget has the lines 2, 1 and 1 percent. You can halve one of them. Which one, and what is the total before and after?
2. Your scale shows 3 percent too little, always. You compare the mass of an apple in the morning with its mass in the evening. By how much is the ratio of the two wrong?
3. Why should the salt water and the water have the same temperature, although the temperature had the smallest line of all in the first budget?
4. In the row with ten syringes the hand has 0.30 percent. Where does this number come from?
:::
