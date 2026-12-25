---
title: The Drift
---

The first chains take four A for each B. Good for the chains. But what does it do to the flask?

## What is liked goes first {#sec:cop-goes-first}

Take 1000 molecules, 500 A and 500 B. Let 100 of them go into chains. By our rule about 79 of these are A and 21 are B. Now there are 421 A and 479 B left. The mixture is not half and half any more. The next chains grow from *this* mixture, so they have less A than the first ones. And they too take more A than there is.

It is like a bowl of nuts and raisins at a party, when all guests like the nuts better. The first handful is mostly nuts. The last guest gets raisins. No guest has changed his mind. The bowl has changed.

This change of the mixture, and of the chains with it, is called the **drift.**

::: figure fig:cop-drift-of-the-mix {fig=m1-09-drift-of-the-mix width=1 interactive=drift-of-the-mix}
Our model pair from equal amounts. The mixture that is left, the chains that form now, and all chains together, against the conversion. In the moving figure you choose the conversion and see a chain of this moment.
:::

::: example ex:cop-drift (From the first to the last chain)
We go in small steps, as with the 1000 molecules, only that a program does it with 4000 steps. The numbers are shares of A.

| conversion | mixture | chains that form now | all chains so far |
| ---: | ---: | ---: | ---: |
| 0 % | 0.50 | 0.80 | 0.80 |
| 10 % | 0.47 | 0.78 | 0.79 |
| 30 % | 0.39 | 0.72 | 0.76 |
| 50 % | 0.28 | 0.60 | 0.72 |
| 70 % | 0.13 | 0.37 | 0.66 |
| 90 % | 0.01 | 0.03 | 0.55 |

Follow the third column. At half conversion the new chains still have more A than B. At 70 % this has turned. At 90 % there are 3 A in 100 units. These are the columns of @fig:cop-opening, from the left to the right.
:::

The last column must end at 0.50. When everything has reacted, all that was in the flask is in the chains. So the mean is right at the end, and it tells you nothing about the single chain.

## By hand, for our pair {#sec:cop-by-hand}

For most pairs a program has to do the small steps. For the pair 4 and 1/4 you can do it on a napkin, and it is worth it.

Both ends take A and B in the proportion $4 f_1 : f_2$. So in each small step A goes four times as fast as B, *each compared with what is left of it*. In the time in which B falls to a half, A falls to a half four times over. That is one sixteenth.

$$ \frac{\text{A left}}{\text{A at the start}} = \left( \frac{\text{B left}}{\text{B at the start}} \right)^{4} . $$ {#eq:cop-fourth-power}

Try it. From 500 B are 250 left. From 500 A there are $500/16 = 31$ left. Together 281 of 1000 remain, so the conversion is 72 %. The share of A in the mixture is $31/281 = 0.11$. Look into the table, between 70 % and 90 %. It fits.

A small lead at each step makes a steep fall at the end. You know this from the half-lives of Volume P4: two substances with different half-lives do not stay together for long.

## The mean hides it {#sec:cop-mean-hides}

::: figure fig:cop-mean-hides {fig=m1-09-mean-hides-the-spread width=1}
All chains of the model pair at 90 % conversion, sorted by their share of A. The mean of all is 0.55, but only 11 of 100 units sit in chains between 0.5 and 0.6.
:::

A laboratory takes the finished product and measures how much A is in it: 55 of 100 units. Correct. Yet the chains in it go from 80 in 100 down to almost none (@fig:cop-mean-hides). It is like a family with a grandmother of 80 and a grandchild of 2. The mean age is 41, and nobody at the table is 41.

Does it matter? Often yes. Chains with much A and chains with much B may not mix well. A clear plastic can get cloudy, and a tough one brittle. We say this here as a warning only. Why two sorts of chains part from each other is a question for Volume M4.

And it is a trap for the measurement. If you want to know what the *first* chains look like, you must look at them before the mixture has changed. The runs of the paper of 2020 that we use below were ended when less than a tenth had reacted [@peltekoff2020]. Now you know why.

## How to keep it constant {#sec:cop-keep-constant}

What could a plant do if it wants all chains alike? With @fig:cop-drift-of-the-mix in front of you, you find three ways yourself.

1. *Stop early.* The first tenth of the chains are nearly all alike. But then nine tenths of the monomer must be taken back and used again.
2. *Start at the crossing.* At the azeotropic mixture of @eq:cop-azeotrope nothing drifts. But then the plastic has the composition that nature gives you and not the one that you wish for. And many pairs have no crossing.
3. *Give back what is taken.* The chains take four A for each B. So let four A and one B flow in, at the speed at which they go. The mixture stays half and half, and each new chain is like the first one.

::: figure fig:cop-feed {fig=m1-09-feed-to-stay-constant width=1}
The third way, as an idea and not as a recipe. The mixture has as many A as B. What flows in has the composition of the *chain*, and so the mixture stays as it is.
:::

The third way surprises many people. To keep a mixture of one to one, you do not add one to one. You add what goes *out*. Think of the bath with the tap and the drain in Chapter 7.

A drift is not always a fault. If it is slow and wanted, one gets a *gradient copolymer*: chains that begin with much A and end with much B, in the same chain [@wikipediacopolymer2026]. But for this each chain must live as long as the whole reaction. The chains of this chapter do not. Those of Chapter 10 do.

::: check chk:cop-first-and-last
::: figure fig:cop-check-first-and-last {fig=m1-09-check-first-and-last width=1}
Two chains of our model pair from one flask, sixteen units each.
:::

1. Which chain of @fig:cop-check-first-and-last was born first?
2. For our pair the quotient A to B in the chain is four times the quotient in the mixture. What was the mixture when each of them was born? (Sixteen units are few, so your answer is rough.)
3. Somebody says: "The flask must have been badly stirred, or the chains would be alike." What do you answer?
:::
