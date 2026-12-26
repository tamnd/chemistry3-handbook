---
title: Answers
---

## The checks

::: answer chk:det-two-rules
1. No. Your line is at 43.3, and 42.9 lies below it.
2. Her line is at 42, so for her it is a signal. She will also call every sixth blank a signal. A sentence such as "we found something" has no meaning without the rule that made it.
:::

::: answer chk:det-four-records
1. In C and in D. In C seven of eight readings cross the line. D is the interesting one. Only three cross it, but three of eight are far too many for a chance of 5 percent each, and all eight lie above the mean of the blanks. There is something in D, too, only less. In A no reading crosses the line, and this fits plain water.
2. In B. One of its eight readings crosses the line. With eight blanks this happens on every third day, because $1 - 0.95^8 = 0.34$.
:::

::: answer chk:det-four-stories
1. A is a false alarm: there was no iron, and iron was reported. B is a miss: there is salt in the soup, and the cook says there is none. C is a miss, too. The strip did not turn, but the caffeine is in the cup.
2. D. There is copper, and the laboratory found it. That the value is not the best one is a different kind of mistake, and it belongs to the calibration.
:::

::: answer chk:det-below-the-limit
She compared the reading with the promise and not with the judge. The line stands at 0.82 µg/L, and 1.1 lies above it. By the rule there *is* a signal, with 5 percent of false alarms. The detection limit is no line for readings. A glass with 1.1 µg/L gives a signal more often than not.
:::

::: answer chk:det-read-the-limit
1. The blank stands at 20, and the band goes from 17 to 23, so $s_\mathrm{B} = 3$.
2. The line climbs from 20 to 45 between 0 and 5 µg/L, which is 5 counts for each µg/L. The limit is $3.29 \times 3/5 = 2.0$ µg/L.
:::

::: answer chk:det-seller
Nobody knows. With seven blanks each limit can easily be wrong by half of its size, and the two differ by a quarter. The same instrument could give 2.1 today and 1.6 tomorrow. Let him measure fifty blanks on each.
:::

::: answer chk:det-report
1. Line C, "copper: 0". No instrument has ever measured zero, and the reader takes it for a proof. Line B is better, but it lacks the limit. Line A has a number with an uncertainty. Line D says honestly that nothing was measured.
2. Write "copper: not detected, less than 5 µg/L", with the limit of this laboratory.
:::

::: answer chk:det-three-laboratories
1. For B, where the count of the light is the largest part.
2. In A most of the scatter comes from what is in the blank, so clean the beakers. C has a wandering lamp, and more light would make both signal and wandering larger. It needs a second beam, or a blank before and after each sample.
:::

## First steps

::: answer exr:det-ten-blanks
1. 13.0 and 1.63 counts. 2. At 15.7 counts. 3. 2.7 µg/L. 4. The one with 16, and it stays. 5. The line goes to 16.0 counts and the limit to 3.0 µg/L.
:::

::: solution exr:det-ten-blanks
1. The sum is 130, so the mean is 13.0. The squares of the distances add up to 24, and $\sqrt{24/9} = 1.63$.
2. $13.0 + 1.645 \times 1.63 = 15.7$ counts.
3. $3.29 \times 1.63/2.0 = 2.7$ µg/L.
4. The seventh, with 16 counts. It stays. A false alarm among ten blanks happens in 40 of 100 cases, since $1 - 0.95^{10} = 0.40$. If you throw out the highest blank each time, then your scatter becomes too small and your line too low.
5. The line goes to $13.0 + 1.83 \times 1.63 = 16.0$ counts. The limit is $2 \times 1.83 \times 1.63/2.0 = 3.0$ µg/L. With ten blanks you pay about a tenth for what you do not know about the scatter.
:::

::: answer exr:det-hundred-alarms
1. 5. 2. 99.4 percent. 3. 0.135, and 13 percent. 4. At about 3.3.
:::

::: solution exr:det-hundred-alarms
1. $100 \times 0.05 = 5$.
2. $1 - 0.95^{100} = 0.994$. A day without an alarm would be the strange one.
3. $100 \times 0.00135 = 0.135$ alarms are expected, and $1 - 0.99865^{100} = 0.126$ is the chance of at least one.
4. At three standard deviations the chance is still 13 percent, so the line belongs a little higher, and at 5 it would be far too high. The exact answer is 3.28. *Who asks a hundred questions needs a line that is twice as high as for one question.*
:::

::: solution exr:det-which-mistake
1. A miss. There is a fire, and nothing was said.
2. A false alarm. There was no salt.
3. A miss, but an honest one. There is iron, and the reading lay below the line. The sentence is still true, because 2 is less than 6. This is what the "less than" is good for.
4. A right answer to the question of the gate, which was made to find metal. It is a false alarm for the question of the people, who look for weapons. Whether something is a mistake depends on the question.
5. At the gate a false alarm costs a minute, and a miss can cost lives. So the line is low, and it beeps often. For the letters it is the other way round. A letter that you do not want costs a second, and a lost letter from a friend may cost much more. This is a matter of choice, and you may have other reasons.
:::

::: solution exr:det-word-for-report
1. That the laboratory cannot count. There is no water with less than nothing in it. But the number is no fault. The blanks scatter about zero, and half of them lie below.
2. "There are 0.3 µg/L in my well." With a scatter of 0.5 a clean well gives 0.3 or more in about 27 of 100 cases. The number does not tell the first well from a clean one.
3. The line is $1.645 \times 0.5 = 0.82$ µg/L and the limit $3.29 \times 0.5 = 1.6$ µg/L. First and second well: "manganese not detected, less than 1.6 µg/L". Third well: "manganese $7.3 \pm 0.5$ µg/L". The uncertainty is one standard deviation of one reading.
4. If many wells in one valley give 0.3, 0.5, 0.2 and 0.6, then their *mean* may show that there is a little in all of them. Four times "not detected" cannot show that.
:::

## Two ideas at once

::: answer exr:det-two-methods
1. The left panel is the quick one. 2. 59.9 counts and 4.9 µg/L; 22.5 counts and 2.5 µg/L. 3. In half of the cases; in 5 percent. 4. 2.5 µg/L. 5. The quick one, if there is little drift: 1.2 µg/L.
:::

::: solution exr:det-two-methods
1. The blank of the left panel stands at 50 counts, and its hill is wide. That is the quick method.
2. Quick: the line is at $50 + 1.645 \times 6 = 59.9$ counts, and the limit is $3.29 \times 6/4 = 4.9$ µg/L. Slow: the line is at $20 + 1.645 \times 1.5 = 22.5$ counts, and the limit is $3.29 \times 1.5/2 = 2.5$ µg/L.
3. In the left panel the middle of the second hill is at 60 counts, on the line. So half of it is missed. In the right panel only a small tail lies below the line, 5 percent. The water stands at the limit of this method.
4. The mean of four scatters by $6/\sqrt 4 = 3$ counts, so the limit is $3.29 \times 3/4 = 2.5$ µg/L. This takes four minutes and is as good as the slow method in sixteen.
5. With 16 quick readings the scatter is $6/\sqrt{16} = 1.5$ counts and the limit 1.2 µg/L. This is half of the limit of the slow method. But the root law holds only as long as the readings know nothing of each other. If the instrument drifts in 16 minutes, then you must read blanks in between, and a part of the gain is lost (@sec:noi-when-to-stop).
:::

::: solution exr:det-water-report
@fig:det-water-report-answer has the report as it should be.

::: figure fig:det-water-report-answer {fig=a3-03-answer-water-report width=0.9}
For @exr:det-water-report. The report as it should be. A model.
:::

1. *Calcium:* too many digits, and no uncertainty. *Iron* is the good line. *Copper:* a zero. *Manganese:* the limit is missing. *Zinc:* a negative amount tells a reader nothing. It belongs into the notebook. *Nickel:* "not detected" is not true, because nobody measured it.
2. The nickel. Each other line can be repaired by somebody who asks. Here the reader believes that a test was done and that it went well. The zero for copper comes second.
3. See the picture.
4. "Less than" and "not detected". One sentence is enough: "If there were as much as this, we would almost surely have seen it. There may be less, or nothing." Perhaps also the ± and what one standard uncertainty is.
:::

::: answer exr:det-dirty-blank
1. Straight: 0.0 and 0.37 µg/L. Whole way: 4.0 and 2.43 µg/L. 2. 1.4 and 9.2 µg/L. 3. No. 4. Not without a reason that you can name. 5. See the solution.
:::

::: solution exr:det-dirty-blank
1. The first row adds up to 0.0, and the squares to 0.96, so $s = \sqrt{0.96/7} = 0.37$. The second row adds up to 32.0, so the mean is 4.0. The squares of the distances add up to 41.42, and $s = \sqrt{41.42/7} = 2.43$.
2. $2 \times 1.89 \times 0.37 = 1.4$ µg/L and $2 \times 1.89 \times 2.43 = 9.2$ µg/L. The way through the laboratory makes the limit more than six times worse.
3. No. It takes away the 4.0 that is the same for all. The scatter from beaker to beaker stays, and the limit is made of the scatter.
4. Only if you know what happened to this beaker, for example that somebody saw a flake fall. If you do not know it, then the next sample can get such a grain, too. Leaving the number out gives a fine limit on paper and a false alarm next week.
5. Look for the grain. Put empty beakers at several places in the hood, wash one half of them twice, cover some of them, and read them all. And look at the common 3 µg/L of the other seven: it comes from something that is in every beaker, perhaps from the acid.
:::

::: answer exr:det-seven-or-twenty
1. 1.94 and 1.73 µg/L. 2. From 0.9 to 3.0 µg/L, and from 1.2 to 2.3 µg/L. 3. 1.4 µg/L. 4. For the judge the blanks, for a lower limit the second readings.
:::

::: solution exr:det-seven-or-twenty
1. $2 \times 1.94 \times 2.0/4.0 = 1.94$ µg/L and $2 \times 1.73 \times 2.0/4.0 = 1.73$ µg/L.
2. $0.45 \times 1.94 = 0.9$ to $1.55 \times 1.94 = 3.0$ µg/L with seven blanks. $0.68 \times 1.73 = 1.2$ to $1.31 \times 1.73 = 2.3$ µg/L with twenty.
3. The mean of two scatters by $2.0/\sqrt 2 = 1.41$ counts. The limit is $1.94/\sqrt 2 = 1.4$ µg/L.
4. The 13 blanks lower the limit by a tenth, but they tell you much better how large it is. The second readings lower it by three tenths, but you still do not know it well. A judge wants a limit that can be trusted. For the 13 waters themselves the second readings bring more. *Many laboratories need not choose:* they keep the blanks of all other days.
:::

::: answer exr:det-mean-of-ten
1. 2.5 counts and 2.1 µg/L. 2. 1.63 counts and 1.3 µg/L. 3. 0.79 counts and 0.65 µg/L. 4. When the beakers are clean, or when each reading has a beaker of its own.
:::

::: solution exr:det-mean-of-ten
1. Squares add: $\sqrt{2.0^2 + 1.5^2} = 2.5$ counts, and $3.29 \times 2.5/4.0 = 2.1$ µg/L.
2. Only the scatter of the instrument shrinks: $\sqrt{2.0^2/10 + 1.5^2} = 1.63$ counts, and the limit is 1.3 µg/L. The dirt in the one beaker is the same for all ten readings.
3. Now both parts shrink: $2.5/\sqrt{10} = 0.79$ counts, and the limit is 0.65 µg/L.
4. When all ten readings are repeats of the *whole* way. In question 2 he promises 0.65 and gets 1.3.
:::

::: answer exr:det-many-less-than
1. Between 5.7 and 8.2 µg/L. 2. 6.75 µg/L. 3. Five. With six or more you can say "less than" something. 4. Between 6.7 and 7.0 µg/L. 5. Zeros were put into the first list.
:::

::: solution exr:det-many-less-than
1. The seven numbers add up to 68.0. With zeros the mean is $68.0/12 = 5.7$ µg/L. With the limit it is $(68.0 + 5 \times 6.0)/12 = 8.2$ µg/L.
2. With twelve months the median lies between the sixth and the seventh. The five unknown ones are the lowest, so the sixth is 6.4 and the seventh is 7.1. The median is 6.75 µg/L. The unknown ones only have to be lower than 6.4, and they are.
3. Five. With six the median lies between an unknown value and the lowest known one. You can then still say that at least half of the months were below 6.0, or give the value that only a quarter of the months exceed.
4. The sum is now 80.5. With zeros for the last two it gives 6.7, and with the limit $(80.5 + 2 \times 2.0)/12 = 7.0$ µg/L. The walls have come close to each other.
5. The bottles are the same, and so is the iron. The first mean was computed with zeros, and with a better limit there are fewer zeros. Only the arithmetic has risen. An honest report gives both walls.
:::

## For an evening

::: hint exr:det-derive-329
Draw the two hills and the line. How far is it from the middle of the left hill to the line, and from the line to the middle of the right hill?
:::

::: answer exr:det-derive-329
2. 3.29, 4.65 and 3.0. 4. 4.1. 5. It falls with $1/\sqrt n$.
:::

::: solution exr:det-derive-329
1. The line stands $z_\alpha s$ above the middle of the blanks. The middle of the sample stands $z_\beta s$ above the line. Together this is $(z_\alpha + z_\beta)\,s$.
2. $1.645 + 1.645 = 3.29$. $2.326 + 2.326 = 4.65$. $3.000 + 0 = 3.0$.
3. The third one. It promises hardly any false alarms, 0.135 percent. A sample at this limit is missed in half of the cases, because it stands on the line.
4. The two ways have different widths: $1.645\,s_\mathrm{B} + 1.645 \times 1.5\,s_\mathrm{B} = 4.1\,s_\mathrm{B}$. The line has not moved, for it knows only the blanks. Only the promise has become more expensive.
5. The mean of $n$ readings scatters by $s/\sqrt n$. So the limit is $(z_\alpha + z_\beta)\,s/(b_1\sqrt n)$. This holds as long as no part of the scatter is common to all $n$ readings.
:::

::: hint exr:det-chance-of-miss
Measure each height from the middle of the *sample*, and use its standard deviation as the unit. How high does the line stand then?
:::

::: answer exr:det-chance-of-miss
2. 5, 26, 64, 91.2 and 99.1 percent. 3. At 0.82 µg/L, on the line. 4. In half of the cases.
:::

::: solution exr:det-chance-of-miss
1. The middle of the sample stands $b_1 x$ above the blank, and the line stands $1.645\,s_\mathrm{B}$ above it. From the middle of the sample to the line it is $1.645\,s_\mathrm{B} - b_1 x$. Divide by the width $s_\mathrm{B}$. A reading is missed if it lies below this height.
2. For each µg/L the height falls by $4/2 = 2$. So the five heights are 1.645, 0.645, −0.355, −1.355 and −2.355. The chances to be seen are $100 - 95 = 5$, 26, 64, 91.2 and 99.1 percent.
3. It is steepest where the height is zero, because there the bell is highest. That is $x = 1.645 \times 2/4 = 0.82$ µg/L, the amount of the line, with 50 percent. Compare your curve with @fig:det-wall.
4. The limit is $x_\mathrm{LOD} = 3.29\,s_\mathrm{B}/b_1$. Put $x = u\,x_\mathrm{LOD}$ into the height: it becomes $1.645 - 3.29\,u$. The scatter and the slope have gone. For $u = \frac12$ the height is zero, so half of these samples are found, with every instrument.
5. It would be zero up to the limit and jump there to 100 percent. No instrument with noise has such a curve.
:::

::: hint exr:det-blanks-in-a-year
Set $1/\sqrt{2(n-1)}$ equal to 0.10 and square both sides.
:::

::: answer exr:det-blanks-in-a-year
1. 51 and 201. 2. For example 2,200. 3. To about 1.5 percent, if nothing changes.
:::

::: solution exr:det-blanks-in-a-year
1. From $2(n-1) = 1/0.10^2 = 100$ follows $n = 51$. For 5 percent it is $2(n-1) = 400$ and $n = 201$. Half the uncertainty costs four times the blanks.
2. We take 5 series in a day, 2 blanks for each, and 220 working days: $5 \times 2 \times 220 = 2{,}200$ blanks. With one series in a day it is still 440. Your number may be another one.
3. $1/\sqrt{2 \times 2199} = 0.015$. So the laboratory has its 51 blanks after about a week, and after a year it knows the scatter better than it needs.
4. Because the scatter of one afternoon is not the scatter of the year. The lamp gets old, the acid comes from a new bottle, another person washes the beakers. A sample is measured on *some* day, and the limit has to hold for this day.
5. A new lamp, a new detector, another cleaning, a new room. After such a day the laboratory begins a new list.
:::

::: hint exr:det-traces-found
Which rivers would have given the old report? Would a river with 8 ng/L have given it?
:::

::: answer exr:det-traces-found
2. Nobody can tell. 3. Ten million litres.
:::

::: solution exr:det-traces-found
1. The marks stand at 1, 8 and 100. The region of the old value goes from the left edge of the line up to 100. It has no left end, because on a line with steps of ten there is no zero.
2. The old report fits a river with 8 ng/L, and also one with 80 or with none. So the caffeine may have risen, fallen, or stayed the same. The reports say only that it was less than 100 then and that it is 8 now. What has surely changed is the instrument.
3. 80 mg are 80 million ng, and $80\,000\,000/8 = 10\,000\,000$ litres. This is a pool of 100 by 50 by 2 metres.
4. For example: "Laboratory can now see a cup of coffee in ten million litres. In the river there are 8 ng/L of caffeine; the old instrument could not have seen so little."
5. The mean of 200 readings scatters fourteen times less than one reading. If the raw numbers were kept, with their signs, their mean could show if there was more than 8 ng/L or less at that time. From 200 times "not detected" nobody can find it out. The mean of the old blanks has to be known just as well.
:::

::: hint exr:det-two-laboratories
Read the row with the factors first. Which one belongs to @eq:det-critical-level?
:::

::: answer exr:det-two-laboratories
1. 0.82 and 2.45 µg/L. 2. A gives a line and B a promise. 3. 1.6 and 1.9 µg/L.
:::

::: solution exr:det-two-laboratories
1. A: $1.645 \times 2.0/4.0 = 0.82$ µg/L. B: $2 \times 2.13 \times 2.3/4.0 = 2.45$ µg/L. This is a factor of 3.
2. A compares readings with its number, so it is a line. A sample with 0.8 µg/L is missed there in half of the cases. B gives the amount that is seldom missed, and pays with its factor for having only five blanks.
3. A: $3.29 \times 2.0/4.0 = 1.6$ µg/L. B: $3.29 \times 2.3/4.0 = 1.9$ µg/L. Of the factor of 3 only 1.15 is left, and with five blanks nobody can say if this difference is real.
4. B read its blanks on five days, so what changes from day to day is in its scatter. The second reason is chance. A scatter from five blanks is easily wrong by a third.
5. The factor with its kind (line or promise), the number of the blanks, and how the blanks were made: on which days, and by the whole way or straight into the instrument.
:::
