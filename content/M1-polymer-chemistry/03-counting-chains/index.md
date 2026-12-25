---
title: Counting Chains
---

::: figure fig:avg-opening {fig=m1-03-opening-one-label-two-masses width=1}
One bottle, one label, two molar masses. The numbers are those of a real certificate. The bottle is drawn from imagination.
:::

In a store room stands a bottle with white pellets. The label says that this is a polyethylene. Then come two lines:

> 18,310 g/mol
>
> 53,070 g/mol

Both lines give the molar mass of what is inside. They do not agree. The second number is nearly three times the first.

Has somebody made a mistake? You look for the certificate, and it is a serious paper. The National Bureau of Standards of the United States printed it in 1978, with the names of nine people who measured. The bottle was sold *so that other laboratories could test their own instruments* with it [@nbs1475]. Below the two numbers stands a table with 57 lines. It says which part of the mass sits in short chains and which in long ones. Nobody made a mistake. Both numbers are right.

With water such a thing cannot happen. Each molecule in a glass of water has the same mass, give or take an isotope, so there is one molar mass and no question. A sample of a plastic is another kind of thing. It is a crowd. Some of its chains have fifty units and some have twenty thousand, and all of them lie in the same pellet (@fig:avg-three-views). If you want one number for a crowd, you have to say what you mean by it.

::: figure fig:avg-three-views {fig=m1-03-three-views-of-a-sample width=1}
One sample in three views: the pellets that you see, forty chains out of the crowd, and the curve that says how the mass is shared among the lengths. The curve is measured. The forty chains were drawn by lot from this curve by a program, so they are simulated. Their averages are 12,300 and 32,100 g/mol, far below those of the label: forty chains are too few to know a crowd.
:::

This chapter asks how one powder can have two molar masses, and what each of them is good for. The answer is a question back: *who is asked?* You can ask each chain how heavy it is, or you can ask each gram in what kind of chain it lives. The chains and the grams do not give the same answer. Once you see this, a good part of polymer chemistry opens, because each method of measuring asks one of the two, and most of them do not tell you which.

At the end the 57 lines are yours. You will cut the measured curve into strips, compute both averages, and lay your numbers beside those of the certificate.

One word before we start. A *chain* has a length and a molar mass. A *sample* has averages. In this book you will not read "the molar mass of polyethylene", because there is no such number. There is only the average of *this* sample, in *this* bottle.

## Goals

After this chapter you can:

- compute the number average and the mass average of a list of chains, and say why the second is never the smaller one;
- say of a method whether it counts chains or weighs them;
- go from the volume that leaves a column of small gel beads to a molar mass, with a calibration;
- get both averages from a measured curve, and say how far to trust each of them.

## Are you ready?

You need three tools, and you have used all of them before.

1. A sample has the values 10, 10 and 40. What is the mean, and how far from it is a typical value? (Chapter 3 of Volume F3 has the [[standard deviation]].)
2. How many moles are 5 g of chains with 20,000 g/mol? (The [[molar mass]] stands in Volume P1.)
3. The decimal logarithm of a molar mass in g/mol is 4.0. What is the molar mass? And if the logarithm is 4.3?

The answers are: the mean is 20, and the typical distance is 14 (the root of the mean square: the distances are 10, 10 and 20); 0.00025 mol, a quarter of a millimole; 10,000 g/mol, and 4.3 is a factor of 2 more, so 20,000 g/mol. Remember the last one. On a logarithmic axis each step of 0.3 doubles the chain.

If the first [[chromatography]] of your life was a line of ink on wet paper, that is enough for @sec:avg-large-ones-first.

## Predict

Somebody takes 10 g of chains with 10,000 g/mol and 10 g of chains with 100,000 g/mol, and mixes them well. What is the mean molar mass of a chain in this mixture? Is it near 55,000 g/mol?

Write down a number and one sentence that defends it. We come back to it in @sec:avg-mixing.
