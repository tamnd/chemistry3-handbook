---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Where a number is invented, the text says so. All plants, towns and people in these problems are invented, if no source stands beside them.

## First steps

::: exercise exr:rtk-quiet-year (A quiet year) {level=1 kind=computation}
In one industry large accidents happen 0.23 times a year on average, by chance.

- *(a)* How likely is a year without one?
- *(b)* And five years in a row?
- *(c)* Five quiet years have just passed. How likely is it that the sixth is quiet too?
:::

::: exercise exr:rtk-five-measures (Which layer?) {level=1 kind=context}
Five measures of a plant are on a list. Sort each into one of the five layers of @sec:rtk-five-layers.

- *(a)* A ditch around the tank catches what runs out.
- *(b)* The substance comes in small loads each week, and not in a large one each month.
- *(c)* At each change of shift two people go through a sheet together.
- *(d)* A bell rings when the tank is nearly full.
- *(e)* The school practises each spring what to do when the siren sounds.
- *(f)* One of the five still helps when the power is off and everybody is asleep, and it has nothing to catch. Which one?
:::

::: exercise exr:rtk-three-facts (One line) {level=1 kind=data}
This line stands in an invented record: *Moorfield county, 2023, methanol, 12.5 t to the air, 0.4 t to the water, 60 t sent away for treatment, estimated.*

- *(a)* Write down three facts that the line gives you.
- *(b)* How many kilograms go to the air on an average day?
- *(c)* Why may "on an average day" be a wrong picture?
- *(d)* Where should a neighbour of *another* place ask a question about this line?
:::

::: exercise exr:rtk-count-of-sixteen (Sixteen) {level=1 kind=computation}
A town has 16 cases of an illness in a usual year.

- *(a)* In which range do you expect most years?
- *(b)* This year there are 22. Is this a reason for an alarm?
- *(c)* A whole county has 160 cases in a usual year, and this year it has 220. The factor is the same. Is the answer the same too?
:::

## Two ideas

::: exercise exr:rtk-tree-from-a-report (A report to take apart) {level=2 kind=context views=true}
@fig:rtk-problem-report is an invented report on a small works beside a river.

- *(a)* Draw the tree of causes. The end "waste water reaches the river" stands on the right.
- *(b)* Put each cause into one of the five layers.
- *(c)* Which cause was a question that nobody answered? Who should have answered it?
- *(d)* Write the headline of a bad newspaper, and then the one of a good one.
- *(e)* The works wants to spend money on *one* thing. Which one would you choose?
:::

::: figure fig:rtk-problem-report {fig=t4-14-problem-invented-report width=1}
The report. The works, the river and the days are invented.
:::

::: exercise exr:rtk-one-power-line (One plug for two) {level=2 kind=computation}
A pump keeps a tank cool, and a siren warns the street. Each of them fails 1 time in 10 when it is needed. Both hang on one power line, and the line is dead 1 time in 50.

- *(a)* How likely is it that both fail, if you forget the power line?
- *(b)* And with the line? By which factor were you wrong?
- *(c)* The siren gets a battery of its own. Compute again.
- *(d)* What was cheaper, the battery or a second siren on the same line? Which one helps more?
:::

::: exercise exr:rtk-jobs-and-breath (Jobs and breath) {level=2 kind=data}
Take the numbers of @fig:rtk-shares-at-the-fence [@ash2018].

- *(a)* For both groups divide the share of the exposure by the share of the jobs.
- *(b)* Do the same with the better paid jobs.
- *(c)* Which number would you find if the people who breathe the air also had the jobs?
- *(d)* "So the plants chose to move to these people." Does the figure show this?
:::

::: exercise exr:rtk-sixty-words (Sixty words) {level=2 kind=context}
Write the leaflet for the empty fridge of the first page. The plant has ammonia in a tank. You have 60 words.

- *(a)* Which four or five things must be in it? Take the list of @sec:rtk-must-be-told.
- *(b)* Write it.
- *(c)* Which word would a child of ten years not know? Replace it.
- *(d)* What must you find out from the authority before the leaflet is true?
:::

::: exercise exr:rtk-the-healthiest-town (The healthiest town) {level=2 kind=computation}
A rare illness hits 2 people a year in a town of a given size. There are a hundred such towns. You can set the mean in @fig:rtk-hundred-towns to 2 and look.

- *(a)* In how many towns do you expect five or more cases by chance?
- *(b)* In how many do you expect none at all?
- *(c)* A magazine visits one of the towns with none and asks what the people there eat. What do you write to the magazine?
- *(d)* How could the magazine find out if the town is special?
:::

::: exercise exr:rtk-all-permits (It has all its permits) {level=2 kind=context}
A speaker says: "The plant has all its permits. So nobody can be harmed."

- *(a)* What does a permit say, and what does it not say?
- *(b)* Give an example from this chapter in which the rules of the place were kept, or there were none, and the harm still came.
- *(c)* Turn the sentence into one that is true.
- *(d)* A neighbour answers: "Permits are worth nothing." What is wrong with this?
:::

## Longer ones

::: exercise exr:rtk-none-in-t-years (None in t years) {level=3 kind=derivation}
Accidents come on average $\lambda$ times a year, by chance, and none knows of another. Find the chance of none in $t$ years without the law for rare events.

- *(a)* Cut the time $t$ into $n$ short pieces. How likely is one piece without an accident, if $n$ is large?
- *(b)* All pieces must be quiet. Write down the product.
- *(c)* Let $n$ grow. Which function comes out?
- *(d)* Take $\lambda t = 2.3$. Compute the product for $n = 10$ and $n = 1000$, and compare it with 0.100.
- *(e)* Where in your derivation did you use that no accident knows of another? Name a real case in which this is wrong.
:::

::: exercise exr:rtk-how-long-to-wait (How long must we wait?) {level=3 kind=derivation}
A new law is to halve the rate of large accidents. The old rate is $\lambda$ a year.

- *(a)* How many accidents do you expect in $T$ years without the law, and how many with it?
- *(b)* The count without the law strays by about its root. Demand that the difference is at least twice this scatter. Show that $T \ge 16/\lambda$.
- *(c)* Compute $T$ for $\lambda = 0.23$ a year. Who will still be there to read the result?
- *(d)* Say the law stops *all* such accidents. After how many quiet years is the chance of such a quiet time by luck below 5 percent?
- *(e)* The same plants count small faults, such as alarms that were switched off: 50 a year. How long must you wait to see that *these* were halved?
- *(f)* What follows for the way in which one should watch a rare danger?
:::

::: exercise exr:rtk-a-better-study (A better study) {level=3 kind=context}
In a town beside a plant more people have a disease of the lungs than in the rest of the country. You may plan a study.

- *(a)* Name three things other than the plant that could give the same result.
- *(b)* Whom do you compare with whom?
- *(c)* What do you measure, and where?
- *(d)* When do you draw the border of the region, and why then?
- *(e)* Which result would convince you that the plant has to do with it? Which one would convince you of the opposite? Write both down before you begin.
- *(f)* The firm offers to pay for the study. What do you ask for?
:::

::: exercise exr:rtk-who-moves-the-school (Who pays for the school?) {level=3 kind=estimation}
A school with 400 children stands 600 m from a plant. The new law allows none within 1,000 m. The school was there first. All prices here are invented: a new school costs 30,000 euros for each child. The plant could also move its tank 700 m away. This costs 3 million euros at once, and 200,000 euros a year for a longer pipe and one more shift.

- *(a)* What does it cost to move the school?
- *(b)* What does it cost to move the tank, over 30 years?
- *(c)* The plant pays 600,000 euros a year in taxes to the town. How many years of taxes is the new school?
- *(d)* Who gains and who pays in each case? Make a table with the plant, the town and the parents.
- *(e)* Does your answer change if the plant was there first?
- *(f)* Which cost is missing from the whole calculation?
:::

::: exercise exr:rtk-three-laws (Three laws) {level=3 kind=data}
Take the years of @fig:rtk-law-after-accident.

- *(a)* How many years lie between each accident and the law that came after it?
- *(b)* Which hole of @sec:rtk-five-lines does each of the three laws try to close?
- *(c)* "Laws come only after accidents." Give two reasons why a figure like this one would show this *even if it were not true.*
- *(d)* How would you look for laws that came before any accident?
- *(e)* Which hole of the four places is still open where you live? Write one question to your town hall.
:::

::: exercise exr:rtk-less-in-store (Less in store, more on the road) {level=3 kind=derivation views=true}
A plant uses up a dangerous substance. It keeps at most $S$ tonnes in store, and trucks bring what is missing. A small store worries the neighbours less, but then more trucks go through the town. Somebody gives points for the worry: $aS$ for the store and $b/S$ for the trucks. The points are invented.

- *(a)* Why does the part of the trucks go with $1/S$?
- *(b)* Draw both parts and their sum against $S$, for $a = 2$ and $b = 5000$.
- *(c)* Show that the sum is smallest at $S = \sqrt{b/a}$, and that both parts are equal there.
- *(d)* Compute $S$ and the sum. How much worse is half of this store, and how much worse is twice of it?
- *(e)* The people beside the road are not the people beside the fence. What does the sum hide?
- *(f)* Name a third way that makes both parts smaller.
:::
