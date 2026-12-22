---
title: Five curves in your spreadsheet
---

**A lab on paper.** You need a spreadsheet, or a pencil and a pocket calculator. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

Somebody gives you five white solids, each with a little dirt that dissolves well. You may cool a hot solution, or you may let the water go off into the air. Which way is right for which solid? Write down your guess for all five before you look at a number.

::: lab lab:cry-five-curves (Five curves) {kind=data data=solubility-curves}

These are rows from the book of Seidell [@seidell1919]. The people who measured them worked between 1878 and 1914. So the numbers are old, and at the end you check what that does to your answer.

| Solid, in 100 g of water | 0 °C | 20 °C | 50 °C | 80 °C | 100 °C |
| --- | --- | --- | --- | --- | --- |
| Sugar, g | 179.2 | 203.9 | 260.4 | 362.1 | 487.2 |
| Table salt, g | 35.63 | 35.82 | 36.67 | 38.00 | 39.12 |
| Benzoic acid, g | 0.170 | 0.290 | 0.775 | 2.715 | 5.875 |
| Salicylic acid, g | 0.124 | 0.200 | 0.642 | 2.258 | 8.116 |

The fifth solid is Epsom salt. Its table counts in another way: 100 g of the full *solution* hold 26.2 g of $\ce{MgSO4}$ at 20 °C and 38.6 g at 80 °C. The folder `data/F2/solubility-curves/` of this book has all rows, from 0 to 100 °C.

**Your work.**

1. **The shape.** Divide each row by its value at 80 °C and draw the four shares against the temperature. Two of the lines nearly fall together. Which ones?
2. **The best yield.** For each of the four, a solution is full at 80 °C and cools to 20 °C. Which share of the solid comes back at best? Use @law:cry-stays-in-solution.
3. **The water.** You have 10 g of each solid. How much water of 80 °C do they need at least, and how many grams come back at 20 °C?
4. **The fifth one.** Start with 100 g of a solution of Epsom salt that is full at 80 °C. The crystals that come out at 20 °C are $\ce{MgSO4.7H2O}$, and 48.8 percent of their mass is $\ce{MgSO4}$. How many grams of crystals come out, as in @ex:cry-epsom? Which share of the $\ce{MgSO4}$ is in them?
5. **Sort.** Write "cool it" where more than two thirds come back, "take the water away" where less than a tenth does, and "neither is easy" for the rest.
6. **Old numbers.** The newer value for salicylic acid at 25 °C is 2.24 g in a litre [@pubchemsolubility2026], and Seidell has 2.48 g in 1000 g of solution. Suppose that all cold values of this acid are too high by a tenth. Does it change place in your list?

:::

## Compare

Do your own work first.

- **The shape.** The two acids, as in @fig:cry-lab-five. In water of 20 °C both hold about a tenth of what they hold at 80 °C. The curve of sugar has more than half, and salt is nearly flat. So the height of a curve says nothing about its shape: 1000 times more sugar dissolves than salicylic acid, and it is the worse one for cooling.

::: figure fig:cry-lab-five {fig=f2-07-lab-five-shapes width=0.9}
Four solids, each one as a share of what water of 80 °C can hold. What lies between the end of a line and 100 percent comes out when the solution cools from there. Data: [@seidell1919].
:::

- **Yield and water.** For 10 g of each solid:

| Solid | Water of 80 °C, g | Comes back at 20 °C, g | Share |
| --- | --- | --- | --- |
| Sugar | 2.8 | 4.4 | 44 % |
| Table salt | 26 | 0.6 | 6 % |
| Benzoic acid | 368 | 8.9 | 89 % |
| Salicylic acid | 443 | 9.1 | 91 % |

- **Epsom salt.** With $x$ grams of crystals, $38.6 - 0.488x = 0.262\,(100 - x)$. So $x = 12.4/0.226 = \qty{55}{g}$, and they hold 26.8 of the 38.6 g, 69 percent. Without the water in the crystals the share would be only 43 percent. The crystals take the water along, and so the cooling and the loss of water happen in one step.
- **Sorted.** Cool it: both acids and Epsom salt. Take the water away: table salt. Neither is easy: sugar. More than half of it stays in the cold syrup, and if you take the water away, the syrup gets thicker and slower and keeps the dirt. You can cool, collect, take off some water, and cool again. @exr:cry-second-crop does this.
- **Old numbers.** With a tenth less in the cold, the share climbs from 91 to 92 percent. The answer does not change. A yield like this is 1 minus a small number, and an error in a small number does little harm. For salt it is different: there the yield is a difference of two numbers that are nearly equal. The two rows of salt in the book, from two laboratories, give 5.7 and 6.3 percent.

**What can you conclude?** The question "does it dissolve well?" is the wrong one. Ask how many times more dissolves in the heat. For the acids it is about ten times, and for salt 1.06 times. Everything else follows from this number.

## Change one thing

- Let the cold end be 0 °C and the hot end 100 °C. Which solid gains most? We get 63 percent for sugar and 9 for salt.
- By how many degrees must the water get warmer before twice as much dissolves? Read it from your lines, starting at 50 °C, for both acids. We get between 15 and 20 degrees.
- A sixth solid dissolves *less* in hot water than in cold. How would you get it out of its solution?
