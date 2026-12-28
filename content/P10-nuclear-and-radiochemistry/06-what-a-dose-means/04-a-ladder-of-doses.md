---
title: A ladder of doses
---

Is one millisievert much? A single number has no size. It gets one when others stand beside it. In this section you build a ladder of doses. Each rung has two labels, the dose and the *time*.

## The rungs {#sec:dse-rungs}

::: figure fig:dse-ladder {fig=p10-06-dose-ladder interactive=dse-dose-ladder width=1}
A ladder of effective doses on powers of ten. Natural and artificial sources have the same colour, on purpose. The next table has the sources.
:::

| What | Dose, mSv | Time | Source |
| :---------------------------- | ---------: | :------------ | :------------------- |
| eating one banana, as it is often counted | 0.0001 | the years after it | [@epafoodradioactivity2026] |
| flight from New York to Los Angeles | 0.02 to 0.05 | some hours | [@epacosmic2026] |
| flight from Tokyo to Frankfurt, north route | 0.051 | 14 hours | [@yasuda2026] |
| one X-ray picture of the chest | 0.1 | an instant | [@epadose2026] |
| the potassium in the own body | 0.17 | one year | [@unscear2024annexb] |
| other countries of Europe, mean after April 1986 | below 1 | first year | [@unscearchernobyl2026] |
| natural sources, mean of the world | 3.0 | one year | [@unscear2024annexb] |
| all sources, mean of the United States | 6.2 | one year | [@epadose2026] |
| typical scan by computed tomography | 9 | one examination | [@unscearchernobyl2026] |
| people who stayed in contaminated areas after 1986, mean | 9 | twenty years | [@unscearchernobyl2026] |
| 115,000 people who had to leave in 1986, mean | 30 | 1986 | [@unscearchernobyl2026] |
| 530,000 recovery workers, mean | 120 | 1986 to 1990 | [@unscearchernobyl2026] |

Table: Effective doses with their times. Means of groups. The dose of a single person can be ten times higher.

Go up step by step. From the banana to the workers the ladder spans a factor of a million. And you now have the second answer to "Predict". The flight from Tokyo gives 0.05 mSv. Your own potassium gives 0.17 in a year, more than three such flights.

::: example ex:dse-sixty-two (Sixty-two pictures)
*Given.* The mean person in the United States gets 6.2 mSv in a year [@epadose2026]. A picture of the chest gives 0.1 mSv. *To how many pictures is the year equal, and is the comparison fair?*

*Compute.* $6.2/0.1 = 62$.

*Look back.* The authority itself uses this comparison [@epacalculator2026]. For the sievert it is fair, for the sievert was made for it. But look at what it hides. The pictures reach the chest and the year reaches all of the body, the lungs most of all. The picture is over in an instant. And the mean hides most: many people had no examination in that year, and a few had many. Hardly anybody has 6.2.
:::

## Where a year comes from {#sec:dse-where-a-year}

::: figure fig:dse-year {fig=p10-06-where-a-year-comes-from width=1}
The parts of a year for a mean person in the United States, in millisievert. The data are in `data/P10/year-of-doses` [@epadose2026].
:::

Two bars stand out. *Medicine* gives 48 percent, and half of that comes from computed tomography. *Radon* and its sister thoron give 37 percent. Radon is a gas that comes out of the ground and stays in houses. How much of it a house has can differ a lot from one door to the next. What radon does, and what people do about it in their country, the radiation authority says [@eparadonrisk2026].

What everybody fears, the industry, is a line that you do not see at this scale. It has 0.003 mSv.

Outside the United States the parts are others. For the whole world there is a famous number: 2.4 mSv in a year from natural sources. You find it in most books. In 2025 the committee of the United Nations printed a new one: 3.0 mSv, with a range from 1 to 14 for the people of the world [@unscear2024annexb].

Has the Earth become more radioactive? No. The report says why the number rose: there are more data and better ones, above all for radon, for thoron and for food. *The radiation stayed, and the knowledge moved.* So when somebody shows you a rising curve of such means, ask first whether the method is the same.

## The banana {#sec:dse-banana}

Bananas are famous for their potassium, and people like to count doses in bananas. The authority of the United States gives 0.0001 mSv for one [@epafoodradioactivity2026]. Is it right to add them up?

::: example ex:dse-banana (Two bananas a day)
*Given.* A banana has 13 decays in each second, from 0.41 g of potassium with 31.7 Bq in each gram. Somebody eats two each day for a year. *Does the dose from potassium double?*

*A naive sum.* $2\times365\times\qty{0.0001}{mSv} = \qty{0.073}{mSv}$. That would be nearly half of the 0.17 mSv from the potassium of the body.

*What the body does.* It keeps its potassium at a level. What comes in too much goes out again within hours, through the kidneys [@wikipediabanana2026]. So the amount in the body stays near 140 g, and with it the 4400 Bq.

*Result.* After a year of bananas the dose from potassium is still about 0.17 mSv. The naive sum counts atoms that left long ago.
:::

::: figure fig:dse-potassium-level {fig=p10-06-potassium-has-a-level width=1}
A tub with an overflow. More potassium comes in, and more goes out. The level stays, and so does the dose. Drawn.
:::

The committee of the United Nations says the same thing: the dose from potassium does not depend on how much a person eats [@unscear2024annexb]. For a substance without such a level the sum would be right, and in the next section you meet the time that decides it. The banana is a good joke and a bad unit [@wikipediabanana2026].

## A fair comparison {#sec:dse-fair}

Compare two doses only when you can answer three questions. *Are both in the same unit?* A milligray to the lungs and a millisievert to the body are no pair. *What are the two times?* A dose in a year beside a dose in a second is allowed, if you say so. *Who gets them?* A mean over a country and the dose of one patient are different things.

And one question no ladder answers: what was the dose *for*? The authority of the United States puts it like this: whether somebody needs a picture is a matter of the medical need, and not of the sum of earlier doses [@epacalculator2026]. A scan can show what no hand can feel. The sievert counts the price and never the gain.

::: figure fig:dse-check-two-doses {fig=p10-06-check-two-doses width=1}
Two invented people get a dose. The curves show how much comes in each hour. Which of the two has the larger dose?
:::

::: check chk:a-ladder-of-doses
1. Look at @fig:dse-check-two-doses. What in the picture is the dose? Which person has more?
2. Somebody flies from Tokyo to Frankfurt and back, once in a year. About how many millisievert is that, if both flights take the same route? To which rung is this near?
3. A headline says "Natural radiation up by a quarter!" It shows 2.4 and 3.0. What do you write to the newspaper?
4. Why do both kinds of sources have the same colour in @fig:dse-ladder?
:::
