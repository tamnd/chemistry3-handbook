---
title: Ten Days of Red Cabbage
---

One hour is short, and a card has five steps. A laboratory has an instrument and more patience. Here are seven bottles of red cabbage colour, measured for ten days. The authors give each of them a half-life. Is a half-life the right word for what these bottles did?

::: lab lab:rgo-a-half-life (Is it a straight line?) {kind=data data=red-cabbage-ten-days}

**What was done.** A group in Romania took the colour out of red cabbage with water or with a mixture of water and ethanol, at pH 3. They kept the extracts in the light or in the dark, with or without air, at 4 °C or at 25 °C, and measured the anthocyanins again and again [@hututui2026].

**The numbers.** The amounts are in milligrams for 100 g of fresh cabbage. The last column is the half-life that the authors give.

| Sample | In | Light, air | °C | Day 1 | Day 5 | Day 10 | Half-life, days |
| ------ | ---------- | -------------- | ---- | ------ | ------ | ------ | ------ |
| P9 | water | light, air | 4 | 72.7 | 59.6 | 49.2 | 16.0 |
| P13 | water | light, air | 25 | 74.3 | 44.7 | 38.5 | 9.5 |
| P14 | water | dark, air | 25 | 74.8 | 58.2 | 49.4 | 15.0 |
| P1 | ethanol | light, air | 4 | 111.4 | 90.8 | 87.6 | 26.0 |
| P2 | ethanol | dark, air | 4 | 115.5 | 107.3 | 104.2 | 60.5 |
| P4 | ethanol | dark, no air | 4 | 116.9 | 110.4 | 107.7 | 76.0 |
| P8 | ethanol | dark, no air | 25 | 116.5 | 97.2 | 91.9 | 26.4 |

"Ethanol" is the mixture of equal parts. The text of the paper gives no error bars for these values.

**Your work.**

1. **Forecast.** Which of the three water samples loses its colour fastest? How many points does one need at least to test whether a line is straight?
2. **Look.** @fig:rgo-lab-days shows three of the samples on a logarithmic scale. Lay a ruler from the first to the last point. Where does the middle point lie?
3. **Compute.** Take P13. Use only day 1 and day 10, and compute the rate constant and the half-life. Do you get the number of the authors?
4. **Test.** With this constant, how much should be there on day 5? How much was found? Do the same for P9.
5. **Split.** For P13 compute one half-life from day 1 to day 5, and a second one from day 5 to day 10. Do it for one ethanol sample as well.
6. **Judge.** Is "P13 has a half-life of 9.5 days" a good sentence? Write a better one. Then look at pairs of samples in which one thing differs. What do light, air and warmth do?

:::

::: figure fig:rgo-lab-days {fig=e3-08-lab-ten-days width=1}
The anthocyanins of three samples on a logarithmic scale, measured [@hututui2026]. The dashed lines join the first and the last point.
:::

## Compare

Do your own work first. These are our numbers.

- **Forecast.** P13 should lose fastest, for it has light, air and warmth. A test needs at least three points. Two points always lie on a straight line.
- **Look.** The middle point lies *below* the ruler, in all three samples. In P9 one hardly sees it.
- **Compute.** For P13, $k = \ln(74.273/38.482)/9 = \qty{0.073}{d^{-1}}$ and the half-life is $0.693/0.073 = 9.5$ days. It is the number of the authors. So they used the first and the last point, or something that comes to the same.
- **Test.** For P13 the constant forecasts 55.5 on day 5, and 44.7 was found, a fifth less. For P9 it forecasts 61.1, and 59.6 was found.
- **Split.** P13 has a half-life of 5.5 days at first and of 23 days later. P1 has 14 days and then 97. All seven samples do the same: the second half-life is longer than the first.
- **The judgement.** The number is right for these ten days, and it is wrong as a forecast. After 19 days the law says that a quarter is left. If the slow part goes on, it will be more than that. A better sentence is: "In P13 half of the colour was gone after about ten days, and the loss got slower with time."

Why does the loss get slower? The data do not say it. Red cabbage has many anthocyanins, some with a lid and some without. If one kind goes fast and the other kind slowly, the sum falls steeply at first and gently later. In P4 and P8 the little oxygen that was still in the bottle can have been used up. Both ideas can be tested. For the first one, somebody must measure each pigment by itself.

Now the pairs. P13 and P14 differ only in the light, and the half-life in the dark is 1.6 times as long. P9 and P13 differ in the warmth, 4 °C and 25 °C, and the loss is 1.7 times as fast. This is a factor of only 1.3 for 10 °C. P2 and P4 differ only in the air, 60 and 76 days. In no pair can you say how sure the difference is, because there are no error bars.

**What the data rule out.** That the colour in these bottles fell by one reaction of first order with one constant. Seven of seven samples bend in the same direction.

**What they cannot tell.** How a pack of cabbage in a fridge behaves, how the extract does at another pH, and what happens after day 10. They also say nothing about whether anything in the bottles is good to eat or drink. They were made for a film that shows a pH.

You can now read a half-life in any paper with one question in mind: *how many points, and over how much of the fall?*

No person has done this lab with the chapter in hand yet. We have worked through the numbers at the desk.
