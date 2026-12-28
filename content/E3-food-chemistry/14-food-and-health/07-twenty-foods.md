---
title: Twenty Foods That Do Nothing
---

You are going to do a study with 800 people this evening, at a table. You will test twenty foods. You will probably find that one of them protects, and one of them harms. And all of it will be wrong, for in this study no food does anything at all. We know this, because we made the people out of random digits.

## The question {#sec:trl-digits-question}

How many of twenty foods *look* as if they did something, when none of them does?

::: lab lab:trl-twenty-foods (Twenty foods that do nothing) {kind=activity kit=kitchen materials="paper 1 piece"}

**What you need.** One sheet of paper, a pencil, and the page of digits below. Nobody eats anything. All people and all foods here are invented. Food 1 has no other name, and that is on purpose.

**The rules.** Each row is one food. Each digit is one person. The twenty digits on the left are people who eat the food, and the twenty on the right are people who do not. A person with the digit 0, 1 or 2 gets ill. All other people stay well. So each person has the same chance of 3 in 10, with the food and without it.

**Before you count.** Agree on a limit now, and do not change it later: a food "does something" if the two numbers of ill people differ by 5 or more. Write down how many of the twenty foods you expect to pass the limit.

**Count.**

1. For each food, count the 0s, 1s and 2s on the left and on the right. Write the two numbers down, for instance "3 and 8". Cover the other rows with the edge of your paper.
2. Mark each food whose numbers differ by 5 or more. More ill people among the eaters means "harms", and fewer means "protects".
3. Write a headline for each marked food. Use the word *study* and leave out how many foods you have tested.
4. *Do it again.* Now a second team repeats the study with new people. They use the same page, but in their study the digits 3, 4 and 5 are the ill ones. Count the marked foods first, and then two others.

**The page.**

| Food | With the food | Without the food |
| ---: | --------------------------- | --------------------------- |
| 1 | 19834 44174 76614 35545 | 82284 20119 50143 66979 |
| 2 | 11995 21783 47937 48411 | 14410 26189 16728 67477 |
| 3 | 66914 76379 71927 49706 | 60595 74548 30874 16103 |
| 4 | 40098 48541 02303 48423 | 39545 08928 35763 68857 |
| 5 | 90367 51412 30234 77286 | 01458 66273 12220 35980 |
| 6 | 96747 51508 11610 21040 | 26920 77780 41434 98083 |
| 7 | 05116 67455 04249 43897 | 01759 69646 30673 68133 |
| 8 | 34131 78003 94673 11257 | 36195 73557 84029 72474 |
| 9 | 80208 04754 52203 81293 | 46979 52538 55861 00442 |
| 10 | 43318 36497 16179 18309 | 83889 63812 57111 89331 |
| 11 | 27875 68151 85427 71508 | 75008 63381 58246 02165 |
| 12 | 73862 88643 43214 38032 | 36413 30340 48335 23042 |
| 13 | 08684 77307 27343 89417 | 60785 65485 81051 32374 |
| 14 | 77660 69314 18993 87675 | 56974 64520 24177 03700 |
| 15 | 26293 26034 20551 83011 | 80386 20559 96969 08700 |
| 16 | 01639 90214 50083 75234 | 47637 38297 34720 16572 |
| 17 | 29865 46850 05088 30800 | 51825 97669 25631 28663 |
| 18 | 41519 48484 73097 16166 | 51514 34315 77048 48482 |
| 19 | 58447 11774 04645 22149 | 98237 93864 66511 88751 |
| 20 | 36267 09459 47664 47624 | 37668 97420 74218 30029 |

**What it does not show.** It does not show that all studies are luck. It shows what luck can do when nobody says how often it was asked.
:::

::: figure fig:trl-lab-digits {fig=e3-14-lab-coin-of-digits width=1}
How a row is read. Each digit is a person, and the ringed digits 0, 1 and 2 are ill. This is the first food of the page.
:::

## Compare {#sec:trl-digits-compare}

Do your own count first. These are our numbers.

- **The first team.** With the foods there are 120 ill people of 400, and without them 113 of 400. Together this is no difference to speak of. But two foods pass the limit. Food 1 "protects": 3 of its eaters are ill and 8 of the others. Food 4 "harms": 7 against 2. All others stay below the limit.
- **The headlines.** Perhaps yours were like ours: "Study: Food 1 cuts illness by more than half", "Study: Food 4 more than triples the risk". Each of them reports a true count.
- **The second team.** Food 1 now has 11 ill eaters against 4. The protector has become a danger. Food 4 has 9 against 8, which is nothing. And Food 3, which was quiet before, "protects" with 3 against 8.
- **How often?** The chance that one food passes the limit is 0.12. By @eq:trl-many the chance that at least one of twenty passes is $1 - 0.88^{20} = 0.92$. On the average 2.4 foods pass. We got two and two.

So a stranger who read only the headlines of the first team would eat Food 1 and avoid Food 4. After the second team he would do the opposite with Food 1. You have built a newspaper that changes its mind each Monday, and no one in it has lied.

*Why 5?* We chose the limit so that a hand count gives something to see. A difference of 6 is close to the usual 0.05: one food passes it with a chance of 0.056. Then about 7 of 10 such pages have at least one hit. Our first page would have none, and that is luck too. The limit has to stand before you look. If you look first, you can always find a limit that lets your favourite food pass.

*What could go wrong.* You may miss a digit now and then. Two or three wrong counts do not matter for the answer. It matters if you count the interesting foods twice and the dull ones once. Real laboratories know this mistake as well.

No person has done this lab with the chapter in hand yet. A program has counted all twenty rows for both teams.
