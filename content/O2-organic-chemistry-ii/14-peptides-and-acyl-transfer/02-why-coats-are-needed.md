---
title: Why Coats Are Needed
---

You want one small molecule, Gly-Ala. It has two units and one link. Both amino acids stand on the shelf, and each of them costs little. So why does the molecule cost so much more than the two together?

Two things are in your way. You know the first one from Chapter 5. When an acid and an amine meet, a proton jumps, and they lie side by side as a salt. An amino acid even does it with itself. Nothing in this pile has a good leaving group, and no link is made. Suppose for a moment that this is solved, and that links form as soon as you shake the box. Then the second trouble begins.

## One pair wanted, four pairs found {#sec:ser-one-pair-wanted}

In the Predict you had two bowls of magnets, glycine and alanine. Here is the answer.

::: example ex:ser-pairs (Two bowls, and how many pairs?)
*Glycine and alanine are joined at random, one link for each pair. How many different pairs are there? And how many different chains can be made from three different units, if each unit is used once?*

*Think in places.* A pair has a place at the N end and a place at the C end. For the N end you have two choices. For the C end you have two choices as well, because nothing forbids that glycine meets glycine.

*Compute.* $2 \times 2 = 4$. The pairs are Gly-Gly, Gly-Ala, Ala-Gly and Ala-Ala. In a chain of three different units there are 3 choices for the first place, then 2, then 1. $3 \times 2 \times 1 = 6$.

*Judge.* If all partners are equally ready, the pair that you want is a quarter of the pairs. And that is the kind case, because the pairs do not stop: each of them has two ends again and goes on to chains of three, four and five units.
:::

Did you write three? Many people do, because Gly-Ala and Ala-Gly sound like the same thing. They are two trains with different engines (@fig:ser-pairs).

::: figure fig:ser-pairs {fig=o2-14-two-units-four-pairs width=1}
A table of all pairs from two units. The row says who gives the acid end, and the column says who gives the amine end. One field in four has the pair that was ordered.
:::

With longer chains the numbers run away, and you should see once how fast.

::: example ex:ser-number-of-chains (How many chains of ten?)
*There are 20 common amino acids. How many different chains of three units can be made, and how many of ten?*

*Compute.* Each place has 20 choices. For three places $20^3 = 8{,}000$. For ten places $20^{10} = 1.02 \times 10^{13}$, ten million million.

*Judge.* Ten units are a small peptide. If you made one new chain in each second, day and night, you would need about 320,000 years for all of them. So nobody finds the right order by chance. Somebody has to *say* it, step by step.
:::

## Coats on, link, coat off {#sec:ser-coats}

How do you tell two molecules which ends they may use? You cover the ends that must be quiet. A group that is put on for a time, and is taken off later without harm to the rest, is called a *protecting group* (Chapter 2). In this chapter we say *coat*.

::: figure fig:ser-coat {fig=o2-14-coat-activate-join width=1}
One link by plan. Coat A covers the amine end of the first unit, and coat B covers the acid end of the second one. X is a good leaving group. Only one amine and one ready C=O are left, so only one link can form. Then coat A goes, and the next round can begin.
:::

Read @fig:ser-coat with the question "who has a pair that is free, and who has a C=O that is ready?". The first unit has a coat on its nitrogen atom. The coat takes the pair away from traffic, for example because it makes an amide-like group out of the amine, and an amide is hardly a base and hardly a partner (Chapter 12). The second unit has its nitrogen atom free. But its own acid end wears a coat too, and it does not react.

Now the C=O of the first unit gets a good leaving group, which we call X. It is the same idea as in Chapter 5: go *up* the ladder first, then the way to the amide is downhill. To make a C=O ready in this way is called to *activate* it. This step has to be paid for. The nitrogen atom of the second unit comes in, and X goes out. A and L, one link, and no choice left.

What makes a good coat? Three things. It goes on easily, it holds while the link is made, and it comes off under conditions in which the links stay and *the other coat stays too*. The last one is the art. If both coats fell at the same moment, you would be back at the box of magnets. Side chains such as that of serine have groups that react as well, so they often need coats of a third kind, which stay on until the very end.

For one link you count now: a coat on, another coat on, activate, join, a coat off. For the next link some of it comes again. A chain of a hundred units is long work.

## A chain on a bead {#sec:ser-bead}

For a long time the hard part was not the joining. After each step the product lay in a flask with everything that was left over, and it had to be cleaned. One peptide of only five units took eleven months in this way, and 7 % of it was left at the end [@mitchell2007].

The man who had made it was Bruce Merrifield in New York. His idea was so plain that it seems strange today that nobody had it before: *tie the chain to something that you can hold*. The C end of the first unit is bound to a small bead of plastic. The next unit comes in large excess, so that nearly every chain finds a partner. Then you pour the liquid away and wash the beads. What is not tied is gone, and the chain is still there (@fig:ser-bead).

::: figure fig:ser-bead {fig=o2-14-chain-on-a-bead width=1}
One round on a bead. The coat comes off, a unit with a ready C=O comes, the link is made, and everything that is not tied goes away with the wash. The same round comes again for each unit, and at the end the chain is cut from the bead.
:::

The first chain that grew on beads had four units, in 1962. A hormone of nine units followed. It took eight days and gave 32 %. In 1984 Merrifield had the Nobel Prize [@mitchell2007]. Today machines do these rounds.

But the bead has a price, and it is hidden in the word "nearly". A chain that misses its partner in one round is not washed away. It hangs on the same bead as the good ones, one unit short, and it goes on growing. You cannot take it out in the middle. So everything depends on one number, the yield of one step.

## The share that is left {#sec:ser-yield}

::: derivation der:ser-chain-yield (The share after many steps) {lean="none: one multiplication, repeated"}
Let $y$ be the yield of one step, the share of the chains that take part as they should. Let all steps have the same $y$, and let $n$ be the number of steps.

*First step.* After one step the share of good chains is $y$.

*Second step.* The second step works on this share only, and it gives $y$ times $y$. Each further step multiplies by $y$ again. After $n$ steps the share is
$$ Y = y^n . $$ {#eq:ser-chain-yield}

*Third step.* Turn it round. For a wanted share $Y$ after $n$ steps you need
$$ y = Y^{1/n} . $$ {#eq:ser-needed-yield}

*Check.* With $y = 1$ the share stays 1, for every $n$. With $y = 0.5$ and $n = 2$ a quarter is left, and you can count it with four chains on your fingers.
:::

Where does it hold? For a chain that is built one unit after the other. We count everything that belongs to one link as one step: the coat off, the washing and the joining. With $y$ equal in all steps this is a model. In a real chain some links are harder than others, and then $y$ is a kind of mean.

::: example ex:ser-fifty-steps (Fifty steps with 90, 99 and 99.5 %)
*A chain needs 50 steps. Which share is good at the end, if each step gives 90 %, 99 % or 99.5 %?*

*Guess first.* 90 % is a very good mark in school. What would you say for 50 steps?

*Compute.* $0.90^{50} = 0.005$, so half a percent. $0.99^{50} = 0.61$, so 61 %. $0.995^{50} = 0.78$, so 78 %.

*Judge.* At 90 % the work is lost: 199 of 200 chains have a fault. From 99 to 99.5 % is only half a percent in one step, and at the end it is 17 of 100 chains. In long plans the last half percent is the one that counts.
:::

::: figure fig:ser-yield {fig=o2-14-yield-to-the-power width=1}
The share of good chains against the number of steps, for four yields. The dots at 50 steps are the numbers of the example, with 95 % added. Computed from @eq:ser-chain-yield.
:::

Slide the two numbers yourself in @fig:ser-chain-yield. Ask it this question: which yield do you need, so that half of the chains are good after 100 steps? Guess, then slide, then compute with @eq:ser-needed-yield. The answer is 99.3 %, and most people guess far too low.

::: figure fig:ser-chain-yield {fig=o2-14-chain-yield width=1 interactive=chain-yield}
A hundred chains as dots. You choose the yield of one step and the number of steps, and you see how many of the hundred are still good.
:::

## The cell does it without coats {#sec:ser-cell}

Your body makes chains of hundreds of units all the time, in water, without a single coat. How can it?

It has the same two needs, a ready C=O and somebody who says the order. The first one it solves as you would. Each amino acid is first bound with its acid end to a carrier, a piece of RNA. The bond to the carrier is an *ester* [@wikipediaaminoacyl2026]. So the unit comes up the ladder, and the way down to the amide is open.

The second one is solved by a machine, the *ribosome*. It holds two carriers side by side, the one with the growing chain and the one with the next unit, and a tape with the message decides which carrier may come in. The nitrogen atom of the new unit attacks the ester, and the whole chain goes over to it [@wikipediapeptidyl2026] (@fig:ser-cell). No other amine is near enough to disturb. The place does the work of the coats.

::: figure fig:ser-cell {fig=o2-14-cell-does-not-need-coats width=1}
One link in the ribosome. The chain hangs as an ester on the left carrier. The amine on the right carrier comes in, and the chain changes its holder. Volume B1 tells how the message is read.
:::

Look at what moves here. The chain hands its C=O from one partner to the next. This is so common in living things that it has a name.

::: definition def:ser-acyl-transfer (Acyl transfer) {lean="none: a definition, with nothing to prove"}
An **acyl transfer** is an acyl substitution seen from the acyl group: the group leaves one partner and is taken by another one, from an O, N or S atom to an O, N or S atom. The word of the moves is A L.
:::

Is there anything new in it? Not in the chemistry. New is the question that it makes you ask, and it will carry you through the rest of the chapter: *who holds the acyl group now?*

One difference is worth a line in your notebook. On the bead a chain grows from its C end to its N end. In the ribosome it grows from the N end to the C end [@wikipediapeptidesynthesis2026].

::: check chk:ser-coats
Somebody wants Ala-Ser and has drawn the plan of @fig:ser-check-coat.

1. What is missing? Name each place that can react and should not.
2. Which pairs could the plan give as it stands? Take it that a link forms only at a C=O with X, and only with an amine end.
3. A chain of 21 units is made on a bead, and 82 % of the chains are good at the end. How large was the yield of one step? (The first unit is on the bead at the start.)
4. Why is a faulty chain on a bead worse than a faulty molecule in a flask that is cleaned after each step?
:::

::: figure fig:ser-check-coat {fig=o2-14-check-which-coat width=1}
For questions 1 and 2. The plan of a learner: alanine with a good leaving group X, and serine. No coat has been drawn.
:::
