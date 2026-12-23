---
title: A stranger types it
---

Minh has a new computer. You give him the folder on a stick, you say "it is easy", and you go for a cup of tea. When you come back, he has written one line on a piece of paper: *What is Go?*

You had forgotten that. Your own computer has had it for so long that it feels like a part of the table.

## The stranger at the door {#sec:onc-stranger}

Everything that you do each day turns invisible. You know in which folder you must stand when you type. You know that the first start takes a while. You know that one file must be opened by hand. None of this is in the folder, and you cannot find it by thinking, because you do not know that you know it. There is only one way: watch somebody who does not.

::: figure fig:onc-stranger {fig=f5-13-stranger-at-the-door width=1}
A friend, a new computer, and the list of what went wrong in the first quarter of an hour. Each line of the list is a missing line in the first page. The list is invented.
:::

What goes wrong most often? The group that ran the 9000 programs looked at the errors. A program that came from other people was missing, or was there in another version. A folder had another name or stood at another place. A result could not be written. The program asked for something that only existed in the memory of the first computer [@trisovic2022]. You could have guessed each of them, and still three programs of four stopped.

::: misconception mis:onc-runs-on-mine (It runs on my computer, so it runs)
*The idea:* I tested it this morning. It ran without an error. So everybody can use it.

*What is true:* You tested the program *and* your computer. Of the programs in the public archive about 25 in a hundred ran as they were, and 40 after a small cleaning, and each of them had an author for whom it worked [@trisovic2022]. To test the program without your computer, take another one. If you have none, make a new folder, put in only what you want to give away, and start from there. This finds already half of the trouble of @sec:onc-stranger.
:::

::: figure fig:onc-error-same-computer {fig=f5-13-error-same-computer width=1}
The wrong idea and the better one. On the left the program leans on things that stand outside the folder. On the right all of them are inside, or are named on the first page.
:::

Some of the troubles have a cure that takes a minute. Write paths that begin at the folder of the project, such as `../data/P4/frere-enzyme`, and never one that begins with the name of your disk. Put the versions into a file. Read each input from a file, and nothing from your memory. The people of @fig:onc-stranger would then have had a shorter list.

## Another machine, letter by letter {#sec:onc-other-machine}

We have promised a test in @sec:onc-fixed. A processor may multiply and add in one step, or in two, and the last digit can depend on it. Do our five files stay the same?

We looked in two ways. First we told Go to make the program for newer processors of the same family, so that it may multiply and add in one step where the lines allow it. The five files came out with the five checksums of the book.

Then we took the other big family, arm64. It sits in nearly every phone and in many laptops. Go can make a program for a processor that is not there: two settings, `GOOS=linux GOARCH=arm64`, stand in front of `go build`. In the program that came out we found 56 instructions that multiply and add in one step, and 31 of them belong to the packages of this volume. For the test we did not use a real computer of this kind. We ran the program in an *emulator*, a program that plays another processor, instruction by instruction. That is slow. What takes seconds took twelve minutes on a busy server. The last line was the one we had hoped for:

```text
5 files made, and all have the checksums of the book
```

So the last digits of the numbers inside may differ, but none of them reached a printed digit. This is a test and no guarantee. An emulator is not a phone, and with other readings one value could lie at the edge between two printed digits. That is why the program compares each time and does not trust our word.

## What if the laptop is gone? {#sec:onc-homes}

Now something less friendly. The bag with your laptop stays in a bus.

::: example ex:onc-loss (Ten minutes, a day, or never)
Make a list of what was on the disk, and write beside each line how long it takes until you have it again.

- *Ten minutes.* The five files that the command makes. The programs, if a copy of the history lies on another machine. The readings of the enzyme, because they have an archive and a number.
- *A day or two.* The programs of the last week, if you did not copy the history since then. You still know what you wrote. The settings of your computer.
- *Never.* The readings that you took yourself on Tuesday, before anybody else had them. The page of the notebook that you only photographed. The reason why you left out a reading, if you wrote it nowhere.

The third part of the list is short, and it is made of @law:onc-made-files read from behind. It tells you what to copy first, tonight.
:::

How often does it happen? A company that keeps about 300,000 disks running counts the ones that fail. In 2024 it was 1.57 percent in a year [@backblaze2025]. This sounds small. But these disks stand still in a cool room, nobody drops them, nobody leaves them in a bus. And the company adds a dry sentence of comfort: if you have exactly one disk, and it fails, then your own rate is 100 percent. Always have a copy, they say, and test it.

::: figure fig:onc-homes {fig=f5-13-three-homes width=1}
Three homes for one folder, and what each of them survives. A cross means that the copy is lost too.
:::

The three homes of @fig:onc-homes have different enemies. A second disk in the same bag goes with the bag. A second disk at home survives the bus and not a fire. An archive survives both, and it even survives you. "And test it" is the part that people forget: a copy that nobody ever opened is only a hope. The test is easy now. Copy the folder back to an empty place, and give the one command.

::: misconception mis:onc-safe-on-my-laptop (My data are safe on my laptop)
*The idea:* I have the file. It is on my disk, and I know where. When somebody asks, I send it.

*What is true:* A group asked the authors of 516 articles for their data. The articles were 2 to 22 years old. For each year of age the odds that the data still existed fell by 17 percent. The odds of finding an address that still worked fell by 7 percent a year [@vines2014]. Nobody had thrown the data away in anger. The computer was changed, the stick was somewhere, the student had left. In @fig:onc-error-safe you see how a file is lost without any accident. The cure is a second and a third home (@sec:onc-homes).
:::

::: figure fig:onc-error-safe {fig=f5-13-error-safe-on-my-laptop width=1}
A file on one laptop, and what happens to it in ten years when nothing bad happens. The story is invented.
:::

## A number that stays {#sec:onc-number}

An archive for research data does two things that your own web page does not. It promises to keep the files as they are. And it gives them a number, which is called a DOI. A number on a page of paper cannot be changed any more. So the number stays the same, and if the files move to another machine, only the entry behind the number is changed [@wikipediadoi2026].

::: figure fig:onc-number {fig=f5-13-number-that-stays width=1}
An address and a number after twenty years. The address leads to a door that is not there any more. The number asks a list where the door is today.
:::

The runs of the enzyme have the number 10.5281/zenodo.10059024. Type `https://doi.org/` in front of it, and you are there. If you look into the paper, you find another number, 10.5281/zenodo.7528423. Is one of them wrong? No. The archive has a number for each version of the files, and one more for all of them together, which always leads to the newest. The paper gives the second kind. For a rebuild you want the first kind, because "the newest" may be another file tomorrow. Our copy is version 4.

## What may I do with it? {#sec:onc-licence}

The folder is on the web now, anyone can open it, and so anyone can use it. Is this so?

No. What a person writes belongs to him or her from the first minute, and nothing has to be said for that. If you give away a program without a word on the rights, other people may look at it, and they may not copy, change or pass it on [@choosealicense2026]. This is mostly not what you meant. You meant to be kind. So write one sentence that says what is allowed. Such a sentence is a *licence*, and you do not have to invent it. There are ready ones.

::: figure fig:onc-licence {fig=f5-13-licence-ladder width=1}
Four steps, from "all is forbidden" to "all is free", for texts, pictures and data. In each step the words say what a stranger may do.
:::

- *Nothing is said.* Others may read. For all the rest they have to ask you, and in ten years nobody knows whom to ask.
- *CC BY-SA.* Others may share it and change it, also to earn money, if they name you, and if their own version gets the same licence [@ccbysa2026].
- *CC BY.* Others may share it and change it, if they name you and say what they changed [@ccby2026]. The readings of the enzyme have this licence.
- *CC0.* You give up what the law lets you give up. Nobody has to ask, and nobody has to name you [@cczero2026]. They still should name you, since a reader wants to know the way of a number. That is a good custom and no law.

There are more steps between them. This book has one of them, CC BY-NC-SA: the letters NC mean that nobody may sell it. For programs people use other licences, made for programs. The programs of this book have the MIT licence: do with them what you want, keep the notice with the name, and do not blame the author if something breaks [@mitlicense2026].

We are chemists and no lawyers, and countries differ in details, for example in whether a plain table of numbers belongs to anybody at all. When it matters, ask somebody who knows. A library often has such a person.

## Eight lines before you hand it over {#sec:onc-hand-over}

::: algorithm alg:onc-hand-over (Before you give it away)
1. The raw files are there, unchanged, with their checksums.
2. The first page answers the five questions.
3. The versions are written down, and the seed stands in the program or in the command.
4. One command makes all results, and I have deleted them and made them again today.
5. No password, no name of a person, and no path of my disk is in it, also not in the history.
6. There is a licence, and all whose work I used are named.
7. There are copies in two places at least, and I have opened the second one.
8. A person who is not me has typed the command.
:::

Seven of the lines you can do by yourself on a quiet evening. The eighth costs you a cup of tea and a bit of pride, and it is worth more than the seven others. The next pages have a lab for it.

::: figure fig:onc-check-licence {fig=f5-13-check-licence width=1}
For the check: five things that somebody found on the web, and what is written beside them. They are invented.
:::

::: check chk:a-stranger-types-it
1. Look at @fig:onc-check-licence. You want to print the picture in a school book that is sold. Which of the five may you use without asking, and what must you write?
2. Why is it not enough to test the command on your own computer in a second folder? Name one trouble that this finds and one that it does not find.
3. You have a laptop and a second disk, and both are in your bag. How many homes is this?
4. A paper says: "The data are available from the authors." It is nine years old. What do you think of when you read this?
:::

You have come to the end of the chain. A stranger can take what you made, make it again, find your slip in a label, and thank you.
