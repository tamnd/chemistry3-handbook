---
title: Solutions
---

## Check yourself

::: answer chk:strips-under-a-bump
1. Only C, with 3 $\sigma$ on both sides. It loses 0.3 percent. A loses 4.6 percent. B loses 2.4 percent, nearly all of it on its short side.
2. 39. Each strip needs two readings.
3. $\sigma = 9.4/2.355 = 4.0$ s, and 0.3 percent means 3 $\sigma$: 188 s and 212 s.
4. The first round would ask for `x[-1]`, and there is no reading before the first one. The program would stop with a message about an index out of range.
:::

::: answer chk:the-floor
1. C, the curve through the quiet places on both sides. "Without the peak the signal would have gone on as it does before and after it." A touches the peak on its flanks, and B is level although the record is not.
2. $0.5 \times 40 = \qty{20}{mV.s}$. This is 1 percent of 2000 and 40 percent of 50.
3. No. Both lose the same share, 26 percent, and it drops out of the ratio. The rule must be the same for both, and the shape too.
4. Because heights below the floor count as negative strips. It tells you that the floor lies above the signal, so the floor is wrong, or there is nothing but noise.
:::

::: answer chk:two-that-touch
1. C, the twentieth with $R_\mathrm{s}$ = 1. It gets about 86 percent, so 14 percent too little. D gets 95.5, B 99.3 and A 100 percent.
2. Yes, if the peaks have the same width too. Then the picture is the same from both sides, and each peak gives as much as it gets.
3. $h_1 + 0.1353\,h_2 = 50$ and the same with the places changed. So both are equal, $50/1.1353 = 44.0$.
4. What is left over with one bell and with two: does it look like noise? And which other fact speaks for five, such as runs with one substance each?
:::

::: answer chk:a-peak-with-a-tail
1. About 1.7. In front of the top the line is 1.8 squares long, and behind it 3.1.
2. Only the area.
3. The height. With one shape the factor between height and area is the same, and the neighbour disturbs the top less than the foot. Then the standards must be read by height, too.
4. No. A sticky place can only delay a molecule. It makes some of them late and none early, and late is behind the top. A slow front needs another cause.
:::

::: answer chk:enough-readings
1. A fifth of 3 s, 0.6 s, or less. $\sigma$ is 1.27 s, and 6 $\sigma$ are 7.6 s, so there are about 13 readings.
2. It gets half as large.
3. The part from the strips gets half as large. The part from the floor stays as it was, as long as each foot is one reading.
4. "Not found with this method", and beside it the limit, about $3 \times 8 = 24$. An area of 12 is what an empty place gives now and then.
:::

## First steps

::: answer exr:pks-seven-strips
(a) 880 mV s. (b) A level floor at 2 mV, 820 mV s. (c) Half a strip at each end, 10 mV s together.
:::

::: solution exr:pks-seven-strips
(a) $5 \times (6 + 26 + 56 + 56 + 26 + 6) = 5 \times 176 = 880$.

(b) The signal was 2 mV without the peak, on both sides, so this is the best guess for the time between. The floor takes $30 \times 2 = 60$ away.

(c) The sum of the readings is 178. The first and the last reading stand in one strip only, so each of them counts half. She has $5 \times (1 + 1) = 10$ too much. For a peak that begins and ends at zero there would be no difference.
:::

::: answer exr:pks-share-inside
(a) 95.4 percent. (b) 84.0 percent. (c) 98.8 percent. (d) 52.3 s and 67.7 s.
:::

::: solution exr:pks-share-inside
(a) The limits are 2 $\sigma$ away on both sides: $47.7 + 47.7 = 95.4$. (b) One is 1 $\sigma$ away, the other 3: $34.1 + 49.9 = 84.0$. (c) 2.5 $\sigma$ on both sides: 98.8. (d) $2.58 \times 3.0 = 7.7$ s.

In (b) the limits are as far from each other as in a pair of ±2 $\sigma$, and they hold much less. A window must sit in the middle.
:::

::: answer exr:pks-read-the-tail
(a) 2.0. (b) 0.9, a front that is a little slow. (c) Change it. Look first at the floor and at a neighbour in the tail.
:::

::: solution exr:pks-read-the-tail
(a) Front $3.22 - 3.10 = 0.12$ min, back $3.46 - 3.22 = 0.24$ min, and the ratio is 2.0.

(b) $0.18/0.20 = 0.9$. The back is shorter than the front.

(c) 2.0 is above 1.8. But a small peak hidden in the tail gives the same number, and so does a floor that is too low at the back. Run the substance by itself, or a blank. If the tail stays, it is the column.
:::

::: answer exr:pks-level-under-slope
(a) 300.8 mV s. (b) 390.8 and 210.8 mV s. (d) 30.1, 120.1 and −59.9 mV s.
:::

::: solution exr:pks-level-under-slope
(a) $2.5066 \times 40 \times 3 = 300.8$.

(b) The wrong floor leaves a triangle, $\tfrac12 \times 30 \times 6 = 90$, once too much and once too little.

(c) *On the screen:* a bump on a line that climbs. *In the cell:* for some seconds molecules pass that take light away, and all the time the lamp gets a little brighter or darker by itself. The detector adds the two. *As a formula:* the error is the area between the wrong floor and the true one, $\tfrac12 W \Delta y$, and no property of the peak is in it.

(d) The true area is a tenth, and the triangle is as large as before: $30.1 + 90 = 120.1$ and $30.1 - 90 = -59.9$. The negative one shows by itself that it is wrong. The 120 looks like a good area, and it is four times too large. The more harmless result is the more dangerous one.
:::

## One more idea

::: answer exr:pks-quick-area
(b) $k = 0.5840$. (c) A tail makes the peak wider near the ground than at half height.
:::

::: solution exr:pks-quick-area
(a) At half height $\mathrm{e}^{-t^2/2\sigma^2} = \tfrac12$, so $t^2 = 2\sigma^2\ln 2$ and $t = \sqrt{2 \ln 2}\,\sigma$ on each side. The width is $2.3548\,\sigma$. The area is $2.5066\,h\sigma = (2.5066/2.3548)\,h\,w_{1/2} = 1.0645\,h\,w_{1/2}$.

(b) With $\ln 10$ in place of $\ln 2$ the width is $2\sqrt{2\ln 10}\,\sigma = 4.2919\,\sigma$, and $2.5066/4.2919 = 0.5840$.

(c) The tail is long and low. At half height it is hardly there, and the formula does not see the area that lies in it: too little. At a tenth of the height it makes the line much longer. A bell with such a wide foot would be wider everywhere, and the formula believes in this bell: too much. The mean of the two is nearer than each of them, but this is luck and no law.
:::

::: answer exr:pks-two-feet
(a) 97.1 percent. (b) 83.0 percent. (c) 3.03 $\sigma$; 97.3 percent.
:::

::: solution exr:pks-two-feet
(a) The rectangle is $6 \times 0.0111 = 0.0667\,h\sigma$, which is 2.7 percent of $2.5066\,h\sigma$. There remain $99.7 - 2.7 = 97.0$, and 97.1 with more digits.

(b) Under the sloping line lies $5 \times (0.1353 + 0.0111)/2 = 0.366\,h\sigma$, 14.6 percent. $97.6 - 14.6 = 83.0$. One bad foot costs nearly all.

(c) $a = \sqrt{2 \ln 100} = 3.03$. The rectangle is $6.07 \times 0.01 = 0.0607\,h\sigma$, 2.4 percent, and $99.8 - 2.4 = 97.4$ (97.3 with more digits). The rule sounds strict, and it still costs almost 3 percent. If all peaks have one shape, all lose the same share, and it drops out against a standard.
:::

::: answer exr:pks-readings-in-four-seconds
(a) $\sigma \approx 0.67$ s; the step is 1.5 $\sigma$. (b) Yes, the worst error is 0.03 percent. (c) About a quarter. (d) About 0.3 s, 13 readings.
:::

::: solution exr:pks-readings-in-four-seconds
(a) From foot to foot a peak has about 6 $\sigma$, so $\sigma = 4/6 = 0.67$ s. One second is 1.5 $\sigma$.

(b) @ex:pks-step gives 0.03 percent for 1.5 $\sigma$. But this is for a bell. A tail or a neighbour is not visible with four readings.

(c) Then the nearest reading is 0.75 $\sigma$ away from the top. $\mathrm{e}^{-0.75^2/2} = 0.75$, so the height is 25 percent too low. In the next run the top falls elsewhere, and the height is another one.

(d) The width at half height is $2.355 \times 0.67 = 1.57$ s, and a fifth of it is 0.31 s. In 4 s there are 13 readings.
:::

::: answer exr:pks-valley-or-bells
(a) Yes, 99.3 percent. (b) The error is 9 percent, too large. (c) None. (d) The places and the shapes, from runs with one substance.
:::

::: solution exr:pks-valley-or-bells
(a) @ex:pks-drop has this case: the small peak loses 0.7 percent.

(b) 9.3 percent too little breaks the rule of 5 percent. The best way out is a better column or a slower run, so that the peaks move apart. The second one is a fit with two shapes. A correction by hand, "always add 10 percent", is no good way: it holds for one ratio of the heights, and the ratio is what you want to know.

(c) A valley is a place that everybody finds in the same way. A shoulder has no such place. The line follows the eye of the person, and two persons will draw two lines.

(d) When the tops come, how wide the peaks are, and if they have tails. Run the main substance without the by-product, and the by-product by itself, on the same column on the same day. If the shape is wrong by a little, the small height is wrong by much more (@exr:pks-shoulder).
:::

::: answer exr:pks-three-units
(a) 8.37 mV min; 0.502 V s. (b) 5.02 cm². (c) 40 mg. (d) About 5 percent.
:::

::: solution exr:pks-three-units
(a) $502/60 = 8.37$, and $502/1000 = 0.502$.

(b) A square of 1 cm stands for $5 \times 20 = \qty{100}{mV.s}$. So there are 5.02 cm².

(c) 80 g for $\qty{10000}{cm^2}$ is 8 mg for each. $5.02 \times 8 = 40$ mg.

(d) $13 \times 0.02 = 0.26$ cm², and $0.26/5.02 = 5$ percent. People who did this cut large peaks, and slowly.
:::

::: answer exr:pks-blank-off
(a) 1263 and 902.5; the difference is 360.5 mV s. (b) 239 mV s. (c) Yes. (d) 80 mV s less.
:::

::: solution exr:pks-blank-off
(a) Blank: the sum of the readings is 103, half of the two ends is 12.75, and $10 \times 90.25 = 902.5$. Sample: $139.1 - 12.8 = 126.3$, so 1263.

(b) The straight floor has $80 \times (20.05 + 5.55)/2 = 1024$, and $1263 - 1024 = 239$. A third of the peak is gone, since the blank hangs below the straight line. The readings were computed from a peak of 361.

(c) 0.05, 0.5, 3, 8.5, 12, 8.5, 3, 0.5, 0.05. It rises and falls evenly and rests at zero on both sides. If the blank did not fit, one of the feet would stand above or below zero.

(d) The blank has $80 \times 1 = 80$ mV s more, so the difference gets 280.5. You notice it at the feet: what is left is −0.95 there and not zero. So always look at the difference reading by reading, and not only at the two areas.
:::

## Take your time

::: hint exr:pks-more-strips
With $N$ strips between fixed limits, each strip has the width $W/N$. Put this into the noise of @der:pks-noise-of-an-area.
:::

::: answer exr:pks-more-strips
(b) Not at all. (c) $m = N/2$. (d) 15.
:::

::: solution exr:pks-more-strips
(a) $u_\text{strips} = \sqrt{N}\,\Delta\,u$ with $\Delta = W/N$ gives $Wu\sqrt{N}/N = Wu/\sqrt{N}$.

(b) $N$ gets twice as large and $u$ is $\sqrt2$ times as large: $W\sqrt2\,u/\sqrt{2N} = Wu/\sqrt{N}$. The noise of the area stays. What counts is how long the detector looks at all, and not how it cuts the time into pieces.

(c) A mean of $m$ readings has $u/\sqrt{m}$. The middle of a line between two such means has $u/\sqrt{2m}$, since the squares add and the sum is halved. This error holds over the whole width $W$. It is equal to the part from the strips when $2m = N$.

(d) The square of the uncertainty is $W^2u^2\,[1/(60 - 2m) + 1/2m]$. The root of the bracket is 0.346 for 5, 0.274 for 10, 0.258 for 15 and 0.274 for 20. Half of the readings belong to the quiet places. A person who sees 30 readings of "nothing" may think that they are a waste, and they are as useful as the 30 on the peak.
:::

::: hint exr:pks-amount
For (b), look first at the size of the area that an empty place gives. For (c), look for the strongest standard.
:::

::: answer exr:pks-amount
(a) 0.298 ± 0.007 mg/mL. (b) Something is there, about 0.01 mg/mL. (c) It lies above the standards, and there the line is not known.
:::

::: solution exr:pks-amount
(a) $35\,000/117\,600 = 0.298$. The relative uncertainties add as squares: $\sqrt{2^2 + 1^2} = 2.2$ percent, 0.007 mg/mL.

(b) The area is about six times as far from zero as that of the blank, and on the other side. So there is something at this time. $1200/117\,600 = 0.010$ mg/mL, and with the 211 of the blank taken into account 0.012. The difference between the two shows how well we know it. Write "about 0.01 mg/mL, below the lowest standard". One blank is not enough for more. Ten would show how much an empty place scatters.

(c) The result would be 2.6 mg/mL, but the strongest standard has 1.00. This one already gives more for each milligram than the others. Nobody tested the line beyond it. Dilute the solution and measure again (@def:cal-calibration-line).
:::

::: hint exr:pks-shoulder
At the second place two signals are added. Take away what the large bell still has there, and see what remains.
:::

::: answer exr:pks-shoulder
(a) No. (c) 100.0 and 10.0. (d) 10.6, about 6 percent too much.
:::

::: solution exr:pks-shoulder
(a) At $2.2\sigma$ the signal is 16.2, at $2.6\sigma$ 12.6, and at $3\sigma$ 11.1. It falls all the way. There is no lowest reading between the two.

(b) *On the trace:* the back slope gets less steep for a while, and there is no second top. *In the column:* the last molecules of the first kind come out together with the first ones of the second kind, and the detector counts both. *As an equation:* $S(t) = h_1 g(t) + h_2 g(t - 3\sigma)$, with a known $g$ and two unknown numbers.

(c) At the second place the first bell still has $0.0111 \times 100 = 1.1$. So $h_2 = 11.1 - 1.1 = 10.0$. At the first place the second bell adds 0.1, and $h_1 = 100.0$.

(d) $11.7 - 1.1 = 10.6$. A slip of 5 percent in the width becomes 6 percent in the small height. For the large one it does nearly nothing. The farther down on the flank of the large bell the small one sits, the more it depends on the shape of the flank.
:::

::: hint exr:pks-limits-that-move
Take each side of the top by itself, and measure its distance to the limit in $\sigma$.
:::

::: answer exr:pks-limits-that-move
(a) 3 $\sigma$, 99.7 percent. (b) 93.3 percent. (c) A slow loss of 6 percent that is not real.
:::

::: solution exr:pks-limits-that-move
(a) $0.12/0.04 = 3$.

(b) The first limit is now $5.94 - 5.88 = 0.06$ min away, 1.5 $\sigma$. The second one is 4.5 $\sigma$ away. $43.3 + 50 = 93.3$ percent.

(c) The substance seems to fall from 99.7 to 93.3 percent within a week, evenly, as if it decayed. Nobody sees a jump. Somebody notices it who prints the time of the top beside each area, or who runs a standard each day: the standard "decays" as well.

(d) For example: find the highest reading between 5.7 and 6.3 min, and put the limits 0.12 min before and after it. It goes wrong when a larger neighbour comes into the window, and when there is no peak at all. Then the rule finds the highest reading of the noise and builds a peak around it, and this area is nearly always positive. For a blank keep the limits where the peak would be.
:::

::: hint exr:pks-three-peaks
The piece under a straight floor has the area of its width times the mean of its two heights.
:::

::: answer exr:pks-three-peaks
(a) 14.93, 5.90 and 4.73 mV min. (b) 11.14, 0.31 and −1.25 mV min. (d) The third one, seen against its own size.
:::

:::: solution exr:pks-three-peaks
(a) Under peak 1: $2.4 \times (10.54 + 9.10)/2 = 23.57$, and $38.50 - 23.57 = 14.93$. Peak 2: $26.23 - 20.33 = 5.90$. Peak 3: $30.75 - 26.02 = 4.73$.

(b) The line falls by 0.2 mV in each minute. In the middle of the three pairs of limits, at 3, 6 and 10 min, it is at 11.4, 10.8 and 10.0 mV. Times the widths 2.4, 2.4 and 3.2 min this gives 27.36, 25.92 and 32.00. Then 11.14, 0.31 and −1.25 remain.

(c) The true floor bends downwards between the limits, as a rope does. The straight pieces lie above it, so they take a little too much, 0.1 to 0.3 mV min. A curve through all quiet places does better.

(d) The errors are 3.9, 5.7 and 6.3 mV min. They do not differ so much, but the peaks do. The first one loses a quarter of its area, the second nearly all, and the third more than all. The line meets the true floor at the two ends only. Between them it lies far above the quiet places. One look at the quiet places would have shown it.

@fig:pks-answer-three has the three results side by side.

::: figure fig:pks-answer-three {fig=f5-06-answer-three-peaks width=1}
For @exr:pks-three-peaks. The three areas with the true floor, with straight pieces and with one line.
:::
::::

::: hint exr:pks-two-people
Write each area of Bo as the area of Ann and a fixed piece. Then divide by the standard, and see what happens to the fixed piece.
:::

::: answer exr:pks-two-people
(a) 41.0 ± 0.16 and 47.9 ± 0.16; both alike. (b) By 6.9, 44 standard deviations. (c) 0.205 and 0.232 mg/L; no. (d) Take the 6.9 away from each area.
:::

::: solution exr:pks-two-people
(a) Both have the standard deviation 0.16, 0.4 percent. They are equally precise.

(b) $6.9/0.16 = 44$. Five records that agree do not show that the floor is right. Each of the two repeats the own floor five times. This is an error of a kind, and no mean makes it smaller (@def:tru-precision, @def:tru-trueness).

(c) Ann: $41.0/200.0 = 0.205$. Bo: $47.9/206.9 = 0.232$, 13 percent more. A standard takes away an error that is a *share* of the area. The difference between the two floors is a fixed piece, 6.9 for the large area and 6.9 for the small one. It does not drop out.

(d) $47.9 - 6.9 = 41.0$ and $206.9 - 6.9 = 200.0$, and then Bo also reports 0.205. The blank shows what the own floor finds where nothing is. We do not know from the areas which floor is better drawn. We know now that it does not matter, as long as the piece is the same in each record.
:::
