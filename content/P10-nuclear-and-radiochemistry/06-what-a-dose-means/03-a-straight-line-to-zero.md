---
title: A straight line to zero
---

What does a small dose do? You cannot look at one person and see it. A cancer carries no label that names its cause. All that people can do is count in large groups and compare.

## What was counted {#sec:dse-what-was-counted}

Two large counts carry most of what is known.

*The people of Hiroshima and Nagasaki.* Researchers have followed 105,444 people, most of them survivors of the bombs of 1945. Between 1958 and 2009 they counted 22,538 first cancers. They estimate that 992 of them, about four of a hundred, go back to the radiation [@grant2017]. These people got their dose in an instant, and for each of them somebody computed it from the place where the person stood.

*Workers in three countries.* In France, the United Kingdom and the United States 309,932 people in the nuclear industry wore a small badge that recorded their dose, for years. The mean sum was about 20 mGy over all the working years. By the end 28,089 of them had died of a solid cancer. The rate of these deaths went up with the dose, by 52 percent for each gray. The 90 percent confidence interval goes from 27 to 77 percent [@richardson2023]. Ranges that are made in this way hold the true value in about 90 of 100 studies.

Try to feel how hard that is. At a mean dose of 20 mGy, 52 percent for each gray means about *one* percent more. About 300 of the 28,089 deaths would go with the radiation. The square root of 28,089 is 168. So even in a group of 300,000 people the effect is only about twice as large as the play of chance in the total. The researchers get further, because they compare workers with much dose and workers with little.

## Where the counts end {#sec:dse-where-counts-end}

In the lifetime of a person in the United States a cancer is found in about 39 of 100 [@ncistatistics2026]. This happens without any extra radiation, and it is the background of each such count. The authority of the United States says that after 100 mSv at one time about 99 of 100 people would *not* get a cancer from it [@epafacts2026]. Turn it round, and about one of 100 would.

::: example ex:dse-one-in-a-hundred (One of a hundred beside thirty-nine)
*Given.* A group of 100 people had 100 mSv each, all at one time. *What do you expect to see, and what can you say about one of them?*

*The group.* About 39 of them would get a cancer in any case. About one more comes from the dose. So the expected number goes from 39 to 40.

*Chance.* In groups of 100 with a chance of 39 percent, the number jumps from group to group, by about $\sqrt{100\times0.39\times0.61} = 4.9$. One more case is lost in it.

*One person.* If a member of the group gets a cancer, the chance that the dose was the cause is about 1 in 40. Nobody can say more, and no test can see it.

*Look back.* Now take 10,000 such people. Expected are 3900 cases without the dose and 4000 with it. The jump is $\sqrt{10{,}000\times0.39\times0.61} = 49$. The extra 100 are now twice as large as the jump, and a careful count begins to see them.
:::

::: figure fig:dse-hundred-people {fig=p10-06-hundred-people width=1}
A hundred people after 100 mSv each. Grey: 39 who would get a cancer in any case. The ring: one more. Which place has the ring? Nobody knows, so it could be drawn anywhere.
:::

Now go down with the dose. In @fig:dse-dots-and-line seven groups have different doses, and a program threw the cases by chance.

::: figure fig:dse-dots-and-line {fig=p10-06-dots-and-a-line interactive=dse-dots-and-a-line width=1}
Seven groups with 10,000 people each. The straight line is the rule by which the cases were thrown, and the bars are two standard uncertainties long on each side. In the grey part the effect is smaller than the bar. Simulated, with invented groups.
:::

At the right all is well. The points climb, and the line follows them. In the grey part of the printed picture both points lie below the line without the dose. Whoever trusted these two would say that a small dose protects, and yet the cases were thrown with the opposite rule. It is the play of chance, and with other throws the points lie above. More people help: the bars get shorter with the square root of their number. But the grey part never goes away. It only gets narrower.

How many people are enough? Say that the effect must be as large as two standard uncertainties.

::: derivation der:dse-people-needed (How many people a count needs) {lean="none: a rough rule from the square root of a count"}
*The effect.* Let $c$ be the extra chance for each millisievert, so at the dose $E$ the share of cases is higher by $c\,E$. With one in 100 for 100 mSv, $c = 10^{-4}$ for each millisievert.

*The jump.* In a group of $N$ people, of whom a share $p$ gets a cancer in any case, the share jumps by $\sqrt{p(1-p)/N}$ (@def:cha-binomial).

*Compare.* Ask for $c\,E = 2\sqrt{p(1-p)/N}$, and solve for the number of people:
$$ N = \frac{4\,p\,(1-p)}{(c\,E)^2} $$ {#eq:dse-people}
:::

The dose stands there with its square. *Ten times less dose needs a hundred times more people.* For 100 mSv the rule gives about 10,000 people, for 10 mSv about a million, and for 1 mSv nearly a hundred million (@fig:dse-people-needed). And each of them needs a known dose, a known life and a good twin in the group without a dose. At some point no country is large enough.

::: figure fig:dse-people-needed {fig=p10-06-why-more-people-are-needed width=1}
The number of people that a count needs, against the dose. Computed with @eq:dse-people and a share of 39 percent.
:::

## Four ways to draw a line {#sec:dse-four-lines}

What do you do with the grey part? You have points on the right, and at zero dose the extra harm is zero. Between them the counts leave room for four forms at least.

::: figure fig:dse-four-lines {fig=p10-06-four-lines-to-zero width=1}
Four ways to get from the first good points down to zero. Model lines through invented points.
:::

*A*, a straight line. *B*, a curve that begins flat and gets steeper. *C*, a threshold: below a certain dose nothing happens at all. *D*, a curve that lies above the straight line at small doses. Some people also claim a fifth form, a dip below zero: a little radiation would then be good for you.

What do the large counts say? For the workers a straight line fits the whole range well enough. But when only the doses up to 100 mGy are used, the line gets about twice as steep: 112 percent for each gray, with an interval from 45 to 180 percent [@richardson2023]. This leans towards *D*. In the two cities the numbers for women fit a straight line, and the numbers for men bend upwards, which leans towards *B*. The writers say themselves that the form is uncertain [@grant2017]. So the counts do not decide it. The people who make rules had to decide.

::: definition def:dse-straight-line (The straight line as a rule) {concept=linear-no-threshold lean="none: a rule for planning, with nothing to prove"}
The **linear no-threshold model** says that the extra chance of a cancer grows in proportion to the dose, down to zero, and that no dose is so small that its chance is exactly zero. Half the dose is half the chance.
:::

This rule is used for protection, and there it has three good sides. It is simple. Doses can be added, whether they come today or next year. And it does not promise a safety that nobody has shown. The authority of the United States uses it, and the National Academy of Sciences there recommends it [@epafacts2026]. Not all agree. In 2005 the French academies of sciences and of medicine rejected it for small doses. And the Health Physics Society in the United States advises not to estimate a risk near the natural dose or below it, because the numbers are too uncertain [@wikipedialnt2026].

*A rule for planning is not a law of nature.* Nobody can say "this small dose has done harm to this person". Nobody can say "it is proved that this small dose does nothing" either. What you can say is: if there is an effect, it is so small that the largest counts cannot see it. That is a number too, and it is a strong one.

::: figure fig:dse-check-line {fig=p10-06-check-what-does-the-line-say width=1}
Four sentences about small doses. Which ones does the straight line say, and which ones do the counts say?
:::

::: check chk:a-straight-line-to-zero
1. Go through the sentences of @fig:dse-check-line. Write "rule", "count" or "neither" beside each.
2. How many people does @eq:dse-people ask for at 50 mSv?
3. A study with 2000 people finds no effect of 5 mSv. Is that a proof that there is none?
4. The rule gives a chance of one in 10,000 for 1 mSv. In a town each of 50 people gets 1 mSv. Why is it senseless to say that 0.005 people will fall ill?
:::
