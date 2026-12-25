---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, squared paper and a calculator. All of them are work on paper. Where a town, a study or a substance is invented, the problem says so.

## First steps

::: exercise exr:jdg-three-ages {level=1 kind=computation views=true}
A well has 7 µg of a substance in a litre (invented). A man of 70 kg drinks 2.0 L of it a day, a child of 12 kg drinks 0.9 L, and a baby of 6 kg gets 0.8 L with its milk powder.

1. Compute the three doses in µg for each kilogram and day.
2. Draw three views for the baby: what the mother sees, what is in the bottle, and the formula with its numbers.
3. At 10 µg/L the man has a certain dose. At which concentration does the baby have the same one?
:::

::: figure fig:jdg-problem-town {fig=e2-14-problem-town width=1}
For @exr:jdg-map. A town with a well, a stream, a factory and a road. The ground water flows from left to right. Invented.
:::

::: exercise exr:jdg-map {level=1 kind=context}
Look at @fig:jdg-problem-town. Which of the six sentences names a hazard, and which one says something about a risk? What is missing in the others, so that they would be about a risk?

1. "There is a tank of solvent in the factory."
2. "The town well lies down the slope from the factory, and 2000 people drink from it."
3. "This solvent is a dangerous substance."
4. "The kindergarten has its own well, up the slope."
5. "Of 100,000 people who drink this water for a whole life, about one more becomes ill."
6. "Lorries with petrol pass on the road."
:::

::: exercise exr:jdg-ledger-of-a-limit {level=1 kind=context}
Put these eight statements about an invented limit into the ledger: measured, calculated, still argued about. One of them fits into none of the three columns. What is it?

1. Rats that got 5 mg/kg each day for two years were no different from the others.
2. A person of 60 kg may take in 3 mg a day.
3. People are up to ten times more sensitive than rats.
4. The water in the town has 0.02 mg/L.
5. With this water a person takes in 0.04 mg a day.
6. Children react more strongly than their parents.
7. The laboratory finds 0.001 mg/L with certainty.
8. The limit shall be 0.1 mg/L.
:::

## Two ideas at once

::: exercise exr:jdg-headline {level=2 kind=computation}
Two headlines, both invented. *One:* "18 percent more illness from a common food." Of 1000 people, 50 get this illness in a life of 70 years. *Two:* "Danger tripled near the old works." The illness hits 2 in a million each year.

1. How many of 1000 people get the first illness if they eat this food?
2. How many more cases a year does a town of 20,000 people have from the first headline, and how many from the second?
3. In how many years does the second headline make one more case in this town?
4. Write both headlines again with the number that was missing.
:::

::: exercise exr:jdg-below-detection {level=2 kind=context}
California has a health goal of 0.004 µg/L for arsenic in drinking water [@frisbie2022]. Suppose that the best laboratory in a country finds arsenic down to 0.5 µg/L.

1. The laboratory reports "not found". What do you know, and what do you not know?
2. By which factor would the method have to improve to check the goal?
3. A law writes the goal as a *limit*. Say what happens at the water works on the next day.
4. Why can a goal that nobody can measure still be of use?
:::

::: figure fig:jdg-problem-dangers {fig=e2-14-problem-two-dangers width=1}
For @exr:jdg-two-dangers. Two dangers of the water of an invented works, against the amount of its disinfectant. One falls, the other rises. Both are given in the same unit, cases a year.
:::

::: exercise exr:jdg-two-dangers {level=2 kind=data}
A water works adds a disinfectant. The more it adds, the fewer people become ill from germs, and the more by-products there are (@sec:tap-two-dangers). Read @fig:jdg-problem-dangers. The numbers are invented. No real works has such simple curves.

1. Read both curves at 0, 1, 2, 3, 4 and 5, and write down the sum for each.
2. Where is the sum smallest, and how large is it there?
3. Somebody demands: "The by-products must go down to zero." What does it cost, in cases?
4. The germ curve moves if the spring gets cleaner. In which direction does the best point go?
:::

::: exercise exr:jdg-forty-years {level=2 kind=derivation}
A risk is 1 in 10,000 in each year, and the years do not depend on each other.

1. Derive a formula for the chance that it happens at least once in $n$ years. Start with the chance that it does *not* happen.
2. Compute it for 40 years. Compare with the easy way, 40 times 1 in 10,000.
3. Do the same for 1 in 100 a year and 70 years. Why does the easy way fail now?
4. How large may $n \times r$ be, if the easy way shall be wrong by less than 5 percent?
:::

::: exercise exr:jdg-no-proof {level=2 kind=context}
"There is no proof of harm. A study with 300 people found nothing." The illness hits 1 in 1000 people without the substance (invented).

1. How many cases do you expect among 300 people if the substance is harmless? And if it doubles the risk?
2. Could this study have seen a doubling?
3. About how many people must a study have, so that you expect 10 cases in one group and 20 in the other?
4. Write a better sentence than the one above.
:::

::: exercise exr:jdg-take-apart {level=2 kind=context views=true}
Take @fig:jdg-in-a-limit. It shows what goes into a limit besides health.

1. Choose the limits of two places from @fig:jdg-six-numbers. For each, say which of the four parts could explain the difference to the other.
2. Draw a glass with 7 µg/L as three views: what you see, the particles, the dose for 60 kg and 2 L.
3. The glass is now carried from Germany to Denmark (@fig:jdg-opening has two towns, here it is two countries). Which of your three views changes?
:::

## An evening each

::: figure fig:jdg-problem-budget {fig=e2-14-problem-budget width=1}
For @exr:jdg-best-share. Lives saved by two measures against the money that each gets. A starts steeply and gets tired soon. B starts slowly and goes on for longer. Invented.
:::

::: exercise exr:jdg-best-share {level=3 kind=derivation}
Measure A saves $40\,(1 - \mathrm{e}^{-x/3})$ lives with $x$ million, and measure B saves $25\,(1 - \mathrm{e}^{-y/6})$ lives with $y$ million (@fig:jdg-problem-budget, invented). Together you have $T$ million.

1. How many lives does the *next* million save in A and in B, when $x$ and $y$ are already spent?
2. Derive the best $x$ for a given $T$. Check it with $T = 10$ against @sec:jdg-move.
3. Below a certain $T$ the best plan gives nothing at all to B. Find it.
4. A mayor says: "Out of fairness each gets half." How many lives does this cost with $T = 5$ and with $T = 10$? Name one good reason to do it all the same.
:::

::: exercise exr:jdg-dust-in-a-town {level=3 kind=estimation}
A town has 200,000 people, and about 2000 of them die in a year. The mean of its fine dust, PM2.5, is 13 µg/m³. The guideline of the World Health Organization is 5. For each 10 µg/m³ more, the risk of dying is 1.08 [1.06 to 1.09] times as high [@chenhoek2020].

1. By which factor is the risk higher at 13 than at 5? Give it with its range.
2. Estimate how many deaths a year belong to the dust above 5 µg/m³, with the range.
3. Can anybody give the names of these people? Say why, or why not.
4. The range comes from the study. Name two more doubts that are not in it.
:::

::: figure fig:jdg-problem-alarm {fig=e2-14-problem-false-alarm width=1}
For @exr:jdg-false-alarm. A thousand wells, one square each. The ten dark ones have too much of a substance. The test will be wrong for one well in twenty. Invented.
:::

::: exercise exr:jdg-false-alarm {level=3 kind=derivation}
Of 1000 wells ten have too much of a substance. A quick test is wrong in 5 percent of the cases, in both directions (@fig:jdg-problem-alarm, invented).

1. How many wells get an alarm? How many of these are truly over the limit?
2. Derive a formula for the share of true alarms, with the share $s$ of bad wells and the error $f$ of the test.
3. All wells with an alarm are tested a second time. The second error does not depend on the first. What is the share now?
4. For which $s$ is every second alarm a true one after one test? What does this say about a test for something very rare?
:::

::: exercise exr:jdg-ten-years-later {level=3 kind=computation}
An invented gas behaves like CFC-11. It stays in the air for 52 years, and from 1960 on the same amount comes in each year. Call it one unit a year. The states stop it completely, either in 1987 or ten years later.

1. How much is in the air when it is stopped, in both cases? Use the tub of @sec:wdg-tap-and-drain.
2. The harm ends when the amount falls to 10 units. In which year is this, in both cases?
3. They waited for ten years. By how many years does the harm last longer? Why is it not ten?
4. Do the thought again with a substance that stays for four days. What follows for the word *precaution*?
:::

::: exercise exr:jdg-fifty-of-five-thousand {level=3 kind=context}
An office has a list of 5000 substances that nobody has tested, and money to test 50 in a year. Here are six from the list, all invented.

| Substance | Tonnes in a year | Half-life in water | Collects in fat | Where it is used |
| --- | ---: | --- | --- | --- |
| A | 20,000 | 2 days | no | washing powder |
| B | 3 | 12 years | yes | a seal in machines |
| C | 900 | 6 years | yes | coats for rain |
| D | 100,000 | 1 day | no | inside a closed plant |
| E | 400 | 9 years | no, but it moves with water | paper for food |
| F | 0.01 | 30 years | yes | one laboratory |

1. How long does the office need for the list, if nothing new comes?
2. Choose two of the six for the first year. Write one reason for each, and one reason against your choice.
3. Would you test C and its forty relatives one by one, or as a group? Name the error that each way can make.
4. Which column would you like to have in addition?
:::

::: exercise exr:jdg-your-own {level=3 kind=data}
Do the fifth sentence of @sec:jdg-fifth with a sentence of this week. Write the five lines, and the ledger with three columns. Then give it to somebody who was not there when you wrote it. Does this person understand what you doubt, and why?
:::
