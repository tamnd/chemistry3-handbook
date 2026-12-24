---
title: Exercises
---

All problems can be done with a pencil and a simple calculator. If you have a computer, check your answers with the programs in `examples/F5`. A bell of Gauss with the height $h$ and the width $\sigma$ has the area $2.5066\,h\sigma$ and the width $2.355\,\sigma$ at half height. The numbers are invented where nothing else is said.

## First steps

::: exercise exr:pks-seven-strips {level=1 kind=computation}
A signal is read every 5 s: 2, 10, 42, 70, 42, 10, 2 mV.

(a) Add the strips down to zero.

(b) The signal was 2 mV before the peak and 2 mV after it. Which floor do you take, and which area do you get now?

(c) A friend adds the seven readings and multiplies the sum by 5 s. She gets 890 mV s for part (a). Which piece does she count too much?
:::

::: exercise exr:pks-share-inside {level=1 kind=computation}
From the top of a bell to a place on one side of it lies this share of the whole area: 34.1 percent up to 1 $\sigma$, 43.3 up to 1.5 $\sigma$, 47.7 up to 2 $\sigma$, 49.4 up to 2.5 $\sigma$ and 49.9 up to 3 $\sigma$.

A peak has its top at 60 s and $\sigma$ = 3.0 s. Which share of its area lies between these limits?

(a) 54 s and 66 s

(b) 57 s and 69 s

(c) 52.5 s and 67.5 s

(d) Where do the limits stand if they are to hold 99 percent? For this they must be 2.58 $\sigma$ from the top.
:::

::: exercise exr:pks-read-the-tail {level=1 kind=computation}
At a tenth of the height a peak goes from 3.10 min to 3.46 min. Its top is at 3.22 min.

(a) What is its asymmetry?

(b) Another peak goes from 4.80 to 5.18 min, with its top at 5.00 min. What is different?

(c) A laboratory has the rule: "Change the column when the asymmetry is above 1.8." What does the rule say about the first peak? Name one thing that you would look at before you throw the column away.
:::

::: exercise exr:pks-level-under-slope {level=1 kind=computation views=true}
@fig:pks-drag shows a peak with $h$ = 40 mV and $\sigma$ = 3 s on a floor that climbs from 4 to 10 mV within 30 s.

(a) Compute the true area of the peak.

(b) Which area do you get with a level floor at 4 mV, and with one at 10 mV?

(c) Tell the same story in three ways: what you see on the screen, what goes on in the cell of the detector, and which formula you use for the error.

(d) Now the peak is ten times lower, on the same floor. Compute the three areas again. Which of them would you believe if you did not know the truth?
:::

## One more idea

::: exercise exr:pks-quick-area {level=2 kind=derivation}
(a) A bell is $h\,\mathrm{e}^{-t^2/2\sigma^2}$ high. Show that its width at half height is $2\sqrt{2\ln 2}\,\sigma$, and that its area is $1.0645\,h\,w_{1/2}$.

(b) Find the factor in $A = k\,h\,w_{1/10}$ for the width at a tenth of the height.

(c) For a peak with a tail of $\tau = \sigma$ the first formula gives 96.3 percent of the area, and the second one gives 103.5. Why does one lie below and the other one above?
:::

::: exercise exr:pks-two-feet {level=2 kind=derivation}
A straight floor goes through two points of a bell on level ground.

(a) The feet are at −3 $\sigma$ and +3 $\sigma$. The limits hold 99.7 percent, and there the bell is $\mathrm{e}^{-4.5}$ = 0.0111 of its height. Which share of the area remains?

(b) Somebody begins too late, at −2 $\sigma$, where the bell has 0.1353 of its height, and ends at +3 $\sigma$. The limits hold 97.6 percent. Which share remains now?

(c) A program has the rule: "The peak begins and ends where the signal is 1 percent of the height." How far are the feet from the top, in $\sigma$? The limits hold 99.8 percent. What remains?
:::

::: exercise exr:pks-readings-in-four-seconds {level=2 kind=estimation}
In fast columns a peak is over in 4 s, from foot to foot. A detector gives one reading each second.

(a) Estimate $\sigma$, and the step in units of $\sigma$.

(b) Is this enough for the area, if there is no noise? Use @ex:pks-step.

(c) How much too low can the highest reading be, if the top falls in the middle between two readings?

(d) Which step do you choose if you also need the height, and how many readings has the peak then?
:::

::: exercise exr:pks-valley-or-bells {level=2 kind=context}
A laboratory looks for a by-product. Its peak has a fifth of the height of the main peak and the same width. The law of the invented country Peakland says that the area must be right to 5 percent.

(a) On a new column $R_\mathrm{s}$ is 1.25. Is the cut at the valley good enough?

(b) After a year $R_\mathrm{s}$ is 0.9, and the cut gives 90.7 percent. What do you tell the laboratory? Name two ways out.

(c) After another year the by-product is a shoulder (@fig:pks-valley-disappears). Somebody draws a vertical line "where the shoulder begins". Which rule does this line follow?

(d) Somebody else fits two bells and gets a good area. What must this person know beforehand, and how can one get to know it?
:::

::: exercise exr:pks-three-units {level=2 kind=computation}
The seven readings of @sec:pks-seven have an area of 502 mV s.

(a) Write it in mV min and in V s.

(b) On an old paper record 1 cm stands for 5 s in one direction and for 20 mV in the other. How many square centimetres has the peak?

(c) The paper weighs 80 g for each square metre. In former times somebody cut the peak out and put it on a balance. What did the balance show?

(d) The scissors slip 0.2 mm outwards along the whole edge, which is 13 cm long. How large is the error in percent?
:::

::: exercise exr:pks-blank-off {level=2 kind=data}
A signal in mV was read every 10 s, first with a blank and then with a sample.

| Time in s | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 |
| ---- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| blank | 20 | 17 | 14.5 | 12.3 | 10.5 | 9 | 7.7 | 6.5 | 5.5 |
| sample | 20.05 | 17.5 | 17.5 | 20.8 | 22.5 | 17.5 | 10.7 | 7.0 | 5.55 |

(a) Compute both areas down to zero, and take one from the other.

(b) Compute the area with a straight floor from the first reading of the sample to the last one.

(c) Take the blank off reading by reading, and draw what is left. Is it a peak that you believe?

(d) On the next day all readings of the blank are 1 mV higher. What does this do to the answer of (a), and how would you notice it?
:::

## Take your time

::: exercise exr:pks-more-strips {level=3 kind=derivation}
$N$ readings lie between two fixed limits. The time between the limits is $W$, and each reading has the standard uncertainty $u$.

(a) Show from @der:pks-noise-of-an-area that the noise of the area is $Wu/\sqrt{N}$.

(b) A detector needs time for a reading. If it reads twice as often, it has half the time for each, and $u$ becomes $\sqrt2$ times as large. How does the noise of the area change?

(c) The floor stands on two means of $m$ readings each. Show that this part of the uncertainty is $Wu/\sqrt{2m}$. For which $m$ is it as large as the part from the strips?

(d) You may take 60 readings in all, on the peak and on the two feet together. How many go to each foot? Try 5, 10, 15 and 20.
:::

::: exercise exr:pks-amount {level=3 kind=data}
Take the three weaker standards of @sec:pks-real-answer. With the straight floor an area of 117 600 counts min belongs to 1 mg/mL, and this slope is known to about 1 percent.

(a) An unknown solution gives 35 000 counts min. Its area is known to 2 percent. What is the concentration, with its uncertainty?

(b) A second one gives 1200 counts min. In the blank, the same limits and the same kind of floor gave −211. Is there furan in it? What do you write?

(c) A third one gives 300 000. Why should you not divide by 117 600?
:::

::: exercise exr:pks-shoulder {level=3 kind=estimation views=true}
Behind a large peak sits a small one with a tenth of its size and the same width, $3\sigma$ later. The signal is 100.1 at the first place and 11.1 at the second.

(a) Is there a valley? Use @fig:pks-valley-disappears, or compute the signal at $2.2\sigma$ and $2.6\sigma$.

(b) Describe the shoulder in three views: on the trace, in the column with its two kinds of molecules, and as an equation with two bells.

(c) At a distance of $3\sigma$ a bell has 0.0111 of its height. Find both heights.

(d) In truth both bells are 5 percent wider than you think. Then the signal at the second place is 11.7. Which height do you find, and how large is the error?
:::

::: exercise exr:pks-limits-that-move {level=3 kind=context}
A program has fixed limits for a peak: 5.88 min to 6.12 min. On Monday the top is at 6.00 min, with $\sigma$ = 0.04 min.

(a) How many $\sigma$ are the limits away from the top? Which share do they hold?

(b) In the course of the week the room gets warmer, and the peak comes earlier each day. On Friday it is at 5.94 min. Which share do the limits hold now? Up to 1.5 $\sigma$ on one side lie 43.3 percent, and on the other side it is practically 50.

(c) The report shows a substance that gets less from day to day. What is the harm, and who could notice it?

(d) Give a rule for limits that move with the peak. When can your rule go wrong?
:::

::: exercise exr:pks-three-peaks {level=3 kind=data}
In @fig:pks-problem-three the floor drifts. The areas down to zero are these.

| Peak | limits in min | area down to zero, mV min | floor at the first limit, mV | floor at the second limit, mV |
| ---- | ---- | ---- | ---- | ---- |
| 1 | 1.8 and 4.2 | 38.50 | 10.54 | 9.10 |
| 2 | 4.8 and 7.2 | 26.23 | 8.83 | 8.11 |
| 3 | 8.4 and 11.6 | 30.75 | 7.97 | 8.29 |

The heights of the floor come from the quiet places beside each peak.

(a) Draw a straight floor under each peak by itself, and compute the three areas.

(b) Somebody draws one line through the whole record, from 12 mV at 0 min to 9.2 mV at 14 min. Compute the areas with this line.

(c) The true areas are 15.04, 6.02 and 5.01 mV min. Why are your areas from (a) all a little too small?

(d) Which of the three peaks suffers most from the line in (b), and why not the first one?
:::

::: figure fig:pks-problem-three {fig=f5-06-problem-three-peaks width=1}
For @exr:pks-three-peaks. Three peaks on a floor that drifts. The quiet places are marked. The record is computed.
:::

::: exercise exr:pks-two-people {level=3 kind=data}
Ann and Bo work out the same five records, each with an own rule for the floor (@fig:pks-problem-two). The areas are in mV min.

| Record | 1 | 2 | 3 | 4 | 5 |
| ---- | ---- | ---- | ---- | ---- | ---- |
| Ann | 41.1 | 40.8 | 41.0 | 41.2 | 40.9 |
| Bo | 47.9 | 48.1 | 47.7 | 47.8 | 48.0 |

(a) Compute the mean and the standard deviation for each. Who works more precisely?

(b) By how much do the two means differ, in units of the standard deviation? What does this say about "precise" and "true"?

(c) A standard with 1.00 mg/L gives Ann 200.0 and Bo 206.9. Each of them divides by the own standard. Which concentrations do they report? Has the difference dropped out?

(d) For a blank, Ann finds 0.0 and Bo 6.9. What can Bo do without drawing a single floor anew?
:::

::: figure fig:pks-problem-two {fig=f5-06-problem-two-people width=1}
For @exr:pks-two-people. Left, one of the records with both floors. Right, the ten areas. Invented.
:::
