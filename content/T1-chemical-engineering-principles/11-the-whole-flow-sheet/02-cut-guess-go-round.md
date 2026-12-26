---
title: Cut, guess, go round
---

You stand in the shower of a strange hotel. How far must you turn the tap? You cannot know. So you turn it somewhere, wait, and feel. Then you turn it again, and this time you are not guessing any more. The water has told you something.

Now do the same with a flow sheet. We take the loop of Chapter 5, because there you know the end. A method that you want to trust should first be tried where the answer is known.

## Two numbers at one place {#sec:wfs-two-numbers}

::: figure fig:wfs-cut-and-guess {fig=t1-11-cut-and-guess width=1 interactive=wfs-go-round-by-hand}
The loop, cut open at stream 7. At one end of the cut stands your guess, and at the other end what the plant makes of it. In the moving version you set the first guess and go round, one round at a time.
:::

The cut has two ends (@fig:wfs-cut-and-guess). At the one end you write what you *guess*. At the other end arrives what the plant *makes* of your guess. In the real pipe there is only one stream, so the two numbers must be the same. As long as they are not, your guess was wrong. But the number that arrives is a better guess than yours, so you carry it over to the other side and go round again.

Here are the rules of the plant, the same as in @ex:rec-loop. In each round 100 mol of fresh gas come in: 99 mol of reactants, which are nitrogen and hydrogen as one to three, and 1 mol of argon. A fifth of the reactants becomes ammonia, and all ammonia is taken out. Of the gas that is left, 1 part of 40 leaves the plant. The rest goes back.

::: example ex:wfs-rounds (Round by round from an empty loop)
*The question.* You guess that nothing comes back. What does the plant make of it, and where does it lead?

*Round 1.* Guess: 0 mol of reactants, 0 mol of argon.

1. Mix: $99 + 0 = 99$ mol of reactants and $1 + 0 = 1$ mol of argon.
2. React: four fifths are left, $0.8 \times 99 = 79.2$ mol. The argon stays 1 mol.
3. Take out the ammonia: the 19.8 mol that are gone have made 9.9 mol of it.
4. Split: 39 parts of 40 go back, $0.975 \times 79.2 = 77.2$ mol of reactants and 0.975 mol of argon.

You guessed 0 and got 77.2. That is a poor match, and it is a good start.

*Round 2.* Guess: 77.2 and 0.975 mol. The mixture has 176.2 and 1.975 mol. Go through the same four lines, and you get 137.5 and 1.93 mol.

*And on.*

| Round | Reactants guessed, mol | Reactants that come back, mol | Argon that comes back, mol | Ammonia, mol |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 77.2 | 0.98 | 9.9 |
| 2 | 77.2 | 137.5 | 1.93 | 17.6 |
| 3 | 137.5 | 184.4 | 2.85 | 23.6 |
| 5 | 221.1 | 249.7 | 4.64 | 32.0 |
| 10 | 313.5 | 321.7 | 8.72 | 41.2 |
| 20 | 347.9 | 348.6 | 15.5 | 44.7 |
| 50 | 351.0 | 351.0 | 28.0 | 45.0 |
| 200 | 351.0 | 351.0 | 38.8 | 45.0 |

*Answer.* The reactants settle at 351 mol, and the ammonia at 45.0 mol. This is what the nine lines of Chapter 5 gave. The argon should come to 39 mol, and after 200 rounds it is nearly there.
:::

Two hundred rounds with a pencil? Nobody does this. If you have a spreadsheet, it goes round for you. Type `0` in the cells A1 and B1. In A2 type `=0.78*(99+A1)`, and in B2 type `=0.975*(1+B1)`. Copy the two cells down 200 rows. (If your spreadsheet writes numbers with a comma, use a comma here, too.) The factor 0.78 is $0.8 \times 0.975$, the lines 2 and 4 in one step.

But look at what happened. You had no idea of the answer, you never solved an equation, and the plant led you to the end by itself.

::: figure fig:wfs-reactants-round-by-round {fig=t1-11-reactants-round-by-round width=1}
The reactants in the recycle for the first 20 rounds, from an empty loop. Each step up is smaller than the one before.
:::

In @fig:wfs-reactants-round-by-round the steps get smaller and smaller. Can you see by which factor? The first is 77.2, the second is 60.2, the third is 47.0. Each is 0.78 of the one before. We will need this number soon.

## What you have done has a name {#sec:wfs-name}

Write the four lines of a round as one formula. If $R$ mol of reactants come back, then a round makes of it

$$ g(R) = \qty{0.975}{} \times \qty{0.8}{} \times (99 + R) = \qty{0.78}{}\,(99 + R). $$

You put in a guess, and you get the next one. At the end the number does not change any more: what you put in comes out.

::: definition def:wfs-iteration (Fixed-point iteration) {lean="none: a definition of a method; what it gives is in the next theorems"}
A rule $g$ makes a new number from an old one. Start with a guess $x_0$, and use the rule again and again:

$$ x_{k+1} = g(x_k). $$

This is a **fixed-point iteration**. A number $x$ with $g(x) = x$ is a *fixed point* of the rule.
:::

Here $k$ counts the rounds. The word *iteration* means that something is done again and again. A fixed point is a number that the rule leaves in peace. For our loop you find it with one line of algebra: from $R = 0.78\,(99 + R)$ follows $0.22\,R = 77.22$, so $R = 351$.

So why go round, if one line of algebra does it? Because the line works only when the rule is as simple as this one. If one box needs a table of steam, and another one a curve from a laboratory, nobody can turn the rule around. But you can still use it forwards. This is the strength of the method: it asks of each box only what the box can do.

## The one that comes last {#sec:wfs-comes-last}

Now back to your guess at the beginning of the chapter. Which one is the last to come to rest?

::: example ex:wfs-slow-one (Who is late, and why)
*The question.* After 20 rounds the reactants stand at 348.6 of 351 mol, and the argon at 15.5 of 39 mol. Why is the argon so slow?

*Look at what is missing,* and not at what is there. At the start 351 mol of reactants are missing. After one round $351 - 77.22 = 273.8$ mol are missing, and this is 0.78 of 351. After two rounds it is 0.78 of that again.

*Why 0.78?* The error goes through the plant like the gas. An error of 1 mol in the guess enters the reactor, four fifths of it are left, and 39 parts of 40 of this go back: $0.8 \times 0.975 = 0.78$.

*The argon* does not react. Of its error nothing disappears in the reactor, and only 1 part of 40 leaves at the split. So the factor is 0.975 for each round. After 20 rounds $0.975^{20} = 0.60$ of the error is still there, and for the reactants it is $0.78^{20} = 0.007$.

*Answer.* Hydrogen and nitrogen settle together, because they are used up in the same ratio in which they come in. The argon is the last one. It has the longest memory, since only the thin stream to the outside lets it forget.
:::

::: figure fig:wfs-argon-is-the-slow-one {fig=t1-11-argon-is-the-slow-one width=1}
Reactants and argon as shares of their last values over 200 rounds. One has arrived long ago, and the other is still on its way.
:::

Were you right? If you said "hydrogen, because there is most of it", then look at @fig:wfs-argon-is-the-slow-one once more. It does not count how *much* there is. It counts how much of an error comes back.

In the hotel it is the same with the long pipe in the wall. The tap answers at once, the water comes late, and whoever has no patience turns too far.

## Any start will do {#sec:wfs-any-start}

But what if the first guess is a bad one? Let us try to break the method.

::: figure fig:wfs-three-guesses-one-end {fig=t1-11-three-guesses-one-end width=1}
Three starts: an empty loop, a loop with far too much in it, and one that was nearly right. All three end at the same height.
:::

In @fig:wfs-three-guesses-one-end one person starts with nothing, and one with 900 mol, of which 100 are argon. The third has read Chapter 5 and starts with 380 mol, of which 40 are argon. After 5 rounds they stand at 254, 573 and 388 mol. In the end all of them stand at 390 mol.

The end does not remember who began where. Each round takes away 22 percent of the error in the reactants and 2.5 percent of the error in the argon, and it does not ask how the error came in. So the first guess decides only how *long* you go round. You can choose it freely, and you can choose it without shame.

Look at the two far starts once more. After 20 rounds one is still 26 mol too low, and the other one 40 mol too high. From there they creep. Why? What is left of their error is nearly all argon.

## A round is not a day {#sec:wfs-not-a-day}

You have seen numbers like these before. In @sec:rec-three-rounds the loop was switched on, and the gas went round for the first time, the second time and the third. The table was the same as the one above. So is a round of the pencil the same thing as a round of the gas?

::: figure fig:wfs-rounds-as-days {fig=t1-11-rounds-as-days width=1}
A round with the pencil, and a round of the gas after a start. For an empty loop the numbers are alike. For any other guess only the end is alike.
:::

Only when you begin with an empty loop, and when all boxes answer at once (@fig:wfs-rounds-as-days). No plant has ever begun with 900 mol out of nowhere. The rounds are a way in your *notebook*. The plant has its own way, with tanks that must fill and steel that must get warm, and you learn to follow it in Chapter 10. What both have in common is the end, because at the end nothing changes any more.

## Before there were machines {#sec:wfs-before-machines}

::: figure fig:wfs-history-first-flow-sheets {fig=t1-11-history-first-flow-sheets width=1}
From the slide rule to the program. The method has stayed the same. Only the hand that goes round is another one.
:::

What did people do before there were computers? They did what you do in this chapter. Three teachers of this subject have written down how it was. People calculated by hand, with a slide rule or a mechanical calculator. Recycle streams could make the work extremely slow and tedious, and sometimes a balance that did not fully close was accepted [@biegler1996].

In the middle of the 1950s came the computer IBM 704 and the language FORTRAN. By 1967 at least six programs from companies and two from universities could calculate a flow sheet. A program of 1968 took from its user something that you know by now: a guess for one stream in each loop. Then it went round until the change was small enough [@biegler1996]. The company Monsanto had written a program for its own plants. It gave licences to others from 1968, and by the middle of the 1970s more than seventy companies had taken it [@scihistflowtran2026].

Programs of today can do much more. But when one of them shows you the word "iteration" and a number that climbs, you know now what it is doing in there. It goes round.

::: figure fig:wfs-check-which-end {fig=t1-11-check-which-end width=1}
Check question. Five rounds of another loop. Where will the curve stop?
:::

::: check chk:wfs-rounds
1. Answer the question of @fig:wfs-check-which-end. Look at the steps first.
2. Go one round from the guess 351 mol of reactants and 0 mol of argon. What comes back? What does this tell you about the two rows of the table?
3. Somebody makes a mistake in round 7 and types 25 for 250. What happens to the end?
4. A loop has no purge, and 1 mol of argon comes in with each round. Does the iteration for the argon come to an end?
:::
