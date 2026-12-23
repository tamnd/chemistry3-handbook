---
title: Paper and string
---

You have the card of @alg:gph-read, and you have seen the program obey it. Now build the graph with your hands. It takes a table, some circles of paper and a few short strings.

## Build what you hear {#sec:gph-lab}

**Not yet tested by a person.** We planned this lab on paper, and nobody has played it for us yet.

**The question.** One of you reads five lines aloud, and the other builds a molecule from them without seeing the text. Then you take strings away until each string is needed. Does the number of strings beside the table agree with $E - V + 1$?

Write down your guess before you begin: the largest number of rings among the five lines is ______.

:::: lab lab:gph-paper-and-string (One reads, one builds) {kind=activity kit=kitchen adult=true materials="paper 4 pieces, coin 1 piece"}

The game is for two people from ten years on. You need four sheets of paper, a pencil, scissors, some string or wool, and a table. It takes about 40 minutes. No substance is needed.

::: safety

- **Small child:** no child under six plays with the circles and the strings, and an adult stays in the room as long as they lie there. Small paper goes into the mouth quickly.
- **String:** no piece is longer than your hand. A long string can go round a neck. Nobody puts a string around a neck, an arm or a finger.
- **An adult** cuts the circles and the strings if you are under 14, and puts the scissors away before the game begins.
- **Count:** 8 circles, 10 strings and the coin or button of step 3 go onto the table. The same number goes back into an envelope at the end. A small child can choke on a coin or a button, so look on the floor, too.
- **Throw away:** the paper goes to the waste paper and the string to the household waste, or you keep both in the envelope, out of the reach of small children.
- **If something goes wrong:** press a clean cloth on a cut. If a cut is deep or does not stop bleeding, call the emergency number of your country. Write the number here before you start: ______

:::

**Get ready.**

1. The adult cuts 8 circles, about as wide as a glass. Number them from 1 to 8, and leave room for a letter. Write the letters with a pencil, so that you can use the circles again.
2. The adult cuts 10 pieces of string, each about 10 cm long.
3. Take a coin or a button as the finger. Draw two boxes on a sheet, one for the digit 1 and one for the digit 2. Take a second sheet for the pile.
4. Write these five lines on a card for the person who reads.

| Line | Text |
| -- | ---------- |
| 1 | `CCO` |
| 2 | `CC(C)O` |
| 3 | `C1CCCC1C` |
| 4 | `C1CC2CCC1C2` |
| 5 | `C1CC(C` |

**Play.**

5. One of you is the *line*. This person reads one sign and waits until the other says "next". The signs have names: "C", "bracket open", "bracket close", "one".
6. The other one is the *program*. This person puts down circles in the order of the numbers and follows @alg:gph-read. A bond is a string from one circle to another. Before each move, say the number of the rule.
7. When the line is over, look at the pile and at the two boxes. Are they empty?
8. Count the circles and the strings. Write them down.
9. Now take strings away, one at a time. A string may go only if all circles still hang together without it. Put it beside the table. Stop when each string is needed.
10. Change places after the third line. Collect all circles and strings before the next line begins.

| Line | Circles | Strings | Strings beside the table | $E - V + 1$ |
| -- | -- | -- | -- | -- |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

::::

::: figure fig:gph-lab-line {fig=f5-11-lab-line-to-model width=1}
Line 3 on the table after five signs and at its end. The coin is the finger, and circle 1 waits in the box of the digit 1.
:::

**What you should find.** Line 1 has 3 circles and 2 strings, and line 2 has 4 and 3. No string can go. Line 3 has 6 circles and 6 strings, and one string can go. Line 4 has 7 circles and 8 strings, and two can go.

Line 5 stops too early. A number lies on the pile, and a circle waits in the box of the digit 1. No rule was broken on the way, and still the line is wrong. You see it only at the end.

::: figure fig:gph-lab-strings {fig=f5-11-lab-string-and-rings width=1}
Line 4 on the table. Two strings lie beside it, and seven circles still hang together on six strings.
:::

**Look at yourself, too.** Look at line 4 before you take a string away. How many rings do you see, two or three? Push the circles into another shape. Did the number that you see change? The number of strings beside the table does not, and you can try it with other strings.

Did the person who built the molecule want to know what it is? You can do the whole game without knowing it.

**It did not work?** If a string is too much at the end, look at the closing bracket: the coin must go back to the circle on the top of the pile. If a string is missing, a digit was forgotten. The second `1` puts down a string even though no new circle comes.

**Change one thing.** Draw any molecule on a card, with one or two rings, and write a line for it. Read it to the other person. Then compare what lies on the table with your drawing. Does it look the same? If not, are the neighbours the same?
