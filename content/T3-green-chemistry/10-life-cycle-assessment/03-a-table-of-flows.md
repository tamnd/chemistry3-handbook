---
title: A Table of Flows
---

The unit is written and the line is drawn. Now comes the long part of the work, and it is bookkeeping: what does each process take in, and what does it give out? You will do it for three processes with a pencil. A computer does the same thing for thousands.

## The shirt as a tree {#sec:lca-tree}

Start at the service and ask, "What do I need for this?" For each answer ask again.

::: figure fig:lca-tree {fig=t3-10-tree-of-a-shirt width=1}
What stands behind 100 days with a shirt that is washed after every second day. Three levels, and then a cut.
:::

A tree is a good picture for the first hour. But it has a fault. Look at the power station. It appears under the washing and under the dryer, and if you go on below the cut, it appears again and again: under the mill, under the water works, and under itself. In a real tree a branch never grows back into its own trunk. Here it does so all the time.

So we need a form in which each process appears *once*, however often it is needed. This form is a table.

## Each process is a column {#sec:lca-columns}

Take a small world with three processes. The numbers are our round numbers.

- A *power station* makes electricity. For each kilowatt hour that comes out of its generator it uses 0.10 kWh itself, for its pumps. It also needs 0.010 kg of steel, because its parts wear out.
- A *steel works* makes steel, and needs 2.0 kWh for each kilogram.
- A *workshop* makes the product that we want. For one piece it takes 4.0 kWh and 0.50 kg of steel.

Write a column for each process and a row for each thing. What a process gives has a plus, and what it takes has a minus.

::: figure fig:lca-machine {fig=t3-10-table-as-a-machine width=1}
Three processes, three columns. The circles below say how often each process has to run, so that one product comes out and nothing else is left over or missing.
:::

Do you know this table? It is the cousin of the atom table from F1 (@def:bal-atom-matrix). There a column was a substance, a row was an element, and the question was: how much of each substance, so that every atom row gives zero? Here a column is a process, a row is a thing, and the question is the same: how often must each process run, so that the rows for electricity and steel give zero, and the row for the product gives one?

::: definition def:lca-inventory (Life cycle inventory) {lean="none: a definition, with nothing to prove"}
The **life cycle inventory** of an account is the list of everything that crosses the system boundary for one functional unit. One finds it with a table: a column for each process, a row for each thing that goes from one process to another. First one finds how often each process runs. Then one adds up what all of them take from nature and give to it.
:::

If each thing has exactly one process that makes it, there are as many unknown numbers as rows. In a world that can feed itself, the table then has one solution and no other. We look at this limit in a moment.

## Round and round {#sec:lca-round-and-round}

The workshop needs steel, the steel works needs power, and the power station needs steel. Where does one begin? Anywhere. Just go round.

::: example ex:lca-loop (A loop with a pencil)
How much electricity and how much steel must be made for one product?

*Start.* The workshop asks for 4.0 kWh and 0.50 kg.

*First round.* To make 4.0 kWh the power station needs 0.40 kWh for itself and 0.040 kg of steel. To make 0.50 kg the steel works needs 1.0 kWh. So 1.40 kWh and 0.040 kg are added. The sums are 5.40 kWh and 0.540 kg.

*Second round.* Now the new 1.40 kWh and the new 0.040 kg have to be made. This asks for $0.14 + 0.08 = 0.22$ kWh and 0.014 kg. The sums are 5.62 kWh and 0.554 kg.

*Third round.* $0.022 + 0.028 = 0.05$ kWh more: 5.67 kWh.

*And so on.* Each round adds much less than the one before. After four rounds the first two digits behind the point stand still: 5.68 kWh and 0.557 kg.

*A second way.* Let $x$ be all the kilowatt hours and $y$ all the kilograms of steel. The two rows of the table say
$$ \qty{0.90}{}\,x - \qty{2.0}{}\,y = \qty{4.0}{}, \qquad y = \qty{0.50}{} + \qty{0.010}{}\,x. $$ {#eq:lca-loop}
Put the second into the first: $0.90\,x - 1.0 - 0.020\,x = 4.0$, so $x = 5.0/0.88 = 5.68$ and $y = 0.557$.

*Look back.* Both ways give the same numbers. The first shows what happens, and the second is shorter. It took one line to jump over infinitely many rounds.
:::

::: figure fig:lca-round {fig=t3-10-lca-round-and-round width=1 interactive=lca-round-and-round}
The loop after two rounds. On the screen a step is one round. Watch how fast the new piece of the bar becomes too thin to see.
:::

::: figure fig:lca-rounds {fig=t3-10-rounds-stand-still width=1}
All the electricity that has been asked for after each round. The violet steps are 1.40, 0.22 and 0.05 kWh.
:::

So the answer to the question at the beginning of the chapter is yes. The account never *stops*, but it *stands still*. Why? Because one kilowatt hour asks for much less than one kilowatt hour again: 0.10 for the pumps, and 0.010 kg of steel times 2.0, which is 0.020. Together this is 0.12, and the part that goes through the steel works needs two rounds to come back. So each round is only about a fifth of the one before, and such steps have an end (@exr:lca-when-does-it-end).

It could also be otherwise. Suppose that one kilowatt hour asked for *more* than one kilowatt hour to make it. Then each round would be larger than the last, and the sum would grow without end. The table says it in its own way: it gives a negative number for $x$, or none. That is no trick of the sum. A power station that eats more than it makes keeps no workshop running.

There is a word that you know for the state in which the rows give zero. It is the steady state of T1 (@def:mbl-steady-state): no heap of steel grows in the yard, and none gets smaller.

## What the loop is worth {#sec:lca-forgotten}

Is all of this only for people who like order? Compute the carbon dioxide once without going round, and once with it. Our small world has 0.4 kg for one kilowatt hour, 1.6 kg for one kilogram of steel and 0.1 kg for the workshop itself.

::: figure fig:lca-forgotten {fig=t3-10-loop-forgotten width=1}
The same product. Above, somebody counted only what the workshop asks for. Below, the loop is in.
:::

Without the loop it is $0.4 \times 4.0 + 1.6 \times 0.50 + 0.1 = 2.50$ kg. With it, it is $0.4 \times 5.68 + 1.6 \times 0.557 + 0.1 = 3.26$ kg. Whoever forgets the loop loses nearly a quarter of the whole. The number that comes out looks just as neat, and nothing in it says that something is missing.

How large is this gap in real life? It hangs on what one leaves below the cut in the tree. An account that somebody builds up process by process always has a cut, and what lies below it is always *more* and never less. So the error of a cut has a direction, and that is unusual. Ask for it when two accounts are compared: did both of them cut at the same depth?

::: figure fig:lca-check-loop {fig=t3-10-check-solve-a-loop width=1}
A power station and a water works that feed each other, and a town that takes 9 kWh. The town takes no water here.
:::

::: check chk:lca-loop (Check yourself)
1. Go round three times in @fig:lca-check-loop. How much electricity and how much water are made?
2. Now write the two rows, and find the exact answer.
3. By how many percent would the sum for the electricity be too small if one forgets the loop?
:::
