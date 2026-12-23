---
title: A history that nobody has to remember
---

On Tuesday your program printed a turnover of 918 per second for the enzyme. On Friday it prints 838. You did not touch the fit in between. You are nearly sure. You changed the colour of the dots, wrote a page, and there was something on Wednesday morning, before the seminar. What was it?

## Steps on a string {#sec:onc-beads}

Your memory is not made for this. It keeps the seminar and drops the line that you changed at ten to ten. So let the machine keep it. The idea is old, and you can do it with paper: when a piece of work is done, put a copy of the whole folder into an envelope, write the day and one sentence on it, and lay it on the pile. Never open the old envelopes to change something. Go on in the folder.

::: figure fig:onc-beads {fig=f5-13-history-as-beads width=1}
A history: each bead is the whole folder at one moment, with a day and a sentence. This one is invented, and its ten steps are the ones of this section.
:::

A program can do this with no paper, and it does two things more. It compares two envelopes and shows you which lines are different. And it brings back any old one in a second.

This is called **version control**. A *version* is the state of the folder at one step. The program that most people use for it is called *Git*. Linus Torvalds began to write it in April 2005, because the people who write Linux together needed one, and after a few days it already kept its own history [@wikipediagit2026]. It works in any folder of your disk, needs no network, and costs nothing.

You need few words of it. They are typed in the folder of the project.

| What you type | What it does |
| ---------------------------- | -------------------------------------------------- |
| `git init` | begins a history in this folder |
| `git add .` | takes all changed files for the next step |
| `git commit -m "one sentence"` | makes the step, with the day and your sentence |
| `git log --oneline` | shows all steps, the newest at the top |
| `git diff` | shows the lines that you changed since the last step |
| `git show cc08dc3` | shows what one old step had changed |

The strange word in the last row is the name of a step. Where it comes from is the subject of @sec:onc-one-character. Here is the history of @fig:onc-beads as Git prints it.

```text
$ git log --oneline
c2f61fa a better word in the first page
d247c71 grey dots in place of red ones
52144cb first page: what each folder holds
cc08dc3 leave out the first reading of each run
375be3d the numbers of the paper beside ours
209d3c9 the seed stands on the command line
e7702eb draw whole runs again, 300 times
2132ad6 larger dots in the plots
812765e words and units on both axes
35bbe10 fit the law of the whole run to all 18 runs
```

Read it from the bottom. Can you follow the work? You were not there, and still you know nearly everything that happened in these four days.

## A sentence for each step {#sec:onc-sentence}

You can follow it because of the sentences. The same history could also say `changes`, `changes`, `fix`, `new`, `fix 2`, `Wednesday`. All steps would still be there, and nobody would find anything.

::: figure fig:onc-sentence {fig=f5-13-good-sentence-bad-sentence width=1}
Three steps, each with a sentence that helps nobody and with one that helps.
:::

What makes the right column of @fig:onc-sentence better? Each sentence says what changed in the *work* and not in the file. That a line was changed, the machine knows by itself. Why it was changed, only you know, and only today. So finish this line in your head: "After this step the folder will ...". And if you need the word "and" for it, you may have two steps there.

How large should a step be? One thought. The label on the axis is one step. The other constant for the dye is another one, also if both took only a minute. The reason comes in the next section, when you must find the bad one.

## Find the day {#sec:onc-find-the-day}

Back to the 838. There are ten steps, and you know that step 1 printed 918. You also know that step 10 prints 838. Somewhere in between a step has changed the number. How do you find it?

You could go through all of them from the bottom. That takes up to nine looks, and each look means that you bring back an old folder and run the program. With a thousand steps nobody would do it. Now think of how you look for a word in a printed dictionary. You open it in the middle.

::: example ex:onc-find-the-day (Ten steps, four looks)
Look at step 5, in the middle. It prints 918. So steps 1 to 5 are all good, and the bad one is among the last five. You have looked once, and half of the pile is gone.

The middle of 6 to 10 is 8. It prints 838. So the first bad step is 6, 7 or 8. Look at 7: 838 again. Then only 6 is left to look at. It prints 918. So the number changed in step 7.

A program that does the same prints this:

```text
$ go run ./F5/cmd/13-day
step 5: k_cat = 918
step 8: k_cat = 838
step 7: k_cat = 838
step 6: k_cat = 918
the number changed in step 7 and it took 4 looks
10 steps: 4 looks
100 steps: 7 looks
1000 steps: 10 looks
1000000 steps: 20 looks
```
:::

::: figure fig:onc-find-the-day {fig=f5-13-find-the-day width=1 interactive=find-the-day}
Halving a history of ten steps. Grey steps are out of the question. On the site you choose where to look and which step is the bad one.
:::

Go through @fig:onc-find-the-day with a finger, and then read the function that does it.

```go file=examples/F5/rebuild/day.go region=day
// FirstBad looks for the first bad one of n steps by halving, if all later ones are bad.
// It gives this step, and the steps at which it looked.
func FirstBad(n int, good func(step int) bool) (int, []int) {
    first, last := 1, n
    looks := []int{}
    for first < last {
        middle := (first + last) / 2
        looks = append(looks, middle)
        if good(middle) {
            first = middle + 1
        } else {
            last = middle
        }
    }
    return first, looks
}
```

`first` and `last` are the two ends of what is still in question. At the start they are 1 and 10. The middle is 5, because a division of whole numbers drops the half. Step 5 is good, so `first` becomes 6. Step 8 is bad. It may be the first bad one, so `last` becomes 8 and not 7. When both ends meet, one step is left. The whole program is in the folder `examples/F5/rebuild` of the repository of this book, and the commands of this chapter are typed in the folder `examples`.

You know this halving from the computation of a pH (@sec:eqc-one-answer). There it looked for a place where a curve goes through zero. Here it looks for a day.

There is one thing that you must be able to say at each look: good or bad. In our case it is one comparison, `near.Near(k, 918, 0.01)`, the function from @sec:tst-near. A test is what makes a history useful. And the halving trusts that there is *one* change from good to bad. If the number was right, then wrong, then right and wrong again, it finds one of the changes and does not tell you that there are more.

So step 7 it is, Wednesday, 9:50: "leave out the first reading of each run". Is that a bad idea? No. The first reading comes a few seconds after the mixing, and it can be a poor one. But look at what the step did. It left out the reading and let the clock run on. So each run began at 3 seconds with an amount of dye that the law takes for the start, at zero. All runs look slower than they were.

::: figure fig:onc-what-changed {fig=f5-13-what-changed width=1}
The repair, as `git diff` shows it. A line with a minus was taken out, a line with a plus was put in. The other lines are there so that you find the place.
:::

The repair in @fig:onc-what-changed sets the clock back, and it is step 11. Now the program prints 911. Not 918? No: leaving out the first reading is a choice, and it moves the constant by 7 per second. The uncertainty from the bags is 39. So this choice may be made, but it must be said, and now it is said, with a day and a sentence.

## Two people, one line {#sec:onc-two-people}

Now you are two. An helps you. Each of you has a copy of the folder with its history, and both of you work. In the evening the two histories are put together. If An wrote on the first page and you changed a plot, there is nothing to decide, and the program lays both changes into one folder. But what if both of you changed the same line?

::: figure fig:onc-two-people {fig=f5-13-two-people-one-line width=1}
Two changes of one line. The program does not choose. It writes both into the file and asks. The two people and their numbers are invented.
:::

This is what stands in the file afterwards:

```text
<<<<<<< HEAD
dye := (end - absorbance) / 0.015 // per µmol/L
=======
dye := (end - absorbance) / 0.0159
>>>>>>> an
```

The upper line is yours: you wrote the unit beside the constant. The lower one is An's: another book gives 0.0159, she says. In a shared folder without a history the one who saves last wins, and the other one never learns of it. Here the program stops and says *conflict*. It is an ugly word for a good thing. Two people have to talk about a constant.

And it is worth talking. With 0.0159 the turnover comes out as 866 per second and not as 918, since each change of the absorbance then means less dye. Which one is right for this light and this solution? The authors of the runs say 0.015. An asks where the other book has its number from. Then one of them mends the line, keeps the unit, and makes a step with a sentence on *why*.

## What does not belong in there {#sec:onc-never}

A history forgets nothing. That is its purpose, and sometimes it is a trouble. If you put a password into step 12 and take it out in step 13, then it is gone from the folder, and it is still in step 12. Everybody who gets the history gets the password.

::: figure fig:onc-never {fig=f5-13-never-in-the-history width=1}
Three things that never go into a history, and where they go.
:::

- *Secrets.* Passwords stay outside of the folder. If one has slipped in, it is no use to hide it. Make a new password.
- *People.* Names of patients, addresses, anything that a person told you and not the world. Such data have their own rules and their own locked places, and a number in the place of a name is often not enough to hide who it was.
- *Large raw files.* The archive of our enzyme has 136 megabytes. A history keeps each version of each file, so it would swell. Put the raw data into an archive, and put the address and the checksum into the history. How a checksum helps here comes next.

And the made files? They can stay out as well, by @law:onc-made-files. A small text file in the folder, `.gitignore`, has the names of what the history should not see. Ours has one line for the results: `/made/`.

::: figure fig:onc-check-history {fig=f5-13-check-history width=1}
For the check: a history of twelve steps for the fit of a melting curve. The rings show at which steps somebody has looked. It is invented.
:::

::: check chk:a-history-that-nobody-has-to-remember
1. Look at @fig:onc-check-history. In which steps can the number have changed? Where do you look next?
2. Write a good sentence for this step: in the program that reads the balance, somebody replaced a comma by a point before the numbers are read.
3. A file with a password was added in step 4 and deleted in step 6. In step 20 you give the folder to a friend, with its history. What must you do before?
4. You and a friend changed the same line, and both changes are right. What does the program do, and what do you do?
:::

You can now go back to any day. But there was a strange word in front of each step, `cc08dc3`. It is a number for a whole folder, and the program computed it. How can a folder have a number?
