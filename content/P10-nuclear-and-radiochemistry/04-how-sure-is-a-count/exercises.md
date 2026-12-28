---
title: Problems
---

A year has 365.25 days, and Avogadro's constant is $\qty{6.022e23}{mol^{-1}}$. Counts without a source are invented for this page. All problems are for paper. For a doubt, two digits are enough.

## First steps

::: exercise exr:sur-four-hundred {level=1 kind=computation}
A counter shows 400 clicks in 5 minutes.

1. What is the doubt of the count, in clicks and in percent?
2. What is the rate per minute, with its doubt?
3. A friend takes the root of the rate and gets 8.9 per minute. Where is the mistake?
4. How many clicks do you need for a doubt of 2 percent?
:::

::: exercise exr:sur-quiet-minutes {level=1 kind=computation}
A faint source gives 2 clicks per minute on the average.

1. Compute the chances of 0, 1, 2, 3 and 4 clicks in one minute with @eq:sur-next.
2. Which counts are the most likely ones?
3. How many silent minutes do you expect in an hour?
4. You want to be sure that a silence is rarer than one in a hundred. For how long must one measurement last at least?
:::

::: exercise exr:sur-net-rate {level=1 kind=computation}
With a sample a counter shows 1250 clicks in 10 minutes. With the empty holder it shows 300 clicks in 20 minutes.

1. What are the gross rate and the background rate?
2. Compute the net rate with its doubt.
3. Which of the two counts gives the larger part of the doubt?
4. You have ten more minutes. For which of the two would you use them?
:::

::: exercise exr:sur-which-chart {level=1 kind=data views=true}
Three counters each ran for 1000 minutes, and each had a mean of 9 clicks per minute. The figure shows how often each count came.

::: figure fig:sur-problem-three-charts {fig=p10-04-problem-three-charts width=1}
Three bar charts with the same mean of 9. Model, computed.
:::

1. Which chart belongs to a steady radioactive source? Compare the width of each hill with the root of 9.
2. One of the others belongs to a machine that drops grains at an even beat. Which one, and how do you see it?
3. The third belongs to a source that somebody took away and brought back many times. What does the chart tell about the two situations?
4. Draw a sketch of what the atoms do in the time of one minute for each of the three cases: mark the clicks on a line.
:::

## Two ideas at once

::: exercise exr:sur-one-percent {level=2 kind=computation}
One gram of carbon from living wood has 14 decays per minute. Suppose for once that a counter sees all of them and has no background.

1. How many clicks do you need for one percent?
2. For how long must you count?
3. How long would it take for wood that is one half-life old?
4. A doubt of one percent in the count makes a doubt of how many years in the age? Use the mean life of 8267 years: a small change in the share changes the age by the mean life times this share.
:::

::: exercise exr:sur-potassium-salt {level=2 kind=data}
**Write the book.** A report describes a count of 10.0 g of potassium chloride, a common salt of the laboratory and the garden. The counter showed 4420 clicks in 20 minutes with the salt and 440 clicks in 20 minutes with an empty dish. A standard of the same shape gave the counting efficiency $\varepsilon = 0.020$. The numbers are invented, and the problem is for paper only.

1. Compute the net rate per minute with its doubt.
2. Compute the activity in becquerels.
3. One gram of natural potassium has the activity 31.7 Bq. Check this number from the half-life of potassium-40, 1.248 × 10⁹ years, and its share of 0.0117 percent of the atoms.
4. How many grams of potassium are in the dish? Compare with what the formula $\ce{KCl}$ says.
5. The *book* of this measurement is the list of nuclei that changed. How many potassium-40 nuclei decayed in the 20 minutes, how many of them made a click, and what share of all potassium-40 nuclei in the dish was that?
:::

::: exercise exr:sur-split-the-night {level=2 kind=derivation}
You have ten hours for a sample and its background together. A short first test gave 18 clicks per minute with the sample and 2 without it.

1. Derive the best ratio of the two times in your own way. You may use a drawing, a table with some splits, or the slope of the curve.
2. How do you split the night?
3. Compute the doubt of the net rate for the best split and for five hours each.
4. In general, what is the best split when the sample is much weaker than the background? Why?
:::

::: exercise exr:sur-below-half {level=2 kind=context}
A report on baby food says: "Caesium-137: below 0.5 Bq/kg." A mother asks you if this means that there are 0.5 Bq in each kilogram.

1. What does the sentence say, and what does it not say?
2. The laboratory counted a jar with 0.35 kg for 1000 minutes and the empty jar for the same time. The background in the peak was 2 clicks per minute, and the counter sees 2 percent of the decays. Compute the smallest activity that it hardly misses, in Bq/kg. Does it fit the report?
3. A second laboratory counts for 10 minutes only. What would it have to write?
4. Which of the two reports sounds better to somebody who looks only for a small number? Write two sentences for the mother.
:::

::: exercise exr:sur-peaks-to-name {level=2 kind=data views=true}
The figure shows a part of a gamma spectrum of moss. It is a model that we computed, and it stands for a time some years after an accident of a reactor.

::: figure fig:sur-problem-peaks {fig=p10-04-problem-peaks-to-name width=1}
A part of a model spectrum. Three peaks stand above the slope.
:::

Use the lines of this chapter and these two lines of caesium-134: 604.7 keV and 795.9 keV, with 97.6 and 85.5 rays for each hundred decays.

1. Read the three places as well as you can and give a name to each peak.
2. Somebody says that the first peak is bismuth-214. Give two reasons against it.
3. Which of the names has a second line as a proof?
4. The half-lives are 2.07 years for caesium-134 and 30.1 years for caesium-137. What will this part of the spectrum look like after twenty years? Draw it, and say in one sentence what the atoms did.
:::

::: exercise exr:sur-check-a-sentence {level=2 kind=context}
**Check a sentence.** We made this sentence up, but you can find its relatives in many places: "They measured the well water for radioactivity and measured nothing, so it is clean."

1. Name two pieces of information that are missing before you can judge the measurement.
2. Can a counter "measure nothing"? What does it show when the water is as clean as water can be?
3. What does "clean" mean in this sentence, and what could it leave out besides radioactive things?
4. Write a better sentence that a newspaper could print.
:::

## Find your own way

::: exercise exr:sur-square-is-mean {level=3 kind=derivation}
Show that the square of the spread is equal to the mean for the chances of @eq:sur-poisson. Use only @eq:sur-next and the fact that all chances add up to 1.

1. Show first that the mean of $n$ is $m$.
2. Find the mean of $n(n-1)$.
3. Put both together.
4. Compare with the slices of @der:sur-root. What did the slices leave out, and where does it vanish?
:::

::: exercise exr:sur-ten-laboratories {level=3 kind=data}
Ten laboratories got a piece of the same sample and counted it in the same way. Their net counts are in the figure. The background was so small that you may forget it.

::: figure fig:sur-problem-ten-laboratories {fig=p10-04-problem-ten-laboratories width=1}
Net counts of ten laboratories, invented: 396, 412, 381, 407, 423, 389, 402, 415, 371 and 478. The bars show the root of each count.
:::

1. Do the first nine agree with each other as well as chance allows? Better than that?
2. How far is the tenth from them, in units of its doubt? How often would chance do this?
3. Give three possible causes that have nothing to do with a mistake in arithmetic.
4. May you leave the tenth out of the mean? What do you write into the report?
:::

::: exercise exr:sur-behind-dead-time {level=3 kind=computation}
A counter has a dead time of 100 microseconds. Its display stands at 2000 clicks per second.

1. What is the true rate by @eq:sur-dead?
2. Suppose that it is a counter of the other kind, in which each ray starts the blind time again. A ray is counted only if no other ray came in the 100 microseconds before it. Show with $P(0)$ from Section 4.2 that the display is $R\,e^{-R\,t_\mathrm{d}}$ for a true rate $R$.
3. Which true rates belong to 2000 on the display now? Find them by trying.
4. What is the largest number that this display can ever show, and at which true rate?
5. How could you find out on which side of the top you are, without any formula?
:::

::: exercise exr:sur-cluster {level=3 kind=estimation}
A doctor in a village sees about 3 people with a certain rash in a week. Last week there were 8. The newspaper writes about "a mysterious wave".

1. How often does chance by itself give 8 or more in one week?
2. How often does it happen at least once in a year?
3. There are perhaps a hundred such villages in the country. What do you expect in each year?
4. Chance would explain it. Does this mean that nobody should look for a cause? Say what you would do in the next week, and which result would change your mind.
:::

::: exercise exr:sur-hundred-places {level=3 kind=context}
A team looks for a rare event at a hundred places. At each place it expects one background count in the time of the measurement. At place 37 it sees 3 and writes: "Three seen where one was expected. The chance for this is only 8 percent."

1. Check the 8 percent.
2. How many of the hundred places will show 3 or more by nothing but chance?
3. How many counts must one place show before the whole team, with its hundred places, has a chance of less than 5 percent, or less than 1 percent, to be fooled?
4. The team goes back to place 37 and counts once more for the same time. Why is a second 3 there worth much more than the first?
5. Chapter 12 tells of elements that are known from a few atoms. What would you ask those teams?
:::
