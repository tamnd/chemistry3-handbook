---
title: Fit for Whom?
---

Is the iodine titration of vitamin C a good method? You have used it, or you will use it in Chapter 8. Iodine reacts with the vitamin, one molecule with one, and starch turns blue when the first iodine is left over. So, is it good? Three people ask for it (@fig:qua-fit-for-whom).

## One method, three people {#sec:qua-three-people}

The first one makes tablets. Each tablet should have 500 mg, and the maker allows 5 percent up or down. The second one sells juice and prints "50 mg in 100 mL" on the bottle. The third one is a doctor with 1 mL of blood serum on the table. One of the sera that you will meet in @sec:qua-one-serum has about 10 mg of the vitamin in a litre.

::: example ex:qua-three-people (The same burette for three)
The iodine in the burette has 0.050 mol/L, and one drop is 0.05 mL. Vitamin C has 176.1 g/mol. How much iodine does each person need?

*The tablet.* 500 mg are 2.84 mmol. A fifth of a dissolved tablet has 0.568 mmol, and this needs $0.568/0.050 = 11.4$ mL. One drop is 0.4 percent of it. The maker asks for 5 percent, so the method is good, with room to spare.

*The juice.* 50 mg are 0.284 mmol and need 5.7 mL. One drop is 0.9 percent of it. This is good as well, if nothing else in the juice reacts with iodine. The burette cannot tell you.

*The serum.* In 1 mL there are 0.010 mg, or $5.7\times10^{-5}$ mmol. They need 0.0011 mL of iodine. One drop is 44 times as much.
:::

It is the same recipe and the same burette, with the same careful hands. For the first person the method is right, for the second one it is right under a condition, and for the third one it is useless. So "a good method" is half a sentence. The other half is the question.

::: figure fig:qua-fit-for-whom {fig=a1-14-fit-for-whom width=1}
One method and three people. The iodine titration has an answer for the tablet, an answer with a condition for the juice, and none for the blood.
:::

::: definition def:qua-method-validation (Method validation) {lean="none: a definition of a word, with nothing to prove"}
**Method validation** is the work before the first use of a method: you write down what the question needs, and then you show with measurements that the method gives it.
:::

The guide of the European laboratories puts it in nearly the same words: define what is required, and confirm that the method can do what the use needs [@eurachem2014]. Note the order. The requirement comes first, because it is easy to call a method good when you decide afterwards what "good" means.

## Six tests before the first day {#sec:qua-six-tests}

What do you test? You know nearly all of it already, because each chapter of this volume has left one test behind (@fig:qua-tests).

::: figure fig:qua-tests {fig=a1-14-tests-before-use width=1}
Six tests of a method and the chapter that taught each of them. The sixth one is new.
:::

- **Only this one?** Does another substance in the sample give the same signal? You add the likely neighbours to a sample and look if the result moves. Chemists call this property [selectivity]{.idx}.
- **How little, how much?** Between which two amounts does the answer follow the truth?
- **Does all of it come back?** You add a known amount and count the recovery.
- **How far does it scatter?** On one day, and on ten days with other hands.
- **When is it nothing?** The detection limit, from blanks.
- **What if I am a little careless?** The answer to this is called [ruggedness]{.idx}, and you will see it in a moment.

You do not need all six each time. If the question is only "is there more than the limit, or not?", then the first test and the detection limit do most of the work. If the question is "how much of the main substance is in the tablet?", nobody asks for the smallest amount, but the scatter and the recovery count. The European guide has a table with four such questions, and no two of them need the same tests [@eurachem2014, page 14].

## A range has two ends {#sec:qua-range}

Take our titration again, and test it with 1 mg, 10 mg, 100 mg and 1000 mg of pure vitamin. @fig:qua-range shows what comes back.

::: figure fig:qua-range {fig=a1-14-range-with-two-ends width=1}
What the titration finds, divided by what was there. At the left end one drop too many weighs more and more. At the right end the burette is empty. Calculated for iodine with 0.050 mol/L, a drop of 0.05 mL and a burette of 50 mL.
:::

On the left, you always go a part of a drop too far. One drop is worth 0.44 mg of the vitamin. For 100 mg this is 0.4 percent, and for 1 mg it is 44 percent. On the right, the burette ends at 50 mL, which is 440 mg.

And now the question comes in again. If the result has to be good to 1 percent, the range goes from 44 mg to 440 mg. If 10 percent are enough, it goes from 4.4 mg to 440 mg. The range belongs to the method *and* to the question, and a report that gives a range without its percent has left out half of it.

## A small change of a small thing {#sec:qua-rugged}

Your method will be used by a person in a hurry, on a hot day, with a bottle from another maker. Somewhere in the recipe there is a step that forgives this, and somewhere there is one that does not (@fig:qua-small-change). It is better to find it before the hot day comes.

::: figure fig:qua-small-change {fig=a1-14-small-change-small-matter width=1}
What becomes of 50.0 mg of vitamin C if one condition moves. More starch does not matter. Waiting in the open flask does, because the air takes the vitamin. The numbers are invented.
:::

So you make the small mistakes yourself, on purpose, on a sample that you know. Must you change one thing at a time? There is a better plan. It lets each result work for all questions at once.

::: example ex:qua-four-runs (Three questions in four runs)
Three things may matter: waiting for 5 minutes in the open flask, twice as much starch, and twice as much water. Each of four runs starts with 50.0 mg. The results are invented.

| Run | Waiting | Starch | Water | Found, mg |
| --- | --- | --- | --- | --- |
| 1 | no | usual | usual | 50.1 |
| 2 | no | double | double | 50.0 |
| 3 | yes | usual | double | 48.4 |
| 4 | yes | double | usual | 48.5 |

*Waiting.* Runs 3 and 4 waited, and runs 1 and 2 did not. The means are 48.45 and 50.05, so waiting costs 1.60 mg.

*Starch.* Runs 2 and 4 had more. The means are 49.25 with more and 49.25 without. The effect is 0.00 mg.

*Water.* Runs 2 and 3 had more. The means are 49.20 and 49.30. The effect is $-0.10$ mg, which is no more than the scatter.

Look at how it works. When you compare waiting with not waiting, each side has one run with much starch and one with little, and the same for the water. So the other two things cancel. Each effect comes from all four results, and one change at a time would have needed eight runs for the same sureness: two of the usual kind, and two for each change.
:::

Harvey's textbook has the larger plan of this kind, in which eight runs test seven things [@harveyac21]. The plan has one condition: the effects must add, and not help or hinder each other. When you doubt this, change the two suspects one at a time.

What do you do with the result? You write one more line into the recipe: "Titrate at once after dissolving." Good recipes are full of such lines. Each of them is there because somebody found the step that does not forgive.

::: check chk:qua-which-test
@fig:qua-check-tests has three complaints. In each case the method was used too early, because one of the six tests was left out.

1. Which test was it, for each of the three?
2. The laboratory of the second one has a drawer full of certificates for its instrument. Why did they not help?
3. A test for lead in toys must say "above the limit" or "below the limit". Which two of the six tests come first?
:::

::: figure fig:qua-check-tests {fig=a1-14-check-which-test width=1}
For the check. Three letters to a laboratory. They are invented.
:::
