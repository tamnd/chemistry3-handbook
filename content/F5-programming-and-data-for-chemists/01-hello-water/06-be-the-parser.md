---
title: Be the parser
---

You have read the six rules, and they look easy. Now be the machine for half an hour. It is the best way to find out what the rules do not say.

## The slit and the saucers {#sec:hlo-lab}

**Not yet tested by a person.** We planned this lab on paper, and nobody has played it for us yet.

**The question.** Six labels wait on strips of paper. The rules of @alg:hlo-parse should turn each into a list of atoms. Which strip is the first one where no rule fits any more?

Write down your guess before you begin: strip number ______.

:::: lab lab:hlo-be-the-parser (One reads, one obeys) {kind=activity kit=kitchen adult=true materials="paper 5 pieces"}

The game is for two people from ten years on. If nobody is there to play with, you pull the strip yourself and take care not to look ahead. You need five sheets of paper, a pencil, scissors, and three saucers that nobody will miss, or three sheets of paper in their place. It takes about 40 minutes. No substance is needed. The formulas are only words on paper.

::: safety

- **Small child:** no child under six plays with the strips and the slips, and an adult stays in the room as long as they lie there. Small paper goes into the mouth quickly. Count the slips at the end.
- **An adult** cuts the strips and the slit if you are under 14, and puts the scissors away before the game begins.
- **Saucers can break.** Put them in the middle of the table. If one breaks, an adult picks up the pieces with a brush and a pan, and nobody walks there with bare feet until it is done.
- **Throw away:** all the paper goes to the waste paper.
- **If something goes wrong:** press a clean cloth on a cut. If a cut is deep or does not stop bleeding, call the emergency number of your country. Write the number here before you start: ______

:::

**Get ready.**

1. Write the six formulas on six strips, one character in each box, and all boxes of the same width. A small letter gets a box of its own, and so does each digit.

| Strip | Formula |
| -- | ---------------- |
| 1 | `CO2` |
| 2 | `Al(OH)3` |
| 3 | `Mg(HCO3)2` |
| 4 | `((CH3)3Si)2O` |
| 5 | `Na2SO4·10H2O` |
| 6 | `Ca(OH2` |

2. The adult cuts a slit into a sheet, as wide as one box. Lay the strip under it, so that one character can be seen.
3. Copy the six rules onto a card, and tear one sheet into thirty slips.

**Play.**

4. One of you is the *strip*. This person knows the formula, pulls the strip on by one box when the other says "next", and says nothing else. A box that is gone does not come back.
5. The other one is the *program*. This person looks at the slit and follows the card. A saucer is a list. What stands on a list is written on slips that lie in the saucer. Before you touch a saucer, say the number of the rule that allows it.
6. If you need to know whether a small letter or a digit comes next, you may say "next" and look. That is allowed. To say "I know this one, it is hydroxide" is not.
7. If no rule fits, stop. Write down the strip, the place and the character. Then the next strip.
8. Change places after the third strip.

| Strip | What lies in the last saucer | Stopped at place | Because |
| -- | ---------------- | -- | ---------------- |
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |

::::

::: figure fig:hlo-lab-cards {fig=f5-01-lab-cards width=1}
The table in the middle of strip 2. The lower saucer has Al 1, the upper one O 1, and the slit shows the next character.
:::

@fig:hlo-lab-cards shows the table in the middle of a game, and @fig:hlo-lab-table shows how strip 2 goes, if every step names its rule.

::: figure fig:hlo-lab-table {fig=f5-01-lab-parser-table width=1}
A filled table for $\ce{Al(OH)3}$. The third column has the numbers of the rules.
:::

**What you should find.** The first four strips work. Strip 1 gives C 1 and O 2. Strip 2 gives Al 1, O 3, H 3. Strip 3 gives Mg 1, H 2, C 2, O 6. Strip 4 gives C 6, H 18, Si 2, O 1, and you need all three saucers for it. At strip 5 you are stuck at place 7, because no rule has a word about the dot. Strip 6 is different. A rule fits each of its characters. But when the strip is over, two saucers stand on the table and not one, and at the end there should be one. That stands under the rules in @alg:hlo-parse, and not on your card.

So a set of rules can fail in two ways. It meets something that it does not know, or it comes to its end and something is left over. A good program watches for both.

**Look at yourself, too.** Did you double or triple a list without a rule, because you know what a hydroxide is? Did you want to say "ah, a bracket is missing" at place 3 of strip 6? At place 3 nobody can know that. It is easy to help the rules without noticing it. A computer never does.

**It did not work?** If a count comes out too small, look at the closing bracket: rule 6 takes *all* slips of the top saucer, not only the last one. If you lost your way in strip 4, say the number of saucers aloud after each bracket: two, three, two, one.

**Change one thing.** Write a seventh rule for the dot, so that strip 5 works. Then let the other person try it with `CuSO4·5H2O`, without any help from you. Your rule is good when it works for a person who has not talked to you. (@sec:hlo-number-in-front has our rule.)
