---
title: Fifteen minutes of silence
---

You will do two things now. First you make the figure of the paper again with your own hands. Then you give it away, and you do the hardest thing that a person can do who knows the answer: you say nothing.

## The figure is yours {#sec:onc-milestone}

This is the last milestone of the volume. You need a computer with Go for it, and the repository of this book. If you have no computer, do the steps 2 and 3 with a pencil. They need only the lines that are printed here.

::: lab lab:onc-one-command (Figure 2 of a paper, made again) {kind=data data=frere-enzyme}
**A lab at the computer or on paper.** You work with readings that were made years ago, and with nothing else. **Not yet tested by a person.** The outputs were made by our own run.

1. Look at `data/P4/frere-enzyme`. Which files did the instrument make, which ones did a person write, and which one is a list of checksums? Compute the checksum of `extract/readings.csv` with the command of your own computer (@sec:onc-can-say), and compare the first eight signs with 681c1c51.
2. Choose a run. Here is run 1003: the absorbance at the end is 1.22, and these are three of its readings.

| time in s | 0 | 48 | 51 |
| -- | --: | --: | --: |
| absorbance | 0.2678 | 0.5154 | 0.5301 |

   Compute the dye at the start, what is left after 48.9 seconds, the mean rate in µmol/L per minute, and $\ln(\text{start}/\text{left})$ per minute.
3. Find run 1003 in the table `rates.csv` below, and check your numbers. Then lay the dot into plot A and into plot C of @fig:onc-paper with a pencil. Does it lie on the curve?
4. Give the one command, `go run ./F5/cmd/13-rebuild`, in the folder `examples`. Compare your screen with @ex:onc-frere, and the first signs of your five files with the list below.
5. Take one of the results away: delete `made/table.txt`. Then give the command again. Is everything back?
6. Change one thing that is yours: another seed, or another number of readings that you leave out. Write down first what you expect. Then write a step into your history, with a sentence.
:::

The table that you need for step 3 has one line for each run. These are six of them.

```text
run,line,start_uM,rate_uM_per_min,log_per_min
201,18,10.91,7.06,0.920
403,179,22.00,11.77,0.703
602,245,35.37,15.81,0.556
801,313,54.27,18.91,0.410
1002,378,67.09,22.17,0.385
1003,400,63.48,20.61,0.377
```

And this is the list for step 4, with the first eight of the 64 signs.

```text
9702200f  rates.csv
b141a5d7  rate.svg
98f9e113  straight.svg
41372758  whole.svg
80ad16f9  table.txt
```

::: figure fig:onc-lab-page {fig=f5-13-lab-rebuild-page width=1}
What you should see at the end: the constants on the screen, the five files, and the first signs of their checksums.
:::

*It did not work?* If the program does not find the readings, you stand in another folder: `examples` is the right one. If a checksum of your results is another one, do not throw them away. Look first at `table.txt`. If the constants are the same, only a digit or a line end differs, and you have found something that belongs into @sec:onc-other-machine. Tell us which computer it was.

*What does it show?* That the way from the readings to the two constants is the one that is written down. It does not show that the enzyme has these constants. The same readings lie under the paper and under your screen.

## The friend and the clock {#sec:onc-friend}

**Not yet tested by a person.** Nobody has done this lab yet. You will be the first to know how long fifteen minutes are.

:::: lab lab:onc-a-stranger-types-it (A stranger types it) {kind=activity kit=kitchen adult=true materials="paper 2 pieces"}

You need a friend who is ten years old or more, a computer that is not yours, a clock, two sheets of paper and a pencil. The folder of this chapter will do. A folder of your own is better, for example the one with your cup from @lab:cur-cup-for-an-hour. If you have no second computer, play it on paper: print the first page and the list of the files, and let the friend say what he would do. It takes half an hour.

::: safety

- **Cable and cup:** no drink stands on the table with the computer. The cable runs where nobody walks.
- **Password:** each of you types a password only by himself, and the other one looks away. Do not send the folder to anybody whom you do not know. If you are under 14, an adult of the house says yes before you copy anything onto a computer.
- **Eyes and back:** after the fifteen minutes both of you stand up and look out of the window for a while.
- **Small child:** no child under six is at the table with the pencil and the cable.
- **Throw away:** the sheets go to the waste paper, if you do not keep them with the notebook.
- **If something goes wrong:** pull no hot or smoking plug with the bare hand. Leave the room and take everybody with you, call an adult, and call the emergency number of your country. Write the number here before you start: ______

:::

**Get ready.**

1. Write on the first sheet: *We test the folder and not you. Each question that you have is a mistake of mine. You can stop at any time.* Read it aloud to your friend, and mean it.
2. Give the folder, and nothing else. Do not open it for the friend. Do not say what is in it.
3. Say what the friend should reach: "Make the results, and tell me the number for $K_\mathrm{M}$."

**Sit still.**

4. Start the clock. Sit where you see the screen and cannot reach the keys.
5. Write down each question, word for word, and the minute. Also write down each place where the friend stops for longer than you like. Do not answer. Say: "I write it down."
6. After fifteen minutes the clock ends the test, also in the middle of a step. Now you may talk.

**Afterwards.**

7. Say thank you.
8. Go through your sheet. For each question write one line for the first page, or change one name. Then ask the friend to read the new page, and to say only which questions are gone.

::::

It is quiet in the room, and you will find it hard. In the third minute the friend reads the wrong file, and your hand moves by itself. Leave it on the table. Each word that you say now is a word that the next stranger will not hear.

**What we expect.** We have no numbers here, since nobody has done it yet. From what is known about other people's folders, we would expect that the first question comes in the first two minutes, that it is about something you thought too simple to write down, and that the page grows by three to six lines.

**Think about it.** Which question surprised you most? Was there one that you could not answer yourself? And would you have found it by reading your page once more?

::: check chk:fifteen-minutes-of-silence
1. In step 5 of @lab:onc-one-command you deleted a result. Why was this no risk, and what would have been one?
2. Your friend asks after four minutes: "Which of the two files called `run` is it?" Which line or which name do you change?
3. Why should you not test the page a second time with the same friend and the same clock?
4. The friend reaches the number in three minutes, without a question. Is your folder perfect?
:::

Go back to the start of the chapter. A stranger types the command. For this folder you know the answer now.
