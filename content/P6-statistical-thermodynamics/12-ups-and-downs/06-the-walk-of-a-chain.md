---
title: The walk of a chain
---

**Not yet tested by a person.** The numbers below come from a count and from random digits of a program. If you do the lab, tell us what your table shows.

You have read that 16 links reach only 4 links far. Now make such chains. The lab costs two sheets of paper and about 40 minutes, by our own estimate.

::: lab lab:ups-walk-of-a-chain (Thirty chains of sixteen links) {kind=home kit=kitchen materials="paper 2 piece, coin 1 piece"}

You need squared paper, a pencil and one coin. You can do the whole lab without the coin, with the printed digits of @sec:ups-lab-digits.

::: safety {}

- **Small children and animals:** do the lab where no child under six years and no animal is in the room. A small child can choke on a coin. Put the coin away when you are done.
- **The table:** throw the coin low, over the table and not over people or glass. If it falls on the floor, pick it up at once.
- **Clean hands:** a coin has been in many hands. Wash yours before you eat.
- **Eyes:** safety glasses are not needed here, because nothing can splash or fly fast.
- **Throw away:** the paper goes to the waste paper.
- **Help:** call the emergency number at once when somebody chokes or cannot breathe. Write the number here before you begin: ____________.

:::

1. Write down two guesses. How many of 30 chains will end exactly where they began? How many will end 8 links away or farther?
2. Mark a start in the middle of the paper. Each square is one link. Throw the coin: heads is one square to the right, tails is one square to the left. After each throw go one line down, as in @fig:ups-lab-sheet.
3. After 16 throws write down the place of the end, for example −2 or +6. It is always an even number.
4. Make ten chains with the coin. This is 160 throws. Take the other 20 chains from the printed digits, lines 11 to 30.
5. Square each of the 30 places, and take the mean of the squares.
6. Draw a cross for each chain above its place.

:::

::: figure fig:ups-lab-sheet {fig=p6-12-lab-sheet-chain width=1}
The sheet for the lab, with the first chain of the printed digits. Its end lies two squares to the left of its start.
:::

## Without a coin {#sec:ups-lab-digits}

Each line has 16 random digits. An even digit (0, 2, 4, 6, 8) is a link to the right, an odd digit is a link to the left. A program made them with the fixed starting number 12.

| Chain | Digits | Chain | Digits | Chain | Digits |
| --: | :------------- | --: | :------------- | --: | :------------- |
| 1 | 62990111 53429661 | 11 | 10466346 70681627 | 21 | 50368523 24908408 |
| 2 | 18387045 41723424 | 12 | 26247119 71554141 | 22 | 10963642 02114503 |
| 3 | 84792251 66694998 | 13 | 66487497 28452772 | 23 | 81827269 56847445 |
| 4 | 30893618 84729786 | 14 | 41113030 67391017 | 24 | 99230081 50829612 |
| 5 | 07728137 70295136 | 15 | 67269414 06528751 | 25 | 48194158 36196117 |
| 6 | 04236197 69078657 | 16 | 20194071 60705149 | 26 | 53817299 54542808 |
| 7 | 75557982 82699974 | 17 | 66942088 54287560 | 27 | 58800936 29183858 |
| 8 | 18875930 98659496 | 18 | 90175231 74425237 | 28 | 36317670 93520208 |
| 9 | 96346219 78419417 | 19 | 24392072 18742734 | 29 | 68994677 51630704 |
| 10 | 38691298 96908201 | 20 | 84583355 25802082 | 30 | 84975218 87607479 |

## Compare {#sec:ups-lab-compare}

The count says what to expect. The mean of the squares of 16 links is 16, and with 30 chains it strays by 4. In 96 of 100 tries it lies between 8 and 24.

| 30 chains | Expected | Digits | Yours |
| ------------------------------ | ---------- | ---------- | ---------- |
| end where they began | 6 of 30 | 6 | |
| end within 4 links | 24 of 30 | 26 | |
| end 8 links away or farther | 2 of 30 | 1 | |
| mean of the squares | 16 ± 4 | 11.6 | |
| its root, in links | 4 | 3.4 | |

The digits gave 11.6, which is one spread too low. We did not look for nicer digits. A list that fits too well would be the more suspicious one.

If your number is above 28 or below 4, look at your coin first. A coin that likes heads moves all ends to one side. Then the mean of the *places* is not near zero, and you can see it in your crosses.

## Change one thing {#sec:ups-lab-change}

Do it in two directions. Throw the coin two times for each link, or take two lines of digits. The first says right or left, the second says up or down. So a link runs along the diagonal of a square. Take chain 1 with chain 16, 2 with 17, and so on up to 15 with 30. What do you expect for the mean of the squares of the distance? Write it down first.

The two directions do not know of each other, and the squares add: 16 + 16 = 32. The digits give 23.2 for 15 chains, and here the number strays by 8. The length of a link is now $\sqrt2$, and $Nb^2 = 16\times2$ is 32 too. The law does not care in how many directions the links can point.
