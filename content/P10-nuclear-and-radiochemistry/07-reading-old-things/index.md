---
title: Reading Old Things
---

::: figure fig:old-opening-linen-with-two-dates {fig=p10-07-opening-linen-with-two-dates width=1}
One strip of linen, one careful count, and two dates about a hundred years apart. The strip and its count are ours, the curve that gives the dates is real.
:::

A museum sends a small strip of old linen to a laboratory. Three weeks later the answer comes. The flax for this cloth was cut between 390 and 350 BC, *or* between 310 and 205 BC. The laboratory adds a line: the measurement went well, and there is no mistake in it (@fig:old-opening-linen-with-two-dates).

The strip is invented. The answer is not strange, though. Laboratories write such answers every week. In 2024 two archaeologists published the date of a burial in Denmark, and with 68 percent it falls between 350 and 305 BC or between 208 and 156 BC. They looked at everything else that lay there, and had to leave it open [@rosemeadows2024].

*A plant dies once. How can it have two dates?*

You know that decay runs evenly (@law:clk-exponential). Nothing winds this clock, and nothing slows it down. But look at a clock on the wall without its hands and its numbers. A steady tick does not tell the time. Somebody must have started it, you must know where the hand stood at the start, and nobody may have touched it since. For old things each of these three is a question of its own, and most of the work goes into them.

So this chapter turns around a common picture. A date is not written inside a thing like a price on a label. *A laboratory counts atoms. The date is what we conclude from the count, together with an event and a history.*

::: figure fig:old-three-views-a-date {fig=p10-07-three-views-a-date width=1}
A date in three views. What you see is a piece of wood with rings. What happens is that atoms go, one by one. What you write down is a count that meets a curve.
:::

> **Only paper is used here.** Nothing in this chapter is measured at home, and no sample is needed. An old thing belongs where it lies, and to the people who study it. *Nobody digs, cuts or scrapes for a date, because what is taken out of its place has lost half of its story.* If you find something old, leave it there and tell a museum. Human remains get the respect that we owe to people. The radioactive atoms of this chapter are the few that each plant, each animal and each stone has by nature.

## Goals

After this chapter you can:

- name the event that starts a clock, and say what a date is the date of;
- turn a count into a radiocarbon age with its doubt;
- lay this age on a curve and read off one, two or more ranges of years;
- compute how far a little foreign carbon moves a date;
- compare the two uranium clocks of one crystal, and say what it means when they do not agree;
- compute the age of a lava from potassium and argon, and name the first check.

## Are you ready?

1. A nuclide has a half-life of 100 years. Which share is left after 200 years, and which after 50?
2. A counter shows 400 counts in ten minutes for a sample, and 100 counts in ten minutes without it. What is the net rate, and how large is its doubt?
3. A nucleus has two ways to decay. One of ten takes the first way. You find 6 daughters of the first way. How many nuclei have decayed, roughly?

Compare. In question 1 a quarter is left, and then $2^{-0.5} = 0.71$. In question 2 the net rate is 30 counts per minute. The doubts of the counts are 20 and 10. Together they make $\sqrt{500} = 22$ counts, so the rate has a doubt of 2.2 counts per minute. In question 3 it is about 60. The boxes help where a question was hard.

> **The law of decay.** In each second each nucleus has the same chance $\lambda$ to decay. From $N_0$ nuclei $N = N_0\,\mathrm e^{-\lambda t}$ are left after the time $t$. The half-life is $t_{1/2} = \ln 2/\lambda$, as in @eq:clk-half-life. After one mean life (@def:are-mean-life), $\tau = 1/\lambda$, a share of 0.37 is left. @sec:clk-one-chance-to-curve finds this law from single atoms that know nothing about time.

> **The doubt of a count.** A count of $n$ random events has a standard uncertainty of $\sqrt n$. The background is counted as well and taken off, and both doubts add as squares (@law:prp-squares). In relative terms, 10,000 counts are known to one percent. @law:sur-square-root gives the rule and its reason, and @eq:sur-net the doubt of a net rate.

> **Two ways out.** Some nuclides decay in two ways. Each way takes a fixed share of all decays. Both ways draw from the same store of mothers, so there is only one half-life (@sec:clk-two-exits).

> **Isotopes in small shares.** Two samples of one element can differ a little in their isotopes. One compares each with a common standard and not with each other. Volume F3 writes such a difference in thousandths (@def:awt-delta).

## Where this chapter stands

Chapter 3 built the clock, and Chapter 4 told how sure a count is. Here you use both. Chapter 14 comes back to a clock of thirty years, in the soil after an accident. How a machine counts single atoms of carbon-14 is told in Volume A5. Volume E10 begins where this chapter ends. It asks what the curve of @sec:old-the-curve says about the Sun and the sea, and it takes the two uranium clocks further. The age of the Earth stands in Volumes E4 and E9.

## Predict

A bone is 40,000 years old on the scale of the laboratories. Somebody touches it with dirty hands, and one percent of its carbon is now new. How old does it seem?

- 39,600 years, one percent less.
- About 38,000 years.
- About 33,000 years.
- No difference, for one percent is too little to see.

Choose one, and write down a reason. @sec:old-a-little-dirt has the answer.
