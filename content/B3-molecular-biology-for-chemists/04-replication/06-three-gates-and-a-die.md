---
title: Three gates and a die
---

**Not yet tested by a person.** The numbers come from a program that played the game 20,000 times. No person has done this lab yet.

::: lab lab:rpl-three-gates (Three gates and a die) {kind=activity materials="paper 4 pieces, dice 1 piece" kit=kitchen adult=true}

**The question.** A hundred cards come out of a machine, and 72 of them are wrong. Two bad testers stand in a row. How many wrong cards get past both? I expect ______.

::: safety
- *Scissors* cut. A child cuts only beside an adult, and nobody walks with open scissors.
- *No child under six years and no animal* is in the room, for the die and the small pieces of paper can be swallowed or block the breath. No die goes into a mouth. Afterwards look for the die, pick up all paper and put the scissors away.
- *Afterwards* the paper goes into the paper bin.
- *Call the emergency number at once* when somebody chokes or cannot breathe. Write it here before you start: ______
:::

You need four sheets of paper, scissors, a pencil and one die. The lab takes about 40 minutes. Two people are faster than one.

**The cards.** Fold each sheet again and again until you see 32 fields, and cut them out. You need 100 cards. Draw a cross on 72 of them, these are the wrong letters. Draw a hook on the other 28, these are the right ones. Shuffle them.

::: figure fig:rpl-paper-gates {fig=b3-04-paper-gates width=1}
The cards and the rule of the two gates. A wrong card passes a gate only with a 1.
:::

**First round: gates that never hurt a right card.**

1. Take the first card. If it has a hook, lay it on the pile "passed".
2. If it has a cross, roll the die. With a 1 it goes to "passed". With any other number it goes to "out".
3. Do this with all 100 cards. Count the crosses that passed.
4. Take the pile "passed" and send it through the second gate, with the same rule and new rolls. Count the crosses again.

**Second round: gates that cost something.**

5. Put all 100 cards together again and shuffle them. The rule for a cross stays the same.
6. Now a hook must roll as well. With a 6 the gate throws it out by mistake.
7. Send the cards through both gates. After each gate, count the hooks and the crosses that passed.

| | Crosses | Hooks |
| --- | --- | --- |
| at the start | 72 | 28 |
| first round, after gate 1 | ______ | 28 |
| first round, after gate 2 | ______ | 28 |
| second round, after gate 1 | ______ | ______ |
| second round, after gate 2 | ______ | ______ |
:::

No die in the house? Take these rolls, made by a program, and read them line by line. For each gate send the crosses through first and then the hooks.

41236 41313 54151 56625 53253 54516

61553 43262 54114 51562 61521 52454

44556 44143 21446 41424 55312 11262

62223 22655 55433 34444 64443 51343

16552 51265 35163 51152 61325 31146

56625 32315 16525 66211 51362 52316

16131 45333 33123 41531 31652 34124

43513 43323 41216 12545 12261 66335

## Compare {#sec:rpl-gates-compare}

*The crosses.* Each gate lets one in six pass. So you expect $72/6 = 12$ after the first gate and $12/6 = 2$ after the second one. Two gates together let one in 36 pass, and this is the product of @law:rpl-product-of-errors.

*Your numbers will not be 12 and 2.* A die has no memory and no plan. In nine games of ten the first number lies between 7 and 17, and the second one between 0 and 5. In one game of eight not a single cross is left after the second gate. Do not think then that your gates are perfect. Small numbers jump. The printed rolls give 14 and 3 in the first round.

*The hooks.* A gate keeps five of six. You expect 23 after the first gate and 19 after the second one. So on average a third of your good cards lies in the bin. (The printed rolls are kinder, with 22 and 21.) That is the price of the second look (@sec:rpl-race).

*Look at the pile at the end.* In the second round there are about 19 hooks and 2 crosses. At the start only 28 of 100 cards were right, and now it is 9 of 10. Two poor testers have done this.

## What a die cannot show {#sec:rpl-gates-limits}

*The numbers are too kind and too cruel.* A real pocket lets one in 100,000 pass, not one in six. With real numbers you would need more cards than there is paper in your house to see one cross.

*The price is too high.* Here a right card is lost with one roll in six. In the round numbers of @ex:rpl-race it was one in twenty, and nothing is lost for good, since the letter goes in again. Your hooks do not come back.

*The gates do not talk.* Each roll is new, so the two gates do not depend on each other. Real tests can be flooded (@sec:rpl-take-away). How would you change the rules so that the second gate gets tired? Try it: after three crosses in a row the second gate lets the next card pass without a roll.
