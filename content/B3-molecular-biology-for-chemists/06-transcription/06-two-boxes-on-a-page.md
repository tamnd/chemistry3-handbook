---
title: Two boxes on a page
---

**Not yet tested by a person.** The page of letters was made by a program, and the program also counted it. No person has done this lab yet.

::: lab lab:trx-two-boxes (Two boxes on a page) {kind=activity materials="paper 2 pieces" kit=kitchen adult=true}

**The question.** A page has 600 letters. Two real starts are hidden in it. How many *false* places are there where at least four of the six letters TATAAT fit? I expect ______.

::: safety
- *Paper has sharp edges.* Do not pull a strip through your fingers.
- *No child under three years and no pet* is at the table, for small pieces of paper can block the breath.
- *Good light and a break.* The letters are small. Stop when your eyes get tired, the page will wait.
- *Afterwards* the paper goes into the paper bin.
- *Call the emergency number at once* when somebody chokes or cannot breathe. Write it here before you start: ______
:::

You need this page, two sheets of paper and a pencil. The lab takes about 30 minutes.

::: figure fig:trx-paper-boxes {fig=b3-06-paper-boxes width=1}
The page: twelve lines of 50 letters, invented. Below it the strip as it looks when it is ready. Each line is a text of its own.
:::

**The strip.** Fold a sheet of paper so that you get a straight edge. Lay the edge under the first line of the page. Make a small mark for each of 29 letters. Now write TTGACA at the first six marks and TATAAT at the last six. The 17 marks between them stay empty. (If your book is a screen, do not change the size of the page any more.)

**First round: only the right box.**

1. Lay the strip under line 1, with the first mark at the first letter. Count how many letters of the *right* box fit.
2. Move the strip by one letter, and count again. There are 22 places in a line.
3. Write down each place where four or more letters fit. Do this for all twelve lines.

**Second round: both boxes.**

4. Go back to the places on your list. Count now the letters that fit in the *left* box, too.
5. Add the two numbers. The best places are your candidates for a real start.

| Line | Strip begins at letter | Right box | Left box | Sum |
| ---: | ---: | ---: | ---: | ---: |
| ______ | ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ | ______ |
| ______ | ______ | ______ | ______ | ______ |
:::

Is this too much for one evening? Share the lines with a friend, or do only the lines 3 to 7. One real start is among them.

## Compare {#sec:trx-page-compare}

*The first round.* The page has 264 places, and at 12 of them four or more letters of TATAAT fit. Ten of the twelve are false. By chance one expects about ten, for among 4096 words of six letters there are 154 that have at least four letters right, and $264 \times 154/4096 = 9.9$.

| Line | Begins at | Right box | Left box | Sum |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 21 | 4 | 1 | 5 |
| 3 | 9 | 4 | 2 | 6 |
| **4** | **10** | **5** | **5** | **10** |
| 5 | 12 | 4 | 3 | 7 |
| 5 | 14 | 4 | 3 | 7 |
| 5 | 15 | 4 | 0 | 4 |
| 7 | 11 | 6 | 0 | 6 |
| 7 | 14 | 4 | 2 | 6 |
| **9** | **16** | **5** | **5** | **10** |
| 11 | 14 | 4 | 1 | 5 |
| 11 | 17 | 4 | 0 | 4 |
| 12 | 4 | 4 | 2 | 6 |

*The false friend.* Line 7 has the only perfect TATAAT of the page. It is there by chance. With one box only you would have chosen it before all others, and you would have been wrong. In the left box nothing fits.

*The other false friend.* Line 2 has a perfect TTGACA, from letter 14 on. On its right side only two letters fit, so it is not on the list at all.

*The second round.* Two places stand out with ten letters each. The next best of all 264 places has eight. So *two poor boxes together are better than one perfect box*. That is the whole trick of the machine.

## What the page cannot show {#sec:trx-page-limits}

*A text of 600 letters is tiny.* The best false place on it has eight letters. In a text of 9.28 million letters there are many false places with nine and ten. So a real start must have something more, or the cell must live with some false ones. Both are true.

*All letters count the same here.* In a cell some letters matter more than others (@sec:trx-letter-heights). Use the points of @fig:trx-check-score for the right box if you like. Do the two real starts still win?

*A strip does not bind.* You looked at every place once and for the same time. The machine stays longer where more fits, and it may come back.
