---
title: The yields of 1976
---

**A lab on paper.** You need the table below, a pencil and a calculator. The numbers come from the Open Reaction Database [@kearnes2021], and you can get all of them from the data folder of this book.

## The question

A patent on a new substance tells how somebody made it, and often it says the yield. One yield is the story of one day. What do two thousand yields say together?

::: lab lab:lim-yields (Two thousand yields) {kind=data data=ord-yields}

A program read patents that the United States granted in 1976 [@ord1976]. It took down each yield that a patent *printed*. Where a patent gave the masses, it also *computed* a yield itself. The table counts the products in steps of ten percent. A yield of exactly 20 stands under "to 20".

| Yield in percent | to 10 | to 20 | to 30 | to 40 | to 50 | to 60 | to 70 | to 80 | to 90 | to 100 | above |
| --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Printed | 63 | 57 | 90 | 127 | 226 | 276 | 348 | 365 | 390 | 378 | 13 |
| Computed | 31 | 48 | 78 | 112 | 137 | 192 | 252 | 241 | 288 | 273 | 202 |

**Your work.**

1. **The shape.** Draw both rows as bars. Half of the products lie below the middle yield. In which step is it, for each row?
2. **Who is missing?** Which part of the printed yields is 20 percent or less? Does a chemist fail so seldom?
3. **Round numbers.** Of the printed yields, 1888 are whole numbers below 100, and 592 of these end in 0 or 5. How many would you expect if all ten last digits were equally common?
4. **Above 100.** The patents have 13 such yields, and the program has 202. Can wet crystals explain both numbers?
5. **Two cases.** Find out what the program did. In case 1 one molecule of A turns into one of the product, and B only helps. It is not used up. In case 2, two molecules of A and one of B make two molecules of the product. Compute both yields yourself.

| | A | B | product | printed | computed |
| ------ | ---------- | ---------- | ---------- | ------ | -------- |
| Case 1 | 49.9 mmol | 0.581 mmol | 42.5 mmol | 85 % | 7323 % |
| Case 2 | 1.519 mol | 0.749 mol | 1.495 mol | 100 % | 199.4 % |

:::

## Compare

Do your own work first. We counted with a short program, and @fig:lim-yields-of-many shows both rows.

::: figure fig:lim-yields-of-many {fig=p1-03-yields-of-many width=1}
The two rows of the table. Each bar is a step of ten percent, and the blue bar has everything above 100.
:::

- **The shape.** Both rows climb and are highest near the end. The middle printed yield is 70 percent, and the middle computed one is 73.
- **Who is missing.** It is 120 of 2333, or 5 percent. But a patent shows what works. The reaction that gave only tar is not in it. So this is a picture of printed yields, and not of all the reactions that somebody ran.
- **Round numbers.** You would expect two digits of ten, or 378. There are 592. It seems that some authors rounded to the nearest 5, so a printed 75 can mean 73 or 77.
- **Above 100.** The program had no wet crystals of its own. It read the same patents, and yet it has fifteen times as many yields above 100. Most of these yields must come from the way it computes.
- **Two cases.** The program divided the amount of the product by the smallest amount in the list. In case 1 this is the amount of the helper, and $42.5/0.581$ is about 73. The limit is A, and the yield is $42.5/49.9$, or 85 percent. In case 2 the quotients are $1.519/2 = 0.760$ and $0.749/1 = 0.749$. So B is the limit, as the program thought. But each run gives *two* molecules of the product. The promise is 1.498 mol, and the yield is 99.8 percent.

@fig:lim-printed-and-computed has all the products with two yields. For 466 of the 569 the two agree within 5 percentage points. The others are not spread evenly. There is a row of dots at 2, where case 2 is. Some of them can have the same forgotten 2, but the figure cannot prove it for each one. There are also dots at 10 and at 0.1. What kind of slip makes a number ten times too large?

::: figure fig:lim-printed-and-computed {fig=p1-03-printed-and-computed width=0.86}
The computed yield divided by the printed one, for the 569 products that have both. Each step upward is ten times as much.
:::

So a machine that has read thousands of recipes made the mistake of @sec:wrong-ideas-about-the-limit. It took the smaller amount and did not ask for the coefficients. Its answer looks as exact as any other. Your guard is the same as for wet crystals. A yield above 100 percent is a message.

## Change one thing

- Leave out all the yields above 100 in the second row. Is its shape now like the first? Which mistakes of the program are still in there, with no alarm?
- Suppose that a chain has three steps, each with the middle printed yield. What is the yield of the chain?
- Ask somebody who cooks or builds things how often it goes wrong. Then ask how often they tell others about it.
