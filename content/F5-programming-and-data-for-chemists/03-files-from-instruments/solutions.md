---
title: Solutions
---

## Check yourself

::: answer chk:look-first
1. The 49.4 at 3 min stands between 46.0 and 43.9, so two digits changed places, and it was 44.9. The largest value (question 5) or a look at the column finds it. `42,9` is a field that is no number (question 6). The time 7 stands there twice and 8 is missing. The count of the lines (question 1) does not find this, because the number of lines is right. You see it when you look at the lines (question 2 or 3).
2. $600/2 + 1 = 301$ lines.
3. Where the 0 stands. The air has no pressure of 0 hPa. Perhaps the sensor was off, or an empty field was read as zero. The 1021 is an ordinary value.
4. The second one. The first reader leaves the time out or stops, and you notice something. The second one gives you a good-looking number, more than two years, and goes on.
:::

::: answer chk:from-lines-to-columns
1. A: semicolon, decimal comma. B: comma, decimal point. C: tab, decimal point. D: blank, decimal point.
2. In C. Between the two tabs stands an empty field, so the reading of the temperature is missing. In D there are two blanks, and a reader that cuts at blanks sees two fields: 0.5 and 7.3. It cannot know which reading is gone. With a semicolon the row is `0.5;;7.3`.
3. For a column in which 0 is a value that can be, such as a temperature in °C or the reading of a blank. Nobody will ask about it. A mass of 0 g for a dish would be seen.
4. For example: "Your file stops my program in line 3, column 1. There stands `0,0` with a decimal comma, and the comma is also the separator; can you save it again with a semicolon?"
:::

::: answer chk:a-spectrum-in-53-characters
1. `C0`, `J1`, `T`, `k`, `L`, `l`. The readings are 30, 41, 52, 50, 53, 50.
2. The step is $(700 - 400)/300 = 1$. The third reading is at 402, two steps behind the first.
3. The heights are wrong, here a thousand times too large, and with them each amount that you compute from a height. The places of the hills and the heights compared with each other are right.
4. The `%` is a step of 0. If it is lost, no value changes, so the end fits. But one reading is missing, and all behind it stand one place too early. `NPOINTS` finds this. So a good file has both, the last value and the count.
:::

::: answer chk:what-the-file-does-not-say
1. You can read a name for the sample, a name for the instrument, a date and two columns: a wavelength in nm and an absorbance. Missing are who measured, what "blue 3" is and in what it was dissolved, how long the way of the light was, what was taken as the blank, the temperature, the hour, and what others may do with the file.
2. The 4th of May 2026, the 5th of April 2026 or the 26th of May 2004.
3. The word "Sample 1", the wavelength and the name of the instrument. The reading is data. The mean is a result.
4. "Not measured", or "guess: 25 °C, the room". Not 25 °C.
:::

::: answer chk:the-raw-file-stays
1. The third. Two lines are taken out of the raw file by hand. Nobody can see later that they were there, or why they went.
2. From `12.091.667` it makes 12.091667. That is right for a run that long, and the check of the steps would find out if not. `1.091.667.5` has three points, so the rule does not touch it. Then the reader refuses it, and no table is written. That is good, because nobody has thought about such a time.
3. If the number is another one some day, you want to know. One empty line is nothing. Forty lines without a number are a broken file.
4. No. Run the program again. If the friend had deleted the raw files, it would be one, and that is why there should be a second copy of them somewhere else.
:::

## First steps

::: answer exr:fil-find-the-separator
(a) A: semicolon and decimal comma. B: comma and decimal point. C: blank and decimal point. (b) 2, 3 and 2. (c) The comma does two jobs.
:::

::: solution exr:fil-find-the-separator
(a) In A there is one semicolon in each line, and the comma stands inside a number. In B the points stand inside the numbers, so the comma cuts. In C there is no other sign than the blank, and two blanks count as one cut.

(b) A has 2 columns, B has 3, and C has 2.

(c) In D the comma is separator and decimal sign at the same time, as in @ex:fil-comma. If it was meant as time and reading, the lines are `0.5;1.25` and `1.0;1.31`. You need the second line to be fairly sure: the times 0.5 and 1.0 make sense, and so do two readings close to each other. Ask the owner all the same.
:::

::: answer exr:fil-units-from-a-head
(a) 0.25 s. (b) 41.2 mV. (c) By a factor of 10. For example `time_ms` and `amplified_mV`, or better `detector_mV` after the division.
:::

::: solution exr:fil-units-from-a-head
(a) $250/1000 = \qty{0.25}{s}$.

(b) $412/10 = \qty{41.2}{mV}$.

(c) Without the line you would take 412 mV for the voltage of the detector, ten times too much. A name with the unit in it cannot get lost from the column. But "mV" is right for both voltages, so the name must also say *which* voltage it is.
:::

::: answer exr:fil-unpack-a-line
(a) `B5` value, `K4` step +24, `J1` step +11, `%` step 0, `j3` step −13, `T` count 2, `k` step −2, `N` step +5. (b) 25, 49, 60, 60, 47, 34, 32, 37. (c) 12 against 23.
:::

:::: solution exr:fil-unpack-a-line
Go from the left to the right: 25, then $25 + 24 = 49$, $49 + 11 = 60$, $60 + 0 = 60$, $60 - 13 = 47$. The `T` says that the step −13 was made twice in all, so once more: 34. Then $34 - 2 = 32$ and $32 + 5 = 37$. @fig:fil-answer-unpacked shows the way.

The packed line has 12 characters. The plain numbers have $8 \times 2 = 16$ digits and 7 blanks between them, 23 characters.

::: figure fig:fil-answer-unpacked {fig=f5-03-answer-unpacked width=0.9}
For @exr:fil-unpack-a-line. Each arrow is one step, and the piece that made it stands beside it.
:::
::::

::: answer exr:fil-mean-with-a-gap
(a) 12.10 mL. (b) 8.64 mL. (c) It is smaller than the smallest reading.
:::

::: solution exr:fil-mean-with-a-gap
(a) The five readings add up to $12.1 + 11.8 + 12.4 + 11.9 + 12.3 = 60.5$, and $60.5/5 = 12.10$.

(b) $60.5/7 = 8.64$.

(c) A mean lies between the smallest and the largest value. The smallest that anybody saw was 11.8.
:::

## One more idea

::: answer exr:fil-a-day-of-milliseconds
(a) 86.4 million. (b) About 1.4 GB. (c) 20 days. (d) The second and the third.
:::

::: solution exr:fil-a-day-of-milliseconds
(a) A day has $24 \times 3600 = \qty{86400}{s}$, and each second has 1000 lines: $8.64 \times 10^{7}$.

(b) $8.64 \times 10^{7} \times 16 = 1.4 \times 10^{9}$ bytes, 1.4 GB. A program for tables will hardly open it.

(c) $8.64 \times 10^{7}/50 = 1.73 \times 10^{6}$ s, and this is 20 days, day and night.

(d) The first ten lines and the last ten. The separator and the decimal sign (question 4) you see there as well. The count, the smallest and the largest value, and the fields that are no number are work for a program that reads line by line. It never needs to hold the whole file.
:::

::: answer exr:fil-check-value
(a) 181, and it does not notice. (b) See the solution. Only when $y_i = y_j$, and then nothing has changed. (c) For example +2 in row 3 and −3 in row 2. (d) The sum for 7732-18-5 is 105, which ends with 5. For 7723-18-5 it is 104, and 4 is not 5.
:::

::: solution exr:fil-check-value
(a) $25 + 49 + 60 + 47 = 181$. A sum does not ask for the order.

(b) Before, the two rows give $i\,y_i + j\,y_j$. After the exchange they give $i\,y_j + j\,y_i$. The difference is
$$ i\,y_j + j\,y_i - i\,y_i - j\,y_j = (j - i)(y_i - y_j). $$
The rows are different, so $j - i$ is not zero. The product is zero only if the two readings are equal.

(c) A mistake of $e$ in the row $i$ changes $W$ by $i\,e$. Two mistakes cancel if $i\,e_1 + j\,e_2 = 0$, as with $3 \times 2 - 2 \times 3 = 0$. No single number finds everything. It finds what happens most often.

(d) From the right, without the last digit: 8, 1, 2, 3, 7, 7. So $1 \times 8 + 2 \times 1 + 3 \times 2 + 4 \times 3 + 5 \times 7 + 6 \times 7 = 105$. In the second number the 2 and the 3 have changed places, and the sum is $8 + 2 + 9 + 8 + 35 + 42 = 104$. The check says "no", and it was made for this kind of slip.
:::

::: answer exr:fil-mass-spectrum
(a) 138.0662 with 999, then 195.0877 with 443 and 110.0712 with 110. (b) 57.0215. (c) $\ce{C2H3NO}$. (d) 443.7, and the file has 443. It cuts.
:::

::: solution exr:fil-mass-spectrum
(b) $195.0877 - 138.0662 = 57.0215$.

(c) Add the masses. $\ce{C2HO2}$ has $24 + 1.00783 + 31.98982 = 56.9977$. $\ce{CHN2O}$ has $12 + 1.00783 + 28.00614 + 15.99491 = 57.0089$. $\ce{C2H3NO}$ has $24 + 3.02349 + 14.00307 + 15.99491 = 57.0215$. $\ce{C3H5O}$ has $36 + 5.03915 + 15.99491 = 57.0341$. All four weigh about 57. Only the digits behind the point tell them apart, and only the third fits. A file that is rounded to whole numbers has lost the answer.

(d) $570716.5/1284951.9 \times 999 = 443.7$. Rounded, that is 444. The file has 443. So the program cuts the digits off, and nothing in the record says so. For most questions it does not matter. But now you know it from the numbers and not from the head.
:::

::: answer exr:fil-two-time-zones
(a) Hanoi, by 40 minutes. (b) London first, by more than six hours. (c) 8 December 2020, 12 August 2020, 20 December 2008. (d) See the solution.
:::

::: solution exr:fil-two-time-zones
(a) In world time the measurement in Hanoi was at $23{:}30 - 7{:}00 = 16{:}30$, and the one in London at 17:10. Hanoi was 40 minutes earlier.

(b) 17:10 comes before 23:30 on the same day, so London would seem to be first, by 6 h 20 min. The order of two events has turned around.

(c) Day, month, year gives 8 December 2020. Month, day, year gives 12 August 2020. Year, month, day gives 20 December 2008. Nothing in the date itself decides between them.

(d) As words: `03-02-26`, `12-11-25`, `25-01-26`. As days: 12 November 2025, 25 January 2026, 3 February 2026. With the year first they are `2025-11-12`, `2026-01-25`, `2026-02-03`, and now the order of the words is the order of the days. This is the best reason for this form.
:::

::: answer exr:fil-your-own-card
Many answers are right. Yours is good if somebody who was not there can say what was measured, with which tool and in which unit, and if each field that you do not know is marked as unknown.
:::

::: solution exr:fil-your-own-card
An example. (a) A fridge with an open door and a thermometer with a dial on the middle shelf, leaning against a jar. (b) The tool feels the jar and the air around it, and the jar is slower than the air. So the drawing has two arrows, one from the jar and one from the air. (c) In the file: `6.5`. On the card: temperature in °C; fridge in the kitchen, middle shelf, against a glass jar; thermometer with a dial, marks each 1 °C; 2026-03-14, 18:20; measured by M.; read to half a mark. (d) Most people no longer know the time, and whether the door had been open a moment before.
:::

::: answer exr:fil-read-a-loop
(a) 0, 0 and 0. (b) It prints 0 and should print −17.9. (c) Take the first number as the start. (d) It leaves the line out in silence.
:::

::: solution exr:fil-read-a-loop
(a) The name `largest` begins with 0. No temperature here is larger than 0, so the condition is false three times, and `largest` stays 0.

(b) It prints `0`, a temperature that nobody measured, and it looks possible for a freezer that is off.

(c) One line is enough: `largest := math.Inf(-1)`. This is a number that lies below every other one, so the first reading is already larger. Another way is to take the first line as the start and to compare from the second on.

(d) If `err` is not `nil`, nothing happens at all. The rule is to stop and to say which line it was. At the least the program should count such lines, as `03-look` does.
:::

::: answer exr:fil-slipped-column
(a) No. (b) After 4 min, one minute too late. (c) The temperatures, down by one line. (d) The mended one.
:::

:::: solution exr:fil-slipped-column
(a) Each line has two fields, and a gap is allowed. The reader takes the file and counts one gap in each column. Two gaps at opposite ends of two columns are a sign that something has slipped, but only a person sees it.

(b) As it stands, the water has 21.0 °C at 4 min and 25.1 °C at 5 min. So it begins to get warm at 4 min. The heater went on at 3 min. A pan is slow, but this start is sharp and exactly one minute late.

(c) The column of the temperatures moved down by one line. The mended table is

| Time, min | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| Temperature, °C | 21.0 | 21.0 | 21.1 | 21.0 | 25.1 | 29.0 | 33.1 | 37.0 | 41.1 |

(d) At 3.0 min the heater is cold, and the water is as warm as the room. At 5.0 min energy goes from the heater into the pan and from there into the water, and it has done so for two minutes. With about 4 °C for each minute the water should have 29 °C. This fits the mended table and not the other one, which has 25.1 °C.
::::

## One step further

::: hint exr:fil-when-does-packing-lose
For one reading: how many digits, and is there a blank? In (c), let the readings change their sign.
:::

::: answer exr:fil-when-does-packing-lose
(a) $N(d + 1)$, $N d$ and $N s$. (b) 20,000, 16,000 and 8,000. (c) For example 5, −5, 5. (d) One character in four against the squeezed form. Rounding first saves much more, see the solution.
:::

::: solution exr:fil-when-does-packing-lose
(a) A plain number needs its $d$ digits and a blank. In the squeezed form the letter is the first digit, so $d$ characters are enough. A step needs $s$ characters in the same way. So steps win against the squeezed values when $s < d$.

(b) $4000 \times 5$, $4000 \times 4$ and $4000 \times 2$.

(c) The values 5, −5, 5 are `EeE` with three characters. The steps are −10 and +10, so the line is `Ej0J0`, with five. When readings jump over zero, a step can be twice as large as any of them.

(d) The readings have four digits and the steps three, so the steps save one character in four. The noise costs the room, and not the spectrum. You could divide all readings by 100 and round them, and put the factor 100 into the head. Then the readings are near 50 and the steps near 3. What you lose are digits that the noise had already made worthless. With a noise of about 300, a step of 100 is still smaller. Only somebody who takes the mean of many such files will miss them.
:::

::: hint exr:fil-three-kinds
Go from the left and ask for each character: is it a digit, a blank, a sign or a letter? What do you do with the number that you have been reading?
:::

::: answer exr:fil-three-kinds
(a) All give 12, 15, −3. (b) See the solution. (c) The x is 4000, and the reading is 52. (d) A letter that is a packed digit is never followed by a sign.
:::

::: solution exr:fil-three-kinds
(a) In the first line blanks part the numbers. In the second the signs do. In the third `A2` is 12, `A5` is 15, and `c` is −3.

(b) 1. Read digits and points until another character comes. This is x. 2. A blank ends the number before it. 3. A plus or a minus begins a number and gives it its sign. A blank in front of it changes nothing. 4. One of the signs `@`, `A` to `I` and `a` to `i` begins a number, gives it its sign and is its first digit. 5. A digit goes on with the number that has begun.

(c) By rule 4 the `E` is a 5, and a 2 follows: 52. A reader that hands the whole piece to a ready function for numbers gets 400,000 without any warning. This is why the packed line must be cut first.

(d) In `4.0E+02` a plus stands behind the letter. In a packed line `E+` would be the reading 5 and then a new number with a sign. Inside one line nobody mixes the packed letters with plain signs, so the reader can tell the two apart by looking at one character more. It is the same look ahead as in @sec:hlo-one-or-two.
:::

::: hint exr:fil-two-files
Take two points far from each other for the slope, and check the line with the three others.
:::

::: answer exr:fil-two-files
(a) No, and no. (b) The slope is 0.5, and the line meets the axis at 0.020. (c) Half the way through the solution, and a blank that was not taken off. (d) The length of the way and the blank. Neither of them is wrong by its numbers.
:::

::: solution exr:fil-two-files
(a) At 500 nm B is two thirds of A, and at 540 nm 54 percent. The differences are 0.040, 0.135, 0.210, 0.170 and 0.055.

(b) From 500 and 540 nm: $(0.250 - 0.080)/(0.460 - 0.120) = 0.170/0.340 = 0.50$. The constant is $0.080 - 0.50 \times 0.120 = 0.020$. Check at 580 nm: $0.50 \times 0.150 + 0.020 = 0.095$. It fits, and so do the two others.

(c) A slope of a half is what a cell of half the length does, for example 5 mm in place of 10 mm. A solution with half the concentration would do the same, but the problem says that it was the same solution. The constant 0.020 is there at every wavelength. The empty cell or the solvent takes away a little light, and B did not take it off as a blank.

(d) `path_mm` and `blank`. With these two lines each file can be turned into the other. Without them the two people can quarrel for a week.
:::

::: hint exr:fil-sixteen-to-eight
How many steps lie between two neighbours of the grid of heights, and where between them does the worst reading lie?
:::

::: answer exr:fil-sixteen-to-eight
(a) 0.0000305 and 0.0078. (b) 0.000015 and 0.0039. (c) 14. (d) The lowest height and the size of a step. The reading of 0.217 cannot be written.
:::

::: solution exr:fil-sixteen-to-eight
(a) $2/65536 = 3.05 \times 10^{-5}$ and $2/256 = 0.0078$.

(b) Let the step be $h$. Each reading lies between two heights that are $h$ apart. If it is further than $h/2$ from the one, it is nearer than $h/2$ to the other. So the nearest is never further away than $h/2$. This gives 0.000015 and 0.0039.

(c) Divide the ends by 0.0078: $0.0534/0.0078125 = 6.8$ and $0.1598/0.0078125 = 20.5$. After the rounding the values go from the 7th to the 20th height, 14 different ones for 133 readings. The curve becomes a stair with about ten readings on each step. A slope between two neighbours is then 0 or far too large.

(d) The head needs the lowest height, 0.05, and the step, $0.12/256 = 0.00047$. This is a `YFACTOR` with a shift. The resolution is 17 times better. But a reading above 0.17 has no height any more. A bad program writes 0.17 for it, and the curve gets a flat roof, which looks like chemistry.
:::

::: hint exr:fil-missing-unit
Compute the time for a half three times and put it into minutes.
:::

::: answer exr:fil-missing-unit
(a) 1/h. (b) 0.0042 1/s, and 165 s. (c) `1/h`, with "our reading, from the text". (d) See the solution.
:::

::: solution exr:fil-missing-unit
(a) $0.693/4.2 = 0.165$. In the three units this is 0.165 s, 0.165 min = 9.9 s, and 0.165 h = 9.9 min. Only 1/h fits "about ten minutes".

(b) The head says that $10^3 k = 4.2$, so $k = \qty{4.2e-3}{}\,\mathrm{s^{-1}}$. The time for a half is $0.693/0.0042 = \qty{165}{s}$, a little less than three minutes. Some people read such a head the other way round and make 4200 of it. A head like $k / (10^{-3}\,\mathrm{s^{-1}})$ is safer.

(c) Into the field `1/h`. Onto the card: "The paper gives no unit. We took 1/h, because the text says that half was gone after about ten minutes." So everybody can see that it is a conclusion and what it rests on.

(d) Look for another number in the paper that depends on it: a curve with a time axis, a time after which a sample was taken, a second constant at another temperature with its unit. If there is nothing, the field stays open.
:::
