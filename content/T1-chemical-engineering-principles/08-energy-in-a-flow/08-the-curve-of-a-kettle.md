---
title: The curve of a kettle
---

A kettle is a small plant: one arrow of energy in, a stream of steam out, and a loss that nobody has written on the box. In this lab you find all three in a table. You need paper, a pencil and something to calculate with.

**Not yet tested by a person.** We have done the sums, but no reader has gone through the pages for us yet.

## A table with four columns {#sec:enf-kettle-table}

**The question.** How much of the electricity gets into the water? Before you begin, guess: ______ percent.

::: lab lab:enf-kettle (Read a kettle like an accountant) {kind=data data=kettle}

You only read, draw and calculate. It takes about 45 minutes. Nobody boils water for this lab.

The numbers are *made up*. We looked for a measured set with an open licence and found none. So a program has played a kettle with one kilogram of water, and it has given each reading a small error of chance. The water is on a scale the whole time. A real kettle switches itself off when it boils. Ours goes on, because it is only a program.

::: figure fig:enf-data-kettle {fig=t1-08-data-kettle width=1}
The made-up kettle. At the top the temperature, in the middle what is left on the scale, at the bottom the power from the wall.
:::

| Time, s | Power, kW | Temperature, °C | Water, g |
| ---: | ---: | ---: | ---: |
| 0 | 2.19 | 15.1 | 1001 |
| 30 | 2.19 | 29.0 | 1000 |
| 60 | 2.21 | 43.0 | 1000 |
| 90 | 2.22 | 56.9 | 1000 |
| 120 | 2.20 | 70.0 | 1000 |
| 150 | 2.20 | 83.8 | 1001 |
| 180 | 2.21 | 97.4 | 1000 |
| 190 | 2.21 | 99.7 | 997 |
| 240 | 2.20 | 99.8 | 951 |
| 300 | 2.21 | 100.1 | 895 |
| 360 | 2.20 | 100.2 | 839 |
| 420 | 2.19 | 100.2 | 785 |

These are twelve rows out of 43. The whole table is in the data of this book, under the name `kettle`.

**Part 1. The way up.**

1. Draw the temperature against the time. Lay a ruler along the first points and along the last ones. Is the line straight up to the boiling?
2. When does it boil? Read it from your drawing.
3. How many kilojoules came through the cable until then?
4. How many kilojoules did 1 kg of water need for the way from 15.1 to 100 °C?
5. Which percentage of the electricity got into the water? Name two places where the rest can be.

**Part 2. The flat part.**

6. From 190 to 420 s the thermometer says nothing new. What does the scale say? How many grams leave in one second?
7. How many kilojoules came through the cable in this time?
8. Divide. How many joules does one gram of steam cost *here*? Compare it with the table of @sec:enf-steam-table.
9. How many kilowatts go into the air and not into the steam?

**Part 3. The books together.**

10. The kettle itself has to get warm, too. The loss to the air at 100 °C you know from question 9. On the way up it is half as large on average. Now find what the kettle itself has taken up.
11. Which of the three gets the most: the water, the kettle or the air?

:::

## What came out for us

**Part 1.** The line is nearly straight, but it bends a little: 13.9 K in the first 30 seconds, and 13.6 K from 150 to 180 s. The hotter the kettle, the more it loses. It boils after about 187 s. Until then $2.20 \times 187 = 411$ kJ came through the cable. The water needed $4.19 \times 84.9 = 356$ kJ. That is between 86 and 87 percent. The rest has warmed the kettle itself, and the air.

**Part 2.** $997 - 785 = 212$ g leave in 230 s, so 0.92 g in each second. Through the cable came $2.20 \times 230 = 506$ kJ. That makes 2390 J for one gram. The table says 2257 J. So the difference of 130 J for each gram went into the air. In each second that is $0.92 \times 130 = 120$ J, or 0.12 kW.

**Part 3.** On the way up the air got about 0.06 kW for 187 s, which is 11 kJ. Then $411 - 356 - 11 = 44$ kJ are left for the kettle itself. The water got the most by far, then comes the kettle, and the air is last.

How good is this? The program behind the table knows the truth. In it the loss at 100 °C is 0.12 kW, and the kettle takes 0.50 kJ for each kelvin, so 42.5 kJ for 85 K. We found 44. With twelve rows and a ruler this is not bad.

*Where do the grams come from that somebody forgets?* A kettle that boils for one minute longer than it has to sends 55 g of steam into the kitchen, and with it 132 kJ from the wall. With that you could have warmed a third of a kilogram of water for the next cup. The cheapest kettle is the one that has only as much water in it as you need.
