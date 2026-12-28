---
title: One Bad Grain
---

You are the laboratory. In front of you lies a sack of maize with a thousand grains, and you may take twenty of them. Is the sack good or bad?

**Not yet tested by a person.** The expected numbers come from a program. No person has done this lab yet.

::: lab lab:enm-one-bad-grain (Twenty grains out of a thousand) {kind=activity kit=kitchen materials="paper 1 piece"}

**The question.** How often does a small sample call a bad sack good? My guess: in ______ of ten samples.

You need this page, a pencil and a sheet of paper. It takes about 25 minutes. Only paper is used, and no grain.

**The sack.** The grains have the numbers from 000 to 999. Ten of them are bad, and their numbers stand under "Compare". Do not look yet. Each bad grain carries so much poison that a sample of 20 grains with *one* bad grain in it shows 100 µg/kg, with two of them 200 µg/kg, and without one 0.

1. Each row of the table is one sample of 20 grains. A number that comes twice is a grain that was put back.
2. Write a list with the rows 1 to 10. Beside it leave room for the number of bad grains and for the result in µg/kg.
3. Now write down what you *expect* to find in the ten rows.
4. Look up the ten bad grains under "Compare". Go through the rows and cross out each bad grain that you meet.
5. Write down the ten results. How many samples say "nothing found"?
6. Join all ten rows into *one* sample of 200 grains. Its result is the mean of the ten.
7. The whole sack has $10 \times 2000/1000 = 20$ µg/kg. Compare it with your ten results and with the joined one.
8. Play again with other samples. Start with the second digit of row 1 in place of the first, and read three digits at a time from there.

| Sample | Twenty grains |
| ---- | ------------------------------------------------------------------ |
| 1 | 448 855 227 314 456 774 828 180 354 741 093 517 977 293 819 655 107 677 398 884 |
| 2 | 046 867 033 957 479 382 605 514 660 939 824 258 416 606 022 018 049 558 422 183 |
| 3 | 628 526 194 282 028 873 116 666 407 503 980 233 386 404 568 906 232 133 538 145 |
| 4 | 633 059 544 907 410 372 910 389 161 119 536 501 909 248 002 579 467 029 167 672 |
| 5 | 005 391 277 502 143 297 406 938 799 001 512 807 958 009 367 204 454 966 704 465 |
| 6 | 323 716 478 129 107 585 656 138 024 353 456 537 840 054 955 263 874 042 182 188 |
| 7 | 021 233 839 113 220 071 012 748 917 113 726 469 882 227 996 302 107 533 912 463 |
| 8 | 121 204 783 986 762 896 078 095 781 854 348 091 750 082 764 058 835 550 657 327 |
| 9 | 607 511 701 236 530 944 560 055 079 681 261 581 393 126 764 154 305 225 823 698 |
| 10 | 393 493 848 234 269 915 687 353 211 419 654 139 153 135 822 337 029 167 609 659 |

:::

::: figure fig:enm-lab-sheet {fig=e3-13-lab-one-bad-grain width=1}
The sack as a sheet of 1000 squares, with the grains of the first three samples marked. The bad ones are not shown. Look how much of the sheet stays empty.
:::

## Compare {#sec:enm-grain-compare}

The bad grains are 214, 376, 432, 626, 632, 683, 898, 902, 966, 984.

*From the first digit on.* Nine of the ten samples find nothing. Only sample 5 has a bad grain, number 966, and it shows 100 µg/kg. So nine papers say "clean", and one says "five times worse than it is". Not one of them says 20.

*Is this bad luck?* No, it is what one must expect. A sample of 20 misses all ten bad grains with a chance of 82 percent (@ex:enm-miss). On average 8 samples in ten find nothing.

*The joined sample.* It has one bad grain in 200, so it shows 10 µg/kg, half of the truth. That is much closer than any of the small ones, and it lies above the limit of 4 µg/kg. But a sample of 200 also finds nothing in about one of eight games. If yours did, you have seen how a bad sack gets a good paper.

*What the game leaves out.* Real bad grains are not equal. Some hold a little poison and a few hold a lot, and they sit together in one corner of the sack, because moulds spread to their neighbours. Both make it worse. A laboratory helps itself in two ways: it takes many small portions from all places of the lot, and it grinds the whole sample before it weighs out a spoon.

::: check chk:enm-the-sack
1. A sack has the same ten bad grains among 1000, and you test all of them. What do you find?
2. Somebody tests three samples of 20 and finds nothing in any of them. How likely is this for our bad sack?
3. Why is it no help to test the same 20 grains three times?
:::
