---
title: Below the Limit
---

Your blank is as clean as you can make it. It still does not read zero, and it does not read the same twice. Everything in this section follows from that.

## Three hills {#sec:trc-hills}

Read clean water many times, and the readings pile up to a hill. A sample with a trace has a hill of its own, a little to the right. Volume A1 draws a line between the two, at three times the scatter of the blank. What lies above the line is called "found" (@def:cal-detection-limit, @sec:cal-two-errors).

In the field there is a third hill (@fig:trc-three-hills). It belongs to the field blank. A little dirt from the way moves it to the right. And because dirt comes in grains, it also gets wider. The line must move with it. So the detection limit does not belong to the instrument that somebody bought. It belongs to the whole way, with the gloves and the car.

::: figure fig:trc-three-hills {fig=e2-13-three-hills interactive=three-hills width=1}
Three hills: clean water at the bench, clean water that made the trip, and the sample. Above, a clean trip. Below, a dirty one with the same sample. The line stands three widths above the field blank. In the web edition you move the amount in the river and the dirt of the way. The numbers are invented.
:::

The mercury method of the American agency says it in one sentence. Its detection limit usually depends on what gets in, and not on the instrument [@epamethod16312002].

::: example ex:trc-limit (A limit from seven blanks)
Seven field blanks for a pesticide give the signals 0.21, 0.35, 0.18, 0.40, 0.27, 0.31 and 0.24. With 1 µg/L more in the water the signal rises by 0.85. (The numbers are invented.) From which concentration on do we say "found"?

*A guess first.* The blanks jump by about 0.1. This should be a few tenths of a µg/L.

*The sum.* The mean is 0.28. The standard deviation is $s = 0.078$. Three of them are 0.235, and so the line stands at a signal of $0.28 + 0.235 = 0.515$. As a concentration this is
$$ c_\mathrm{L} = \frac{3s}{\text{slope}} = \frac{\qty{0.235}{}}{\qty{0.85}{}} = \qty{0.28}{}\ \text{µg/L} . $$ {#eq:trc-limit}

*What this means:* the mean of the blanks went into the place of the line, and only their *scatter* went into the limit. A laboratory with a high blank that never changes can still see little amounts. One with a low blank that jumps cannot (@fig:trc-seven-blanks).
:::

::: figure fig:trc-seven-blanks {fig=e2-13-seven-blanks width=1}
The seven blanks of @ex:trc-limit, their mean, and the line at three standard deviations above it. On the right the same scale as a concentration, with zero at the mean of the blanks. The numbers are invented.
:::

Why seven? With two or three blanks you know the mean, but you hardly know the scatter. The official American recipe asks for at least seven blanks. It also asks for seven samples with a small known amount in them, all taken through the whole method. Each group gives a limit, and the larger one counts [@epamdl2016].

## Two lines on one ruler {#sec:trc-two-lines}

At the detection limit you can say "there is something". You cannot yet say how much, because the bar of the error is a third of the number. So a laboratory has a second line, higher up. From there on it writes a number. This line is the *reporting limit* (@fig:trc-two-limits).

::: figure fig:trc-two-limits {fig=e2-13-two-limits width=1}
Two lines on one ruler, for mercury in water by one method. Below 0.2 ng/L a sample cannot be told from clean water. From 0.5 ng/L on the laboratory gives a number. In between it may say that there is something. The values are those of the method [@epamethod16312002].
:::

The detection limit comes from your blanks. The reporting limit comes from an agreement. For the search of @fig:trc-look-here the agency set it so that at least three laboratories in four can be expected to reach it, with 95 percent confidence [@epaucmr2026]. A better laboratory may see further down, and it still has to write "below 4". This is on purpose. All rows of the table should mean the same.

And now you can solve the case of the two laboratories. The first one reports from 0.5 µg/L on. It read 0.8 ± 0.1. The second one reports from 1 µg/L on. If it is honest, its "below 1" and the 0.8 agree. The two reports are one result, written with two rulers.

::: example ex:trc-how-small (How small is 4 ng/L?)
The United States set 4 ng/L of PFOA as a limit for drinking water in April 2024 [@epapfasrule2024]. How many molecules of water are there for one of PFOA?

*A guess first.* Millions? Write down your own power of ten.

*The sum.* PFOA has 414 g/mol. So 4 ng are $4\times 10^{-9}/414 = 9.7\times 10^{-12}$ mol. A litre of water has $1000/18.0 = 55.6$ mol. The ratio is
$$ \frac{\qty{55.6}{}}{\qty{9.7e-12}{}} = \qty{5.7e12}{} . $$

*What this means:* one molecule in six million millions. If you counted one molecule of water in each second, you would meet the first PFOA after 180,000 years. But the litre has $5.8\times 10^{12}$ molecules of PFOA in it. "Hardly any" and "a great many" are both true (@fig:trc-three-views).
:::

::: figure fig:trc-three-views {fig=e2-13-three-views-trace width=1}
One trace in three views. What you see: a glass of clear water. What the particles do: one molecule among so many that no picture can hold them. What the symbols say: a number, a unit and a limit.
:::

## When the limit moves {#sec:trc-limit-moves}

Now back to the riddle of the beginning. In the first round of the search, from 2013 to 2016, PFOA was found in 115 of 4435 water works, or 2.6 percent. In the second round, from 2023 on, it was found in 785 of the same works, or 17.7 percent. In a newspaper this would be the headline: "Seven times as many wells poisoned".

::: experiment xp:trc-two-rounds (One country, looked at twice)
- **What was done:** public water works in the United States sent samples of the water that goes to the people. Laboratories looked for PFOA with methods of the agency. We compare the 4435 works that are in both rounds.
- **What was seen:** in the first round, with a reporting limit of 20 ng/L, there was a number at 115 works. In the second round, with a limit of 4 ng/L, there was one at 785.
- **What it means:** we read the second round again with the old limit. Only values of 20 ng/L and more count. Then there are 33 works, or 0.7 percent.
- **What it cannot show:** why there are fewer. The two rounds took their samples at other times and partly at other places. Some works may have closed a well or put in a filter.
- **Sources:** the files of both rounds [@epaucmr2026], and our count in `data/E2/two-rounds`.
:::

So with the same eyes, the second look saw *less* than the first (@fig:trc-two-rounds). The water did not get worse seven times over. The glasses got five times better.

::: figure fig:trc-two-rounds {fig=e2-13-limit-of-two-rounds width=1}
The same 4435 water works. First round with the limit of 20 ng/L, second round with the limit of 4 ng/L, and the second round read again as if its limit were still 20. Compare only bars that were measured with one ruler. Measured, and counted by us [@epaucmr2026].
:::

Both sentences are true: "PFOA is in more water works than we knew" and "there are fewer works above 20 ng/L than before". The false one is the third, "PFOA has spread". Before you compare two years, ask for the limit of each.

## What you write {#sec:trc-sentence}

"Not detected" is half a sentence. A reader cannot know if somebody looked with a magnifying glass or from a moving train. The full sentence has the number in it. @fig:trc-what-to-write has four readings of the laboratory of @ex:trc-limit.

::: figure fig:trc-what-to-write {fig=e2-13-what-to-write width=1}
Four readings and the sentence for each. The detection limit is 0.28 µg/L, and the laboratory reports numbers from 0.5 µg/L on. The third column is what you write, and the last one what you must not write. The numbers are invented.
:::

A report that one can work with says six things: what was looked for, the value with its unit or "below" with a number, the reporting limit, the method, the place and time of the sample, and the blanks. The blanks are often on the last page. Begin there. If the field blank is missing, or if it is not clean, the first page does not matter.

::: check chk:trc-limit
@fig:trc-check-limit shows readings of three samples, each read five times, and the lines of the laboratory.

1. Which sample gets a number, which one the word "found", and which one "below"?
2. For sample P, write the full sentence.
3. A method has a detection limit of 0.3 µg/L. A sample has exactly 0.3 µg/L in it. How often will the method miss it?
4. A new instrument gives twice the signal for everything, also for the blanks. What happens to the detection limit?
:::

::: figure fig:trc-check-limit {fig=e2-13-check-limit width=1}
For the check. Five readings of each of three samples, as concentrations. The lower line is the detection limit, the upper one the reporting limit. The numbers are invented.
:::
