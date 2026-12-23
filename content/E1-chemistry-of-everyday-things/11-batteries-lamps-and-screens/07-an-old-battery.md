---
title: How long will it last?
---

**A lab on paper.** You need the table below, a pencil, a ruler and a calculator. There is no battery on your table. The numbers come from an open data set [@zhu2022], and the capacities of all its cells are in the data folder of this book.

## The question

A maker cannot wait three years to learn how long a new battery will last. So somebody measures the first months and foretells the rest. How good is that? You will foretell the end of a real cell, and then look up what happened.

::: lab lab:led-old-battery (Foretell the end of a battery) {kind=data data=cell-ageing}

Two cells of the same type were charged and emptied again and again. The table says how much charge each of them could still give, in mAh. The people of the laboratory stopped at about 2500 mAh and called the cell old.

| Charges | 1 | 100 | 200 | 300 | 400 |
| ------------------- | ------ | ------ | ------ | ------ | ------ |
| Cell A, at 25 °C | 3207 | 3048 | 2955 | 2854 | 2696 |
| Cell B, at 35 °C | 3206 | 3008 | 2926 | 2866 | 2813 |

**Your work.**

1. **Percent.** Compute for each number of cell A how many percent of the first one it is.
2. **Draw.** Put the number of charges to the right, from 0 to 1200, and the charge in mAh upward, from 2400 to 3300. Mark the points of both cells with two different signs.
3. **Steps.** How many mAh does each cell lose from one column to the next? Which cell loses more in the first hundred, and which one in the last?
4. **Foretell.** For cell A use only the columns 100 and 300 at first. Lay the ruler through these two points. Where does it meet 2500 mAh? Then do the same with the columns 300 and 400. Write both numbers down.
5. **Cell B.** Lay the ruler through its last two points. Where does it meet 2500 mAh?
6. **Grams.** Suppose that all the loss of cell A is lithium that got stuck. How many grams is it after 400 charges? A battery of 4000 mAh moves 1.04 g (@ex:led-phone).

:::

## Compare

Write down your three numbers before you read on.

- **Percent.** Cell A has 100, 95.0, 92.1, 89.0 and 84.1 percent.
- **Steps.** Cell A loses 159, 93, 101 and 158 mAh, and cell B 198, 82, 60 and 53. So the warmer cell is the worse one at first and the better one later. Whoever had stopped after 100 charges would have praised the wrong one.
- **Foretell.** The columns 100 and 300 of cell A give a loss of 0.97 mAh for each charge, and the ruler meets 2500 after about 665 charges. The last two columns give 1.58 mAh for each charge, and the end comes at about 524. In the laboratory it came after 480.
- **Cell B.** The loss is 0.53 mAh for each charge, and the ruler gives about 990. The cell reached 1124.
- **Grams.** $3207 - 2696 = 511$ mAh are lost, and this is $\tfrac{511}{4000} \times 1.04 = 0.13$ g of lithium.

A straight line was too kind to cell A and too strict with cell B. The line of A bends down, and that of B was still getting flatter. A ruler knows nothing of a bend. It carries on what was there, and the metal on the carbon does not ask the ruler.

There is a second thing to learn. Only four of the 23 cells at 25 °C ran to the end in this data set, and cell A lived the longest of the four. The other three were tired after 307 to 345 charges. So two batteries from one factory, treated in the same way, do not reach the same age. A maker who promises "500 charges" speaks of a mean or of a least value, and it is worth asking which.

## Change one thing

- Call a cell old at 80 percent of its first charge, as many makers do. When is cell A old now?
- Take the columns 1 and 100 of cell A, and foretell the end from them. Why is this the worst choice?
- Open the file `capacity.csv` of the data folder, choose a cell at 45 °C, and do the same with it.
