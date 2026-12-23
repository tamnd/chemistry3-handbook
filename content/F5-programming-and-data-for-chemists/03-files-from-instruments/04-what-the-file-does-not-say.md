---
title: What the file does not say
---

You can read the file now. Each number stands in its column, and none is lost. Here is one of them: 0.412. What is it?

## A number without a name {#sec:fil-number-alone}

It could be an absorbance. It could be a mass in grams, a pressure in bar, or the price of something. Without words it is a number and no result.

::: figure fig:fil-number-without-a-name {fig=f5-03-number-without-a-name width=1}
One number, and the seven words that it needs before a stranger can use it.
:::

Now ask the same of our real file. It has a title, `pvo201`, which means something to the person who gave it. It says when, with a date that can be read in more than one way. It has the word "Start" for the sample. And then:

- Which enzyme was in the cell, and how much of it?
- At which colour of light did the instrument measure?
- How warm was the cell?
- Who stood beside it?

Four questions, and the file answers none. This is no reproach. The people who did the experiment knew all of this, and the answers are in their paper and in the words beside the data. But they are not *in the file*. Copy the file to a stick, send it to a friend, find it again in ten years, and what you have is 133 numbers.

::: definition def:fil-metadata (Metadata) {lean="none: a definition, with nothing to prove"}
**Metadata** are the words that belong to a set of data: what was measured, on which sample, with which instrument and setting, in which unit, when, by whom, and what others may do with it. They are data about data.
:::

You know this list. It is the page of the notebook with its eight fields (@sec:nbk-eight-fields), and the test is the same as well: can a stranger use it without a question (@law:nbk-stranger)? New is only that a file travels, and the notebook stays at home.

## Three files, one substance {#sec:fil-three-settings}

Is a setting worth a line in the file? Look at three records from MassBank, an open collection of spectra from instruments that weigh molecules [@horai2010]. All three come from one laboratory and one instrument, and the substance is caffeine each time. Such an instrument gives molecules a charge, lets them hit a gas so that some of them break, and weighs the pieces. Each piece is a line, and the place of the line says how heavy it is.

::: figure fig:fil-three-settings {fig=f5-03-three-settings width=1}
Three spectra of caffeine from one instrument. The largest line of each is set to 999. Only one setting was changed, the energy of the collision. Data: Eawag, in MassBank [@eawagcaffeine].
:::

::: example ex:fil-three-settings (Which line is the largest?)
The three records differ in one line of the head, `COLLISION_ENERGY`. It is 30, 60 or 90 percent of a scale of the maker.

| Setting | Number of lines | The largest line | Height of the whole molecule |
| ---- | ---- | ---- | ---- |
| 30 % | 2 | 195.088 | 999 |
| 60 % | 10 | 138.066 | 443 |
| 90 % | 13 | 138.066 | no line in the record |

At the gentle setting nearly all molecules stay whole, and the largest line belongs to the whole molecule with one more proton. At the hard one it has gone, and only pieces are left. If the setting were not in the head, three honest people would give three answers to the question what caffeine looks like in this instrument.
:::

Did you notice how these records differ from the enzyme file? They are also plain text. But the head has more lines than the data. It names the instrument, the column, the solvents, the flow, the people, the year and the licence. Nearly all of it can be written by a program, because the instrument knows its own settings. That is the best kind of metadata: written at the moment of the measurement, when everybody still knows, and by a machine that does not get bored.

## The card beside the data {#sec:fil-card}

Your own files will rarely have such a head. So give them a card. It is a small text file with the same name as the data, and it lies in the same folder.

::: figure fig:fil-card {fig=f5-03-card-beside-the-data width=1}
A card for the run from the front page. What we found in the file is in black, what we found in the words beside the files is in blue, and what we did not find is left open and marked.
:::

Go through the card in the figure and look at the fields with a question mark. It is tempting to fill them with what "must have been". Do not. An open field asks, and a guessed one answers wrongly and looks exactly like the truth. If you do guess, write "guess" in front of it.

Three fields get forgotten most often.

1. **The unit.** `time` is no name for a column. `time_s` or `time_min` is. The head of our enzyme file says `min` for the time. For the absorbance it has only the letter `A`, and that one you must know.
2. **The date with its order.** Write 2020-12-08, with the year first. This is an international standard, and nobody can turn it around. If the hour matters, say of which place on the Earth.
3. **The licence.** It says what others may do with the data. Without it a careful person has to ask you, and in ten years perhaps nobody can.

## Your phone writes metadata all day {#sec:fil-photo}

You own a machine that does this without a word. Each photograph has a head in its file, a small list that you do not see in the picture.

::: figure fig:fil-photo-knows {fig=f5-03-photo-knows width=1}
What the file of a photograph can tell besides the picture. The values are invented.
:::

For a measurement this is a gift. The head says how long the camera let the light in and how strongly it made the signal larger. In the lab of this chapter you will need both. But the same head can also say *where* the picture was taken, to a few metres. If you put a picture of your kitchen table on the internet, you may give away where your kitchen is. So look at the head before you share a file, and take the place out. Many programs do it if you ask them, and many websites do it without being asked. Do not count on that.

::: misconception mis:fil-file-is-the-data (The file is the data, and it speaks for itself)
*The idea:* everything I measured is in the file. If somebody needs it, they have all the numbers.

*What is true:* they have the numbers and nothing to hang them on. You read your own file and see 0.412, and your memory adds "blue solution, second glass, 630 nm, Tuesday". The memory is not in the file. In a year it is not in your head either. We know of no study that has counted how often this happens. But try it with a file of your own that is two years old. The card of @sec:fil-card is the way out.
:::

::: figure fig:fil-error-file {fig=f5-03-error-file-is-data width=1}
The wrong idea and what is true. On the left is what the owner of the file sees, on the right what the stranger sees.
:::

::: figure fig:fil-check-missing {fig=f5-03-check-missing width=0.8}
For the check: the head of an invented file and its first rows.
:::

::: check chk:what-the-file-does-not-say
1. What can you read from the head in @fig:fil-check-missing, and what is missing? Name at least four things.
2. The date in it is `04-05-26`. Which days can that be?
3. Which of these is metadata: the reading 0.0534, the word "Sample 1", the wavelength, the mean of all readings, the name of the instrument?
4. You find a field that you cannot fill. A friend says: "Write 25 °C, it is always 25 °C." What do you write?
:::
