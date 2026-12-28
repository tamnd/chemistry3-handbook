---
title: The Odd Cup
---

A maker of a drink has changed one step in the kitchen. "Nobody will notice," says the cook. "Everybody will notice," says the seller. Both of them are sure, and neither has asked anybody. How do you find out, and how do you keep luck from answering in place of the people?

::: lab lab:nos-odd-one-out (Did they know, or did they guess?) {kind=data data=none}

**What was done.** Nothing was done. This is a lab on paper. The tasters, the drinks and the answers are invented, and nobody has to taste or smell anything for it. Only the arithmetic is real.

**The invented test.** Forty people get three cups each, with the letters A, B and C. Two cups hold the old drink and one holds the new one, or the other way round. So one cup is the odd one. Each person names the odd cup. A person who does not know has to guess. The place of the odd cup changes from person to person.

**The answers.** Each pair has the odd cup first and the answer second. Person 1 had the odd cup at B and said A.

| Persons | Odd cup and answer |
| ------------ | ------------------------------------------------ |
| 1 to 10 | BA BB BB AB CA CC AB BA AC AA |
| 11 to 20 | CC AA AB AA AC CC BA AA AA BA |
| 21 to 30 | CB CC AB BA BB BA BB BB CB BA |
| 31 to 40 | BC AA CA AA AA CC CB CC CB CC |

**A second panel.** Another firm asks only twelve people, with two other drinks.

| Persons | Odd cup and answer |
| ------------ | ------------------------------------------------ |
| 1 to 12 | CC AB BC CB CC BB BC BB AA CB AB AA |

**Your work.**

1. **Guess.** Before you count: how many right answers would you expect from forty people who all guess?
2. **Count.** How many of the forty are right? How many of the twelve? Write both as a share too.
3. **Look at the design.** How often was the odd cup A, B or C among the forty? How often did the people say A, B or C? Why is this worth a look?
4. **Ask chance.** @fig:nos-chance shows how often forty people who only guess get each number of right answers. How often do they get as many as you counted, or more? For the twelve the chance of six or more is 0.18.
5. **Decide.** Agree on a limit *before* you look, for instance 0.05. What do you say about each of the two tests?
6. **Judge.** Which of these three sentences does the first test allow? "Half of the people can tell the drinks apart." "Some people can tell them apart." "People like the new drink better."

:::

::: figure fig:nos-forty-votes {fig=e3-09-lab-forty-votes width=1}
The forty answers as cards. The large letter is the answer, and the small one is the odd cup. All of them are invented.
:::

::: figure fig:nos-chance {fig=e3-09-lab-chance-or-not width=1}
Forty people guess, and each has one chance in three. The bars show how often each number of right answers comes. The dark bars from 20 on make 2.1 % together. Computed with the binomial distribution.
:::

## Compare

Do your own work first. These are our numbers.

- **The guess.** One in three is right by luck. For forty people this is 13.3 on the average (@def:cha-binomial).
- **The count.** 20 of the 40 are right, and 6 of the 12. In both tests the share is one half.
- **The design.** The odd cup was A 14 times, B 13 times and C 13 times. The people said A 17 times, B 13 times and C 10 times. If the odd cup were always A, then a panel that likes the letter A would look like a panel of experts.
- **Chance.** Forty people who guess get 20 or more in 2.1 % of such tests. Twelve who guess get 6 or more in 18 %, or in more than one test out of six.
- **The decision.** With the limit 0.05 we say of the first pair: luck is a poor explanation, and we take it that the drinks can be told apart. Of the second pair we say: we do not know. We do *not* say that these two drinks are the same.
- **The judgement.** Only the second sentence is allowed. Half of the answers were right, but this includes the lucky ones. If a share $s$ of the people really knows, and the rest guesses, the share of right answers is $s + (1-s)/3$. Set this equal to $1/2$, and $s = 1/4$. So about ten of the forty knew, and ten more were lucky. The third sentence was never asked.

**What the data rule out.** With a small risk of error they rule out that all forty guessed.

**What they cannot tell.** They cannot tell who knew and who was lucky. They do not say what the difference was, or whether anybody cares. And a test with twelve people that finds nothing has not shown that there is nothing. It was too small to see much: @exr:nos-how-many-tasters has the numbers.

No person has done this lab with the chapter in hand yet. A program counted the answers and computed the chances.
