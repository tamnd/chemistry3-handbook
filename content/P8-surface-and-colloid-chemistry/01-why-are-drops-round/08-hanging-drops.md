---
title: Two hundred and fifty pictures of a drop
---

**A lab on paper.** You need the tables below and a calculator, or a spreadsheet and the file `data/P8/hanging-drops`. The numbers are from an open data set [@pfeufer2023]. A program took them out of the files. No person has compared them with the files yet.

## The question {#sec:dro-hanging-drops}

A camera looks at a drop of water that hangs from a needle. Every few seconds a program fits the outline and prints a tension (@sec:dro-a-picture). It prints it with four digits. Which of these numbers would you believe?

::: lab lab:dro-hanging-drops (Which numbers do you believe?) {kind=data data=P8/hanging-drops materials=none}

The first table has 14 of the 273 pictures of clean water. $V$ is the volume that the program found. The files do not say how warm the water was.

| picture | time, s | $V$, µL | $\gamma$, mN/m |
| ------------ | ------------ | ------------ | ------------ |
| 1063 | 0 | 0.75 | 43.26 |
| 1065 | 3 | 1.26 | 30.88 |
| 1067 | 7 | 2.48 | 38.25 |
| 1069 | 11 | 4.10 | 46.12 |
| 1078 | 42 | 13.80 | 54.81 |
| 1082 | 58 | 13.80 | 54.70 |
| 1091 | 93 | 13.83 | 54.66 |
| 1109 | 167 | 5458.31 | 2944.48 |
| 1133 | 291 | 22.31 | 75.03 |
| 1157 | 397 | 22.34 | 74.40 |
| 1181 | 503 | 22.34 | 74.84 |
| 1205 | 611 | 22.33 | 74.75 |
| 1253 | 831 | 22.34 | 74.52 |
| 1325 | 1183 | 22.25 | 75.02 |

The second table is for water with a small amount of a molecule that has a long oily tail. This drop has 17.2 µL all the time.

| time, s | 1005 | 1255 | 1505 | 1755 | 2005 | 2255 | 2505 | 2755 |
| ------- | ------- | ------- | ------- | ------- | ------- | ------- | ------- | ------- |
| $\gamma$, mN/m | 48.6 | 47.9 | 47.2 | 46.6 | 46.1 | 45.6 | 45.2 | 44.9 |

**Your work.**

1. Look only at the volumes. Which rows cannot be a drop on a needle of 2 mm, or cannot show a tension? Give a reason for each. Decide this *before* you look at the tensions.
2. Compute the radius of a ball of 1.26 µL. Divide by the capillary length, 2.7 mm, and square the result. What does this number say about row 1065?
3. The rows that are left form two groups. Give the mean and the spread of each.
4. Pure water has 72.74 mN/m at 20 °C and 74.94 mN/m at 5 °C (@sec:dro-the-line-falls). Which group agrees with which value?
5. Say that the water had 20 °C and that only the length scale of the pictures was wrong. How large was the length error in the second group?
6. Draw the second table. Would you print a final value for this drop?

:::

Do your own work first. The rest of the page has our results.

## Compare

::: figure fig:dro-pendant-drop-data {fig=p8-01-pendant-drop-data width=1}
All 273 pictures of clean water, and the drop with the oily tails. The grey line is the value of pure water at 20 °C. Seven pictures with impossible volumes are off the scale. Data: R. A. Pfeufer, CC BY 4.0.
:::

**Rows that go out.** Picture 1109 has a volume of 5.5 mL. That is a teaspoon, and no needle holds it. The fit has failed, and its tension of 2944 mN/m is nonsense too. The first four rows are a drop that still grows. Such a small drop is nearly a ball, whatever its tension is.

**How round is a small drop?** A ball of 1.26 µL has a radius of 0.67 mm. Divided by 2.7 mm this is 0.25, and the square is 0.06. This number compares the weight with the edge (@sec:dro-weight-wants-it-flat). The weight bends the outline of this drop by a few parts in a hundred only. The program must read the tension from this small bend, so a small error of the picture becomes a large error of $\gamma$. The first four rows jump between 31 and 46, and this shows it.

**Two groups.** The three pictures at 13.8 µL have a mean of 54.7 with a spread of about 0.1. In the whole file there are 27 such pictures, and they give 54.7 ± 0.2. The six pictures at 22.3 µL have a mean of 74.8 with a spread of about 0.3. In the whole file there are 223, and 221 of them give 74.9 ± 0.2.

**Which is right?** Look at the first group. It repeats well, and it is wrong for pure water: the tension would fit water of about 120 °C. *A small spread does not show that a value is right.* It shows only that the same error came back each time. Why did the first drop give 55? The file does not say it, and we do not know it. A trace of oil on the needle would act in this direction. So would a drop that the program did not see well.

The second group lies between 20 °C and 5 °C, close to the value for 5 °C. But a room with 5 °C is not a usual laboratory. Another reason is more likely.

**A small error of length.** Suppose the water had 20 °C. Then 74.8 is too high by 2.8 %. The tension goes with the square of the length, so the scale of the picture is wrong by the root, $\sqrt{1.028} = 1.014$. An error of 1.4 % is 0.03 mm in the 2.11 mm of the needle. That is easily done. It is a guess that fits, and not a proof.

**The drop with the tails.** The tension falls from 48.6 to 44.9 in half an hour, and each step is a little smaller than the one before: 0.7, 0.7, 0.6, 0.5, 0.5, 0.4, 0.3. It is still falling at the end. So an honest report gives the value and the time, "44.9 mN/m after 46 minutes", and no final value. What the molecules do in this half hour is the story of Chapter 4.

## If your numbers are strange

| What you see | What it probably is |
| ------------------------ | ------------------------ |
| the radius of the ball is 6.7 mm | 1 µL is 1 mm³, not 1 cm³ |
| the length error is 2.8 % | you forgot the root |
| your spread of the first group is 10 mN/m | the growing drop is still in it |

## Change one thing

- Take the median of all 14 rows of the first table without sorting out anything. How far is it from the mean of the second group? What does the median forgive, and what not?
- The file has a picture 1086 with 22.20 µL and 20.72 mN/m, in the middle of the first group. By which rule would you take it out?
- Use the ratio method: the second drop of clean water stands for 72.7. What does the drop with tails have after 46 minutes?
