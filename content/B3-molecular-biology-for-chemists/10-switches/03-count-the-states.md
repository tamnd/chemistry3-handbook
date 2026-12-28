---
title: Count the states
---

One thing in the last section was too simple. We let the repressors swim in clean water. A real cell is full of DNA, and all of it looks a little like the right place. And we have forgotten the polymerase, for which the whole business is made. Let us put both in. *We need no new law for it, only a list.*

## Where are the others? {#sec:swi-wrong-places}

The DNA of the bacterium has 4.6 million pairs [@razomejia2018]. A repressor can sit down at each of them, since every DNA has the same line of phosphates with negative charge. It sits badly there, and it leaves soon. But there are 4.6 million such places, and only one good one. In a living cell a repressor spends about nine tenths of its time on wrong places [@elf2007].

::: figure fig:swi-many-wrong-places {fig=b3-10-many-wrong-places width=1}
One right place and 4.6 million others. A wrong place holds badly, but there are many of them. The two large numbers are weights for one repressor.
:::

So the question changes. It is not "right place or water?" but "right place or one of the many others?". The energy that counts is the *difference* between them. Let the right place be better by $15\,RT$. By the Boltzmann factor (@law:bol-ratio) one repressor is then $\mathrm{e}^{15} = 3.3$ million times as often there as on *one* given wrong place. Against all of them together this is

$$ \frac{\qty{3.3}{}\ \text{million}}{\qty{4.6}{}\ \text{million}} = \qty{0.71}{} . $$

Three million sounds like much. *It is just enough to stand against the crowd.*

## Three states, three weights {#sec:swi-three-states}

What can happen at the start of our gene? Make a list.

1. It is empty.
2. The polymerase sits there, and the gene can be read.
3. The repressor sits there, and the polymerase cannot get in.

There is no fourth line, since the two are in each other's way. Give the empty state the weight 1. This is our choice, and we may make it because only ratios count. Each other state gets a *weight*: the number that says how many times as often it occurs as the empty state. You know such weights from Volume B1 (@sec:prt-two-doors).

::: figure fig:swi-three-states {fig=b3-10-three-states width=1}
The three states and their weights. Under each stands its share, for a polymerase of weight 0.05 and ten repressors with $15\,RT$. The energies and the numbers of copies are chosen for this page.
:::

::: law law:swi-shares-from-weights (Shares from weights) {lean="none: a sum of terms, and each term over the sum"}
A place has several states that exclude each other. It changes between them again and again, and it is in balance. If state $i$ occurs $w_i$ times as often as the empty state, then its share of the time is
$$ p_i = \frac{w_i}{\sum_j w_j} , $$ {#eq:swi-shares}
where the sum goes over all states, with $w = 1$ for the empty one.
:::

*Where does it come from?* By the meaning of the weights $p_i = w_i\,p_0$, with $p_0$ for the empty state. All shares together are 1, so $p_0 \sum_j w_j = 1$. Put $p_0$ back, and there it is. The chemistry is in the weights, and they come from the Boltzmann factor.

How large is the weight of the repressor when the cell has $n$ of them? Each one can be the one that sits on the right place. That makes $n$ chances, and

$$ w_\mathrm{R} = \frac{n}{N}\,\mathrm{e}^{\Delta\varepsilon/RT} , $$ {#eq:swi-weight}

with $N$ for the number of wrong places and $\Delta\varepsilon$ for the energy by which the right one is better.

## How far down? {#sec:swi-how-far}

The gene is read when the polymerase sits there. So compare its share with repressors and without. Without them it is $w_\mathrm{P}/(1 + w_\mathrm{P})$, and with them $w_\mathrm{P}/(1 + w_\mathrm{P} + w_\mathrm{R})$. Divide:

$$ \frac{\text{with repressor}}{\text{without}} = \frac{1 + w_\mathrm{P}}{1 + w_\mathrm{P} + w_\mathrm{R}} \approx \frac{1}{1 + w_\mathrm{R}} . $$ {#eq:swi-fold-change}

The right side holds when the polymerase binds weakly, so that $w_\mathrm{P}$ is small against 1. This number has a name in the papers, the *fold change*. It is 1 when the repressor does nothing, and 0.1 when it turns the gene down ten times. *All that we do not know about the polymerase has fallen out.* That is why one can test this formula so well.

::: example ex:swi-weights (Ten repressors and fifteen RT)
Ten repressors, 4.6 million wrong places, and a right one that is better by $15\,RT$. How far is the gene turned down?

$$ w_\mathrm{R} = \frac{10}{\qty{4.6}{} \times 10^6} \times \mathrm{e}^{15} = \qty{7.1}{} , \qquad \frac{1}{1 + \qty{7.1}{}} = \qty{0.12}{} . $$

*The gene is read 8.1 times less often.* With $17\,RT$ in place of 15 the weight is 52.5, and the gene is turned down 53.5 times. Two units of $RT$ are about 5 kJ/mol. This is little for a protein, and it makes a factor of $\mathrm{e}^2 = 7.4$ in the weight.

*Back.* The exact formula with $w_\mathrm{P} = 0.05$ gives $8.16/1.05 = 7.8$ times. The short one is wrong by 4 percent here.
:::

::: figure fig:swi-fold-change-line {fig=b3-10-fold-change-line width=1}
How far the gene is turned down, against the number of repressors, for three energies. Computed with the short form of @eq:swi-fold-change. The small circles on the lines mark the point where the gene is read half as often.
:::

Look at the small circles in @fig:swi-fold-change-line. With $15\,RT$ the gene is halved by 1.4 copies in the cell. In the words of the last section these are 2.3 nmol/L, and that is nothing else than $K_\mathrm{R}$ *as the cell feels it*. In clean water the same repressor binds better, for there no wrong places draw it away. So never take a constant from a test tube and put it into a cell without a second look. *The wrong places belong to the constant.*

## Move the energy {#sec:swi-move-energy}

::: figure fig:swi-move-the-energy {fig=b3-10-move-the-energy interactive=move-the-energy width=1}
The shares of the three states, when the right place gets better and better. The polymerase has the weight 0.05, and the cell has ten repressors. In the moving figure you choose both the energy and the number of copies.
:::

At $8\,RT$ in @fig:swi-move-the-energy the repressors are there, and nobody notices them. At $13\,RT$ they have the place for half of the time. At $18\,RT$ they have it nearly always. Between "nothing" and "nearly shut" lie about five units of $RT$. That is about 12 kJ/mol. *This is why a single wrong letter in the place can break the switch.*

::: check chk:swi-weights
::: figure fig:swi-check-weights {fig=b3-10-check-weights width=1}
The states of another gene with their weights. Invented for this page.
:::

1. Which share of the time does the polymerase sit there?
2. The repressor is taken away. What is the share of the polymerase now, and how large was the fold change?
3. The number of repressors doubles. Which weight changes, and how?
:::
