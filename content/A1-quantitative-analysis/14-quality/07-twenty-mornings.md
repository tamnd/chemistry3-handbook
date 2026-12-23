---
title: Twenty Mornings
---

**Not yet tested by a person.** We planned this lab on paper, and nobody has done it yet. If your scale behaves in another way than we expect, your scale is right.

## The question {#sec:qua-mornings-question}

Is my scale the same today as yesterday? You weigh a closed bottle of water and a coin each morning for twenty days. The first ten mornings give you a middle and two lines. The next ten are the watch. And on one of them, a second person makes the bottle a little heavier and does not tell you when. @fig:qua-lab-setup has the table.

Write down your prediction first. The scale shows steps of 0.01 g. The same bottle will scatter from morning to morning by ______ g. A strip of paper of 0.04 g on the bottle: I will see it on ______ (the same day, after three days, never).

::: figure fig:qua-lab-setup {fig=a1-14-lab-morning-weight width=1}
The closed bottle with its label, the coin, the scale and the sheet with twenty lines. The folded paper has the secret day. After the weighing only the paper stays on the table. A drawing.
:::

::: lab lab:qua-twenty-mornings (Twenty mornings) {kind=home kit=kitchen,measuring adult=true materials="water 50 mL, coin 1 piece, paper 2 pieces, pocket-scale 1 piece"}

You need a small clean plastic bottle with a tight cap and about 50 g of tap water, one coin, a paper label with a loose edge, and a pocket scale that shows 0.01 g. The bottle with the water must be lighter than the largest load that is printed on the scale. You also need a sheet with twenty lines and a second person. The first day takes 15 minutes, and each day after it takes 5. An adult is there each time.

::: safety

Read this first. The danger is a coin, a small battery and a small cap in the reach of a child, on each of twenty days.

- **Who is there:** no child under six years and no animal is in the room while the scale and the coin are on the table.
- **The coin:** a small child can choke on it. After each weighing it goes with the scale to a place that no small child can reach. If somebody has swallowed a coin or chokes on one, call the emergency number at once, and do not make the person vomit [@poisoncontrolfirstaid2026].
- **The scale:** it can have a button battery in it, and a small child who swallows a button battery can be badly hurt within two hours [@poisoncontrolbattery2026]. The lid of the battery stays closed for the whole lab. If a child has swallowed a battery, call the emergency number of your country at once, and do not make the child vomit.
- **Your number:** write the emergency number and the number of the poison centre here before you start: ______ and ______.
- **The bottle:** its cap is small enough to choke on. After each weighing the bottle goes to the same high place as the scale and the coin. Write "Lab, not a drink" and the date on its label before the water goes in. Dry the bottle and your hands before the bottle comes near the scale. Use a scale with a battery and none with a plug.
- **Water only.** Nothing else goes into the bottle. Safety glasses are not needed, because nothing is thrown, heated or mixed.
- **Nobody drinks it.** Water that has stood for three weeks in a warm room is no drink. At the end pour the water down the sink. The bottle goes into the waste for plastic, and the paper into the waste paper. The coin is washed and goes back.

:::

**The first morning.**

1. The adult cuts a strip of usual writing paper, 1 cm by 5 cm. The second person keeps it. Look at @sec:qua-mornings-why for its mass.
2. Fill the bottle with about 50 g of water, close it tightly, and dry it with a cloth. Stick the label to it, so that one edge stays loose.
3. Put the scale on a firm and level table, away from the window and the heater. Mark its place on the table. After each weighing the scale, the coin and the bottle go to a place that no small child can reach, and the next morning the scale goes back to its mark.

**Each morning, at about the same hour.**

4. Switch the scale on, wait for one minute, and set it to zero.
5. Weigh the bottle three times. Take it off the scale between the readings, and set the scale to zero again if it does not show 0.00. Write down the mean.
6. Do the same with the coin.

**After ten mornings.**

7. Compute the middle and the standard deviation of the ten means of the bottle. Draw the chart with the lines of @eq:qua-limits. From now on the lines stay where they are.
8. The second person chooses one of the days from 12 to 18 and writes it on a paper that is folded and put away. On the evening before this day, when you are not in the room, the strip goes under the loose edge of the label. It stays there until the end.

**After twenty mornings.**

9. Look at the chart and name the day, or say that the chart cannot tell. Then open the folded paper.

| Day | Bottle, g | Coin, g | What is new today |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |
| ... | | | |
| 20 | | | |

:::

## Compare {#sec:qua-mornings-compare}

@fig:qua-lab-chart has an example that we computed, with a scatter of 0.012 g and a strip on day 15. Yours will look different.

::: figure fig:qua-lab-chart {fig=a1-14-lab-morning-chart width=1}
An example with invented numbers: the bottle on twenty mornings, minus the middle of the first ten. The strip of 0.04 g comes on day 15 and stays. The empty part below is for your own points.
:::

**Your scatter.** Is it 0.00 g for the coin, with the same number on each day? Then the last digit of the scale hides the scatter, and the lines of @eq:qua-limits lie on top of each other. This is no perfect scale. It is a scale with coarse steps. Take one step, 0.01 g, as your $s$, and set the lines by hand.

**The day.** If $s$ is 0.012 g, the strip is a shift by 3.3 standard deviations, and the first point after it lies outside with a chance of 63 percent. If $s$ is 0.03 g, the strip is 1.3 of them, and you need the run of points on one side.

**The coin.** The coin does not dry and gets no paper. It is the control sample of the control sample. If the bottle and the coin rise together, the scale has moved. If only the bottle rises, something is on the bottle. If the bottle falls a little each day and the coin does not, water is going out through the cap.

## Why 0.04 g? {#sec:qua-mornings-why}

Usual writing paper has 80 g in a square metre, and the number stands on the pack. The strip has $5\ \text{cm}^2$, or $0.0005\ \text{m}^2$. So it weighs $80 \times 0.0005 = 0.04$ g. You could never feel this in your hand, and still a scale from the kitchen can find it on the right day.

## Change one thing {#sec:qua-mornings-change}

Read the scale once each morning and not three times. Predict what happens to the limits. If your three readings were independent, the scatter of a single one is larger by a factor of $\sqrt{3}$, about 1.7. If the scatter from one morning to the next comes from the room and not from the reading, it hardly changes. Which one is it for your scale? This is the difference between repeatability and the scatter of many days, on your own table.
