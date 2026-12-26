---
title: The First Day of a Machine
---

## Three doors {#sec:vad-three-doors}

A new machine stands in a box in the corridor. It has a good name, it was expensive, and a certificate lies on top. The certificate says that all tests were passed. *May it measure your water today?*

Not yet. The tests were done on the bench of the maker, before a truck carried the machine over a thousand kilometres. And they were done with the sample of the maker, which is clean. So the machine has to go through three doors (@fig:vad-first-day). Laboratories that make medicines give each door a name [@todde2017].

::: figure fig:vad-first-day {fig=a3-13-first-day width=1}
The three doors for a new machine. The names under the doors are the ones of the rules for medicines.
:::

*Is it here?* The right machine has come, with all its parts and papers, and it stands where it should, away from the window and from the door. This is called the *installation qualification*.

*Does it run?* Each part does by itself what it promises. A pump that is set to 1 mL/min runs into a flask on a balance for ten minutes, and you weigh 10 g of water. The known lines of a lamp come at the right wavelengths, as in @sec:grt-known-line. This is the *operational qualification*.

*Does it do our work?* Now it gets your samples, day after day, with your people. This is the *performance qualification*.

The certificate helps with the second door and says nothing on the third one. And behind the third door waits the validation of the method, which is another thing. The doors test a *machine*. A validation tests a *whole way of working*, from the sample to the number, and the machine is one part of it.

## Every morning a small test {#sec:vad-morning-test}

The machine passed the doors in January. Today is a day in June. A seal has got old, and somebody has filled up the solvent. *May it work today?*

Nobody can repeat all tests each morning. So one picks a few numbers that go wrong first. For a liquid chromatograph you inject one known mixture some times and look at four things (@fig:vad-morning-test). Laboratories call it the *system suitability test*.

::: figure fig:vad-morning-test {fig=a3-13-morning-test width=1}
One peak of the morning and the numbers that one reads from it. The fourth number needs repeats. A model.
:::

- *The time.* If the peak comes early or late, the flow, the solvent or the temperature has changed.
- *The plates.* With @law:clm-plates the peak of @fig:vad-morning-test has $5.54 \times (3.40/0.160)^2 = 2502$ plates.
- *The tail.* Measure the width at a twentieth of the height. Let $a$ be the part before the top and $b$ the part after it. Then
$$ T = \frac{a+b}{2a} $$ {#eq:vad-tail}
is 1 for a peak with two equal sides, and more than 1 for a peak with a tail. Here it is $(0.15 + 0.24)/0.30 = 1.3$.
- *The scatter of the areas* over five or six injections. It tests the drop, the valve and the detector together.

A blank belongs to it, too. A peak in the blank comes from the last sample or from the glass.

What are good limits? Here are real ones. A team that measures vitamin C, caffeine and the bitter substance of grapefruit wanted at least 2,000 plates and a tail of at most 2 [@abualhasan2026]. They found this:

| Substance | Plates | Tail |
| --- | --: | --: |
| vitamin C | 2,094 | 1.4 |
| caffeine | 2,292 | 1.3 |
| naringin, from grapefruit | 3,660 | 1.5 |

All three pass. But vitamin C passes by less than 5 percent. Such a test tells you more than yes or no. It tells you which number to watch.

## A column gets old {#sec:vad-old-column}

A column does not break like a glass. It fades. A little dirt from each sample stays at its front, and the peaks get wider and longer.

::: figure fig:vad-old-column {fig=a3-13-column-gets-old width=1}
Forty mornings of one column. The plates fall and the tail grows. On the morning 35 the tail crosses its limit. The dashed lines are the limits. A model.
:::

Read @fig:vad-old-column from left to right. No single morning looks bad beside the morning before. Only the row of them shows what is coming. If you keep a chart, you can order a new column in the week 6, in peace. If you only write "passed" into a list, you will learn it on the day on which nothing works.

This is the control chart of A1 (@def:qua-control-chart), with one difference. There you watched the *result* of a sample that never changes. Here you watch the *machine*, before there is a result. You need both. A machine can have fine peaks and a wrong standard.

::: figure fig:vad-may-it-work {fig=a3-13-may-it-work-today width=1}
Five mornings of one machine. The limits stand at the top. The last column is the decision, with its reason. The numbers are invented.
:::

## Four numbers, four alarms {#sec:vad-four-alarms}

If four numbers are good, why not watch ten? Because each number can cry without a reason.

::: example ex:vad-false-alarm (Four numbers and twenty mornings)
A laboratory puts limits at two standard deviations on all four numbers. The machine is in perfect order. How often does the test stop the work?

One number stays inside with the chance 0.9545. We take the four as independent. Then all four stay inside with $0.9545^4 = 0.830$. So on 17 of 100 mornings the test cries, and nothing is wrong.

A month has 20 working mornings. The chance that all of them are calm is $0.830^{20} = 0.024$. *In 98 of 100 months there is at least one false alarm.*

With limits at three standard deviations one number stays inside with 0.9973. The same sum gives a false alarm on 1.1 percent of the mornings, and in 19 of 100 months.
:::

You met the sum for one number in @ex:qua-false-alarm. With four numbers it gets worse. And people get used to alarms. After the fifth false one, somebody will switch it off, or press "again" until the test passes. So choose few numbers, put the limits where the work suffers, and write down before what you do when a number falls outside. "We repeat it once, and if it fails again we stop" is a plan. "We repeat it until it passes" is a way not to see.

## And your own spectrometer? {#sec:vad-own-morning}

You have an instrument, too: the box, the film and the phone (@lab:grt-own-spectrometer). Its morning test takes three pictures, and the safety rules of that lab hold for them too.

1. A blank. It shows if light falls in from somewhere, and if something is on the cup.
2. One known cup, for example the middle one of your row. Its absorbance should be as it was last time, within your scatter.
3. The same cup once more, after you have taken it out and put it back.

If the third picture differs from the second by more than usual, the cup does not stand at its place. If both agree and differ from last week, look at the lamp or at the solution. You knew these three from the first chapters. Now they have a purpose: they decide if today's numbers may be written down.

::: check chk:vad-may-it-work
@fig:vad-check-work shows the test of this morning for a machine that was good yesterday.

1. Which number is outside its limit?
2. Name a cause that fits. Which causes do not fit, because another number would have changed as well?
3. What do you do first?
:::

::: figure fig:vad-check-work {fig=a3-13-check-may-it-work width=1}
Check question. Six injections of the known mixture this morning, with four numbers for each. Three limits are dashed. For the areas the limit is a scatter of 2 percent. A model.
:::
