---
title: Joining by Chains
---

::: figure fig:rdc-opening {fig=m1-07-opening-two-flasks width=1}
Two flasks with 1800 units each. In both of them one link in a hundred is made. On the left the links lie anywhere, and they make pairs. On the right all 18 sit in one chain. Drawn by a program.
:::

Here are two flasks. Each of them holds a monomer, and in each of them one hundredth of the work is done. You can look at the molecules one by one.

In the first flask you find monomers, and here and there a pair. That is the step growth of Chapter 4. Everybody can join with everybody, so the pieces grow slowly, all of them together, and nobody is long before nearly all links are made.

In the second flask you find monomers, and among them a chain. It is not a short piece that will grow later. It is finished. There is nothing between one unit and a whole chain. If you come back after an hour, you find more chains of the same kind, and still a sea of monomer (@fig:rdc-opening).

The second flask holds something like styrene, the liquid that polystyrene is made from. (Styrene catches fire. It irritates the skin, the eyes and the airways, and breathing it for a long time harms the body [@pubchem2026]. We only compute with it.) Take pure styrene at 60 °C, with a few radicals in it. At a radical one molecule after the other joins, a thousand of them in *a third of a second*. And after an hour less than one hundredth of the liquid has changed.

How can the growth be so fast and the change so slow?

::: figure fig:rdc-three-views {fig=m1-07-three-views-polystyrene width=1}
Polystyrene in three views: a clear cup, a piece of one chain with a ring at every second carbon atom, and the short formula with brackets. Drawn.
:::

You may guess the answer already: there must be very few radicals. This chapter counts them. It needs three constants of a paper from 2024 and one idea of Volume P4, the steady state. From them come the number of living chains, the life of one of them, and its length. These three numbers explain nearly all of the rest: why more starter makes *shorter* chains, why warmth does the same, why a trace of the wrong substance can stop a whole kettle, and why another trace is put in on purpose.

One rule goes with us, as in the whole volume. **Ask how many chains there are, and what makes and ends one.**

A last word before we start. A large mass of monomer that joins gives off heat, and the heat makes it join faster. If the heat cannot get out, nothing holds it. In 2006 a reactor in a small factory ran away like this, and one worker died [@csb2007] (@sec:bat-twelve-percent). This reaction belongs into plants that are built for cooling and for relief. Chapter 8 has the numbers of the heat. Here it is mechanism and arithmetic, and no page of this chapter is an instruction.

## Goals

After this chapter you can:

- draw the four steps of a chain growth with half arrows;
- compute from three rate constants how many chains are alive, how long one of them lives, and how long it becomes;
- say what more starter and what more heat do to the speed and to the length;
- say what happens when the electron moves to another molecule;
- tell from a graph of the length against the conversion which sort of growth it was.

## Are you ready?

1. What does a half arrow mean, and what is a [[radical]]? (@sec:arr-hook and @def:rad-radical, both in Volume O1.)
2. A bath has a tap and a drain. Water runs in at 5 L/min, and 20 L stand in the bath all the time. How long does a drop stay? (@sec:nev-stock in Volume P4.)
3. A [[chain-reaction]] makes 200 turns for each start. What happens to it if you take away one carrier? (@def:whl-chain-length.)

The answers are: one electron moves, and a radical has an electron without a partner; 4 minutes; about 100 turns never happen, because a start gives two carriers.

If the second one was easy, you have the tool for the whole chapter. A stock is a flow times a stay. The living chains are such a stock.

## Predict

Somebody puts four times as much starter into the flask. What happens to the speed, and what happens to the mean length of the chains?

Choose for each of them: four times, twice, the same, half, a quarter. Write down your choice and one reason. We come back to it in @sec:rdc-four-times.
