---
title: Half a Molecule of Hydrogen
---

## One box of everything {#sec:krl-one-box}

Cannizzaro begins his course with Avogadro. Equal volumes of gases have equal numbers of molecules, if temperature and pressure are the same. He does not prove this at the start. He says: let us accept it, and see where it leads.

It leads to a balance for molecules. Fill two equal boxes, one with hydrogen and one with another gas. There are equally many molecules in both. So if the second box weighs 16 times as much, then one of its molecules weighs 16 times as much as one of hydrogen. You need not know *how many* there are.

::: figure fig:krl-equal-boxes {fig=f6-07-equal-boxes width=1}
Equal boxes, equal numbers. Each box has the same number of molecules, and only their weights differ. The numbers under the boxes come from page 9 of the print. In each box there is nothing but the gas; the weight of the box itself is taken away.
:::

And here Cannizzaro does something that looks like a trifle. He treats all gases alike, "without enquiring if they are simple or compound" [@cannizzaro1858, page 8]. Berzelius had not allowed this. He took equal numbers for the elements that are always gases, and not for compounds and not for vapours (@sec:krl-odd-vapours). For Cannizzaro steam, ether and the vapour of mercury stand in one line with oxygen. There is one rule, and nobody gets an excuse.

::: figure fig:krl-three-views {fig=f6-07-three-views-hcl width=1}
Hydrogen, chlorine and hydrogen chloride in three views: the volumes, the molecules and the numbers. Look for the row in which something is halved.
:::

## From air to hydrogen {#sec:krl-air-to-hydrogen}

In the books of the time the density of a gas is given against *air*, because air is what lies around every balance. The density of hydrogen chloride against air was 1.247 in an old measurement by Biot and Arago [@meyer1864, page 34]. But air is a mixture. It is a bad thing to build atoms on. So one has to change the ruler.

Hydrogen is 14.44 times lighter than air. A gas with the density 1 against air has 14.44 against hydrogen. And if we say that hydrogen shall have not 1 but 2, it has twice as much, about 28.87 [@cannizzaro1858, page 7].

::: definition def:krl-vapour-density-method (Vapour density method)
The **vapour density method** gives the weight of a molecule from the density of its gas or vapour. On the scale with 2 for a molecule of hydrogen, and with $d$ for the density against air at the same temperature and pressure,
$$ M = \qty{28.87}{} \times d. $$
*It needs* the idea of Avogadro, and a vapour whose molecules stay whole. *It gives* the weight of the molecule, and not the weight of an atom.
:::

::: example ex:krl-from-air-to-hydrogen (The weight of a molecule of hydrogen chloride)
Given: the density of hydrogen chloride against air is 1.247. By analysis, 1 part of hydrogen goes with 35.5 parts of chlorine. Find: the weight of the molecule.

*From the density:* $M = 28.87 \times 1.247 = 36.0$.

*From the analysis:* a molecule with 1 of hydrogen has $1 + 35.5 = 36.5$. A molecule with 2 of hydrogen has 73.

*Together:* the density is near to 36.5 and far from 73. So the molecule has 1 of hydrogen, and its weight is 36.5.

*Check.* Go back: $36.5/28.87 = 1.264$. The old measurement is 1.4 percent lower. That is a normal error for a gas on a balance, and it does not matter, for the next possible value lies at 2.53.
:::

::: figure fig:krl-air-to-hydrogen {fig=f6-07-air-to-hydrogen width=0.9}
One line, two rulers. The lower axis has the density against air, and the left axis has the weight of the molecule. The dots are gases of the print, with $d = M/28.87$. The ring is the old measurement for hydrogen chloride.
:::

Look at the work that is shared here. The density is rough, but it *chooses*: 36.5 or 73 or some other multiple. The analysis is sharp, but it cannot choose. Cannizzaro says openly that he does this. The densities give numbers that are only near, he writes in a note, and one comes nearer by "bringing the two into harmony" with the chemical ones [@cannizzaro1858, page 7]. That is why his table has such round numbers. The harmony is no cheating, as long as it is said aloud. Chapter 6 has shown what happens when a step of 2 is hidden: the wrong number looks just as good.

::: check chk:krl-molecule
@fig:krl-check-molecule has a line like the last one. A gas X has the density 0.59 against air, and a gas Y has 1.52. Read both weights from the graph. Then compute them. One of the two gases is ammonia. Which one?
:::

::: figure fig:krl-check-molecule {fig=f6-07-check-molecule width=0.85}
For @chk:krl-molecule. Read from the lower edge up to the line, and then to the left.
:::

## Why 2 and not 1? {#sec:krl-why-two}

One question is open. The lightest molecule is that of hydrogen. Would it not be natural to give it the number 1?

::: figure fig:krl-scale-of-two {fig=f6-07-scale-of-two width=0.9}
The same gases on two scales. On the left a whole molecule of hydrogen has 1, on the right it has 2. All the ratios are the same. Look at the red line in the middle.
:::

One may do so. Then hydrogen chloride has 18.25, water has 9, and everything is as true as before. But look into the acid. In its molecule there is only *half* as much hydrogen as in a molecule of the free gas. Half of 1 is 0.5. So on this scale there would be weights with a half in them, and the smallest piece would not be 1. Cannizzaro puts the piece at 1, and the molecule gets 2. The number 2 is a choice. The *half* is not.

## The argument {#sec:krl-half}

Here it is, the sentence from the page that is so easy to miss. Let us do it slowly.

::: example ex:krl-half-of-hydrogen (How many parts has a molecule of hydrogen?)
Given: on the scale with 2 for a molecule of hydrogen, the shares of hydrogen are 1 of 36.5 in hydrogen chloride, 2 of 18 in water, 3 of 17 in ammonia, 4 of 28 in ethylene, and 2 of 2 in the free gas. Find: the largest number of which all these shares are whole multiples, and what it says about the free gas.

*List the shares:* 1, 2, 3, 4, 2.

*Find the largest common part:* it cannot be more than 1, because 1 is one of them. And 1 goes into all the others.

*Turn to the free gas:* its share is $2 = 2 \times 1$. So a molecule of hydrogen has two of these pieces.

*Check.* Take the weights of the molecules on the other scale, with 1 for hydrogen gas. The shares are 0.5, 1, 1.5, 2 and 1. The largest common part is 0.5, and $1 = 2 \times 0.5$. Again two pieces. The answer does not depend on the scale.
:::

::: figure fig:krl-half-of-hydrogen {fig=f6-07-half-of-hydrogen width=1 interactive=krl-cannizzaro-machine}
The shares of hydrogen as bars. All are built from bricks of 1, and the free gas has two bricks. On the web you choose one of twelve gases. Its bar appears at its full length, and the shares of the elements fall out of it.
:::

Do you see what has happened? We have never looked at a molecule of hydrogen. We looked at *hydrogen chloride*, and it told us something about another gas. One cannot see on a loaf of bread that it was cut into halves. One sees it on a plate where only a half is lying.

The same thing can be shown by a second way, with volumes in the place of weights. This is the way of Avogadro.

::: derivation der:krl-half-of-hydrogen (A molecule of hydrogen can be halved) {lean="none: an argument on numbers of particles in gases, with a law of nature as its premise"}
*What we use.* One volume of hydrogen and one volume of chlorine make two volumes of hydrogen chloride. Equal volumes have equal numbers of molecules. All molecules of one gas are alike.

*Step 1.* Let one volume have $N$ molecules. Then $N$ molecules of hydrogen are used up, and $2N$ molecules of hydrogen chloride are there at the end.

*Step 2.* No hydrogen is lost or made. So the hydrogen of $N$ molecules is now spread over $2N$ molecules.

*Step 3.* All these $2N$ molecules are alike, so each has the same amount: $N/2N = 1/2$ of the hydrogen that one free molecule had.

*Result.* A free molecule of hydrogen has at least two equal parts, and in this reaction they part. With the same steps a molecule of chlorine has at least two parts as well.
:::

Read the result again and look for the words "at least". The argument shows that the molecule falls into two. It does *not* show that each half is one atom that can never be cut. For this Cannizzaro needs the table, with many gases, and even then he stays careful. That is the subject of the next section.

So what does the 1 say about the 2? *That a molecule of hydrogen gas has two pieces of the kind of which a molecule of hydrogen chloride has one.* If you wrote something like this at the start of the chapter, you were in the room.
