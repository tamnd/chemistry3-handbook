---
title: A Rule of Your Own
---

In @sec:dgr-rule you got a rule from us. Now you make one, and you find out whether it is any good. For this you need a pencil and the table below, and no jar and no river.

**Not yet tested by a person.** This lab needs paper and a pencil. A program has done the counts, and no class has tried it.

::: lab lab:dgr-rule-on-trial (A rule on trial) {kind=data data=T3/ready-in-28-days materials=none}
**The question.** Can a rule with at most three signs beat the answer "never"?

**The data.** The set "QSAR biodegradation" has 1055 substances with the result of a test [@ucibiodeg2013]. We use its two parts. On the first 837 substances you *make* your rule. The other 218 stay under your hand until the end. On them you *test* it.

We asked four questions about each formula: does it have a halogen atom, a carbon with four carbon neighbours, a nitrogen atom, a ring? This gives sixteen kinds of substances.

| Halogen | Four neighbours | Nitrogen | Ring | Ready | Not ready |
| :--: | :--: | :--: | :--: | ---: | ---: |
| no | no | no | no | 115 | 27 |
| no | no | no | yes | 91 | 83 |
| no | no | yes | no | 32 | 36 |
| no | no | yes | yes | 30 | 164 |
| no | yes | no | no | 2 | 25 |
| no | yes | no | yes | 4 | 31 |
| no | yes | yes | no | 0 | 4 |
| no | yes | yes | yes | 0 | 13 |
| yes | no | no | no | 6 | 22 |
| yes | no | no | yes | 3 | 63 |
| yes | no | yes | no | 0 | 1 |
| yes | no | yes | yes | 1 | 50 |
| yes | yes | no | no | 0 | 15 |
| yes | yes | no | yes | 0 | 11 |
| yes | yes | yes | no | 0 | 1 |
| yes | yes | yes | yes | 0 | 7 |

**Do this.**

1. Add up both columns. How often is "never" right on the 837?
2. Try the rule with one sign: "yes, if there is no halogen atom". Which lines get a yes? Count the four fields: right yes, wrong yes, wrong no, right no.
3. Compute the share of right answers. Compare with step 1. Are you surprised?
4. Now choose at most three signs. Write your rule down in words *before* you count.
5. Count its four fields and its share. You may change the rule three times.
6. Write down what you expect for the new 218 substances: the same share, a better one or a worse one?
7. Turn the page and test your last rule on the second table. Do not change it any more.

**What you write down.** One rule in words, two sets of four fields, two shares.
:::

## The substances that you did not see {#sec:dgr-lab-new-ones}

| Halogen | Four neighbours | Nitrogen | Ring | Ready | Not ready |
| :--: | :--: | :--: | :--: | ---: | ---: |
| no | no | no | no | 25 | 5 |
| no | no | no | yes | 24 | 25 |
| no | no | yes | no | 7 | 12 |
| no | no | yes | yes | 8 | 40 |
| no | yes | no | no | 3 | 1 |
| no | yes | no | yes | 1 | 11 |
| no | yes | yes | no | 0 | 0 |
| no | yes | yes | yes | 0 | 4 |
| yes | no | no | no | 3 | 7 |
| yes | no | no | yes | 1 | 19 |
| yes | no | yes | no | 0 | 0 |
| yes | no | yes | yes | 0 | 6 |
| yes | yes | no | no | 0 | 5 |
| yes | yes | no | yes | 0 | 6 |
| yes | yes | yes | no | 0 | 3 |
| yes | yes | yes | yes | 0 | 2 |

::: figure fig:dgr-cards {fig=t3-08-three-hundred-cards width=1}
The 218 substances of the second table as a wall of dots, one for each. A full dot was ready, a ring was not. They stand in the order of the lines of the table. The four squares show the signs. *Cl* stands for any halogen, *4 C* for a carbon atom with four neighbours.
:::

## What we found {#sec:dgr-lab-found}

Cover this part until you have your two shares.

*Step 1.* 284 were ready and 553 were not. "Never" is right in 66.1 percent.

*Steps 2 and 3.* The first eight lines get a yes: 274 right and 383 wrong. Ten ready ones get a no. The share is $(274 + 170)/837 = 53.0$ percent. That is *worse* than "never". And yet a halogen atom is the best single reason for a no. The trouble is the other half of the rule. "No halogen" is no reason for a yes.

*Steps 4 and 5.* Here are some rules on the first table.

| Say yes, if there is no ... | Right yes | Wrong yes | Wrong no | Right no | Share |
| -------------------------------- | ---: | ---: | ---: | ---: | ---: |
| ring | 155 | 131 | 129 | 422 | 68.9 |
| four neighbours, ring | 153 | 86 | 131 | 467 | 74.1 |
| halogen, four neighbours, ring | 147 | 63 | 137 | 490 | 76.1 |
| halogen, four neighbours, nitrogen | 206 | 110 | 78 | 443 | 77.5 |

With these four signs nothing beats the last line. You can see why. In the big table only the first two lines have more ready ones than others, and the last rule says yes to these two.

*Step 7.* On the 218 new ones the last rule is right in 75.7 percent, and "never" in 67.0. So the gain is 9 in 100 and no longer 11.

## How sure is it? {#sec:dgr-lab-sure}

You chose your rule *because* it was good on the first table. A part of its luck belongs to that table and does not travel. This is why the 218 have to stay under your hand. Whoever looks at them, changes the rule and looks again has used them up.

The second table is small. If one rule gets 165 of 218 right and another one 160, this is no difference to build on. In a new draw of 218 substances the number would move by about six up or down.

And what the table does not know: the temperature, the place, the pieces. It has one answer for each formula, from jars with one kind of sludge. All that @sec:dgr-pass says about a single test is also true for a thousand of them.

## What you see, what the particles do, what the symbols say

**You see:** a table with yes and no. No substance has a name in it.

**The particles:** an enzyme meets a molecule. If a chlorine atom sits where a hydrogen atom should be, the enzyme does not fit, or it fits and cannot pull. Your rule is a rough picture of this meeting.

**The symbols:** right answers divided by all, and beside it the share of the lazy answer.
