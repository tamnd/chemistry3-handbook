---
title: One Flask, Two Answers
---

**A lab on paper.** You need the table below, a calculator and squared paper. No person has done this lab yet.

## The question

You have six shares from two books, at four temperatures. Two simple theories stand against each other. One says that only the hills count, at each temperature. The other says that only the valleys count. Which of the six numbers does each theory get right? And what would you expect at −80 °C, where the table has no number?

Write down a guess first: at which temperature does the first theory fail?

::: lab lab:cjg-one-flask-two-answers (Hills or valleys?) {kind=data data=O1/diene-shares}

**The table.** Buta-1,3-diene and one hydrogen bromide, shares of the two products in percent. E is the first book, whose numbers we took from a drawing [@commonsbutadiene2026], and W is the second one [@libretextswade2026].

| Book | Temperature in °C | Near product | Far product |
| --- | ---: | ---: | ---: |
| W | −15 | 70 | 30 |
| E | 0 | 71 | 29 |
| W | 0 | 60 | 40 |
| E | 40 | 15 | 85 |
| W | 40 | 15 | 85 |
| W | 60 | 10 | 90 |

**Your work.**

1. For each row compute $RT$ in kJ/mol, with $R$ = \const[4]{R}. A kilojoule is a thousand joules.
2. Compute $D = RT \ln(\text{near}/\text{far})$ for each row. A plus sign means that the near product leads.
3. Look at your column. Where do you find the numbers that could belong to one difference of hills? Where do you find those that could belong to one difference of valleys?
4. Take $D = \qty{2.03}{kJ/mol}$ from the first book at 0 °C. Assume that it is a difference of hills, that it is the same at each temperature, and that both ways have the same factor $A$. Foretell the share of the near product at −80, −15, 40 and 60 °C.
5. Now do the same with $D = \qty{-4.52}{kJ/mol}$ from 40 °C, as a difference of valleys. Foretell the shares at −15, 0 and 60 °C.
6. Draw both curves on one sheet, with the temperature from −80 to 80 °C, and put in the six points.

:::

## Compare

Finish your own table before you read on.

| Book | °C | $RT$ in kJ/mol | $D$ in kJ/mol | Only hills: near | Only valleys: near | Measured: near |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| none | −80 | \qty{1.606}{} | | 78 % | | |
| W | −15 | \qty{2.146}{} | \qty{1.82}{} | 72 % | 11 % | 70 % |
| E | 0 | \qty{2.271}{} | \qty{2.03}{} | taken from here | 12 % | 71 % |
| W | 0 | \qty{2.271}{} | \qty{0.92}{} | 71 % | 12 % | 60 % |
| E, W | 40 | \qty{2.604}{} | \qty{-4.52}{} | 69 % | taken from here | 15 % |
| W | 60 | \qty{2.770}{} | \qty{-6.09}{} | 68 % | 16 % | 10 % |

@fig:cjg-lab-differences draws both theories.

::: figure fig:cjg-lab-differences {fig=o1-11-lab-two-differences width=1}
The two theories as curves, and the six measured shares. At 40 °C both books have the same share, so the ring of the second one lies round the dot of the first one.
:::

- **Two groups.** The first three values of $D$ are positive and between 0.9 and 2.0. The last three are negative. No single number, and no single theory, can do both. The change comes between 0 and 40 °C, and the table cannot tell you where. It also depends on how long the flask stood, and neither source says it.
- **The hills by themselves cannot turn the ratio round.** Look at the third column from the right. Even at 60 °C the near product would lead with 68 to 32. A lower hill stays the lower one.
- **The valley at 60 °C.** The theory says 16 %, and the book has 10 %. A difference that is only a difference of heat would make the share of the near product *grow* with the temperature, and the numbers fall. Perhaps the flask at 40 °C was not at rest yet. Perhaps the numbers are rounded, or come from two different papers. We cannot decide it.
- **The two books at 0 °C.** They differ by 11 in 100. So a third book with 65 would not be a surprise, and a theory that is right within 10 cannot be refused by this table.
- *At −80 °C* the hills by themselves say 78 to 22, which is a ratio of about 3.5 to 1. This is a prediction. In the experiment of Nordlander, with another diene and with DCl, about 75 to 25 was found at −78 °C [@libretextsdienes2026]. That is near, but it is another flask, and there it is the nearness of the chloride ion that decides.

What have you shown? Two numbers, 2.03 and −4.52, describe the six shares to within 11 in 100, if you may choose which one to use. The choice is the discovery. Something changes between ice and a warm bath, and it is not the height of the hills. It is that the way back opens.

## Change one thing

- Take the 60 to 40 of the second book as the start of step 4. What do you foretell for −80 °C now? How far apart are the two predictions?
- Suppose that a mistake of 3 in 100 is in each share. How large is the mistake of $D$ at 0 °C, and how large at 60 °C?
- Ask for the missing measurement. Which one flask, at which temperature and looked at how often, would tell you most?
