---
title: Exercises
---

A pencil is enough for every problem, and no problem needs a computer. For @exr:fil-slipped-column and @exr:fil-two-files squared paper is a help. All files here are invented, except where the problem names its source.

## First steps

::: exercise exr:fil-find-the-separator {level=1 kind=context}
Here are the last two lines of four files.

```text
A   12;3,41          B   12,3.41,0.2      C   12  3.41        D   0,5,1,25
    14;3,58              14,3.58,0.2          14  3.58            1,0,1,31
```

(a) For A, B and C say which sign stands between the fields and which one is the decimal sign.

(b) How many columns has each of the three?

(c) What is wrong with D? Write its two lines in a form that everybody can read.
:::

::: exercise exr:fil-units-from-a-head {level=1 kind=computation}
The head of a file from a detector says this, and the first row of numbers is `250;412`.

```text
# time: ms
# signal: mV, behind an amplifier
# gain: 10
time;signal
```

(a) What is the time in seconds?

(b) The amplifier makes the voltage ten times as large. Which voltage did the detector itself give?

(c) The line with the gain is missing in another file of the same person. By which factor could you be wrong? Which names would you give the two columns, so that this cannot happen?
:::

::: exercise exr:fil-unpack-a-line {level=1 kind=computation}
Here is a packed line, without its x: `B5K4J1%j3TkN`.

(a) Cut it into pieces, and say for each piece if it is a value, a step or a count.

(b) Write down all readings.

(c) How many characters has the packed line, and how many have the plain numbers with a blank between them?
:::

::: exercise exr:fil-mean-with-a-gap {level=1 kind=computation}
Seven titrations were planned, and two glasses fell. The column has these fields, in mL: 12.1, 11.8, empty, 12.4, 11.9, empty, 12.3.

(a) Compute the mean of what was measured.

(b) A program reads an empty field as zero. Which mean does it give?

(c) How do you see at once that the second mean is impossible, without knowing about the gaps?
:::

## One more idea

::: exercise exr:fil-a-day-of-milliseconds {level=2 kind=estimation}
A sensor writes one line each millisecond, for a whole day. A line such as `43200000;0.4127` has about 16 characters, with the sign for the new line.

(a) How many lines are that?

(b) How large is the file, if a character needs one byte?

(c) You let the lines run over the screen, 50 in each second. How long do you look?

(d) So for this file the first question of @alg:fil-look-first is not a job for your eyes. Which two of the six questions can your eyes still answer?
:::

::: exercise exr:fil-check-value {level=2 kind=derivation}
You want to protect a column of whole numbers with one more number at its end.

(a) Take the sum of all readings, $S = \sum_i y_i$. The column is 25, 49, 60, 47. What is $S$? Now somebody exchanges the 49 and the 60 by mistake. Does $S$ notice?

(b) Take $W = \sum_i i\,y_i$ in its place, where $i$ is the number of the row. Show that $W$ changes by $(j - i)(y_i - y_j)$ if the readings in the rows $i$ and $j$ are exchanged. When is this zero?

(c) Find two mistakes at the same time that $W$ does not notice.

(d) The number of a substance in the register of the CAS has such a check. Count the digits from the right, without the last one, multiply each by its place 1, 2, 3 and so on, and add. The last digit of the sum is the last digit of the number. Test it with water, 7732-18-5, and with 7723-18-5.
:::

::: exercise exr:fil-mass-spectrum {level=2 kind=data}
@fig:fil-problem-mass-spectrum has the end of the record of caffeine at the middle setting [@eawagcaffeine]. Each line has the place, the signal and the signal relative to the largest one.

(a) Which line is the largest, and how large are the others against it? Name the three largest.

(b) The line at 195.0877 is the whole molecule with one more proton. How much lighter is the piece at 138.0662?

(c) Which of these groups has left: $\ce{C2HO2}$, $\ce{CHN2O}$, $\ce{C2H3NO}$ or $\ce{C3H5O}$? Take the masses C 12, H 1.00783, N 14.00307 and O 15.99491.

(d) Compute the third column of the line 195.0877 from the second. Did the program that wrote this file round the numbers, or did it cut them off?
:::

::: figure fig:fil-problem-mass-spectrum {fig=f5-03-problem-mass-spectrum width=0.85}
For @exr:fil-mass-spectrum. The end of a record, as it stands in the file.
:::

::: exercise exr:fil-two-time-zones {level=2 kind=context}
Two laboratories work on one sample. The file from Hanoi has the time `2026-03-28T23:30+07:00`, and the one from London `2026-03-28T17:10+00:00`. The last part says how far the clock of the place is ahead of the common world time.

(a) Which measurement was first, and by how much?

(b) What would you have thought if the last part were missing?

(c) A third file has the date `08-12-20`. Write down three days that it can mean.

(d) A program sorts file names like words, from the left to the right. Sort the names `03-02-26`, `12-11-25`, `25-01-26` (day, month, year) in this way. Then write the same days with the year first, and sort again. What do you notice?
:::

::: exercise exr:fil-your-own-card {level=2 kind=context views=true}
Take the last thing that you measured yourself: the time to school, the height of a plant, the temperature in the fridge.

(a) Draw the thing as you saw it, with the tool in your hand. Mark what the tool touched.

(b) Below it draw what the tool itself feels or counts. A thermometer, for example, takes the warmth of what lies against it.

(c) Write the number as it would stand in a file, and beside it the card: what, which sample, tool, unit, when, who, how sure.

(d) Which field of the card can you no longer fill today?
:::

::: exercise exr:fil-read-a-loop {level=2 kind=computation}
This piece of a program should print the largest of three temperatures of a freezer. The text has the lines `-18.2`, `-17.9` and `-19.4`.

```go file=examples/F5/cmd/03-check/main.go region=largest
    lines := bufio.NewScanner(strings.NewReader(text))
    largest := 0.0
    for lines.Scan() {
        x, err := strconv.ParseFloat(lines.Text(), 64)
        if err == nil && x > largest {
            largest = x
        }
    }
    fmt.Println(largest)
```

(a) Go through the round three times. What does `largest` hold after each?

(b) What does the program print, and what should it print?

(c) Change one line, so that it works for all numbers.

(d) What does the program do with a line that is no number? Which rule of @sec:fil-stop does it break?
:::

::: exercise exr:fil-slipped-column {level=2 kind=data views=true}
Somebody heated a pan of water and read a thermometer each minute. The heater went on at 3.0 min. One field was deleted in the table, and the column below it moved. The numbers are invented.

```text
time_min;temp_C
0;
1;21.0
2;21.0
3;21.1
4;21.0
5;25.1
6;29.0
7;33.1
8;37.0
;41.1
```

(a) Does a strict reader refuse this file?

(b) Plot the points as they stand. When does the water begin to get warm? Compare this with the heater.

(c) Which column moved, and by how many lines? Write the mended table.

(d) Draw the pan twice: at 3.0 min, and at 5.0 min with arrows for the energy that goes in. Which of the two tables fits your drawing?
:::

## One step further

::: exercise exr:fil-when-does-packing-lose {level=3 kind=derivation}
A column has $N$ whole numbers with $d$ digits each. The steps between them have $s$ digits.

(a) How many characters are needed for the plain numbers with a blank before each, for the squeezed form without blanks, and for the steps? The first value and the signs `S` to `s` may be left out of the count.

(b) A spectrum has 4000 readings with four digits, and most steps have two. How many characters does each form need?

(c) Find three readings for which the steps need more characters than the squeezed values.

(d) A sensor has noise. Two neighbours differ by about 300, though nothing changes in the sample, and all readings lie near 5000. What does the packing by steps save now? What would you do before you save the file, and what do you lose by it?
:::

::: exercise exr:fil-three-kinds {level=3 kind=computation}
The standard allows several ways to write the same readings behind the x. Here are three lines with x = 4000.

```text
4000 12 15 -3
4000+12+15-3
4000A2A5c
```

(a) Show that all three mean the same readings.

(b) Write the rules, not more than five, with which a reader finds out where a number begins. The x is written plainly in all three.

(c) In a fourth file stands `4000E2`. Many programs read this as a power of ten, 4000 times 100. What is it here?

(d) Somewhere else the standard does allow a power of ten, and writes it with a sign and two digits, as in `4.0E+02`. Why does this sign help the reader?
:::

::: exercise exr:fil-two-files {level=3 kind=data}
Two people measured the absorbance of the *same* solution. Their files are in @fig:fil-problem-two-files, and the numbers are invented.

| Wavelength, nm | 500 | 520 | 540 | 560 | 580 |
| --- | --: | --: | --: | --: | --: |
| File A | 0.120 | 0.310 | 0.460 | 0.380 | 0.150 |
| File B | 0.080 | 0.175 | 0.250 | 0.210 | 0.095 |

(a) Is B half of A? Is B always lower than A by the same amount?

(b) Plot B against A. Find the slope and the place where the line meets the axis.

(c) An absorbance is proportional to the length of the way through the solution (@eq:sol-beer-lambert). What could have made the slope, and what the constant part?

(d) Which two lines are missing in the heads of the files? Which file is wrong?
:::

::: figure fig:fil-problem-two-files {fig=f5-03-problem-two-files width=0.9}
For @exr:fil-two-files. One solution, two files. The numbers are invented.
:::

::: exercise exr:fil-sixteen-to-eight {level=3 kind=derivation}
An instrument can tell $2^{16}$ heights apart between the absorbances 0 and 2. To save room, somebody saves only 8 of the 16 bits, so that $2^{8}$ heights are left.

(a) How large is one step in each case?

(b) A reading is set to the nearest step. Show that it is wrong by at most half a step, and compute this for both.

(c) The run `vo201` goes from 0.0534 to 0.1598 in 133 readings. How many different values are left with 8 bits? Sketch how the curve looks.

(d) You could also spread the 256 heights between 0.05 and 0.17 only. What must then stand in the head? What happens to a reading of 0.217?
:::

::: exercise exr:fil-missing-unit {level=3 kind=context}
In a table of an older paper stands a column with the head $k$, and in it the value 4.2. No unit is given. The text says that the reaction is of first order and that "half of it was gone after about ten minutes". The numbers are invented.

(a) For a reaction of first order the time for a half is $0.693/k$. Try the units 1/s, 1/min and 1/h. Which one fits?

(b) Another paper writes the head as $10^3 k$, in 1/s, and also has 4.2. What is $k$, and what is the time for a half?

(c) You put the first value into your own table. What do you write into the field for the unit, and what onto the card?

(d) How could you test your answer, if the sentence about the ten minutes were missing?
:::
