---
title: What to Write
---

## Found is not measured {#sec:det-found-not-measured}

A glass gives 46.6 counts. This is far above the line, so there is manganese in it. The calibration turns the 6.6 counts into 1.6 µg/L. May you print "1.6 µg/L"?

Look at the scatter. One reading trembles by 2 counts, and this is as much as 0.5 µg/L. So your result is $1.6 \pm 0.5$ µg/L, and the uncertainty is 30 percent of the value. You know that there *is* something. How much there is, you know badly.

::: example ex:det-error-at-the-limit (Thirty percent and ten percent)
The scatter of one reading is the same everywhere near the floor. How large is it as a share of the signal, at 3.3 times the scatter and at ten times?

At $3.3\,s$ the share is $s/(3.3\,s) = 0.30$, or 30 percent. At $10\,s$ it is $s/(10\,s) = 0.10$, or 10 percent.

*Is it sensible?* In our model ten times the scatter is 20 counts, or 5 µg/L. The uncertainty of one reading is still 0.5 µg/L. The noise has not changed. Only the signal is larger.
:::

::: figure fig:det-error-floor {fig=a3-03-error-near-the-floor width=1}
The scatter of one reading as a share of the amount, for our model. At the detection limit it is 30 percent, and at 5.0 µg/L it is 10 percent.
:::

The curve in @fig:det-error-floor has no step, so once more somebody had to decide. Many laboratories take ten times the scatter [@harveylimit2026], and so does the guide for medicines [@fdaq2r22024]:

::: definition def:det-quantification (Limit of quantification) {lean="none: a definition of a word, with nothing to prove"}
The **limit of quantification** is the smallest amount for which a method gives a number with a stated uncertainty. With ten times the scatter of the blank it is
$$ x_\mathrm{LOQ} = \frac{10\,s_\mathrm{B}}{b_1} , $$ {#eq:det-loq}
and one reading at this amount has a scatter of 10 percent of its value.
:::

Now there are three zones, and in each of them you may say something else (@fig:det-zones).

::: figure fig:det-zones {fig=a3-03-three-zones width=1}
Three zones for a *reading* in our model. The first border is the line at 0.82 µg/L and the second one is the limit of quantification at 5.0 µg/L. The promise, 1.6 µg/L, is no border between zones. It is what you write when a reading falls into the first one.
:::

## Five results and five sentences {#sec:det-five-sentences}

Five samples have been read. Our calibration turns the counts into these numbers. What stands in the report?

::: figure fig:det-words {fig=a3-03-words-for-a-report width=1}
Five results of our model, and what a reader should get to see.
:::

Go through @fig:det-words from the top.

- *7.3 µg/L.* It is above the limit of quantification. Write the number with its uncertainty.
- *2.9 µg/L.* It is above the line, so there is something. It is below 5.0, so the number is rough. Write that it was found and that it is less than 5.0 µg/L. You may add the rough number if you add its uncertainty.
- *0.3 µg/L.* It is below the line. This is what blanks look like. Write "not detected, less than 1.6 µg/L".
- *−0.4 µg/L.* It is below the mean of the blanks. This is no mistake, and it happens to every second blank. The sentence is the same as before: "not detected, less than 1.6 µg/L".
- *The bottle broke.* Write "not measured". This is no result, and nobody may take it for one.

Why 1.6 in the third sentence, and not 0.82? Because the reader does not want to know where your line is. He wants to know how much could be in his water. If there were 1.6 µg/L or more, you would have seen it in at least 95 of 100 cases. This is the promise, and "less than" tells it to him.

::: pitfall
**"Not detected" without a number is half a sentence.** It says the same for an instrument that finds a millionth of a gram and for one that was not switched on. The second half is "less than", and then the limit. The third half, for people who count like this, is how the limit was made.
:::

*Keep the raw numbers.* The report is for the reader. In your own notebook the 0.3 stays 0.3, and the −0.4 stays −0.4. If you put zeros in their place, then the mean of many blanks is no longer zero, and all that you could still learn from them is gone.

## The mean of what was not seen {#sec:det-mean-with-less-than}

The laboratory tests the water of ten wells. Six of them give numbers: 1.9, 2.2, 2.4, 3.0, 3.5 and 5.0 µg/L. For the other four the list says "less than 1.6". What is the mean?

You must put *something* in the place of the four. Three habits exist (@fig:det-zeros).

::: figure fig:det-zeros {fig=a3-03-zeros-in-a-mean width=1}
The same ten wells three times. The hollow points are the four wells with "less than 1.6". Left they are counted as zero, in the middle as half of the limit, and right as the limit. A model.
:::

- With zeros the mean is $18.0/10 = 1.8$ µg/L.
- With half of the limit it is $(18.0 + 4 \times 0.8)/10 = 2.1$ µg/L.
- With the limit itself it is $(18.0 + 4 \times 1.6)/10 = 2.4$ µg/L.

Which one is right? None of them has been measured. But two of them are useful, the first and the last. They are the walls: the four wells cannot have less than nothing, and they hardly have more than the limit. So the mean lies between 1.8 and 2.4 µg/L. *This* is a true sentence. The half is a guess that looks like a measurement.

And now a surprise. Ask for the *median* and not for the mean, the well in the middle of the list. With ten wells it lies between the fifth and the sixth. The four unknown ones are at the low end, whatever they are. So the fifth is 1.9, the sixth is 2.2, and the median is 2.05 µg/L. No habit is needed. As long as fewer than half of the values hide below the limit, the median does not care about them.

::: check
A page of a report stands in @fig:det-check-report. One line of it misleads the reader more than all others. Which one? How would you repair it?

::: figure fig:det-check-report {fig=a3-03-check-repair-a-report width=0.9}
Four lines from a report about one tap. A model.
:::

::: answer
It is line C, "copper: 0". No instrument has ever measured zero, and the reader takes it for a proof. Write "copper: not detected, less than 5 µg/L", with the limit of this laboratory. Line B is better, but it lacks the limit. Line A has a number with an uncertainty. Line D says honestly that nothing was measured.
:::
:::

Back to the kitchen table. "Not detected," says the report. With the second half of the sentence it would say: "not detected, less than 1.6 µg/L". Then nobody would have to ask us. *How much manganese could still be in the glass?* Up to about 1.6 µg in a litre. *What was the number?* It stands in the notebook of the laboratory, somewhere below 0.82. *Who decided?* People did, with a line and two chances to be wrong.
