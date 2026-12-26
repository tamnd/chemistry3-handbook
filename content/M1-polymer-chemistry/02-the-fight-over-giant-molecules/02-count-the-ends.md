---
title: Count the Ends
---

## Every chain has two ends {#sec:gnt-two-ends}

You stand in a dark room full of ropes. You cannot see how long they are. But you can feel along the floor and count the loose ends. You also know what all the ropes weigh together. How long is a rope?

Half of the ends is the number of ropes, and the total mass divided by this number is the mass of one rope. That is the whole method. It works when the ends of a chain differ from its middle *in a chemical way*, so that some reaction finds them and passes the middle by.

In cellulose one end of each chain is special. The rings are linked so that the last ring at one side keeps a group that all the others have used up. In a polyester an end may be an acid group, and you can count acid groups by titration: a base drips in until all the acid is used up, and its volume gives the count.

::: figure fig:gnt-ends {fig=m1-02-ends-on-a-chain width=1}
The same 200 units, once as ten chains of 20 and once as one chain of 200. The ends are red. Twenty red ends against two.
:::

::: derivation der:gnt-mass-from-ends (The molar mass from the ends) {lean="none: a count and one division"}
Let $m$ be the mass of the sample and $n_\text{end}$ the amount of ends that the reaction finds. Suppose that every chain has just one such end. Then there are as many chains as ends. The molar mass is the mass divided by the amount of chains, so
$$ M = \frac{m}{n_\text{end}} . $$ {#eq:gnt-ends}
If both ends of a chain are found, there are half as many chains as ends, and the right side gets a factor of 2. If the chains have different lengths, $M$ is a mean in which each chain counts once, for the reaction asks each chain once.
:::

Chapter 3 gives this mean its name. Here it is enough to remember who is asked: the chains, one by one.

## One gram and a burette {#sec:gnt-burette}

How many ends are there? Few, and with longer chains fewer still.

::: example ex:gnt-ends-in-a-gram (The ends in one gram)
A sample has chains of 5700 g/mol, and another one has 225,000 g/mol. These are the shortest and the longest of the lecture. Each chain has one end that can be counted. How many are there in 1.0 g? And how much base with 0.10 mol/L would they use up?

From @eq:gnt-ends the amount of ends is $m/M$. For the short chains it is
$$ n_\text{end} = \frac{\qty{1.0}{g}}{\qty{5700}{g/mol}} = \qty{0.175}{mmol}, $$
and for the long ones 0.0044 mmol. The base needed is 1.75 mL for the short chains and 0.044 mL for the long ones.

*Check:* the ratio of the molar masses is 39, and so is the ratio of the volumes.
:::

Now look at the second volume. It is about one drop. You wanted to measure something, and what you have to measure is a single drop on the wall of a glass.

::: figure fig:gnt-ends-per-gram {fig=m1-02-ends-per-gram width=1}
The ends in one gram against the length of the chains. The five points on the left are the samples of the opening. Computed for one countable end in each chain.
:::

Say that you can read the volume to 0.03 mL. Then 1.75 mL is known to 2 percent, and nobody will complain. For the chains with 15,800 g/mol you have 0.63 mL, and the error is 5 percent. For those with 225,000 it is 70 percent. The method does not break at one point. It fades (@fig:gnt-limit).

::: figure fig:gnt-limit {fig=m1-02-limit-of-the-titration width=1}
The molar mass that you would report, when the volume is wrong by 0.03 mL in either direction. The band is narrow on the left and opens like a trumpet. Computed for 1 g and a base with 0.10 mol/L.
:::

This is no invention of ours. The largest number from the ends in the table of the lecture is 15,100. For longer chains, says the text, this molecular weight "can not be determined" [@staudinger1953, page 406]. The figure tells you why. You will find better ways of counting ends today, with colour or with an NMR spectrum, and each of them moves the trumpet to the right. None of them closes it.

## When the count lies {#sec:gnt-when-it-lies}

What must be true for @eq:gnt-ends? Every chain has the number of ends that you think it has. And everything that you count sits on a chain. Both can fail.

- *Dirt with the same group.* A trace of a small acid is counted as ends. You see too many chains, and $M$ comes out too small.
- *Branches.* A chain with one branch has three ends. You take it for one and a half chains.
- *Rings.* A ring has no end at all. The count passes over it, but the balance does not, and $M$ comes out too large.
- *Lost ends.* The group at the end has reacted with something else on the way. Again $M$ comes out too large.

::: remark rem:gnt-direction (Which way does it lie?)
For each fault you can say in which direction the number moves, before you know how much. Make this a habit. When two methods disagree, the *direction* often tells you who is to blame.
:::

::: check chk:gnt-mass-from-ends
@fig:gnt-check-ends has three samples of 2.0 g. Each chain has one end that counts.

1. Compute the three molar masses.
2. Which of the three would you believe least, if the amount of ends is known to 0.002 mmol?
3. Sample C has a trace of a small acid in it. Is its true molar mass larger or smaller than your number?
:::

::: figure fig:gnt-check-ends {fig=m1-02-check-mass-from-ends width=1}
For @chk:gnt-mass-from-ends. The values are invented.
:::
