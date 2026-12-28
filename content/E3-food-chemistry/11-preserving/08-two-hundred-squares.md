---
title: Two Hundred Squares
---

You cannot watch a single cell die. But you can play the rule on paper, and then you see what no graph shows: how the last ones behave.

**Not yet tested by a person.** The expected numbers come from a program. No person has done this lab yet.

::: lab lab:hur-crossed-squares (Crossed squares) {kind=activity}

**The question.** Two hundred cells, and in each round every cell has one chance in two to die. In which round does the last one go? My guess is round ______.

You need a sheet of paper with squares, a pencil and the digits printed here. It takes about 30 minutes.

1. Draw a field of 10 by 20 squares. These are your 200 cells.
2. Pick a place in the printed digits, any place. From there you read to the right, and at the end you go on from the start.
3. *One round.* Go through all squares that are not crossed yet, row by row. Read one digit for each. If it is 0, 1, 2, 3 or 4, cross the square out. If it is 5 to 9, it stays.
4. Count the squares that are left, and write the number down with the number of the round.
5. Go on until none is left.
6. Draw two graphs against the round. In one of them the number of squares is on a plain scale. In the other it is on a scale with powers of ten, or you draw the logarithm.

**The digits.**

18261 96146 49956 34045 78065 50850 98530 57434 87709 43943

33202 04102 08934 86762 78618 31149 67024 35020 83951 81881

76332 83563 93361 16801 86198 00652 03076 29888 66343 23984

29929 29816 84578 76823 01738 75393 08343 50009 96268 95206

38339 69600 60767 52270 94443 80551 57148 61172 67101 69740

59109 42693 36435 32382 02154 06284 97377 62990 85365 08985

52777 67612 60167 46400 31203 96567 51857 06351 71437 76781

81551 71378 04062 72909 00448 26844 07865 20362 38546 00006

83888 51921 77266 15940 56946 73227 00635 16512 81144 74563

24100 93147 46750 35841 66077 81822 95557 44757 05017 29896

:::

::: figure fig:hur-lab-squares {fig=e3-11-lab-crossed-squares width=1}
The field after three rounds, when the digits are read from their first one. Of 200 squares 29 are left. The number under the field is the count after each round.
:::

## Compare {#sec:hur-squares-compare}

*From the first digit on.* If you begin at the start of the list, the counts are 200, 100, 51, 29, 12, 6, 2, 1, 1 and 0. So the last square goes in round 9.

*The straight line.* On the scale with powers of ten the first rounds lie near a line that falls by one half each time. When few squares are left, the points jump. Chance does not even out any more. The counts of a laboratory do the same at their lower end, and this is one reason why they scatter there.

*The last round.* We let a program play 20 000 times. The mean was 9 rounds. In 78 of 100 games the last square went in round 7, 8, 9 or 10. In about 5 of 100 it took 13 rounds or more. So the first rounds can be foretold well, and the last one cannot. A factory has the same trouble. It can promise a share. It cannot promise the moment of the last cell.

*What is not like a cell.* The squares are all equal. Real cells are not, and some sit in a drop of fat or in a corner that stays cooler. And the rule "one half in each round" is ours. With heat it depends on the temperature.

::: check chk:two-hundred-squares
1. How many rounds of this game are one $D$?
2. Somebody begins with 400 squares. How many more rounds does this take on average?
3. Your friend has 3 squares left after round 6 and says "so the next round ends it". How likely is this?
:::
