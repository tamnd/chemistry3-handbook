---
title: One thread of RNA
---

Can one measure the work for one molecule? In 2002 a group reported it. They opened a single RNA again and again, slowly and fast, and took the mean of the factors. The result was within half a $kT$ of the best value from another way [@liphardt2002].

## How to hold a molecule {#sec:ups-how-to-hold}

A thread of RNA can fold back on itself. Its two halves lie side by side and hold each other with hydrogen bonds, like the two sides of a zip. In B3 you will meet it as the *hairpin*. Pull at both ends, and at some force the zip opens from its mouth to its turn.

::: figure fig:ups-rna {fig=p6-12-rna-opens width=1}
A hairpin of RNA under a pull: closed, half open and open. The number of pairs is not that of the real thread.
:::

Fingers are too large. So a long handle is tied to each end of the thread, made of a double strand of DNA and RNA [@collin2005]. A handle ends at a tiny bead, and a focus of laser light holds the bead. The light acts like a soft spring: the farther the bead is from the focus, the harder it is pulled back [@wikipediaopticaltweezers2026]. So the place of the bead tells the force. It is some trillionths of a newton.

The force times the way is the work. @fig:ups-loop shows the shape of such a curve. While the thread is closed, the handles stretch and the force climbs. Then the zip opens, the thread gets longer at a stroke, and the force drops a little. On the way back it closes at a *lower* force. The area between the two curves is waste.

::: figure fig:ups-loop {fig=p6-12-force-and-length width=1}
The force against the length, for one opening and one closing. The curves are *drawn* for this page. They show the shape and are not measured.
:::

## Six rows, one number {#sec:ups-six-rows}

In 2005 three of the same people and three others published numbers for another hairpin [@collin2005]. They pulled it with three speeds, 1210 times in all. We read the table. The work is that between two fixed lengths, 25 nm apart, at 25 °C.

| Force grows by | Pulls | Opening: mean and spread | Closing: mean and spread | Best $\Delta A$ |
| -------------: | ----: | -----------------------: | -----------------------: | --------------: |
| 1.5 pN/s | 130 | 110.9 and 2.35 | 108.7 and 2.21 | 110.0 ± 0.2 |
| 7.5 pN/s | 380 | 113.8 and 2.63 | 106.6 and 2.84 | 110.3 ± 0.5 |
| 20 pN/s | 700 | 115.7 and 3.2 | 104.1 and 3.5 | 110.2 ± 0.6 |

Table: Work in $kT$. For closing it is the work that the machine *gets back*.

Read the first column of work from the top. The faster the pull, the more it costs. The closing gives back less and less. Between the two lies a number that does not care about the speed. This is the free energy. (The authors write $\Delta G$. For a thread in water the two differ by a trace.)

Their best numbers come from both directions together, with a rule that we do not derive. Can you find the same number from *one* direction, with @eq:ups-bell? The authors say that the bars of the work can be fitted with bells. Take the third row:
$$ \qty{115.7}{} - \tfrac12\times\qty{3.2}{}^2 = \qty{115.7}{} - \qty{5.1}{} = \qty{110.6}{}. $$
From pulls that waste more than 5 $kT$ in the mean you get a number that is off by 0.4 $kT$. You do the other rows yourself in @lab:ups-six-rows.

What does the number mean? 110.3 $kT$ is 454 pN nm. Divide by the 25 nm, and the mean force is 18 pN. Most of the work went into the handles and into stretching the open thread. The authors take off 23.8 and 23.7 $kT$ for them, and 62.8 $kT$ or 156 kJ/mol are left for the zip itself. A program that predicts the energy of a fold from its letters gives 159 kJ/mol, for water with a little more salt.

::: figure fig:ups-law-one-many {fig=p6-12-law-for-one-and-for-many width=1}
What the second law says. For one pull it only sets a price on luck. For the mean of many pulls it forbids less than $\Delta A$.
:::

## How many pulls? {#sec:ups-how-many}

With a bell the formula needs only a mean and a spread. Without a bell there is only the mean of the factors, and it lives from rare pulls. How many do you need? We let a program draw false pulls from a bell, and asked how far the result lies from the truth.

| Mean waste | 10 pulls | 100 pulls | 1000 pulls | 10,000 pulls |
| ---------: | ----: | ----: | ----: | ----: |
| 1 $kT$ | 0.62 | 0.23 | 0.08 | 0.03 |
| 3 $kT$ | 1.5 | 0.72 | 0.33 | 0.15 |
| 5 $kT$ | 2.6 | 1.3 | 0.68 | 0.37 |
| 10 $kT$ | 5.7 | 3.2 | 1.9 | 1.2 |

Table: The usual error of $\Delta A$ from the mean of the factors, in $kT$. Computed.

::: figure fig:ups-how-many {fig=p6-12-how-many-pulls width=1}
The error of the mean of the factors against the number of pulls, for a mean waste of 1, 3 and 5 $kT$. False pulls of a program, drawn from bells.
:::

So the equality is true at every speed, and it is *useful* only when the waste is a few $kT$. The second thread in the paper shows it. It is larger, and its opening wastes 37 $kT$ in the mean. There the bars are no bell. The rule for bells gives 127.5 $kT$ for the opening, and the best value is 154.1. That is not a small miss. A formula with a condition is wrong when the condition is.

Here is the answer to the question from the first page. Some pulls take less than $\Delta A$, and nobody has broken a law. The law of P3 was always about crowds. For one thread it holds for the mean, and in place of "never" it has a price list.

::: check chk:ups-faster-still
Somebody pulls the same thread much faster, and the mean waste of the opening is 12 $kT$. Take the work as a bell. *(a)* What are the mean work and the spread? *(b)* He has 100 pulls and takes the mean of the factors. Will his result be too high or too low, as a rule? *(c)* Name two things that he can do better.
:::
