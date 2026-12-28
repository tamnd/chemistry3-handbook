---
title: Twelve and seven
---

Let us count for longer than two minutes. We let a program do it, because a program can promise something that no stone can promise. Behind all its minutes stands the same mean, 9.5 clicks. Nothing drifts, no battery gets weak, and nobody walks past.

::: figure fig:sur-hundred-minutes {fig=p10-04-hundred-minutes-of-the-same width=1}
A hundred minutes from one steady source, simulated. The line is the mean that the program was given, 9.5. The band goes from 6.4 to 12.6.
:::

## Find the change that is not there {#sec:sur-nothing-moved}

Look at @fig:sur-hundred-minutes for a while. In minute 16 the source seems to fall asleep, with only 3 clicks. From minute 81 on it seems to wake up: 4, 8, 9, 11, 13, 13. The eye finds a story in each row of numbers. *But we know that there is no story.* The smallest count is 3, the largest is 17, and all of them come from the same steady 9.5.

So a counter that shows 12 and then 7 is not broken. It would be suspicious if it did *not* do this. A source that gives 9, 10, 9, 10, 9 minute after minute would be no radioactive source. It would be a clock.

What stays the same is the *scatter*. In 64 of the 100 minutes the count lies in the grey band, which is about three steps wide on each side. If you count another hundred minutes, the single numbers will be others, and the band will be the same. Chance has a size, and this size can be computed.

::: definition def:sur-counting-statistics (Counting statistics) {lean="none: a name for a branch of statistics"}
**Counting statistics** is the part of statistics that says how far the number of random events may lie from its mean, when each event comes by itself and with a steady chance.
:::

## The root of the count {#sec:sur-count-doubt}

How large is the scatter? Cut the minute into thin slices, so thin that a slice holds one click or none. A thousandth of a second will do. For each slice the chance of a click is a tiny number $p$.

::: derivation der:sur-root (Why the root) {lean="none: a sum over slices, given in words; the exact case is that of F1"}
*We need:* slices that do not know of each other, and a chance $p$ that is the same in each.

1. In one slice the count is 1 with the chance $p$ and 0 otherwise. The mean is $p$.
2. How far is a slice from its mean? With a click the distance is $1 - p$, without one it is $p$. The mean of the squares is $p(1-p)^2 + (1-p)p^2 = p(1-p)$. For a tiny $p$ this is $p$.
3. In $N$ slices the means add up, and the mean count is $m = Np$. The squares of the spreads add up too, because the slices are independent (@eq:sca-squares-add). Their sum is also $Np$.
4. So the square of the spread is equal to the mean, and the spread is $\sqrt{m}$.

*What it says.* A mean count of 9 scatters by 3, and one of 10,000 by 100. The scatter grows, but more slowly than the count.
:::

There is one gap left. The rule needs the mean $m$, and nobody knows it. All that you have is one count $n$. But $n$ lies near $m$, and the root changes little when you put the one in place of the other. For $m = 100$ the counts between 90 and 110 have roots between 9.5 and 10.5. So take the root of what you have.

::: law law:sur-square-root (The doubt of a count) {evidence="In 1910 Rutherford and Geiger counted 10,097 flashes in 2608 equal intervals; the shape of their counts is that of chance with one mean." lean="none: an estimate from one count"}
A count of $n$ random events has the standard uncertainty
$$ u(n) = \sqrt{n} . $$ {#eq:sur-root}
It holds for the number of clicks itself, before you divide by a time or take anything away.
:::

Is it true for real atoms, and not only for a program? Volume F1 has the test. Rutherford and Geiger let two people count the flashes of alpha particles for 2608 intervals of 7.5 seconds [@rutherford1910]. The mean was 3.87, and the intervals with 0, 1, 2, 3 flashes came as often as chance says (@sec:cha-rare).

You can test the rule in our hundred minutes as well. Their mean is 9.39. The mean of the squared distances is 9.32. The two numbers should be equal, and they nearly are.

::: example ex:sur-ten-percent (One hundred and ten thousand)
*The question.* How sure is a count of 100, and how sure is a count of 10,000?

*A hundred.* The root is 10. We write $100 \pm 10$. The doubt is ten percent.

*Ten thousand.* The root is 100. We write $10\,000 \pm 100$. The doubt is ten times as large in clicks, but only one percent of the count.

*Look back.* A hundred times as many clicks gave a doubt that is ten times smaller in percent. If a hundred clicks took one minute, ten thousand take a hundred minutes.
:::

This is the answer to "Predict": a hundred minutes. In general
$$ \frac{u(n)}{n} = \frac{1}{\sqrt{n}} . $$ {#eq:sur-relative}
Four times the time halves the doubt. *The last bit of certainty is always the expensive one.*

::: figure fig:sur-longer {fig=p10-04-longer-is-surer width=1 interactive=longer-is-surer}
The doubt in percent against the number of clicks, computed with @eq:sur-relative. In the moving figure you choose the rate and the time. Both axes go in powers of ten.
:::

::: pitfall pit:sur-root-of-a-rate (Take the root of clicks, never of a rate)
A source gives 1000 clicks in 10 minutes. The rate is 100 per minute. Is its doubt $\sqrt{100} = 10$ per minute?

No. The counter has seen 1000 clicks, and their root is 32. Divide both by the time: $100 \pm 3.2$ per minute. The root needs the bare number of things that were counted. A rate has already forgotten how long you waited, and so it cannot know how sure you are. This is why a good report gives counts and times, not only rates.
:::

## Were they different? {#sec:sur-same-or-not}

Back to the stone. We have $12 \pm 3.5$ and $7 \pm 2.6$. The difference is 5, and its doubt is $\sqrt{12 + 7} = 4.4$. A difference that is about as large as its doubt says nothing. The two minutes agree.

And which of them is right? Neither, and none of them is wrong. The best that you can do is to use both. In two minutes there were 19 clicks, so the rate is $9.5 \pm 2.2$ per minute. The second minute did not spoil the first one. It made it better.

How large must a difference be? Physicists and chemists like to see at least twice the doubt before they raise an eyebrow, and three times before they speak of a finding. Remember what "twice" means. When nothing has changed, about one pair in twenty still differs by more. *Whoever compares a hundred pairs will find about five such pairs, and all five are luck.* We come back to this in the problems.

::: figure fig:sur-check-same {fig=p10-04-check-same-or-changed width=1}
For the check questions. Two pairs of counts with their doubts, invented.
:::

::: check chk:sur-twelve-and-seven
1. In @fig:sur-check-same the first pair is 25 and 36, the second pair 400 and 520. For which pair would you say that something has changed? Use the doubts.
2. A counter shows 400 after 5 minutes. Give the count with its doubt, and then the rate with its doubt.
3. A friend counts the same source for ten minutes. Each minute shows exactly 50. What do you think of the counter?
4. You want half the doubt that you have after an hour. For how long do you have to count in all?
:::
