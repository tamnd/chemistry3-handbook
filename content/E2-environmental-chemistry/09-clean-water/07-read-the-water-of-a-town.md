---
title: Read the Water of a Town
---

**Not yet tested by a person.** The numbers are real. The steps and the answers were computed by us, and nobody has worked through the page with a class.

## The question {#sec:tap-report-lab}

Is the water of this town clean? It sounds like a question with one word as the answer. A report has 25 rows, and each row answers a small part of it.

::: figure fig:tap-report {fig=e2-09-report-of-a-works width=1}
How to read one row of a report. The town and all numbers are invented. Six things belong to a row: what, in which unit, how often, the middle, the largest, and the limit.
:::

Write three predictions before you start. The substance that comes closest to its limit is (nitrate, iron, trihalomethanes, arsenic). Nitrate is highest in (winter and spring, summer, autumn). The number of rows with a zero as the largest value is ______.

::: lab lab:tap-report (One year of tap water) {kind=data data=tap-rennes-2025}

**The data.** The health office of the region took 285 samples of the water of Rennes in 2025. The service Hub'Eau publishes all of them. We made the table of numbers from the list, and the program that did it lies beside the data.

| Data set | What it holds | Where it comes from | Licence |
| --- | --- | --- | --- |
| `tap-rennes-2025` | `numbers.csv`: 25 rows with the number of results, the lowest, the middle and the highest one, and the limit; `samples.csv`: 285 samples; `trihalomethanes.csv`: 15 samples | [@hubeau2026] | Licence Ouverte, Etalab |

Here is a part of `numbers.csv`. A *limit* protects the health. A *reference* says that the works runs as it should.

| what | unit | results | middle | highest | limit or reference |
| --- | --- | --: | --: | --: | --- |
| *E. coli* | in 100 mL | 283 | 0 | 0 | limit 0 |
| pH | | 566 | 8.0 | 8.3 | reference 6.5 to 9 |
| turbidity at the tap | NFU | 281 | 0 | 1.6 | reference 2 |
| nitrate | mg/L | 281 | 17.4 | 41.8 | limit 50 |
| iron | µg/L | 282 | 0 | 216 | reference 200 |
| aluminium | µg/L | 281 | 0 | 52 | reference 200 |
| arsenic | µg/L | 8 | 0 | 0.31 | limit 10 |
| four trihalomethanes | µg/L | 15 | 17.6 | 80.1 | limit 100 |
| sum of pesticides | µg/L | | | 0.082 | limit 0.5 |
| calcium | mg/L | 13 | 53.4 | 65.4 | none |
| sodium | mg/L | 8 | 21.35 | 40.6 | reference 200 |

And here is the middle value of nitrate for each month, in mg/L.

| Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 17.3 | 19.2 | 23.3 | 25.0 | 19.4 | 17.4 | 15.1 | 12.1 | 6.7 | 4.3 | 6.1 | 21.9 |

**What to do.**

1. *Units first.* Put iron, arsenic and the trihalomethanes into mg/L. Which of the three limits is the lowest?
2. *How near?* Divide the highest value by the limit or the reference, for each row that has one. Order the rows by this share.
3. *One row is over its border.* Find it. Is the border a limit or a reference? What would you ask the works?
4. *The year.* Draw the middle values of nitrate against the month, as dots. In which season does the river bring most? Now compare with the highest value of the year. Why is it so far above the middle of any month?
5. *What a zero says.* *E. coli* has 283 zeros and arsenic has some as well. What does "0" mean for a germ that is counted, and what for a substance with a smallest amount that the method finds?
6. *Test the table.* Add up the charges of the middle values: calcium 53.4, magnesium 4.21, sodium 21.35 and potassium 5.49 against hydrogencarbonate 129.3, chloride 52.9, sulfate 14.4 and nitrate 17.4, all in mg/L. Do plus and minus agree?

:::

## What we found

- *The nearest.* Iron comes first with 1.08 of its reference. Nitrate has 0.84 of its limit, the trihalomethanes 0.80, the turbidity 0.8. Arsenic has 0.03.
- *The row that is over.* It is iron: 216 µg/L in one sample of 8 October 2025, with a reference of 200. The sample of a week later was in order. Iron at this amount does not make anybody ill. It says that a pipe gives off rust.
- *The year.* The middle of a month goes from 4.3 mg/L in October to 25.0 in April. The highest single value, 41.8, is from February. The name of the net in the source counts several works, Villejean, Rophémel and Mézières among them. Water of different origin can meet in one town, so one month has high and low samples side by side.
- *The charges.* We get 4.08 mmol/L of plus and 4.19 mmol/L of minus. They differ by less than 3 percent, although the middle values come from different samples. If a row were wrong by a factor of ten, you would see it here.

**What your result rules out.** "The water of a town has *a* nitrate value." In this town it goes from 1.6 to 41.8 mg/L in one year.

**What it does not say.** 285 samples are not all the water of the year. Nobody took one at your tap. One sample of May has a comment that coliform bacteria were found, and in the list the number is missing. The next sample was in order. You see this only if you read the comments and not only the numbers. And the report speaks of the things that were looked for. What nobody measured is not in it.

**Your own town.** Look for the report of your works. Many put it on their page, and others send it when you ask. Take one row, and find its six parts (@fig:tap-report).
