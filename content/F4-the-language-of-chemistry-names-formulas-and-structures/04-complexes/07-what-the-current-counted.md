---
title: What the Current Counted
---

**A lab on paper.** You need the two tables below, a pencil and graph paper, or a spreadsheet. The numbers are those of Werner and Miolati, from the paper of 1894 that you met in @fig:cpx-page [@wernermiolati1894]. A program typed them two times from the scan of the pages. A second program then compared every number with the pages and found no difference. No person has compared them yet, and no person has done the lab.

## The question

Section 4.1 gave you a few values from this paper: near 100, about 250, and 432. Can so few numbers carry so much? Now you get twenty salts, and you get them the way a chemist of that time had them. An analysis has told you which pieces are inside, and how many. It has not told you where the bracket stands.

Think of the first salt, with cobalt, five ammonia molecules and three chlorines. How many of its pieces would you put outside, if all you had was one number for the current?

::: lab lab:cpx-werner (Where does the bracket stand?) {kind=data data=werner-miolati-1894}

All the work here is with numbers. Salts of cobalt and platinum are poisonous, and nobody needs one for this lab.

**The first table.** One mole of the salt is in 1000 L of water at 25 °C. The number µ says how well this solution conducts, in the units of 1894. Use it only to compare.

| Salt | Pieces in the formula | µ | Salt | Pieces in the formula | µ |
| -- | -------------- | --- | -- | -------------- | --- |
| a | Co, 5 $\ce{NH3}$, 3 Cl | 261.3 | k | Pt, 4 $\ce{NH3}$, 4 Cl | 228.9 |
| b | Pt, 3 $\ce{NH3}$, 4 Cl | 96.75 | l | Co, 6 $\ce{NH3}$, 3 Cl | 431.6 |
| c | K, Pt, $\ce{NH3}$, 3 Cl | 106.8 | m | K, Pt, $\ce{NH3}$, 5 Cl | 108.5 |
| d | Co, 6 $\ce{NH3}$, 3 Br | 426.9 | n | Co, 4 $\ce{NH3}$, 2 $\ce{NO2}$, Cl | 100.7 |
| e | 2 K, Pt, 4 Cl | 267.6 | o | Pt, 3 $\ce{NH3}$, 2 Cl | 115.8 |
| f | Co, 4 $\ce{NH3}$, 2 $\ce{NO2}$, Cl | 98.3 | p | 2 K, Pt, 6 Cl | 256.8 |
| g | Pt, 4 $\ce{NH3}$, 2 Cl | 260.8 | q | Cr, 5 $\ce{NH3}$, 3 Cl | 260.2 |
| h | Co, 3 $\ce{NH3}$, 3 $\ce{H2O}$, 3 Cl | 383.8 | r | Co, 5 $\ce{NH3}$, $\ce{NO2}$, 2 Cl | 258.4 |
| i | K, Co, 2 $\ce{NH3}$, 4 $\ce{NO2}$ | 99.29 | s | Co, 5 $\ce{NH3}$, 3 Br | 257.6 |
| j | Co, 5 $\ce{NH3}$, $\ce{NO2}$, 2 Cl | 246.4 | t | Co, 4 $\ce{NH3}$, $\ce{CO3}$, Br | 106.0 |

**The second table.** One more salt has cobalt, three ammonia molecules, one water and three chlorines. Its solution changes while you look at it, so they measured it at 1 °C and with a watch. One mole is in 119 L. Beside it are three salts whose ions were known, at the same temperature and nearly the same dilution.

| Time | µ | Salt for comparison | µ |
| ------------- | ------ | ------------------ | ------ |
| first reading | 89.62 | $\ce{KCl}$ | 77.62 |
| 1 min | 124.7 | $\ce{BaCl2}$ | 131.8 |
| 3 min | 145.5 | $\ce{[Co(NH3)6]Cl3}$ | 212.0 |
| 5 min | 154.5 | | |
| 10 min | 160.1 | | |
| 15 min | 162.7 | | |
| 30 min | 165.3 | | |

**Your work.**

1. **The heaps.** Draw a line from 0 to 500 and put a dot on it for each salt of the first table. How many heaps do you see? How wide is each one, and how wide are the gaps?
2. **From heap to count.** Salts d and l have all six places of the cobalt filled with ammonia. How many ions stand outside in this heap? What do you propose for the other two?
3. **The brackets.** Write the formulas of a, b, c, g, h, k, p and t with a bracket. A positive ion such as $\ce{K+}$ always stands outside.
4. **The neighbours.** Count the neighbours of the metal in each of your eight brackets. Which number does cobalt have? And platinum? Look out for a ligand with two teeth.
5. **A name.** Name b and m by the rules of Section 4.3.
6. **What the current does not see.** Two pairs in the table have the same pieces and the same heap. Which are they? What could be different in them?
7. **The salt that will not wait.** Draw µ of the second table against the time, with the three salts for comparison as level lines. How many ions stand outside the bracket at the first reading? What happens then?
8. **An older test.** Jørgensen had put silver nitrate into a cold solution of this last salt, and all three chlorines went into the white solid. He was a careful man, and his result is right. Why does it not decide where the chlorines were?

:::

## Compare

Finish your own work first. A small program made the numbers below from the same tables, and @fig:cpx-heaps has both drawings.

::: figure fig:cpx-heaps {fig=f4-04-werner-heaps width=1}
(a) The twenty salts on one line. The count is the number of ions outside the bracket. (b) The salt that changes, at 1 °C. The level lines are the three salts with one, two and three chlorides.
:::

- **The heaps.** There are three. Eight salts lie between 96.75 and 115.8, nine between 228.9 and 267.6, and three between 383.8 and 431.6. The heaps are 19, 39 and 48 units wide, and the gaps between them are 113 and 116 units. So no salt sits on a border.
- **The count.** Three ions are outside in the last heap, two in the middle one and one in the first.
- **The brackets.** $\ce{[CoCl(NH3)5]Cl2}$, $\ce{[PtCl3(NH3)3]Cl}$, $\ce{K[PtCl3(NH3)]}$, $\ce{[Pt(NH3)4]Cl2}$, $\ce{[Co(NH3)3(H2O)3]Cl3}$, $\ce{[PtCl2(NH3)4]Cl2}$, $\ce{K2[PtCl6]}$ and $\ce{[Co(CO3)(NH3)4]Br}$. In c and p the potassium ions are the ones outside.
- **The neighbours.** Cobalt has six every time. For t you must give carbonate two teeth, or you find only five. Platinum has six in b, k and p, and four in c and g. By @eq:cpx-charge the ones with six are platinum(IV), and the ones with four are platinum(II).
- **The names.** Salt b is triamminetrichloridoplatinum(IV) chloride. Salt m is $\ce{K[PtCl5(NH3)]}$, potassium amminepentachloridoplatinate(IV).
- **The twins.** They are f and n, and j and r. The current counts ions and nothing else, so it cannot see a place. For f and n the paper itself says that they are probably cis and trans. For j and r the table only says "isomer". Section 4.2 has a way in which $\ce{NO2-}$ could make such a pair.
- **The salt that will not wait.** The first reading is 89.62. That is 12 units above $\ce{KCl}$ and 42 below $\ce{BaCl2}$, so there is one chloride outside: $\ce{[CoCl2(H2O)(NH3)3]Cl}$. A minute later µ has gone up by 35. Before the second minute is over the curve crosses the line of $\ce{BaCl2}$, and it does not stop there. Water goes in, and chloride comes out. After 30 minutes it is still far below the line for three.
- **The older test.** Silver takes away each chloride that comes out, and it waits for the next. The test counts all chlorides that are free at any time before you look. In this salt the bracket opens within minutes, so the count at the end says nothing about the start.

Now check the authors. They wrote that the first group goes from 96.7 to 108.5, the second from 234.4 to 267.6 and the third from 383.8 to 426.9. Between two groups, they said, lie at least 140 units. Look at salts o, k and l. Your gaps are 113 and 116. Three values of their own table did not get into their sentence, and the claim came out too strong. The heaps do not need it, and the count of the ions stands. The check took you a minute.

There is a trap in your own answer too. In step 2 you used d and l, whose brackets you already knew. Somebody had to know them first, from silver and from simple salts. A heap by itself only says that these salts are alike.

## Change one thing

- The second table has a twin in the paper. The same salt was dissolved again, and the first reading was 108.1. Use your curve to say how many seconds later than the first time they may have read the instrument.
- At 25 °C the first reading of this salt was 273.6, and after twelve hours, in 1000 L, it was 383.8. In which heap of the first table does the end lie? Write the formula of the salt that is in the water then.
- The table of the paper has one more salt, with µ = 522.9 and no formula beside it. How many ions do you expect outside? How sure can you be with one salt? Then compare with a drawing two pages later in the paper, where the salt is $\ce{[Pt(NH3)6]Cl4}$.
