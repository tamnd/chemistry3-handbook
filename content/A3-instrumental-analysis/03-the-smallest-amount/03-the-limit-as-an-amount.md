---
title: The Limit as an Amount
---

## From counts to micrograms {#sec:det-counts-to-amounts}

Nobody drinks counts. The family with the report wants to know how much manganese could be in a litre. So the signal of @law:det-limit must become an amount.

You have the tool. It is the calibration line, and its slope $b_1$ says how many counts one µg/L is worth. Go up from the blank by $3.29\,s_\mathrm{B}$, walk across to the line, and go down to the axis (@fig:det-from-signal):

$$ x_\mathrm{LOD} = \frac{3.29\,s_\mathrm{B}}{b_1} . $$ {#eq:det-lod}

The index stands for *limit of detection*, which is another name for the detection limit. For our model it is $3.29 \times 2/4 = 1.6$ µg/L.

::: figure fig:det-from-signal {fig=a3-03-from-signal-to-amount width=1 interactive=limit-machine}
From a height to an amount. The grey band is the scatter of the blank, one standard deviation to each side. The lower arrow starts at the critical level and the upper one at the signal that is seldom missed. On the web you choose the scatter and the slope. A model.
:::

Read the formula as a sentence: *the limit is the noise, counted in micrograms.* What you see of the substance stands below the line, what hides it stands above, and only their ratio matters.

So a steep line helps as much as a quiet blank (@fig:det-steep). An instrument with twice the slope and the same scatter has half the limit. But if somebody only turns the display from 40 to 400, then slope and scatter both grow by ten, and nothing is won.

::: figure fig:det-steep {fig=a3-03-steep-or-flat width=1}
One scatter, two slopes. The steep line comes down at 1.6 µg/L, and the flat one at 3.3 µg/L. A model.
:::

::: check
Read the detection limit from @fig:det-check-limit. How large is it?

::: figure fig:det-check-limit {fig=a3-03-check-find-the-limit width=0.9}
A calibration line, and the band of one standard deviation about the blank. A model.
:::

::: answer
The blank stands at 20, and the band goes from 17 to 23, so $s_\mathrm{B} = 3$. The line climbs from 20 to 45 between 0 and 5 µg/L, which is 5 counts for each µg/L. The limit is $3.29 \times 3/5 = 2.0$ µg/L.
:::
:::

## You do not know the scatter {#sec:det-few-blanks}

So far we have cheated a little. We *knew* that the scatter is 2, because we built the instrument. In a real laboratory nobody tells you. You read some blanks and compute $s_\mathrm{B}$ from them, and this number scatters itself (@der:sca-s-of-s).

Is that bad? It is, and in a nasty way. When the blanks by chance lie close together, $s_\mathrm{B}$ comes out too small. Then the line stands too low, and you get more alarms than you have ordered.

A brewer has helped us with this before. Student's curve is wider than the bell, and it gets wider when there are fewer readings (@law:two-student). The factor 1.645 belongs to a scatter that is well known. With few blanks a larger factor takes its place. Look into the table of Student in the column $P = 0.10$. This $P$ counts both ends of the curve, and we use only the upper one with its 5 percent. For seven blanks there are six degrees of freedom, and the factor is 1.94.

The rules of the United States for tests of water ask for even more. There only 1 percent of false alarms is allowed, and the table gives 3.143 for seven repeats [@epamdl2026]. In the table of F3 this is the column $P = 0.02$.

::: figure fig:det-factor {fig=a3-03-factor-for-few-blanks width=1 interactive=add-more-blanks}
The factor of Student against the number of blanks, for 5 percent and for 1 percent of false alarms. The filled points are the values that the rules of the United States print [@epamdl2026]. On the web you see a hundred limits from a hundred sets of blanks.
:::

::: example ex:det-seven-blanks (Seven repeats)
A laboratory measures seven times a water with a small known amount of manganese. The seven results scatter with a standard deviation of 0.8 µg/L. How high must a result be, so that with 99 percent certainty it does not come from a blank?

For seven repeats and 99 percent the factor is 3.143:
$$ 3.143 \times 0.8\ \text{µg/L} = 2.5\ \text{µg/L} . $$

*Is it sensible?* With a well known scatter the factor for 1 percent would be 2.33, and the result would be 1.9 µg/L. The laboratory pays 0.6 µg/L for its small number of repeats.
:::

Stop at this example for a moment, because there is a trap in it. The rule calls these 2.5 µg/L the *method detection limit*. It defines it as the smallest measured amount that can be told from a blank with 99 percent confidence [@epamdl2026]. This is a sentence about a *reading*. In the words of our last section it is a judge and not a promise. **Two reports can both say "detection limit" and mean two different things.** So write next to each limit how you got it.

## The limit has an error, too {#sec:det-limit-error}

One more question. The laboratory has its seven repeats and writes 2.5 µg/L. How good is this number? Nobody would print a mass without its uncertainty. A limit is a measured number like any other.

Let us do what is never done in a real laboratory, and repeat it all a hundred times. A program makes a hundred sets of seven blanks. The scatter of the instrument is the same each time. From each set we compute a limit. The hundred limits go from less than half to more than one and a half times the true one.

The bell curve gives us numbers for this. With seven blanks the $s_\mathrm{B}$ that you find lies, in 95 of 100 cases, between 0.45 and 1.55 times the true scatter. With twenty blanks it lies between 0.68 and 1.31 times, and with fifty between 0.80 and 1.20 times.

This has two consequences.

- *A limit has one digit that you can trust, or two at most.* Whoever writes "the detection limit is 2.514 µg/L" has not understood what he has measured.
- *Two limits have to differ by a lot before the difference means anything.* The rules of the United States say it with numbers: if the new limit lies between 0.5 and 2.0 times the old one, and few blanks are above it, the laboratory may leave the old one where it is [@epamdl2026].

So here is the good news for the winter evenings of a laboratory. Blanks are cheap, and each one makes the limit more certain. The same rules ask for *all* blanks of the last two years, if possible. A laboratory that keeps its blanks in a drawer throws away the best thing that it knows about itself.

::: check
Instrument A has a detection limit of 2.1 µg/L, from seven blanks. Instrument B has 1.6 µg/L, also from seven blanks. The seller of B says that his instrument is better. Is he right?

::: answer
Nobody knows. With seven blanks each limit can easily be wrong by half of its size, and the two differ by a quarter. The same instrument could give 2.1 today and 1.6 tomorrow. Let him measure fifty blanks on each.
:::
:::

There is a small debt to pay. We took the mean of the blanks for a number without a scatter. It has one: $s_\mathrm{B}/\sqrt{n}$ for $n$ blanks. The difference between one reading and this mean scatters by $s_\mathrm{B}\sqrt{1 + 1/n}$ (@eq:sca-squares-add). With seven blanks this makes the line 7 percent higher, and with twenty 2.5 percent. For a limit that is known to one digit you may forget it. If you have only two or three blanks, you may not.
