---
title: Signs in a Formula
---

A chemist draws a molecule that nobody has ever made. There is no jar, no river and no curve yet. Can the drawing tell something about the end?

It can, a little. In this section we find out how much a little is.

## Places to begin, places that stop {#sec:dgr-begin-and-stop}

Think of a microbe again as somebody with a box of tools. The tools were made in the course of a long history for leaves, wood, fat and meat. So a molecule is easy when it looks like food, and hard when it looks like nothing that has ever fallen into a river.

::: figure fig:dgr-signs {fig=t3-08-signs-in-a-formula width=1}
Five signs, each on one small molecule. Two of them help, and three of them stop the work.
:::

*Life can begin* at these places.

- *An ester.* Water and a common enzyme cut it into an acid and an alcohol. Fats are esters, so the tool is everywhere.
- *A free end of a straight chain.* It is eaten in bites of two (@sec:dgr-why-a-branch).
- *An oxygen atom that is there already,* as in an alcohol or an acid. The first step of the work is mostly to put oxygen on. Here somebody has done it.

*The work stops or slows down* at these.

- *A halogen atom.* The bond of fluorine to carbon is the extreme case, and few enzymes can open it (@sec:pop-strong-bonds).
- *A carbon atom with four carbon neighbours.* There is no hydrogen on it, and no room for a tool.
- *A nitro group on a ring,* or several rings together. Enzymes that open a ring like it rich in electrons. A nitro group draws electrons away.

These are reasons, and reasons are cheap. Do the numbers agree?

## A thousand answers {#sec:dgr-five-signs}

A group in Milan collected the results of such tests from a Japanese institute and put 1055 substances into a table [@mansouri2013; @ucibiodeg2013]. For each there is a list of numbers that a program counted in the formula, and one word: ready or not ready. The names are not in it. We took the table and counted.

First the whole: 356 of 1055 were ready. That is 34 percent. So the common answer is *no*.

| Sign in the formula | How many have it | Ready with it | Ready without it |
| -------------------------------- | ---: | ---: | ---: |
| a halogen atom | 232 | 6.0 percent | 41.6 percent |
| a carbon with four carbon neighbours | 149 | 6.7 percent | 38.2 percent |
| a nitro group on a ring | 63 | 3.2 percent | 35.7 percent |
| an ester on a benzene ring | 30 | 73.3 percent | 32.6 percent |
| no ring at all | 357 | 54.1 percent | 23.4 percent |

::: figure fig:dgr-with-and-without {fig=t3-08-with-and-without width=1}
The table as bars. The line in the middle is the share of all 1055. A sign is worth something when its two bars lie far apart.
:::

Look back at your guess for the 100 substances with a halogen atom. It is 6.

The three stops are strong. An ester on a ring helps much, but only 30 substances have one, so the number is shaky. To have no ring helps, but it is far from a promise: nearly one half fails all the same.

## A rule on trial {#sec:dgr-rule}

Now put the signs together. Say *yes*, "this one will be ready", if the formula has

- no halogen atom,
- no carbon atom with four carbon neighbours,
- no nitro group on a ring,
- at least one oxygen atom,
- at most one ring.

In all other cases say *no*. We ask this rule about all 1055 substances and compare with the test.

::: figure fig:dgr-trial {fig=t3-08-rule-on-trial width=1}
The rule on trial. Each dot is one substance. The dots on the diagonal from top left to bottom right are right answers.
:::

::: example ex:dgr-rule-on-trial (How good is the rule?)
The rule says yes 387 times, and 263 of these were ready. How often is it right, and is it better than no rule at all?

*Fill the four fields.* Wrong yes: $387 - 263 = 124$. Ready ones that got a no: $356 - 263 = 93$. The rest are right noes: $1055 - 263 - 124 - 93 = 575$.

*Right answers.*
$$ \frac{263 + 575}{1055} = 0.794 $$

*No rule at all.* Somebody who says "no" each time, without a look, is right $699/1055 = 66.3$ percent of the time.

*Look back.* The rule is right in 79 of 100 cases, and the lazy answer in 66. So the gain is 13 in 100, and not 79. Such a share is only worth something *beside the lazy answer*.
:::

What does this mean for a designer? When the rule says yes, it is right in 263 of 387 cases, about two in three. That is no proof, but it is twice as many as the one in three of the whole table. When it says no, it is right in 575 of 668 cases. So a rule can help you to choose which of twenty drawings you make first. It cannot stand in for the test.

Two warnings. The table has the substances that somebody wanted to test in Japan, and not all substances. And a sign is not a cause. A rule that finds a pattern in one table has to be tried on another one. The data lab at the end of the chapter does this.

::: check chk:dgr-use-the-rule
Look at the six molecules in @fig:dgr-use-the-rule.

1. What does the rule say for each of them? Name the sign that decides.
2. Number 5 was tested. After 28 days nothing had been used up [@epamtbe2007]. Which of the four fields does it go into?
3. Which place in number 5 does our rule not see?
:::

::: figure fig:dgr-use-the-rule {fig=t3-08-check-use-the-rule width=1}
Six molecules for the rule of @sec:dgr-rule.
:::
