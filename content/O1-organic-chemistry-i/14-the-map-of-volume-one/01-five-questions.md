---
title: Five Questions
---

A good doctor who sees a patient for the first time does not leaf through all diseases. She asks a few questions, always the same ones, and always in the same order. Each answer closes some doors. After five answers there are two or three doors left, and now she can think about those.

You will do the same with a molecule. The five questions are the five parts of this book, and @fig:map-gates has them in a row, like gates on a path.

::: figure fig:map-gates {fig=o1-14-five-questions-as-a-path width=1 interactive=path-with-an-unknown}
Five gates on one path. The name of the reaction stands behind the last gate, and you can stop before it.
:::

## The five gates {#sec:map-gates}

| Gate | The question | What you write | Where you learned it |
| --- | --- | --- | --- |
| 1, electrons | Which pairs are rich? | the best pair, and the second best | Chapters 3 and 4 |
| 2, places | Where can a pair go? | the poor places that can take a pair | Chapters 3 and 4 |
| 3, charges | What is left behind, and can it bear its charge? | the leaving group, the ion, the cation between two steps | Chapters 3, 8, 10 |
| 4, shape | Can the two ends meet in space? | the side, the turn of the chain, the crowd | Chapters 5, 6, 8, 9 |
| 5, hill | Which of the ways that are left has the lowest pass? | the main product, a share, "slow" or "nothing" | Chapters 7 to 13 |

Why this order? The first two questions need nothing but the drawing and your pencil. The third one needs a table. The fourth needs a model or a good eye, and the fifth needs a number that somebody has measured. So the cheap questions come first, and they throw out the most. If you begin with the hill, you will compare the heights of twenty ways, and eighteen of them were never open.

*One line for each gate.* Do not write more. A line that you can read again next week is worth more than half a page of doubts. If you cannot fill a line, write "I do not know" there and go on. This is an answer too, and it tells you which chapter to open.

## The unknown, gate by gate {#sec:map-unknown}

Now take the page from the beginning of the chapter. The molecule is 4-bromobutan-1-ol, and the partner is a hydroxide ion. @fig:map-guess shows the same meeting in three views.

::: figure fig:map-guess {fig=o1-14-three-views-of-a-guess width=1}
What you would see, what the particles do, and what you write. The page has five lines and no name of a reaction.
:::

**Gate 1, electrons.** Two oxygen atoms have lone pairs, one in the hydroxide ion and one in the chain. The ion is richer. The bromine atom has three pairs as well, but it holds them more tightly, and they begin nothing here. So the hydroxide ion begins.

**Gate 2, places.** Look at @fig:map-unknown-charges for the poor places of the chain. There are two. The hydrogen atom on oxygen can take a pair, because oxygen will keep the old one. The carbon atom beside bromine can take a pair, because bromine will leave with the old one. A third place is hidden: a hydrogen atom one carbon farther in, whose loss would make a double bond.

::: figure fig:map-unknown-charges {fig=o1-14-gate-one-electrons width=0.9}
4-Bromobutan-1-ol with its rich and poor places, a sketch by hand and not a calculation. The sign beside each area says the same as the colour, and the numbers are the three places of the text.
:::

**Gate 3, charges.** Which place goes first? A proton on oxygen goes in far less than a second, and a carbon atom waits. So first there is a step of a proton, and it gives an alkoxide ion. How much of it? A relative helps. Ethanol has a $\mathrm{p}K_\mathrm{a}$ of 15.9, and water has 14.0. With 1 mol/L of hydroxide, about $10^{14.0-15.9} \approx 0.013$ of the chains have lost their proton. That is one chain in eighty. Is this enough? Yes, if the ion is used up, for then the balance makes new ones.

**Gate 4, shape.** Now there is a pair on oxygen that is as rich as the hydroxide ion, and it is *tied to its own target*. Four carbon atoms away there is a poor carbon with a bromine atom on it. Can the pair reach it? It must come from behind, on the line of the C-Br bond. Take a model, or turn the one in @fig:map-bite. The chain bends round, the oxygen atom comes in from the far side, and nothing has to be forced. Five atoms stand in a ring, and a ring of five has little strain.

::: figure fig:map-bite {fig=o1-14-gate-four-shape width=1 interactive=gate-four-shape}
The chain bites its own tail. Oxygen stands behind the carbon atom, nearly in one line with the bond to bromine. The model is computed, and the two curved arrows on the right are the step.
:::

**Gate 5, hill.** What else could happen? A hydroxide ion could do the same exchange from outside. An alkoxide ion of a second chain could do it, and a long chain would grow. A base could take the hidden hydrogen atom. The first two need two particles that meet, and the ring needs only one that turns. You expect the ring.

So you write in the empty place on the right: a ring of four carbon atoms and one oxygen atom, a bromide ion and water. The ring is oxolane, which many bottles call tetrahydrofuran. You found it, and you never asked for the name of the reaction. If you want one now, look at what you have drawn. It is an SN2, and it is also the plan for an ether from Chapter 13, with both halves in one molecule.

## Ring or chain {#sec:map-ring}

"You expect the ring" is a guess. How good is it? The rate of closing is $k_1 c$, because one ion does it by itself. The rate of joining two chains is $k_2 c^2$. Divide one by the other:

$$\frac{\text{ring}}{\text{chain}} = \frac{k_1 c}{k_2 c^2} = \frac{C}{c}, \qquad C = \frac{k_1}{k_2}.$$

The number $C$ has the unit of a concentration. It is the concentration at which ring and chain are equally fast. Below it the ring is ahead. The share of the ring is $C/(C + c)$. This holds at the start, for $c$ falls while the chains are used up, and then the ring gets a larger part. Chemists have measured $C$ for a close relative of our case. In this relative the oxygen atom of a $\ce{COO-}$ group bites the far end of its own chain and pushes a bromide ion out [@weathers2005].

| Atoms in the ring | $C$ in mol/L | Share of ring at the start, at 0.1 mol/L |
| --- | --- | --- |
| 5 | 1600 | 99.99 % |
| 6 | 14.5 | 99.3 % |
| 7 | 0.0551 | 36 % |
| 8 | 0.00057 | 0.6 % |

What a fall! A ring of five would beat the chain even if you could pack 1600 mol into one litre, which nobody can. Pure water has 55 mol in a litre. A ring of eight has hardly a chance. But look at @fig:map-ring-share: if you thin the solution, the ring of eight comes up. There are now fewer partners about, and the chain has time to find its own end.

::: figure fig:map-ring-share {fig=o1-14-ring-against-chain width=1}
The share of rings at the start against the concentration, for three sizes of ring, computed from the measured numbers of the relative.
:::

Two things make this table. A short chain has its ends near each other, but the ring must bend its bonds. A long chain has no strain, but its two ends are seldom at the same place. The ring of five has a little of both troubles and not much of either.

::: example ex:map-ring-or-chain
**Five lines for the unknown.** *Write the answer for 4-bromobutan-1-ol and a hydroxide ion in five lines, and say how sure you are.*

*Solution.*

1. Electrons: the pair of the hydroxide ion, and then the pair of the alkoxide ion.
2. Places: the proton on oxygen, and then the carbon atom beside bromine.
3. Charges: bromide leaves well, and the minus sign ends on it.
4. Shape: the chain can bend, and the pair comes from behind. Five atoms make a ring with little strain.
5. Hill: one particle is enough for the ring, and two are needed for all others. Expected: oxolane, nearly all of it.

*How sure?* We are sure of the ring as the main product. We are less sure of "nearly all". The number 99.99 % is for a relative with a $\ce{COO-}$ group, and it counts only the ring against the chain. Some hydroxide ions will reach the carbon atom with bromine first.

*Check.* Count the atoms. $\ce{C4H9BrO + OH- -> C4H8O + Br- + H2O}$ has 4 C, 10 H, 1 Br and 2 O on each side, and the charge is $-1$ on both.
:::

## When a gate stays shut {#sec:map-shut}

Often the most useful answer is "no". Put 1-bromo-2,2-dimethylpropane through the gates, with ethoxide as its partner. Gate 1: a rich pair. Gate 2: a poor carbon atom with bromine. Gate 3: bromide leaves well. So far it looks like any other bromide, and a person who works from likeness would write the ether at once.

Gate 4 stops you. Three methyl groups stand round the next carbon atom, and one of them is always in the way of a pair that comes from behind. Could the base take a hydrogen atom and make a double bond? The next carbon atom has no hydrogen atom. Could the bromide ion leave first? Then a primary cation would stay behind, and gate 3 says no. What is left is "nearly nothing". Chapter 8 has the number: with 1 mol/L of ethoxide at 55 °C half of it is still there after 2.7 years.

So a shut gate is not a hole in your knowledge. It is a prediction, and somebody has tested it.

::: misconception mis:map-looks-alike (What looks alike reacts alike)
Look at the first pair in @fig:map-error-likeness. Both molecules are $\ce{C5H11Br}$, both have bromine at the end of the chain, and both have a branch. With ethoxide one gives an ether and the other gives next to nothing. Now look at the second pair. A long ion bites its own tail, and a small ion meets a stranger. The drawings have nothing in common, and the step is the same: a pair comes from behind, and bromide goes. So the likeness that counts is not in the drawing as a whole. It sits at two spots, the pair and the place. When Daniel Domin and his colleagues let students sort compounds, the feature by which the students sorted was not stable. It moved with the topic of the week [@domin2008]. We read the abstract only. So before you say "this is like that", go through @sec:map-gates and say *at which gate* the two are alike.
:::

::: figure fig:map-error-likeness {fig=o1-14-error-by-likeness width=1}
Two molecules that look alike and go two ways, and two that look different and do the same.
:::

::: check chk:map-five
1. In @fig:map-check-five you see a case with five empty lines. Fill them in. Do not write a name.
2. Which gate decides between 1-bromobutane and 2-bromo-2-methylpropane when each of them stands in water?
3. A friend says: "4-Bromobutan-1-ol is a bromide, and with a base bromides give alkenes." Which gate did your friend skip?
4. A ring of seven has $C = 0.0551$ mol/L in the table. At which concentration do you get 90 % ring at the start?
5. What do you write for 7-bromoheptan-1-ol and a base at 0.1 mol/L: the ring of eight, or a chain?
:::

::: figure fig:map-check-five {fig=o1-14-check-five-lines width=1}
A case for the check questions, with five lines to fill in.
:::
