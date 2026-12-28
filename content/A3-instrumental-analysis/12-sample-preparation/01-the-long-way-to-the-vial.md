---
title: The Long Way to the Vial
---

## From 25 kilograms to a hundredth of a millilitre {#sec:pre-the-way}

The sack of tea holds 25 kg. The instrument takes 10 microlitres, and that is less than a drop. Between the two there is a way with many hands (@fig:pre-the-way). Follow it once with your finger.

::: figure fig:pre-the-way {fig=a3-12-field-to-vial width=1}
The way of our sample. The amounts are a model. Each arrow is a choice that somebody makes, and most of them are made before the instrument is switched on.
:::

Somebody takes 500 g out of the sack. A mill turns them into powder, and a spoon takes 2.0 g of it. The caffeine goes from the powder into 100 mL of water. A little of this water is cleaned and comes into a small bottle with a lid, the *vial*. A needle takes 10 µL from the vial. And only now the instrument begins to work.

How much of the sack has the instrument seen? The 10 µL are one part in 10,000 of the 100 mL. So they carry the caffeine of 0.2 mg of tea. That is one part in 125 million of the sack. The number in the report is about this crumb. That it is also about the sack is a promise, and the steps before the instrument have to keep it.

::: definition def:pre-sample-preparation (Sample preparation) {lean="none: a definition of a word, with nothing to prove"}
**Sample preparation** is everything that is done to a sample between the moment when it is taken and the moment when an instrument reads it: dividing, grinding, drying, dissolving, cleaning, making stronger or thinner, and filling into a vial.
:::

You know some of these steps from other volumes. A1 showed how a sample is taken so that it can speak for the whole ([[representative-sample]]), and how a solid is brought into solution. Here we ask what the steps do to the *number*, and which of them deserves your care.

## Three things that no screen shows {#sec:pre-three-things}

At each arrow in @fig:pre-the-way three things can happen.

- *Something is lost.* Caffeine stays in the wet leaves, on a filter or on the wall of a vessel. The number is too low.
- *Something comes in.* The mill, the water, the bottle or the last sample brings a little of the substance, or of another one that looks the same. The number is too high.
- *The part is not like the whole.* The spoon got more dust than the sack has. The number can be too high or too low, and next time it will be another one.

The first two push in one direction. They are a [[bias]]. The third one is mostly a scatter. Now ask the question of this volume: *what would the instrument show if the step had gone well?* It would show another number, just as steady, with just as many digits. No lamp would blink. An instrument that measures a spoiled sample measures it perfectly.

So each of the three needs its own witness, and the witness has to walk the whole way with the sample. A known amount that is added at the start shows what is lost (@def:sep-recovery). An empty vessel that goes through all steps shows what comes in (@sec:pre-blank-goes-along). And repeats that begin at the sack, and not at the vial, show how unlike the parts are.

## Errors add as squares {#sec:pre-squares}

Back to the sack. The laboratory has looked for the scatter of each part of the way. Taking the sample: 5 percent. The preparation from the powder to the vial: 2 percent. The new instrument: 0.5 percent. The standard, with which the instrument was compared: 0.2 percent. What is the scatter of the result?

::: example ex:pre-which-step (Which step rules?)
The four parts know nothing of each other, so their squares add (@eq:sca-squares-add):

$$ s = \sqrt{5^2 + 2^2 + \qty{0.5}{}^2 + \qty{0.2}{}^2} = \sqrt{\qty{29.29}{}} = \qty{5.41}{} \text{ percent.} $$

Now three offers are on the table, and each of them costs the same.

1. *A perfect instrument* with no error at all. Then $s = \sqrt{25 + 4 + 0.04} = 5.39$ percent.
2. *A better preparation* with half of its error. Then $s = \sqrt{25 + 1 + 0.29} = 5.13$ percent.
3. *A better sampling* with half of its error. Then $s = \sqrt{6.25 + 4 + 0.29} = 3.25$ percent.

*Is it sensible?* The largest part by itself is 5 percent. As long as it stays, nothing can bring the sum below 5.
:::

::: figure fig:pre-errors {fig=a3-12-error-of-each-step width=1}
The four errors as squares, with sides of 5, 2, 0.5 and 0.2 percent. What adds up is the *area*. The instrument is the small square, and the standard is hardly to be seen. A model.
:::

Look at the areas in @fig:pre-errors. The instrument is ten times better than the sampling, and its area is a hundred times smaller. The new machine has made a small square smaller. That is why nobody can find it in the report (@fig:pre-offers).

::: figure fig:pre-offers {fig=a3-12-better-instrument-same-report width=1}
The error of the report before and after the three offers. Only one of them can be seen without a ruler. A model.
:::

The statistician William Youden made a rule out of this. If the scatter of the sampling is more than three times as large as the scatter of the method, then it is vain to improve the method [@harveyac21]. You can test it. With parts of 3 and 1 the sum is $\sqrt{9 + 1} = 3.16$, and a perfect method would bring it down to 3.00. This is a gain of 5 percent of the error, and nobody will notice it. So here is the rule for the money: *begin with the largest part, and stop when it is no longer the largest.*

## How do you know the parts? {#sec:pre-how-to-know}

Nobody hands you the four numbers. You find them with repeats, and the art is to start the repeats at different places of the way.

- *Read the same vial ten times.* Only the instrument is in the scatter.
- *Take ten spoons from the same powder,* and carry each of them to its own vial. Now the preparation and the instrument are in it.
- *Take ten bags from the sack.* Now everything is in it.

::: example ex:pre-three-rows (Three rows of repeats)
The three rows scatter by 0.5, 2.1 and 5.4 percent. How large is each part?

The second row holds the preparation and the instrument, and its square is the sum of theirs. So the preparation by itself has $\sqrt{2.1^2 - 0.5^2} = 2.04$ percent. In the same way the sampling has $\sqrt{5.4^2 - 2.1^2} = 4.97$ percent.

*Is it sensible?* Both numbers are only a little smaller than those of their rows. This is the largest part at work again.
:::

A laboratory that reads one vial ten times and prints 0.5 percent has not lied about the instrument. But the reader of the report wants to know about the sack. *Where did the repeats begin?* is a good question to ask about each uncertainty that you see.

And one warning. The three rows show scatter only. If the leaves keep a tenth of the caffeine in *each* repeat, then all thirty results are too low by the same tenth, and they agree nicely. No number of repeats finds a bias. Only a witness does.

::: check chk:pre-which-step
Three laboratories have measured the parts of their errors (@fig:pre-check-step).

1. Each of them has money for one improvement that halves one part. Where should each of them spend it?
2. In one laboratory two parts are equally large. What does it gain if it halves only one of them?
3. Whose instrument is good enough for everything that it will do this year?
:::

::: figure fig:pre-check-step {fig=a3-12-check-which-step width=1}
For @chk:pre-which-step. The parts of the error in three laboratories, in percent. A model.
:::

So the answer to the opening question is this. The five percent are the sack. Next year the laboratory could halve them, and it would not need a machine for it. It would need a mill, a clean floor and a better plan for the spoon.
