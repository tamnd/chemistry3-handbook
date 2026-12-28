---
title: A heap of snips
---

**Not yet tested by a person.** The numbers come from a program that played this game 20,000 times. No person has done this lab yet.

::: lab lab:sqc-heap-of-snips (A heap of snips) {kind=activity materials="paper 3 pieces, dice 1 piece" kit=kitchen adult=true}

**The question.** Can you put a text of 48 letters together again when all you have is a heap of snips? And what changes when ten letters stand in it three times? I expect that the first text can be put together ______, and the second one ______.

::: safety
- *Scissors* cut. A child cuts only beside an adult, at the table and away from the hand. Nobody walks with open scissors.
- *No child under six years and no pet* is in the room, for a die and small snips can be swallowed. Count the snips when you have cut them, and count them once more at the end.
- *Afterwards* all snips go into the waste paper on the same day. Look on the floor too, for paper there is slippery.
- *Call the emergency number at once* when somebody chokes or cannot breathe. Write it here before you start: ______
:::

You need three sheets of squared paper, scissors, a pencil, a die and a second person. The lab takes about 70 minutes. One of you is the *writer* and knows the texts. The other one is the *reader* and does not look at this page until the end.

**The two texts.** Both are invented.

Text 1: ATACCGATTC GCCTAATGCG TGTAGAACTC ACAGTTGACG GAGCATCT

Text 2: GCGG ACTAAGTCAG CTTCC ACTAAGTCAG GTGTT ACTAAGTCAG ATCT

The spaces are only for your eyes. Do not write them on the strips.

**What can go wrong.** Most often a snip lies upside down, and an M or a W comes into the text. Draw a thin line under each strip before you cut it. The line is always *below*.

**The writer.**

1. Turn the paper so that its long side lies before you. Write text 1 on six strips, one letter in each square. Draw the line below, and cut the strips out. Leave them two squares high.
2. On the strips 2, 4 and 6 throw the die and cut off as many letters from the left end as it shows. These three pieces are not snips. Put them aside for the waste paper.
3. Now cut each strip from left to right into snips. For each snip throw the die and add 5. So a snip has 6 to 11 letters. The last one of each strip is as long as it is.
4. Count the snips. Turn them over, mix them, and take away one in ten without looking. Give the rest to the reader.

**The reader.**

5. Turn the snips so that the line is below. Look for two snips that share *three letters or more* at their ends, and lay them over each other.
6. Go on until nothing fits any more. Write the text down. Is it one piece, or are there two?
7. Now do the same with text 2. Say to each other *before* you begin: will it be easier or harder?
8. If you get a text 2, try to find a *second* one that uses the same snips.

**Together.** Compare with the page. Count the snips once more, and put the scissors away.
:::

::: figure fig:sqc-heap-lab {fig=b3-13-paper-snips width=1}
Two of the six strips, with their cuts, and a place where the snips share letters. The die gave 3, 6, 1, 4 and 2 for the first strip, and the last snip is the rest.
:::

## Compare {#sec:sqc-heap-compare}

*Text 1.* Six strips give about 35 snips, and three or four of them go away. In the game of the program there was almost never a letter that no snip had. The coverage is about 5.2. And still the whole text came out in only 83 of 100 games. In the others there was a place where the snips on both sides shared less than three letters. *Each letter was seen, and yet there was a gap.* A row needs more than letters that were seen. It needs overlaps.

In text 1 each word of three letters stands only once. We made it that way. So three letters are enough to lay two snips together.

*Text 2.* Here you get stuck, and it is not your fault. The ten letters ACTAAGTCAG stand three times. After them comes CTTCC in one place, GTGTT in another one and ATCT at the end. No snip has more than 11 letters, and so none reaches from one side of the ten letters to the other. Two texts fit to all the snips:

- GCGG ACTAAGTCAG *CTTCC* ACTAAGTCAG *GTGTT* ACTAAGTCAG ATCT
- GCGG ACTAAGTCAG *GTGTT* ACTAAGTCAG *CTTCC* ACTAAGTCAG ATCT

The first one is ours, but nothing in the heap says so. A program made the list of all words of 11 letters in both texts. The two lists are the same.

*What would help?* One single snip of 20 letters that begins in CTTCC and ends in GTGTT. Or 12 letters are enough if they have a letter on each side: C-ACTAAGTCAG-G is only in the first text. Ten more strips cut in the old way would not help at all.

## What this lab leaves out {#sec:sqc-heap-leaves-out}

*Your snips had no wrong letters.* With a few of them, "three letters are the same" would no longer be a safe sign.

*You knew which side is up.* A real read can come from either of the two strands. So a program has to try each snip a second time, as its partner in the other direction.

*The words of a real text are not so tidy.* In 48 letters one can avoid that a word of three stands twice. In three thousand million letters the same words come again and again, and the overlaps must be much longer (@sec:sqc-ends-that-fit).
