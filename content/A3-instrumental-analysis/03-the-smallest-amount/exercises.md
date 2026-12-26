---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, squared paper and a calculator. All of them are work on paper. The numbers are invented, unless a problem names a source.

Guess the size of each answer before you compute it.

## First steps

::: exercise exr:det-ten-blanks {level=1 kind=computation}
Ten readings of a blank gave 12, 15, 11, 13, 14, 12, 16, 13, 11 and 13 counts. The calibration line rises by 2.0 counts for each µg/L.

1. Compute the mean and the standard deviation of the blanks.
2. Where is the line for 5 percent of false alarms, if you use the factor 1.645?
3. How large is the detection limit in µg/L?
4. One of the ten blanks lies above the line. Which one? Do you throw it away?
5. For ten blanks the factor of Student is 1.83. What does it do to the line and to the limit?
:::

::: exercise exr:det-hundred-alarms {level=1 kind=computation}
A laboratory measures 100 clean waters.

1. The line stands at 1.645 standard deviations. How many false alarms do you expect?
2. How likely is at least one?
3. Answer both questions for a line at three standard deviations, where 0.135 percent of the blanks cross it.
4. The laboratory wants at least one false alarm in only 5 of 100 such series. Does the line belong at about 2, 3.3 or 5 standard deviations?
:::

::: exercise exr:det-which-mistake {level=1 kind=context views=true}
A false alarm, a miss, or a right answer? Decide for each story, and draw the four fields of @fig:det-four-fields with the stories in them.

1. A detector for smoke stays silent, and there is a small fire in the bin.
2. A cook tastes "salt" in a soup to which nobody has added any, and there is none in it.
3. A laboratory writes "iron: not detected, less than 6 µg/L". The water has 2 µg/L.
4. A gate at an airport beeps because of a belt.
5. For which of the two mistakes would you rather have more at the gate? And for a program that throws unwanted letters away?
:::

::: exercise exr:det-word-for-report {level=1 kind=context}
Imagine a laboratory that has no line. It prints each number as it comes from the calibration. This week it prints for the manganese of three wells: 0.3, −0.4 and 7.3 µg/L. The blank scatters by 0.5 µg/L.

1. What will the owner of the second well think?
2. What will the owner of the first well think, and why is it not wise to believe it?
3. Compute the line and the limit, and write three sentences for the three owners.
4. What is lost if the laboratory keeps only the sentences and throws the numbers away?
:::

## Two ideas at once

::: exercise exr:det-two-methods {level=2 kind=data}
A laboratory has two methods for the same metal. The quick one takes one minute for a reading: its blank gives 50 counts and scatters by 6, and the slope is 4 counts for each µg/L. The slow one takes 16 minutes. Its blank gives 20 counts and scatters by 1.5, and the slope is 2.0. @fig:det-two-methods shows for each of them the blank and a water with 2.5 µg/L.

1. Which panel belongs to which method? Say how you see it.
2. Compute the line in counts and the detection limit in µg/L for both.
3. How often does each method miss the water with 2.5 µg/L? Estimate it from the figure.
4. You take the mean of four quick readings. What is the limit now?
5. You have 16 minutes for one water. Which method do you take? What do you have to know about the drift before you decide?
:::

::: figure fig:det-two-methods {fig=a3-03-problem-two-methods width=1}
For @exr:det-two-methods. Each panel has the hill of the blank, the hill of a water with 2.5 µg/L, and the line for 5 percent of false alarms.
:::

::: exercise exr:det-water-report {level=2 kind=context views=true}
@fig:det-water-report shows a report about the water of one tap. The notebook of the laboratory says more. The limits are 0.03 mg/L for calcium, 0.006 mg/L for iron, 5 µg/L for copper, 1.6 µg/L for manganese and 2 µg/L for zinc. The uncertainty of the calcium is 2 percent. Next to nickel it says "bottle lost".

1. Find a fault in five of the six lines.
2. Which fault can do the most harm, and to whom?
3. Write the whole report again.
4. Somebody at home reads your new report. Which words does he need to have explained?
:::

::: figure fig:det-water-report {fig=a3-03-problem-water-report width=0.9}
For @exr:det-water-report. A report with six lines. A model.
:::

::: exercise exr:det-dirty-blank {level=2 kind=data}
A laboratory reads eight blanks in two ways. For the first row, pure water went straight into the instrument. For the second row it went through beakers, acid and a hot plate, like a sample. The numbers are iron in µg/L.

| Blank | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Straight | 0.1 | −0.4 | 0.6 | −0.2 | 0.3 | −0.5 | 0.2 | −0.1 |
| Whole way | 4.1 | 2.2 | 3.0 | 9.8 | 2.6 | 3.4 | 2.9 | 4.0 |

1. Compute the mean and the standard deviation of both rows.
2. The factor of Student for eight blanks is 1.89. Compute both limits as twice this factor times the scatter.
3. The mean of the second row is subtracted from each sample. Does this repair the limit?
4. Without the 9.8 the second row has a scatter of 0.70 and a limit of 2.7 µg/L (for seven blanks the factor is 1.94). May you leave it out?
5. What would you do on the next morning?
:::

::: exercise exr:det-seven-or-twenty {level=2 kind=computation}
What would you pay for? One reading takes ten minutes, whether it is a blank or a sample. The true scatter is 2.0 counts, and the slope is 4.0 counts for each µg/L. You have read seven blanks. There is time for 13 more readings today, and 13 samples are waiting for their only reading.

1. With seven blanks the factor for the line is 1.94, with twenty it is 1.73. Compute both detection limits as twice the factor times the scatter, divided by the slope.
2. With seven blanks the scatter that you *find* lies between 0.45 and 1.55 times the true one, in 95 of 100 cases. With twenty it is between 0.68 and 1.31 times. Between which limits can your answers of question 1 lie?
3. In place of the 13 blanks you read each of the 13 samples a second time and take means. What is the limit for a mean of two, with the factor for seven blanks?
4. For what would you spend the 13 readings if you must tell a judge how good your limit is? And if you want to see less?
:::

::: exercise exr:det-mean-of-ten {level=2 kind=computation}
An instrument scatters by 2.0 counts from reading to reading. Dirt from the beakers adds a scatter of 1.5 counts from beaker to beaker. The slope is 4.0 counts for each µg/L, and both scatters are well known.

1. How large is the scatter of one reading of one beaker, and which detection limit follows?
2. You read the *same* beaker ten times and take the mean. What are scatter and limit now?
3. You fill ten beakers, read each once, and take the mean. What now?
4. A colleague says: "With ten readings the limit falls by the root of ten." When is he right?
:::

::: exercise exr:det-many-less-than {level=2 kind=data}
A laboratory measures the iron of a brook in each month of a year. Seven months give 6.4, 7.1, 7.9, 8.6, 10.2, 12.0 and 15.8 µg/L. For the other five the list says "less than 6.0".

1. Between which two values does the mean of the year lie?
2. How large is the median? Why do you not need the five missing numbers for it?
3. How many months may be below the limit before the median is lost? What can you still say then?
4. The five bottles were kept and are measured with a better instrument. It gives 5.1, 4.4 and 3.0 µg/L, and twice "less than 2.0". Between which values does the mean lie now?
5. A newspaper takes the two lists and writes: "Iron in the brook has risen from 5.7 to 6.7." Explain what happened.
:::

## For an evening

::: exercise exr:det-derive-329 {level=3 kind=derivation}
@der:det-two-times has used the same share for both mistakes and the same scatter for both hills. Now drop these two helps.

1. Let $z_\alpha$ be the height that cuts off the share $\alpha$ from the upper end of a bell with a standard deviation of 1. You accept a share $\alpha$ of false alarms and a share $\beta$ of misses. Show that the signal at the limit is $(z_\alpha + z_\beta)\,s$.
2. Compute the factor for $\alpha = \beta = 0.05$, for $\alpha = \beta = 0.01$, and for $\alpha = 0.00135$ with $\beta = 0.5$. Take $z = 1.645$, 2.326, 3.000 and 0.
3. Which of the three is the "three times the scatter" of the old books? What does it promise?
4. The hill of the sample is wider than the one of the blanks, $s_\mathrm{S} = 1.5\,s_\mathrm{B}$. What is the factor for 5 and 5 percent?
5. A result is the mean of $n$ readings. How does the limit depend on $n$?
:::

::: exercise exr:det-chance-of-miss {level=3 kind=derivation}
How often is a glass with the amount $x$ missed? You know two answers: 95 percent for $x = 0$, and 5 percent at the detection limit.

1. Show that the share of misses is the area of a bell with a standard deviation of 1 that lies below the height $1.645 - b_1 x/s_\mathrm{B}$.
2. The area below 1.645 is 95 percent, below 0.645 it is 74, below −0.355 it is 36, below −1.355 it is 8.8 and below −2.355 it is 0.9 percent. Compute with these numbers the chance to be *seen* for 0, 0.5, 1.0, 1.5 and 2.0 µg/L in our model instrument ($s_\mathrm{B} = 2$, $b_1 = 4$).
3. Draw the curve. Where is it steepest, and what stands there?
4. Show that for *every* instrument the curve is the same if you measure the amount in units of its detection limit. How often is a sample with half of the limit found?
5. How would the curve look if the limit were a wall?
:::

::: exercise exr:det-blanks-in-a-year {level=3 kind=estimation}
How many blanks does a laboratory need, so that it knows its scatter to 10 percent? Does it get them in a year?

A standard deviation that was computed from $n$ readings is itself uncertain by the share $1/\sqrt{2(n-1)}$ (@eq:sca-s-of-s).

1. Compute $n$ for 10 percent and for 5 percent.
2. Estimate how many blanks a laboratory reads in a year if a blank stands at the start and at the end of each series. Choose the number of series in a day and of working days yourself.
3. To how many percent could it know its scatter after a year?
4. You could also read 51 blanks on one afternoon. Why is it better to take them from many days?
5. What could change during the year, so that the old blanks do not count any more?
:::

::: exercise exr:det-traces-found {level=3 kind=context views=true}
A headline: "Traces of caffeine found in the river! Ten years ago it was clean." The old report says "caffeine: not detected, less than 100 ng/L". The new one says "8 ng/L", and its detection limit is 1 ng/L. (One nanogram, ng, is a thousandth of a microgram. All numbers are invented.)

1. Draw a line with steps of ten from 0.1 to 1000 ng/L. Mark both limits, the new value, and the region in which the old value can lie.
2. Has the caffeine become more? What do the two reports say about it, and what do they not say?
3. Take 80 mg of caffeine for a cup of coffee. How many litres of the river hold as much?
4. Write a headline and one sentence that are true.
5. The old laboratory still has its notebook with the raw numbers of 200 samples of that time. How could they help?
:::

::: exercise exr:det-two-laboratories {level=3 kind=data}
Two honest laboratories have the same type of instrument and publish a "detection limit" for the same metal. A says 0.8 µg/L and B says 2.5 µg/L. You ask how they did it.

| | Laboratory A | Laboratory B |
| --- | --- | --- |
| Blanks | fifty, all on one afternoon | five, on five days |
| Scatter of the blanks, counts | 2.0 | 2.3 |
| Factor | 1.645 | 2 × 2.13 |
| Slope, counts for each µg/L | 4.0 | 4.0 |

1. Compute both limits.
2. Which of the two numbers is a line and which one is a promise?
3. Give both laboratories the same factor, 3.29. How far apart are they now?
4. Why does B find a larger scatter? Give two possible reasons.
5. Which three things must stand next to a limit, so that nobody has to ask?
:::
