---
title: The errors of messages
---

**A lab on paper.** You need a pencil, a sheet with squares and a pocket calculator with a key for powers.

## The question {#sec:trx-data-question}

How long may a message be, if half of all messages shall have no mistake? I expect about ______ letters.

::: lab lab:trx-errors-of-messages (The errors of messages) {kind=data data=B3/errors-of-messages}

**Where the numbers come from.** Traverse and Ochman read the messages of two bacteria in 2016 and counted the wrong letters [@traverse2016]. The trick is to read each message several times. A mistake of the reading instrument is not repeated, and a mistake in the message is. One of the two bacteria is *E. coli*. The other one is *Buchnera aphidicola*, which lives inside plant lice and has a very small genome.

| Bacterium | Wrong letters in a million | Give or take |
| --- | ---: | ---: |
| *E. coli* | 46.3 | 3.4 |
| *Buchnera aphidicola* | 26.9 | 7.3 |

**Your work.**

1. **One message.** The message of insulin has 465 letters after the cutting of Chapter 7. A machine of *E. coli* makes it. What share of the messages is whole? Use $(1 - e)^N$.
2. **A table.** Compute the share for 300, 1000, 3000 and 10,000 letters, for both bacteria.
3. **Draw.** Put the shares against the length, one curve for each bacterium.
4. **Read the answer.** At what length does the curve of *E. coli* cross 50 percent?
5. **The uncertainty.** Do the sum for 10,000 letters again with $46.3 + 3.4$ and with $46.3 - 3.4$. Do the same for the other bacterium. Do the two ranges touch?
6. **An old number.** Before such counts people often used one error in 10,000 letters [@milo2015errors]. What share of messages of 10,000 letters would be whole?
:::

## Compare {#sec:trx-data-compare}

::: figure fig:trx-data-errors {fig=b3-06-data-errors-of-messages width=1}
The share of whole messages against the length, computed from the two measured shares of errors. The pale bands show what the uncertainty does.
:::

*Step 1.* $(1 - 4.63 \times 10^{-5})^{465} = 0.979$. So 97.9 percent are whole.

*Step 2.*

| Letters | *E. coli* / % | *Buchnera* / % |
| ---: | ---: | ---: |
| 300 | 98.6 | 99.2 |
| 1000 | 95.5 | 97.3 |
| 3000 | 87.0 | 92.2 |
| 10,000 | 62.9 | 76.4 |

*Step 4.* At about 15,000 letters. For the other bacterium it is about 26,000. Few messages are so long.

*Step 5.* For *E. coli* the range goes from 61 to 65 percent, for the other one from 71 to 82. They do not touch. But the width is one standard error on each side, and that is a narrow fence. The authors say that the two are not surely different. With a fence twice as wide the two ranges overlap a little, near 66 percent.

*Step 6.* 37 percent. The older number was twice as large as the new one, and at this length it makes much of a difference.

## What these numbers cannot do {#sec:trx-data-limits}

The count includes damage. A letter of the message can change *after* it was put in, and in the count it looks the same. So the machine itself may be a little better than 46 in a million.

And the sum treats all letters as equal. In truth some changes are more frequent than others. For the share of whole messages this hardly matters, as long as the mean is right.

Last, "not whole" is not "useless". Many wrong letters change nothing in the protein, as Chapter 8 will show.
