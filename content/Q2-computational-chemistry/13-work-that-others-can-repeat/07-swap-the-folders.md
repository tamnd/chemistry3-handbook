---
title: Swap the folders
---

**An activity on paper.** It takes about 40 minutes for the folder and 20 for the test. You need another person, or a week of patience. No person has tried it for us yet.

## The question

You know how you got your number. Can somebody else get it, if he may read all and ask nothing?

::: lab lab:aga-swap-the-folders (A stranger in the next chair) {kind=activity materials=none}

You need paper, a pencil and an envelope. The envelope is the folder.

**Before you start.** Write down your guess. How many questions will the stranger have?

**Make the folder.**

1. *Choose* a small result that you got by hand in this volume. It should have five to ten numbers in the input and one number at the end. The four errors of one kind of molecule in @lab:err-errors-by-kind are a good size.
2. *Compute* it again on a clean sheet. This sheet is your raw output. Write down every step, also a wrong one. Strike a wrong line through once, so that one can still read it.
3. *Write the input* on a second sheet: the numbers, their units, and where they come from.
4. *Write the versions* on a third sheet. For work by hand that is the edition of the book, the page, the kind of calculator, and your rule for rounding.
5. *Write the table* on a fourth sheet, with the result.
6. *Write the first page*: the question, the answer in one line, the list of the sheets, and what the stranger shall do.
7. *Number the sheets*, and write on the first page how many there are. This is your list. Then close the envelope.

**The test.**

1. Give the envelope to the other person, and take his. If you are by yourself, put it away for a week. By then you will be a stranger to it.
2. The stranger gets the number again from the input. He must not ask. If he does not know how to go on, he writes the question on the sheet of @fig:aga-lab-sheet, makes a guess, and goes on.
3. He compares his number with the table.

**After the test.** Read the questions together. Each one is a hole. Write beside it on which sheet the answer should stand, and mend the folder.

:::

::: figure fig:aga-lab-sheet {fig=q2-13-lab-swap-the-folders width=1}
The sheet for the stranger. The two lines that are filled in are examples of ours.
:::

## Compare

We have no numbers from a class, so we can only tell you what we expect.

*The number is off in the last digit.* This will be common, and the cause is the rounding. One person rounds after each step and the other one at the end. Look at the third sheet: is the rule there, and does it say *when* to round?

*The sign is turned.* "Error" can be computed minus measured or the other way round. It is one short line in the input, and it is missing because it was in your head.

*The number is right, and there are still questions.* These are the most useful ones. The stranger guessed, and he guessed well. The next one may not.

*There are no questions at all.* Then look at the time. Did he compute the number, or did he read it in the table? Next time leave the table out of the envelope, and put it into a second one.

**If you have nobody and no time.** The folder `broken` in `examples/Q2/folder/testdata` waits for you. Be the stranger, and write down your questions before you let the program look.
