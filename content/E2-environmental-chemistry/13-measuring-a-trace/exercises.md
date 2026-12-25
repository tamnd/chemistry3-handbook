---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, squared paper and a calculator. All of them are work on paper, and nobody has to take a sample for them. Where the numbers are invented, the problem says so.

Many answers here are sentences and not numbers. Write them down in full. A sentence in the head is always a little better than the one on paper.

## First steps

::: exercise exr:trc-five-blanks {level=1 kind=computation}
Five field blanks for a pesticide give the signals 0.12, 0.20, 0.09, 0.17 and 0.12. With 1 µg/L more in the water the signal rises by 0.40. The numbers are invented.

1. Find the mean and the standard deviation of the blanks.
2. At which signal does the line stand, and what is the detection limit?
3. Two samples give the signals 0.25 and 0.30. For which one do you say "found"?
4. The laboratory reports numbers from 1 µg/L on. Write the sentence for each of the two samples.
:::

::: exercise exr:trc-last-page-first {level=1 kind=data views=true}
@fig:trc-problem-report is a report about the water of a well. It has four faults.

1. Find all four. Begin with the last page.
2. Which of the numbers may you still use?
3. For which fault must somebody go to the well again?
:::

::: figure fig:trc-problem-report {fig=e2-13-problem-report width=1}
For @exr:trc-last-page-first. A report of two pages. The well, the laboratory and the numbers are invented.
:::

::: exercise exr:trc-fill-the-ledger {level=1 kind=context}
A cheap sensor hangs on a wall. Say for each sentence if it is *measured*, *calculated* or *still argued about*.

1. The eye of the box gets more light in the evening than at noon.
2. The box shows 42 µg/m³.
3. With the correction for the humidity these are 22 µg/m³.
4. Of 49 boxes 46 read more than their station.
5. A box that has hung in the smoke of many fires still shows the right value.
6. The mean of 100 such boxes has an error of 5 µg/m³.
:::

## Two ideas at once

::: exercise exr:trc-grains-for-ten-percent {level=2 kind=derivation}
A trace sits in a few grains. You expect $n$ of them in your spoon, and they lie about by chance. Then the number in the spoon scatters by $\sqrt{n}$ from spoon to spoon (@eq:qst-relative).

1. Write the relative error of the spoon as a formula of $n$.
2. How many of the rare grains must you expect, so that the error is 10 percent? And for 3 percent?
3. In the sand there is one flake in each gram, on average. How large must the spoon be for 10 percent?
4. You have a mill that breaks each flake into 1000 crumbs, and then you mix well. How large must the spoon be now?
:::

::: exercise exr:trc-two-laboratories {level=2 kind=data views=true}
Six bottles were shaken and divided. Half of each went to laboratory one, which reports from 0.5 µg/L on. The other half went to laboratory two, which reports from 1 µg/L on. @fig:trc-problem-two-labs shows the results. The numbers are invented.

1. For which bottles do the two agree?
2. For which bottles do they disagree, and why?
3. Somebody types 0 for each "below" and finds that laboratory two has the lower mean, so that "it works badly". What do you answer?
4. Two bottles are a real quarrel. What should be done next?
:::

::: figure fig:trc-problem-two-labs {fig=e2-13-problem-two-labs width=1}
For @exr:trc-two-laboratories. Six bottles and two laboratories. A dot with a bar is a number with its uncertainty. A band goes from zero up to the reporting limit. The numbers are invented.
:::

::: exercise exr:trc-foot-of-a-pile {level=2 kind=context}
A lorry has tipped a pile of crushed brick at a building yard. Such a pile has large pieces and dust in it. The report about it is based on one shovel from the foot of the pile.

1. When a pile is poured, large pieces roll down further than small ones. What does the shovel have too much of?
2. Suppose the trace sits in the dust. Is the report too high or too low?
3. Would ten shovels from the foot be better? Which kind of error do they mend?
4. At which moment would it have been easy to take a fair sample?
:::

::: exercise exr:trc-one-hot-day {level=2 kind=data views=true}
On 8 July 2019 there are numbers for 25 boxes of the test and for the stations beside them. @fig:trc-problem-one-day shows both numbers for each box. Some stations have more than one instrument, and then the mean of the instruments is drawn.

1. How many boxes hung beside a station with a mean of more than 35 µg/m³, and how many boxes showed more than 35 themselves?
2. The mean of the 25 dots is 13.3 µg/m³ for the station and 24.1 for the box. Does the mean of 25 boxes help here?
3. Look at the eight boxes of Iowa by themselves. They showed 49.3 on average, and the stations beside them 24.1. What is the ratio? And for the other 17 boxes, with 12.2 against 8.2?
4. With the correction the 25 boxes have a mean of 14.6. What would you have told a newspaper on that evening?
:::

::: figure fig:trc-problem-one-day {fig=e2-13-problem-sensor width=1}
For @exr:trc-one-hot-day. One day and 25 boxes. Each dot is a box, with its own mean and the mean of all instruments of its station. The eight boxes of Iowa hung at five stations. The filled dots are in Iowa. Measured [@barkjohn2021].
:::

::: exercise exr:trc-molecules-in-a-drop {level=2 kind=computation}
A water has 1 ng/L of a substance with 250 g/mol.

1. How many molecules of it are in a litre?
2. How many are in a drop of 0.05 mL?
3. You thin the water one to ten, again and again. After how many steps does a litre have less than one molecule on average?
4. At some step a litre has *one* molecule on average. In which part of such litres is none at all?
:::

::: exercise exr:trc-no-pesticide {level=2 kind=context}
"We found no pesticide in any of our 40 samples of apples." This stands on the wall of a shop.

1. Write five questions that you must ask before the sentence tells you anything.
2. The answers are: the shop looked for 12 substances, with a reporting limit of 0.05 mg/kg, on apples from one farm in May. Write the sentence in an honest form.
3. The shop next door says: "We found traces of three pesticides in our apples." It looked for 500 substances with a limit of 0.001 mg/kg. Whose apples have less in them?
:::

## Three stars

::: exercise exr:trc-hot-spot {level=3 kind=derivation}
In a field of 100 m by 100 m something is buried. It makes a round spot with the radius $R$. You take samples on a square grid with the distance $G$ from point to point (@fig:trc-problem-grid).

1. Show that the chance to hit the spot is $\pi R^2/G^2$, as long as $R$ is not larger than $G/2$.
2. How large is the chance for $R = 5$ m and $G = 20$ m? How many samples are this?
3. All samples are clean. A report says: "There is no spot in the field." What may it say?
4. From which $R$ on is the spot hit for sure?
5. How many samples do you need to hit each spot of 5 m for sure?
:::

::: figure fig:trc-problem-grid {fig=e2-13-problem-grid width=1}
For @exr:trc-hot-spot. A field of 100 m by 100 m with a grid of 20 m. The spots all have a radius of 5 m, and somebody drew them where the grid does not know of them. Which are hit? A drawing.
:::

::: exercise exr:trc-eighty-below {level=3 kind=data}
In the second round of the search each of the 4435 water works has a highest value for PFOA. At 3650 of them it is "below 4 ng/L". The other 785 have numbers. Of these, 627 are 5 or more, 290 are 8 or more, 188 are 10 or more, 33 are 20 or more, and 4 are 40 or more. None is 70 or more.

1. Which percentage of the works is below the limit?
2. What is the median of the highest values?
3. What can you say about the value that nine of ten works do not exceed?
4. The 785 numbers add up to 6713 ng/L. Between which two values is the mean of all works?
5. Why is this mean of little use? Name a better number for a newspaper.
:::

::: exercise exr:trc-cost-of-fifty {level=3 kind=estimation}
A town wants to know the mean of a trace in the soil of its parks. It has 30,000 in its own money. To walk to a place and to fill a bag costs 200. Three laboratories make an offer, and each price is for one bag:

| Laboratory | Price | Scatter of its results |
| --- | --: | --: |
| ordinary | 400 | 10 percent |
| the best | 1000 | 3 percent |
| simple | 100 | 25 percent |

The soil differs by 40 percent from place to place. All numbers are invented.

1. Guess first: which laboratory gives the best mean?
2. How many bags can the town pay with each of them?
3. Compute the relative uncertainty of the mean for each.
4. Which two questions must you ask the simple laboratory before you choose it?
5. Of the bags, one in ten should be a blank or a double. What does this change?
:::

::: exercise exr:trc-one-day-is-not-enough {level=3 kind=data views=true}
Somebody hangs a box beside the station for a single day, 4 March 2019, and sees: the box shows 1.3 µg/m³ too little. He writes down "+1.3" and hangs the box on his wall. @fig:trc-problem-one-week shows that day and the days around it, at the same place in the state of Washington.

1. What does his rule give for 9 March, when the box showed 30.9? What did the station show?
2. Which rule would he have found if he had come on 9 March instead?
3. What was different on the two days? Use the lower part of the figure.
4. Compute the value for 9 March with @eq:trc-correction.
5. Write one instruction for him: how long, and on which kind of days?
:::

::: figure fig:trc-problem-one-week {fig=e2-13-problem-one-week width=1}
For @exr:trc-one-day-is-not-enough. Eight days at one place in March 2019. Above, the station and the box. Below, the humidity in the box. Measured [@barkjohn2021].
:::

::: exercise exr:trc-blank-above-the-sample {level=3 kind=context}
A river was sampled at five places. The samples have 0.9, 1.4, 1.1, 0.8 and 6.2 µg/L of zinc. The one field blank of the day has 1.2 µg/L.

1. A colleague subtracts 1.2 from each. What does he get, and what is strange?
2. May one say that there is no zinc at the first four places?
3. What may one say about the fifth place? Be careful.
4. One field blank was taken for five places. What would three of them have told you?
5. Write two sentences for the report.
:::

::: exercise exr:trc-map-of-a-country {level=3 kind=context}
@fig:trc-problem-map shows a country with 100 water works, three times. The laboratories got better from map to map: the limit fell from 40 to 10 and to 4 ng/L. The water stayed the same.

1. Count the dark dots on each map.
2. Write the three headlines that a careless newspaper would print, one for each year.
3. How would you draw the maps so that they do not lie? Give two ways.
4. The next laboratories will reach 0.1 ng/L. What will the map look like, and what will it tell?
5. Think of the opposite case. In which case would you *not* notice that things get worse?
:::

::: figure fig:trc-problem-map {fig=e2-13-problem-map width=1}
For @exr:trc-map-of-a-country. One country and three limits. Each dot is a water works, and a dark dot means "found". The country is invented. The shares are those of the 4435 works of the second round, rounded to whole dots [@epaucmr2026].
:::
