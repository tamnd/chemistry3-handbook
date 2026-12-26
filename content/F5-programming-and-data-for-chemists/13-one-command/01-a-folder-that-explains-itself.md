---
title: A folder that explains itself
---

"Can you send me the numbers of Figure 3?" A friendly question, in a friendly mail, two years after the figure was made. You open the old folder. There is `final`, and there is `final2`. There is `final_new_really`. There is `plot (copy)`, and a table that has no name at all, only a date. You remember that one of them was wrong. You do not remember which.

## The drawer {#sec:onc-drawer}

Nobody makes such a folder on purpose. It grows. On Monday the figure is ready, on Tuesday somebody finds a mistake, and on Wednesday it is late. Each name was clear on the day when it was given. "New" is a good word for exactly one evening.

::: figure fig:onc-drawer {fig=f5-13-folder-from-the-drawer width=1}
The same work twice. On the left the names tell when somebody was tired. On the right each name tells what is in it. The folder is invented.
:::

Look at the right side of @fig:onc-drawer. Nothing in it is clever. There are three places and one page. Everything that a person measured lies in one place. The programs lie in the second place. What the programs made lies in the third. The page at the top says what is what. A group of people who teach computing to scientists went through many projects and came to nearly the same shape. They ask for a folder for raw data, one for results, one for programs, and a file with the name README, because people do read it [@wilson2017].

Here is the real folder of this chapter.

::: figure fig:onc-tree {fig=f5-13-folder-tree width=1}
The project of this chapter as a tree. The readings are grey, the programs blue, and the files with a broken frame are made by a program.
:::

The readings of @fig:onc-tree are the 18 runs of the enzyme that you know from @sec:cur-eighteen-runs. They stand under `data`, and nothing else in the whole book may write there. The programs stand under `examples/F5`. The folder `made` is not in the repository of this book at all. It appears on your disk when you give the command, and you can throw it away each evening.

## The way of one number {#sec:onc-way}

Take one number of the paper, for example $K_\mathrm{M} = 31$ µmol/L. Where does it come from? Walk backwards. A person typed it into a table. Before that a fit printed it. The fit had 18 runs and a start. The runs were readings of an absorbance, turned into micromoles with a constant from somewhere. The absorbance was light on a detector, and in front of the detector stood a cell, with a solution that somebody had mixed on a morning.

::: figure fig:onc-way {fig=f5-13-map-of-one-number width=1}
The way of one number from the cell to the page, and five places where it can get lost.
:::

At each of the five places in @fig:onc-way a small thing is forgotten: which cell it was, that the first reading was left out, which constant was used, where the fit began, that somebody rounded. None of it is a mistake. It is only not written down. And then a second person finds another number and cannot find out why.

::: definition def:onc-provenance (Provenance) {lean="none: a definition, with nothing to prove"}
The **provenance** of a number is its way: which readings it comes from, which programs with which settings worked on them, in which order, and who did it when.
:::

The word comes from people who trade with old pictures. A picture is worth more when you know in whose house it hung each year since it was painted. Is there a gap of forty years? Then someone will ask what happened in it. With numbers it is the same, only that nobody pays for them.

Do you know this already? In F1 you wrote it by hand, in the notebook with its numbered pages (@def:nbk-laboratory-notebook). In Chapter 3 it was the card that travels with a file (@def:fil-metadata). The metadata tell about the readings. The provenance also tells about everything that happened to them afterwards.

## Made or measured? {#sec:onc-made}

A disk is full. Which files may you delete? People look at the size, or at the date, or at the name. There is a better question, and it has only two answers. *Did a person measure this, or did a program make it?*

::: figure fig:onc-made {fig=f5-13-made-or-measured width=1}
Two boxes. What is in the left one happened once. What is in the right one happens again when you give the command.
:::

The enzyme in run 403 was mixed on one day in Liège, and that minute is over. If the readings are gone, no program will bring them back. The plot of run 403 is another matter: one command, and it is there again. So the two boxes of @fig:onc-made need two kinds of care. Lock the first one. Empty the second one often, because then you notice early if you cannot fill it again.

::: law law:onc-made-files (What a program made may go) {lean="none: a rule for good work, not a mathematical statement"}
A file that a program made can be deleted, if the program and all that it reads are kept. A file that a person measured or wrote cannot.
:::

The rule has a small word in it, *if*. Suppose you moved one label in the finished plot with the mouse, because it lay on a point. It took ten seconds. Now the plot is no longer made by the program. It is half made and half written, and the ten seconds belong to nobody's list. If you delete it, the label is gone. If you keep it, no program knows about it, and the next version has the label on the point again. What do you do? Put the label into the program. It takes ten minutes, once.

Is a program itself made or measured? A person wrote it, so it belongs to the left box, together with the notebook, the card and the text of the report. Only the third folder is free.

## The first page {#sec:onc-first-page}

A stranger opens your folder. She has never seen you, and you are asleep on the other side of the earth. What does she read first? The page at the top. It should fit on one screen and answer five questions.

::: figure fig:onc-first-page {fig=f5-13-first-page-of-a-folder width=1}
The first page of the project, with the five questions that it answers. It is a plain text file.
:::

1. *What is this?* One sentence, with the substance and the quantity.
2. *Where is what?* One line for each folder.
3. *How do I make the results?* The command, exactly as it is typed.
4. *What should come out?* One number that she can compare.
5. *What may I do with it, and whom do I name?* The licence, and the source. This is the business of @sec:onc-licence.

Question 4 is missing on most first pages, and a stranger needs it more than all the rest. If the program prints $K_\mathrm{M} = 24.9$ on her screen, is this right? She cannot know, unless you told her that it was 30.2 on yours.

How long should the page be? As long as it is read. The page in @fig:onc-first-page has fifteen lines, and it took longer to write than some of the programs. If you feel that you must explain a file for half a page, then perhaps the file has the wrong name.

::: figure fig:onc-check-folder {fig=f5-13-check-folder width=1}
For the check: an invented folder of somebody who measured the melting points of five acids.
:::

::: check chk:a-folder-that-explains-itself
1. Which files of @fig:onc-check-folder may be deleted, and which not? One of them is a hard case. Say what you would ask.
2. A friend keeps only the plot of a run, because "all the points are in it". What is lost?
3. The first page says: "Run the program in the folder." Which two of the five questions are still open?
4. A table was made by a program, and then a person corrected a typing mistake in it. In which box does it belong now, and how do you repair this?
:::

So the folder has a shape. But a shape is a photograph: it shows how things are today. The work goes on, and tomorrow the number is another one. When did it change?
