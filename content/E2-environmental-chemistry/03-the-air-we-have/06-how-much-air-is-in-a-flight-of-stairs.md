---
title: How Much Air Is in a Flight of Stairs?
---

**Not yet tested by a person.** We planned this lab with the numbers of the chapter. No person has climbed the stairs for it yet. The readings that we print are invented, and they follow our sum.

## The question

Many phones have a small sensor for the pressure of the air. Can it feel the air that you leave below you when you go up one floor? And can you find from your own stairs how high the air is?

Write three predictions before you start. One floor up, the pressure falls by (1, 0.3, 0.03) hPa. It falls (more, less, the same) from the second floor to the third as from the ground to the first. Back at the ground, the phone shows (the same, another) number as at the start.

::: lab lab:atm-stairs (One reading on each floor) {kind=home kit=measuring adult=true materials=none}

You need half an hour and a stair that you use anyway. No phone with a sensor, or no stair? Take the readings of the table below, and go to the analysis.

::: safety {}

- **An adult** comes along with a child, on all the floors.
- **Stop, then look.** Nobody looks at the phone while walking. You stand still on the landing, with both feet on flat ground, and only then you take the phone out.
- **One hand for the rail.** Going down, the phone is in a pocket. Wear shoes, and not only socks.
- **Only inside, and only the usual way.** You stay on a stair with a rail and with light, in your own house or in one where you may be. No ladder, no roof, no window, no balcony, and nobody leans over a rail to measure a height.
- **Not in a hurry.** Rest when you are out of breath. A person with a sick heart or sick lungs, or with bad knees, takes the lift or takes the readings on the page.
- **Eyes:** safety glasses are not needed, because nothing splashes or flies. You need to see each step.
- **Throw away:** there is nothing to throw away. The sheet with your table is for your notebook.
- **The app:** one that shows the pressure does not need your name, your place or money. If it asks for them, take another one.
- *A child under six* does not come along. It stays with another adult, because the adult of the lab reads a phone and has one hand on the rail. No child runs ahead on the stairs.
- *If somebody falls* and cannot get up, or was hit on the head, call the emergency number at once. Do the same for a person with a pain in the chest, or for one who does not get enough breath. That person stops and sits down. Write the number here before you start: ______

:::

**What you need.** A phone with a sensor for the pressure, and a free app that shows it in hPa with two decimals. A pen, this table, and a folding rule for one step. A watch.

**Before.**

1. Open the app on a table and leave it for five minutes. How much does the last digit jump? Write this down. It is the noise of your sensor.
2. Measure the height of one step with the rule, while you stand on flat ground. Count the steps of one floor, and multiply. Ours is a floor of 2.80 m.

**Up and down.**

3. Stand at the lowest floor with the phone in your hand, at the height of your belt. Wait until the number is quiet. Write it down with the time.
4. Put the phone into your pocket. Go up one floor, stand still, wait, and read again, with the phone at the same height above the floor.
5. Go on to the highest floor. Three floors are enough, and more are better.
6. Read on each floor once more on the way down, and at the end at the lowest floor again.

| Floor | Height, m | Up, hPa | Down, hPa | Your height | Your up | Your down |
| ---: | ---: | ---: | ---: | --- | --- | --- |
| 0 | 0.0 | 1008.36 | 1008.20 | | | |
| 1 | 2.8 | 1008.08 | 1007.84 | | | |
| 2 | 5.6 | 1007.71 | 1007.51 | | | |
| 3 | 8.4 | 1007.40 | 1007.26 | | | |
| 4 | 11.2 | 1007.06 | 1006.92 | | | |
| 5 | 14.0 | 1006.69 | 1006.60 | | | |
| 6 | 16.8 | 1006.31 | 1006.29 | | | |
| 7 | 19.6 | 1005.95 | 1005.95 | | | |
| 8 | 22.4 | 1005.66 | 1005.63 | | | |

The first readings are invented.

:::

## What you see, what the particles do, what the symbols say

**You see:** the number should fall on each floor by about the same step, a third of a hectopascal. It does not jump back to the old value on the way down, but nearly.

**The particles:** one floor up, there are fewer molecules above you, and so their weight is smaller. What you left below is a slab of air 2.8 m thick. On each square metre it has 3.4 kg.

**The symbols:** it is one slice of @eq:atm-slice. With $\rho = 1.2$ kg/m³ you expect $1.2 \times 9.81 = 11.8$ Pa for each metre, or 0.12 hPa.

## The analysis {#sec:atm-stairs-analysis}

1. **The mean.** Take the mean of the readings up and down for each floor. If the weather changed at an even rate while you climbed, this takes the change out.
2. **The line.** Draw the means against the height, and lay a straight line through them. Its slope is the pressure of one metre of air. @fig:atm-lab-stairs does it for the invented readings: 0.118 hPa for a metre.
3. **The height of the air.** Divide the pressure at the ground by the slope. That is the scale height, because in @eq:atm-slice the same air of density $\rho$ would have to be $p/(\rho g)$ high. Here $1008/0.118 = 8.5\times 10^3$ m, or 8.5 km.
4. **Compare.** For air of 20 °C the formula $H = RT/(Mg)$ gives 8.6 km. You have found the height of the air with a stair of 22 m.

::: figure fig:atm-lab-stairs {fig=e2-03-lab-stairs width=1}
The readings of the table against the height. Open rings: invented, on the way up and on the way down. The line goes through their means. Your own points belong into the free squares beside it.
:::

**How sure?** The slope of the way up is 0.123, and the one of the way down is 0.113. So take $0.118 \pm 0.005$ hPa for a metre, and the scale height is between 8.2 and 8.9 km.

**What your data rule out.** "The pressure of the air is the same in the whole house." And: "The sensor of a phone is much too coarse for this." If your points lie on a line, both are wrong.

**An error that a repeat does not show.** A sensor can show some hectopascals too much, all the time. You do not see it when you repeat. For the slope it does no harm, because only differences count. But a wrong height of a step goes into all the floors, and into $H$ with its full size.

## It did not work?

These are the causes that we expect, because nobody has sent a result yet.

- **The app shows no number.** Many phones do not have this sensor. Take our readings.
- **The numbers of up and down lie far apart.** The weather changes. When a storm comes, the pressure can fall by a hectopascal in an hour, which is as much as three floors. Do it again on a quiet day, and read only on each second floor. Climb as calmly as before.
- **One floor is out of line.** In a house with a fan or in a strong wind, a door that shuts makes a small push. Wait until the number is quiet.
- **The number follows slowly.** Some apps show a mean over many seconds. Wait for half a minute on each floor.

## Change one thing

- *A lift.* Stand in a lift and read only when it stands still. Do you find the same slope?
- *A cold day.* Suppose that the stair is outside the heated part of the house, at 0 °C. By how much is the slope larger? Compute first. (Cold air is denser by $293/273$, so 7 percent.) Could you see it?
- *A day of weather.* Leave the phone on the table and write down the pressure each hour from morning to evening. How many floors is the change of your day?
