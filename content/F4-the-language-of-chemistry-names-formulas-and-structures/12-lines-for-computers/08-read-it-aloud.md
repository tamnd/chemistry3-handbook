---
title: Read It Aloud
---

**Not yet tested by a person.** A program read all lines of this lab and drew them. Nobody has played the game with them yet.

## The question

The first page said that a voice can carry a molecule. Does it work with your voice, and with a friend who has read only the first three sections? There are twelve lines, from three atoms to 21. Write down two guesses. How many of the twelve drawings will be right? And if one sign gets lost on the way, how often will the listener notice?

::: lab lab:smi-phone (Twelve molecules by voice) {kind=home kit=kitchen materials=none}

Take three quarters of an hour and two other people. You need this page, some sheets of paper, three pens, and two chairs that stand back to back.

::: safety

- **On the table:** there is paper and nothing else. The substances in the list stay words on a page, and you need none of them. Paper needs no safety glasses. Keep them for every lab in which something can splash or break.
- **Throw away:** the sheets go into the waste paper.
- **If something goes wrong:** wash a paper cut with water and put a plaster on it. For anything worse call an adult, or the emergency number of your country.

:::

**Your work.**

1. Sit back to back. The *speaker* has the first table. The *drawer* has paper and may look at @def:smi-smiles and @def:smi-ring-number. The *namer* has the second table and does not see the first.
2. Agree on the words. A large letter is its name, a small one is "small c". Then there are "open", "close", "equals", and the digits. Nothing else may be said.
3. The speaker reads line 1, one sign in each second. The drawer draws while listening. Questions are not allowed, but "again" is.
4. The namer takes the drawing, counts the atoms with their hydrogens, and finds the name in the second table.
5. Go through all twelve lines. Change the roles after each four.
6. *One sign lost.* Now the speaker chooses a line, leaves out one sign in secret, and reads the rest. The drawer says one of two things: "this breaks" or "this is a molecule". Do this ten times and keep a count of both.

*With nobody to call.* Copy the twelve lines today onto a sheet without the names, and put the book away. Tomorrow draw them from your sheet, find the names, and only then open the book. For step 6, cover one sign of each line with a strip of paper.

:::

| No. | Speaker | No. | Speaker |
| --- | ------------------ | --- | ---------------------------------- |
| 1 | `OCC` | 7 | `O=CC=Cc1ccccc1` |
| 2 | `CC(=O)C` | 8 | `COc1cc(C=O)ccc1O` |
| 3 | `NC(=O)N` | 9 | `CC(=O)Nc1ccc(O)cc1` |
| 4 | `OC(=O)C` | 10 | `OC(=O)CC(O)(C(=O)O)CC(=O)O` |
| 5 | `OCC(O)CO` | 11 | `CC(C)Cc1ccc(cc1)C(C)C(=O)O` |
| 6 | `CC(O)C(=O)O` | 12 | `CC1=C(C(C)(C)CCC1)C=CC(C)=CC=CC(C)=CCO` |

| Namer | Formula | Namer | Formula |
| ----------------- | ------------- | ----------------- | ------------- |
| acetic acid | $\ce{C2H4O2}$ | glycerol | $\ce{C3H8O3}$ |
| acetone | $\ce{C3H6O}$ | ibuprofen | $\ce{C13H18O2}$ |
| cinnamaldehyde | $\ce{C9H8O}$ | lactic acid | $\ce{C3H6O3}$ |
| citric acid | $\ce{C6H8O7}$ | paracetamol | $\ce{C8H9NO2}$ |
| ethanol | $\ce{C2H6O}$ | urea | $\ce{CH4N2O}$ |
| | | vanillin | $\ce{C8H8O3}$ |
| | | vitamin A | $\ce{C20H30O}$ |

## Compare

Play first. Then lay your drawings next to @fig:smi-phone-drawings. Yours may be turned, bent or mirrored on the page. Compare neighbours and not shapes.

::: figure fig:smi-phone-drawings {fig=f4-12-phone-twelve-drawings width=1}
The twelve molecules. The numbers are those of the lines.
:::

- **The namer has it easy.** The twelve formulas are all different, so a correct count finds the name even when a group sits at a wrong place. A drawing of vanillin with $\ce{OH}$ and $\ce{OCH3}$ exchanged gets the name vanillin and is another substance. Look for this in lines 8, 9 and 11.
- **Rings cost attention.** In the lines 1 to 6 you can forget each atom after its neighbour is drawn. From line 7 on, somebody has to remember where the number 1 was. If your mistakes begin there, write a small 1 at the open end of your drawing.
- **Brackets in brackets.** Line 10 has a carbon with four neighbours, and one side trip follows the other. Line 12 has a side trip inside a side trip. If the drawer lost the way there, did the speaker make a stop after "close"? A line has no stops, and a voice needs them.
- **The lost sign.** The twelve lines have 181 signs together. Our program left out each of them, one at a time. In 116 cases the rest cannot be read at all. In 65 cases it is a correct line for another molecule, and nobody will notice. So about one lost sign in three is silent.

Which signs are silent? The program counted this too:

| Sign that is lost | Cases | The line breaks | Another molecule |
| -------------------- | ------ | ------ | ------ |
| a bracket | 46 | 46 | 0 |
| a digit | 10 | 10 | 0 |
| a small letter | 24 | 24 | 0 |
| `=` | 17 | 0 | 17 |
| a large letter | 84 | 36 | 48 |

Brackets and digits come in pairs, and a ring of small letters has a fixed size, so a loss leaves a hole. A lost `=` leaves none. Hydrogens fill the place, and the molecule looks healthy. Did the ten trials of step 6 give you about one silent loss in three? With only ten trials, anything from one to six is no surprise.

And what would help the friend on the phone? You could say the formula at the end. It finds each of the 65 silent losses, because a lost letter or a lost `=` always changes it.

## Change one thing

- Read line 1 backward, and you still have ethanol. Now read line 5 backward, with "open" and "close" exchanged. Which molecule comes out, and why is it not glycerol?
- Make a longer alphabet: one word for a whole benzene ring, one for $\ce{COOH}$. How many words do you save in line 11? What do you lose?
- Play with the names in place of the lines. Which of the twelve could your friend draw from the systematic name of Chapters 8 to 10?
