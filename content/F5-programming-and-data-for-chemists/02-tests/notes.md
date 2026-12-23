---
title: Notes
---

## History

::: note {for=history}
The two stories of @sec:tst-files and @sec:tst-sign are told after the words of the people who found the faults. For the first one we read the paper of 2019 in an open copy [@bhandari2019]. The new programs that came with it lie in a second file, which we did not open. For the second one we read the notice with which the authors withdrew one of their papers [@machang2007]. We do not name them in the text. They did what one should do, and their names are in the notice.

The idea to compare two answers of a program with each other, when no right answer is known, has a name among people who test software: *metamorphic testing*. A paper of 2009 took it to programs for biology [@chen2009]. We read only its abstract. We do not tell who was the first to plant mistakes on purpose, since we did not look for the first papers.
:::

## For teachers

::: note {for=teachers}
Begin with the lamps. Let the class vote how many of the eight copies pass with water, and write the votes on the board. Then give each pair one formula from @fig:tst-against and the list of mistakes. After ten minutes the class has the whole table, and nobody needed a computer.

@lab:tst-hunt-eight-bugs on paper takes about as long as a game of cards. The friend who plays the wrong copy learns more than the one who asks, because he or she must follow a wrong rule without mending it. The lab is not yet tested by a person.

The first idea to look for is "it works with my example, so it works". Do not argue with it. Ask: "Which mistake would your example show?" The second one is the tolerance that grows until the lamp is green (@pit:tst-widen).

For a short lesson take @sec:tst-table and @sec:tst-plant. A class without programming can leave out all listings. @sec:tst-gaps and @sec:tst-too-large are for those who will write programs themselves.
:::

## Where the numbers come from

- *Outputs.* All outputs of programs come from runs of the files in `examples/F5`, with Go 1.26.5 on Linux. This holds for the crosses in @fig:tst-against, for the 24 planted mistakes, for the red lamps and for the table in @exr:tst-above-twenty.
- *A second time.* The table of the nine tests was made once more by a second parser, written in another way and in another language. It has the same eight mistakes, and it gives the same crosses. The other numbers of the sections and of the solutions were computed again in that language, too.
- *Masses.* The short values of the standard atomic weights, as in Chapter 1.
- *What Go promises.* That constants are exact, and that a whole number turns over without an error, stands in the specification of the language [@gospec2026].
- *Spreadsheets.* The numbers in @mis:tst-i-looked are from a paper in which Raymond Panko put many studies together, his own and those of others [@panko2016]. The studies are not all of one kind, and in some of them fewer cells were wrong.
- *Invented.* The eight copies and their mistakes, the six shapes in @fig:tst-files, the medicine, the brass on the balance, all friends and colleagues, and the student who swaps two digits.

## Where it goes

Every program of this volume comes with tests from now on, and you can judge them. In Chapter 3 a file from an instrument is the bad input. In Chapter 5 a computed curve is compared with measured points, and near means something else there. In Chapter 8 a program follows a reaction, and the sum of the amounts must stay. Chapter 13 repeats the work of others, and there the two stories of this chapter come back.

## Talk about it

1. A program has never had a red lamp. Does this make you trust it more or less?
2. The two groups told everybody about a fault in their own work. What did it cost them? What would it have cost the others, if they had said nothing?
3. How would you test a cookbook? What is its water, and what is its bracket?
