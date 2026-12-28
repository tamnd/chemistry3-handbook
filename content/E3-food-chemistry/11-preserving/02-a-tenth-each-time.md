---
title: A Tenth Each Time
---

Take a thousand cells of a bacterium in warm water. At 60 °C they start to die. After some minutes a hundred are left. How long does it take until none is left? The first idea is this: 900 died in that time, so the last hundred need only a ninth of it. The data say something else.

## Ten times, and ten times again {#sec:hur-ten-times}

In the next equal time not the last hundred die, but 90 of them. Ten are left. Then one is left. The time buys a *share*, and not a number.

::: figure fig:hur-tenth {fig=e3-11-a-tenth-each-time width=1}
A thousand squares, a hundred, ten and one. Each arrow takes the same time.
:::

You know this rule. A radioactive sample does the same, and so does any reaction of first order (@sec:fas-first-order). For each cell there is a chance to die in the next minute, and this chance does not depend on how many others are still there. Heat unfolds the proteins that a cell cannot do without. When the wrong one goes, the cell is lost. It has no memory of the minutes before.

People who work with atoms use the half-life. People who work with food use a tenth.

::: definition def:hur-d-value (Decimal reduction time)
The **decimal reduction time** $D$ of a microbe is the time at one temperature after which a tenth of it is left. The temperature stands as an index: $D_{60}$ is the time at 60 °C. In the texts of the food industry it is called the *D value*.
:::

After one $D$ there are 10 percent left, after two 1 percent, after three 0.1 percent. In general, after the time $t$ the logarithm of the share has fallen by $t/D$.

::: law law:hur-survivors (Survivors of a heat treatment) {lean="none: a straight line fitted to counts of living cells, not a theorem" evidence=lab:hur-line-of-the-dead}
At a constant temperature the number $N$ of living cells falls from $N_0$ with the time $t$ as

$$ \log_{10} \frac{N}{N_0} = -\frac{t}{D} $$ {#eq:hur-survivors}

The law holds as long as all cells are equally hard to kill and the temperature is the same everywhere. Real counts often bend a little at the start or at the end.
:::

With the constant $k$ of first order it is the same equation with another base: $D = \ln 10 / k = 2.303/k$. And a $D$ is 3.32 half-lives, because $\log_2 10 = 3.32$.

In the industry one says "a fall by six logs" or "6D". It means that one cell out of a million is left. In this chapter we say *six powers of ten*.

## Counted in a curd {#sec:hur-counted}

A group in Honduras and Costa Rica measured this in the curd of *quesillo*, a fresh cheese [@marquezgonzalez2022]. They mixed *Salmonella* and *Listeria* into it, about ten million cells to a gram, warmed small flat samples to a fixed temperature, and counted what was still alive after different times.

::: figure fig:hur-survivors {fig=e3-11-survivors-four-temperatures width=1 interactive=slide-time-and-temperature}
What is left of *Salmonella* in curd at four temperatures. The lines are drawn from the measured rates [@marquezgonzalez2022]. They go further than the counts, which ended after 35 minutes at 54 °C, 14 minutes at 60 °C, 6 minutes at 65 °C and 2 minutes at 70 °C. Slide the temperature and the time. The moving picture takes $D$ from the straight line of @fig:hur-d-against-temperature, so its numbers differ a little from the table.
:::

On the scale with powers of ten each temperature gives a straight line. At 54 °C it goes down slowly, and at 70 °C it falls like a stone. Here is the whole table.

| Temperature | 48 °C | 54 °C | 60 °C | 65 °C | 70 °C |
| ---------------------- | ----- | ----- | ----- | ----- | ----- |
| $D$ of *Salmonella*, min | 91.74 | 16.05 | 4.50 | 1.62 | 0.80 |
| $D$ of *Listeria*, min | 96.15 | 23.42 | 6.08 | 2.32 | 0.90 |

::: figure fig:hur-d-on-line {fig=e3-11-d-on-the-line width=1}
How to read $D$ from one line. Go down by one power of ten, and look how much time this took.
:::

::: example ex:hur-curd (Six powers of ten)
**How long for one in a million?** *How long does it take at each temperature until one cell of* Salmonella *out of a million is left in this curd?*

*Solution.* Six powers of ten take $6D$. This is $6 \times 91.74 = \qty{550}{min}$ at 48 °C, and in the same way 96 min at 54 °C, 27 min at 60 °C, 9.7 min at 65 °C and 4.8 min at 70 °C.

*Check.* The first number deserves doubt. At 48 °C the group watched for one hour only, and the authors write that they saw no fall in this time. The slope gives $60/91.74 = 0.65$ powers of ten, with an error of half this size. So the 550 minutes are not measured. They are a line that we made nine times longer than its data. At the other four temperatures the falls were seen, but only over two to four powers of ten and not over six. At 60 °C the counts ended after 14 minutes, and $14/4.50 = 3.1$. The rest is the line again.

*This is a measurement in one curd in one laboratory. Nobody may heat a food after it.*
:::

## Zero is not on the list {#sec:hur-no-zero}

Now to the second question of the chapter. How long must one heat until there are none?

@eq:hur-survivors has no answer. The logarithm of zero does not exist, and the line never gets there. After enough time it says 0.01 cells. What is a hundredth of a cell? It is a chance. If you had a hundred such packs, you would expect a living cell in one of them, and none in the other 99.

This is how food law thinks. It does not say "none". It says how many powers of ten a treatment must take away. For pasteurized milk the usual demand is five powers of ten of the toughest dangerous bacterium that was expected in it [@wittwer2022]. For a can that stands in a warm cupboard for years the industry takes twelve powers of ten of the spores of *Clostridium botulinum* (@sec:hur-cans). The number depends on what could be there at the start and on how bad it would be.

::: pitfall pit:hur-start (The number at the start counts, too)
"This treatment kills 99.999 percent." Is that enough? With 10 cells in a pack 0.0001 are left, so one pack in ten thousand still has one. With ten million cells in a pack 100 are left, in every pack. A treatment has no answer without the start. This is why clean work before the heat is not a nicety but half of the job.
:::

Here is a rule that you can use at once. Ten times more cells at the start need exactly one $D$ more time, whatever the numbers are. @fig:hur-check-start shows it.

::: figure fig:hur-check-start {fig=e3-11-check-start-with-more width=1}
For the check question 3. The same food at the same temperature, with ten times more cells in B at the start. Invented data.
:::

::: check chk:a-tenth-each-time
1. A bacterium has $D_{60} = \qty{3}{min}$. Which share is left after 12 minutes at 60 °C?
2. How long is the half-life of this bacterium at 60 °C?
3. In @fig:hur-check-start read $D$ from line A. How much longer does B need to come down to 10 cells?
4. A friend says "if 5 minutes kill 90 percent, then 10 minutes kill 180 percent, so all of them". What is right instead?
:::
