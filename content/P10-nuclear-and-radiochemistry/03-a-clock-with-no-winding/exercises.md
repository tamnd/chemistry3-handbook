---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute. All of this is work on paper, and invented numbers are marked. Half-lives stand in the table in @sec:clk-grams. A year has 365.25 days.

## First steps

::: exercise exr:clk-iodine-eighty-days {level=1 kind=computation}
**Eighty days.** Iodine-131 has a half-life of 8.025 days.

- *(a)* What share is left after 80 days? Do it first in your head, with ten half-lives.
- *(b)* After how many days is one percent left?
- *(c)* A sample begins with $10^{12}$ atoms. How many are there after 160 days?
- *(d)* Somebody says after 80 days: "Nearly nothing is left, so the last atoms will soon be gone, too." How long does the half of these last atoms need?
:::

::: exercise exr:clk-caesium-in-years {level=1 kind=computation}
**One atom of caesium.** The half-life of caesium-137 is 30.08 years.

- *(a)* What is its decay constant for each year? With which chance does one atom decay in the next year?
- *(b)* What is the mean life?
- *(c)* With which chance is a certain atom still there after 100 years?
- *(d)* An atom of caesium-137 is sixty years old and still there. With which chance will it decay in the next year?
:::

::: exercise exr:clk-behind-a-megabecquerel {level=1 kind=computation}
**A million decays per second.** A sample of fluorine-18 has an activity of 1 MBq, a million decays in each second. The half-life is 109.77 minutes.

- *(a)* How many atoms are in it?
- *(b)* What is their mass? The molar mass is 18.0 g/mol.
- *(c)* What are the number of atoms and the activity a day later?
- *(d)* Compute with the formula after how many hours less than one atom is left. What does "less than one atom" mean?
:::

::: figure fig:clk-problem-jars {fig=p10-03-problem-three-jars width=1}
Three jars, each with 64 atoms at the start, and three curves, for @exr:clk-three-jars. The lower row shows the jars after six hours. The numbers are invented.
:::

::: exercise exr:clk-three-jars {level=1 kind=data views=true}
**From three jars to three curves.** Each jar of @fig:clk-problem-jars holds one nuclide.

- *(a)* Which curve belongs to which jar?
- *(b)* What are the three half-lives?
- *(c)* Draw jar P as it looks after 12 hours. Must your drawing look like that of your neighbour?
- *(d)* Which jar has the largest activity at the start, and which one after six hours? Write a table with the numbers in decays per hour.
:::

## Two ideas together

::: exercise exr:clk-grams-of-iodine {level=2 kind=computation}
**The book of the nuclei.** A sample of iodine-131 has 100 MBq. The number is chosen for this problem.

- *(a)* Write the equation of the decay with all mass numbers and charges. Iodine has 53 protons, and a beta comes out.
- *(b)* How many atoms of iodine-131 are there?
- *(c)* What is their mass?
- *(d)* A gram of ordinary potassium has 31.7 decays per second. How many tonnes of potassium have the same 100 MBq?
:::

::: figure fig:clk-problem-five {fig=p10-03-problem-five-readings width=1}
Five counts of one nuclide on an axis with equal factors, for @exr:clk-five-readings. Invented, with the scatter of a real count.
:::

::: exercise exr:clk-five-readings {level=2 kind=data}
**Five readings.** A counter ran for one minute at each of five times. The background is already subtracted, and the numbers are invented.

| Time in h | 0 | 5 | 10 | 15 | 20 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Counts | 3984 | 2463 | 1477 | 896 | 530 |

- *(a)* Lay a ruler on the points of @fig:clk-problem-five and read the half-life.
- *(b)* Compute it from the first and the last count.
- *(c)* Compute it from the first two counts. Why does the answer lie farther off?
- *(d)* A count of $N$ scatters by about $\sqrt{N}$. What does the law give for 20 h with a half-life of 7.0 h and 4000 at the start? Is 530 compatible with it?
:::

::: exercise exr:clk-equal-at-the-top {level=2 kind=derivation}
**The top of the daughter.** Begin with @eq:clk-two-rules and @eq:clk-daughter.

- *(a)* Show without solving anything that both activities are equal when $N_2$ is largest.
- *(b)* Set the derivative of @eq:clk-daughter to zero and derive @eq:clk-top.
- *(c)* The mother has 10 h and the daughter 2 h. When is the top, and which share of the first mothers is there as daughters?
- *(d)* Now the mother has 2 h and the daughter 10 h. Show from the formula that the top comes at the same time. By which factor is it higher?
- *(e)* Compare in both cases how many stable atoms there are at the top.
:::

::: exercise exr:clk-second-banana {level=2 kind=context}
**One more banana.** In a banana 13.4 atoms of potassium-40 decay in each second, and in a person some 4,400.

- *(a)* By how many percent would the number in a person grow if a banana stayed in the body with all its potassium?
- *(b)* The body holds its potassium at a level. What does this mean for the number a few days later?
- *(c)* How many atoms of potassium-40 decay in a banana in a year, if nobody eats it? Which share of its $7.6\times 10^{17}$ is that?
- *(d)* Somebody uses "one banana" as a unit for each kind of radioactivity, also for iodine or radon. Name two things that are lost in this comparison.
:::

::: figure fig:clk-problem-mixed {fig=p10-03-problem-mixed-curve width=1}
Counts per minute of a sample with two nuclides, on an axis with equal factors, for @exr:clk-bent-line. Invented, and without scatter.
:::

::: exercise exr:clk-bent-line {level=2 kind=data views=true}
**A line with a bend.** @fig:clk-problem-mixed shows the counts of a sample that holds two nuclides.

- *(a)* Read the half-life of the slow nuclide from the end of the curve.
- *(b)* Follow its line back to the start. How many counts per minute has each of the two nuclides at 0 h?
- *(c)* At 3 h the curve is at 618. How much of it is the fast nuclide? What is its half-life?
- *(d)* Draw the same sample in two other ways: as a jar with full, open and empty places at 0 h and at 6 h, and as one sentence.
- *(e)* Somebody measured only at 0 h and at 2 h, and found 2000 and 893. Which half-life do they publish?
:::

::: exercise exr:clk-safe-after-sixty {level=2 kind=context}
**"The half-life is thirty years, so after sixty it is over."** Somebody says this about caesium-137 in a soil.

- *(a)* Which share is there after 60 years?
- *(b)* After how many years is it a thousandth?
- *(c)* A rule of thumb says "after ten half-lives it is gone". For a sample with $10^{4}$ becquerels and one with $10^{12}$, what is left after ten half-lives?
- *(d)* The word "over" hides a question that no half-life answers. Which one? Write a better sentence.
:::

## An evening each

::: exercise exr:clk-sum-of-throws {level=3 kind=derivation}
**How long does a die last?** A die is thrown until it shows a 1. Let $p = 1/6$ be the chance in each throw.

- *(a)* Show that the mean number of throws is the sum of the shares that are left: $1 + (1-p) + (1-p)^2 + \dots$ (Ask how many dice of a hundred have a first throw, a second throw, a third throw.)
- *(b)* Find the sum.
- *(c)* The smooth curve $\mathrm{e}^{-\lambda t}$ with $\lambda = -\ln(1-p)$ goes through the same shares. How large is the area under it?
- *(d)* The two numbers differ by about a half. Draw the shares as steps and the curve over them, and say where the half is.
- *(e)* What happens to the two numbers when $p$ is tiny, as for an atom in one second?
:::

::: exercise exr:clk-while-you-read {level=3 kind=estimation}
**While you read.** A person has some 140 g of potassium, and it makes 4,400 decays per second.

- *(a)* Guess: how many atoms of potassium-40 decay in a person who reads this chapter? A thousand, a million, a billion?
- *(b)* Compute it with your own reading time.
- *(c)* How many of them become argon?
- *(d)* Which share of the potassium-40 atoms of a body would decay in 80 years, if they all stayed there?
- *(e)* Which of your numbers is the least sure one, and does it change the answer to *(a)*?
:::

::: figure fig:clk-problem-stair {fig=p10-03-problem-missing-stair width=1}
Activity of thorium-230 and of radium-226 in a crystal that began with too little radium, for @exr:clk-missing-stair. Computed for an invented crystal.
:::

::: exercise exr:clk-missing-stair {level=3 kind=data}
**A stair that was missing.** A crystal grew from water and took up thorium-230, but only 60 percent of the radium-226 that would keep step with it. Since then nothing has come in or gone out. Thorium-230 lives so long (75,584 years) that you may take it as steady.

- *(a)* Let $\mathcal{A}_1$ be the activity of thorium and $\mathcal{A}_2$ that of radium. Show that the gap $\mathcal{A}_1 - \mathcal{A}_2$ falls by the law of decay, with the half-life of radium.
- *(b)* How large is the gap after 1,600, 3,200 and 4,800 years? Compare with @fig:clk-problem-stair.
- *(c)* In a crystal of this kind the gap is 5 percent today. How old is it?
- *(d)* After how long is the gap below 1 percent? What does this mean for the reach of this clock?
- *(e)* Radon-222 comes after radium in the chain. Does it keep step in this crystal? With what?
:::

::: figure fig:clk-problem-day {fig=p10-03-problem-day-count width=1}
Counts in each of 24 hours, for @exr:clk-billions-in-a-day. Invented, with the scatter of a real count.
:::

::: exercise exr:clk-billions-in-a-day {level=3 kind=data}
**Billions of years in one day.** Nobody has waited for half of a piece of uranium-238 to decay. Yet its half-life is known to about one in a thousand. Here is how, with invented counts. A thin layer has 1.00 mg of uranium-238 (238.05 g/mol). A counter sees 32 of each hundred alphas that uranium-238 sends out, and it knows them by their energy. In 24 hours it counts 344,566 (@fig:clk-problem-day).

- *(a)* What is the activity?
- *(b)* How many atoms are in the layer?
- *(c)* Compute the decay constant and the half-life.
- *(d)* Which share of the atoms went in this day?
- *(e)* The share of 32 percent is known to ±1. The count scatters by its root. Which of the two decides how sure the half-life is?
- *(f)* Why must the counter know the alphas by their energy? Look at the table in @sec:clk-staircase.
:::

::: exercise exr:clk-smooth-to-a-percent {level=3 kind=estimation}
**Dice for a smooth curve.** How many dice do you need, so that the number left after four throws is right to about one percent?

- *(a)* Write down a guess.
- *(b)* Of $N$ dice each is left with the chance $s$. The number that is left scatters by $\sqrt{N s(1-s)}$. Show that relative to its mean this is $\sqrt{(1-s)/(sN)}$.
- *(c)* Compute $N$ for four throws and one percent, and then for ten throws.
- *(d)* A person throws five dice at a time and needs ten seconds for it. How long does the game of four throws take?
- *(e)* In a microgram of radon there are $2.7\times 10^{15}$ atoms. How smooth is their curve after one half-life?
:::
