---
title: The cell does the rest
---

We have a DNA with two loose ends. The protein has done all it can do. What happens now decides everything, and it is done by others.

## A cut is not an edit {#sec:cpr-cut-is-not-edit}

Put Cas9 with a guide and a DNA into a test tube. After an hour the DNA lies there in two pieces. After a day it still lies there in two pieces. No letter has changed. You have a pair of scissors and two pieces of paper, and the text on them is the old one.

In a cell it is different, for there the two ends are not left lying there. A chromosome in two pieces is a danger: at the next division one piece may be lost. So cells have enzymes that look for ends and join them. They did this long before anybody thought of Cas9, because rays and accidents break DNA too. *And it is in this mending that letters change.*

::: figure fig:cpr-cut-is-not-the-edit {fig=b3-14-cut-is-not-the-edit width=1}
Who does what? The guide says where, and Cas9 cuts there. Then the enzymes of the cell mend the cut. Only this last step changes a text, or leaves it as it was.
:::

::: definition def:cpr-genome-editing (Genome editing) {lean="none: a definition, with nothing to prove"}
**Genome editing** means to change a text in the DNA of a living cell at a chosen place. With Cas9 it has two steps. The protein cuts, and the cell mends the cut in a way that leaves another text.
:::

You see why the word *editing* promises too much. An editor strikes out a word and writes a better one. Here somebody cuts the page at the right line and hands it to a bookbinder. The binder does not know what you meant.

(There are younger tools that change one letter without cutting both strands. They hang another enzyme on a Cas9 that no longer cuts, or cuts one strand only. We leave them out.)

## Two ways to mend {#sec:cpr-two-ways}

Remember @sec:dmg-cut-fill-close. When *one* strand is damaged, the other one still has the whole text, and the gap is filled without loss. That is no help here, for both strands are cut at the same place. *Where can the missing information come from?* There are two answers, and each of them is a way of mending.

**Glue the ends.** Proteins sit down on the two ends and hold them together, and a ligase closes the strands. Nobody asks for a pattern. If the ends are clean, this works without a loss. But often the ends are trimmed a little first, or a few letters are filled in, and then letters are missing or too many. We say the ends are *joined*.

**Copy a pattern.** The cell looks for another DNA with the same text on both sides of the cut. After the copying of the DNA there is one: the sister, the second copy of the same chromosome. The broken end pairs with it, and a polymerase writes along it what is missing. That is exact. But it needs time and it needs a sister, so most cells can do it only in a part of their life.

::: figure fig:cpr-two-ways {fig=b3-14-two-ways-to-mend width=1}
Two ways to mend a cut. Left, the ends are joined, and some letters may be lost at the seam. Right, the gap is filled along a second DNA with the same text, and the seam cannot be seen.
:::

Here is the point at which something *new* can be written. The second way copies whatever pattern it finds. If a pattern lies there that has the same text at both sides and another word in the middle, then this word is copied too. So it is a polymerase that writes, and it reads from a DNA. *The protein with the guide never has a letter in its hand.*

Which way does a cell take? Nobody can choose it by a word. It depends on the kind of cell, on its time of life and on the text at the cut. In most of our cells most cuts are joined. That is the reason why it is easy to break a gene and hard to mend one.

How fast does it go, and how well? A group watched four cut places in human cells hour by hour [@brinkman2018]. Half of the open cuts were mended after 1.4, 3.9, 8.8 and 10.7 hours, each place with its own time. That is slow, if you think of a ligase that closes a seam in seconds. And at the place that they studied most closely the mending was poor. At most 28 of 100 cuts were closed without a change, and probably fewer.

There is a second reason why changes pile up. When a cut is mended *without* a change, the old text is back. So the guide fits again, and Cas9 can cut again. *Only a mistake ends the game.* A coin that is thrown until it shows a head always shows a head in the end.

## In the frame or out of it {#sec:cpr-frame}

Now to the question from the beginning of the chapter. A gene is cut, the ends are joined, and some letters are lost or added. *Is the frame of the text still right?*

You know from @sec:cdn-one-two-three what counts. Words have three letters. If three letters are lost, or six, one or two words are missing, one at the seam may be another one, and all the rest is read as before. If one letter is lost, or two, every word behind the cut is wrong. Mostly a stop comes soon.

::: example ex:cpr-frame (The first answer: one in three)
**All small numbers of lost letters are equally frequent. In which share of the cases does the frame survive?** *Sort the numbers by what they leave when you divide them by three.*

*Sort.* The numbers 3, 6, 9 and so on leave nothing over, and the frame is right. The numbers 1, 4, 7 leave one over, and 2, 5, 8 leave two. In both cases it is wrong.

*Count.* Of the numbers from 1 to 30 there are ten in each group. So the share is $10/30 = 1/3$.

*What does it mean?* From this sum you would expect that one joined cut in three leaves the frame as it was. Did you guess 33 percent? Then you made the same assumption as we did: *all lengths are equally frequent.*
:::

Are they? The sum cannot know. A group measured it in 2018, with about two thousand cut places in human and mouse cells [@shen2018]. Two results matter for our sum.

- **One added letter is frequent.** Between 9 and 30 percent of all changed texts, from one kind of cell to the next, had just one letter more. One letter more *never* keeps the frame.
- **The lost letters come close to the sum.** For losses of 1 to 60 letters the frame is wrong in about 66 percent of the cases, on the mean over our genes. (This is no count. It comes from a model that was fitted to the counts.) That is two in three, as computed.

So take away the added letters first. Say that a quarter of all changes adds letters and three quarters lose some. Then the frame survives in about $0.75\times0.34 = 0.26$ of the cases, for among the few cases with more than one added letter only some keep it. *About one in four, and not one in three.* That is the second answer. The measured number is lower because one mistake is preferred.

::: figure fig:cpr-frame-after {fig=b3-14-frame-after-the-cut width=1}
Three ways to join the same cut in an invented text. Three letters lost: there is one word less, one word at the seam is another one, and the rest is right. One letter lost or one letter added: all words behind the cut change.
:::

There is more in these measurements, and it is the more surprising part. The lost letters are not drawn by lot. At one place of the DNA the same few losses come again and again, and at another place it is other ones [@vanoverbeek2016]. One reason is easy to see on paper. If the same two or three letters stand on both sides of the cut, the ends can pair over them, and what lay between is lost. *Chance has less to say here than one thinks. The text at the cut takes part in the decision.*

And now a warning. Not all changes are small. Sometimes thousands of letters are lost, or an end is joined to a wrong chromosome [@liu2021cuts]. A test that reads only a hundred letters around the cut will not see it. *You find what you look for with the window that you open.*

::: check chk:cpr-frame
::: figure fig:cpr-check-frame {fig=b3-14-check-frame width=1}
An invented text and four texts after the cut and the joining. The words of three letters begin at the left end.
:::

1. For each of the texts A to D in @fig:cpr-check-frame, say how many letters it has more or less than the first one.
2. In which of them is the frame right again behind the cut?
3. In one of them nothing has changed. Was this DNA ever cut? Can you know it?
4. A cell has two copies of the gene. Both were cut, and each was joined for itself. In how many cases of a hundred is the frame wrong in *both*, if one joined cut in four keeps it?
:::
