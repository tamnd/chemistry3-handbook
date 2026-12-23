---
title: The fillings we left out
---

**A lab on paper.** You need a computer with a spreadsheet and 24 masses. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

At the start of this chapter we left out nine of Rayleigh's 24 fillings, and we did it before we computed anything. That was the right order. But a reader may still ask: would the gap be another one with all of them? Here you take them in again, one group after the other. On the way you make several small tests, and you learn how careful one has to be with the smallest $P$ of a handful.

Write down a guess before you open the file. The gap of 10.6 mg will move by at most ______ mg, whichever fillings I take.

::: lab lab:two-rayleigh (The fillings we left out) {kind=data data=rayleigh-1894}

**Get the numbers.** They are in Rayleigh's paper [@rayleigh1894] and in this book in the file `data/F3/rayleigh-1894/extract/weighings.csv`. Each row has the date, what the nitrogen came from, what took the oxygen away, and the mass in grams. The column `electrified` says "yes" when the gas was treated with electricity. If your computer writes decimals with a comma, change the points into commas first.

**Before you compute.** One of the fillings, that of 1 January 1894, will look odd to you. Rayleigh himself calls it "somewhat anomalous", and one reason is that the empty globe was not weighed a second time [@rayleigh1894]. Write down now what you will do with it: keep it, leave it out, or report both. @sec:odd-rule-first says why this has to come first.

**Your work.**

1. **The fifteen.** Repeat the test of @ex:two-globe-test. In a spreadsheet, `T.TEST` with two sides and type 3 gives $P$. You make $u$, $t$ and $\nu$ with @eq:two-gap-uncertainty, @eq:two-t and @eq:two-welch.
2. **More air.** Add the five fillings of the summer of 1892 to the seven, and test again.
3. **Four small questions.** @fig:two-data-who-is-where shows the fillings that each one takes. Test each of them:
   - (a) the air of 1892 against the seven of 1893 and 1894
   - (b) hot copper against hot iron, only for air without electricity
   - (c) hot iron against ferrous hydrate, a compound of iron, again for this air
   - (d) nitrous oxide without electricity against the same gas with it

::: figure fig:two-data-who-is-where {fig=f3-08-data-who-is-where width=1}
Each card is one of the 24 fillings. The rows say where the nitrogen came from, and the columns what took the oxygen away. The two heavy lines of each question stand under the two groups that it compares. Data: [@rayleigh1894].
:::

4. **The smallest of four.** Which of the four has the smallest $P$? What limit would you ask for, now that you have made four tests?
5. **1 January.** Compute the mean and $s$ of all the air, with this filling and without it. By how many $s$ of the seven does it stand apart from their mean?
6. **All of them.** Put everything made from compounds into one group and all the air into the other. Test it as you decided before you began, and then the other way.
7. **The cards, by computer.** Give each of the fifteen masses a random number with `RAND()`, call the seven with the smallest numbers "air", and compute the gap. Do it a thousand times. How often do you get 10.6 mg or more?

:::

## Compare

Do your own work first.

- **The fifteen.** The gap is 10.64 mg, $u = 0.49$ mg, $t = 21.7$ and $\nu = 7.2$. The range is 9.5 to 11.8 mg.
- **More air.** With twelve fillings from air the gap is 10.69 mg and $u$ is still 0.49 mg. Five more readings have not made it smaller, because the doubt is in the eight fillings from compounds. More of those would help.
- **Four small questions.** All gaps are in milligrams, the second group minus the first.

| Question | $N$ | Gap | $u$ | $t$ | $\nu$ | $P$ |
| ------------------------------------ | ------ | ------ | ------ | ------ | ------ | ------ |
| (a) 1892 against 1893 and 1894 | 5, 7 | $-0.14$ | 0.065 | $-2.1$ | 9.7 | 0.06 |
| (b) hot copper against hot iron | 5, 4 | $-0.21$ | 0.076 | $-2.8$ | 4.8 | 0.04 |
| (c) hot iron against ferrous hydrate | 4, 3 | $0.17$ | 0.086 | $2.0$ | 5.0 | 0.10 |
| (d) nitrous oxide, without and with electricity | 2, 2 | $1.6$ | 0.37 | $4.3$ | 1.2 | 0.12 |

The table is a lesson in itself. The largest $t$, in (d), has the largest $P$, because two readings in each group leave almost no degrees of freedom. Its range goes from $-3$ to $+6$ mg, so (d) tells us nothing. And (b) is below 0.05. Would you print it?

- **The smallest of four.** If nothing were there and the four tests knew nothing of each other, one or more of them would fall below 0.05 in $1 - 0.95^4 = 0.19$, or 19 of 100 cases (@sec:two-twenty-tests). A safer limit for each of the four is $0.05/4 = 0.0125$, and 0.04 does not reach it. So (b) is a hint. It is also a small thing: 0.2 mg beside 10.6.
- **Two names for one question.** All five fillings with hot copper are the five of 1892, and all four with hot iron are from the winter of 1893. So (b) cannot tell the metal from the year, and (a) and (b) share five readings. Another way to calculate does not help here. Only new fillings would, with both metals in one winter.
- **1 January.** The filling has 2.31163 g. It lies 1.5 mg above the mean of the seven, and this is 11 of their $s$. @fig:two-data-doubtful-filling shows it. The mean of all the air moves only from 2.31012 to 2.31023 g when you take it in, but $s$ goes from 0.21 to 0.45 mg.

::: figure fig:two-data-doubtful-filling {fig=f3-08-data-doubtful-filling width=1}
All fourteen fillings with nitrogen from air. The open circle is the filling of 1 January, which Rayleigh himself did not trust. Below are the two means, without it and with it. Data: [@rayleigh1894].
:::

- **All of them.** With all 24 the gap is 10.52 mg, $u = 0.43$ mg and $t = 24.3$. Without 1 January it is 10.41 mg, $u = 0.42$ mg and $t = 24.8$.
- **The cards.** Only one of the 6435 hands reaches the gap, and it is Rayleigh's own. So of a hundred readers who deal a thousand times, about 14 see a hit, and the others see none. A thousand deals without a hit do not say that $P$ is zero. They say that it is below about 0.003.

In all these choices the gap stays between 10.4 and 10.7 mg (@fig:two-data-gap-of-each-choice). This is a better answer to the reader than any single $P$. A result that lives through all the reasonable choices does not hang on one of them.

::: figure fig:two-data-gap-of-each-choice {fig=f3-08-data-gap-of-each-choice width=1}
The gap for four choices of the fillings. The bars reach one $u$ to each side. The choice moves the gap by less than its uncertainty, and zero is far away. Data: [@rayleigh1894].
:::

## Go on

1. Leave out one of the eight fillings from compounds at a time. Between which limits does the gap move, and which filling moves it most?
2. Rayleigh put a little hydrogen into some of the gas from air, to see if his copper oxide takes it out again. The column `hydrogen_added` marks these four. Hydrogen is the lightest gas. If some of it had stayed, would the gap have grown or shrunk? Look if the four are lighter than the others.
3. Take the four fillings from nitric oxide against the four from the other two compounds, and compare their *scatter* with @eq:two-f. You had a reason to look before you computed. Which limit of $F$ do you use?
