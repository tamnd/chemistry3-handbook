---
title: A stiff thread in water
---

An engineer who gets a new material bends it, lets it hang and pulls at it. Let us do the same, on paper. The helix is 2 nm thick and can be millimetres long. If it were as thick as a thread of sewing cotton, 0.2 mm, one millimetre of it would be a hundred metres. Does such a thread lie straight, or does it fall into a tangle?

## How far does it remember its direction? {#sec:dhm-stiffness}

::: figure fig:dhm-stiff-then-soft {fig=b3-02-stiff-then-soft width=1}
The same thread at three scales: a piece of 10 nm, a piece of 100 nm and a piece of 1 µm. The first one is a rod and the last one is a curl. Drawn by a program that turns each little step by chance.
:::

Stand on the thread and look along it. Close to you it goes straight on. Far away it may go anywhere, because the water has pushed it a little at each place, now to this side and now to that. Somewhere between lies a length on which the direction is forgotten (@fig:dhm-stiff-then-soft).

::: remark rem:dhm-persistence (The persistence length)
For a stiff thread in warm water the mean of $\cos\theta$, where $\theta$ is the angle between two directions at the distance $s$ along the thread, falls like $\mathrm{e}^{-s/P}$. The length $P$ in it is called the *persistence length*. A stiff thread has a long one. After one $P$ the mean of the cosine is $1/\mathrm{e} = 0.37$, like that of an angle of 68 degrees.
:::

For DNA in salt water at 25 °C, $P$ is about 48 nm [@geggier2011]. The round number is 50, and we use it. That is 150 pairs, or 14 turns, or 25 times the width. How much does one pair bend against the next? On average (the root of the mean square) about 6.6 degrees. The motion of heat is enough for this. You see it as a rod on the scale of a protein and as a thread on the scale of a cell.

What makes it stiff? You know both answers already. When a helix bends, the plates open a little on the outer side, and stacking is lost. And the phosphates on the inner side come closer, against their charge. The measurements fit this. In warm water the thread gets softer: 53 nm at 5 °C, 44 nm at 42 °C and 36 nm at 60 °C [@geggier2011]. And ions with several charges make it softer too, down to 25 or 30 nm [@baumann1997]. A *single* strand has almost no stiffness. Its $P$ is less than 1 nm [@smithcui1996]. So two soft strands make one stiff helix. That is the work of the stacked plates.

## From a thread to a ball {#sec:dhm-coil}

Let the thread be much longer than $P$. Think of it as a chain of straight pieces, each of the length $2P$, and each with a new direction. This is a random walk (@def:stw-random-walk). The walker takes $N = L/2P$ steps of the length $2P$, and the mean square of the way is $N(2P)^2$:

$$ \langle R^2 \rangle = \frac{L}{2P}(2P)^2 = 2PL , \qquad R \approx \sqrt{2PL} . $$ {#eq:dhm-coil}

$R$ is the distance between the two ends. The thread itself fills a loose ball that is about as wide. Why $2P$ and not $P$? Add up the mean of the cosine over the whole thread, and the factor comes out [@wikipediawormlikechain2026]. The rule holds for $L$ much longer than $P$. For the gene of insulin, 475 nm long, it gives 218 nm, and the full formula gives 206.

::: example ex:dhm-ball (Too large for the cell)
**The DNA of *E. coli* has 4.64 million pairs. How wide is the ball that it makes in salt water?** *First the length, then the rule.*

*Length:* $4.64\times10^6 \times 0.332$ nm = 1.54 mm.

*Ball:* $R = \sqrt{2 \times 50\ \text{nm} \times 1.54\times10^6\ \text{nm}} = \sqrt{1.54\times10^8}$ nm = 12,400 nm = 12 µm.

*Compare.* The cell is about 2 µm long [@wikipediaecoli2026]. The ball is six times as wide as the cell is long, and the thread is 770 times as long as the cell.

*How good is it?* We forgot two things. The DNA of *E. coli* is a ring, and a ring makes a smaller ball. And a thread cannot go through itself, which makes the ball larger. So it is an estimate: *about ten micrometres*, and not two.
:::

::: figure fig:dhm-ball-and-cell {fig=b3-02-ball-and-cell width=1}
The loose ball of the DNA of *E. coli* and the cell it comes from, at one scale. The path is computed by chance with 2000 steps and is not that of a real molecule.
:::

@fig:dhm-ball-and-cell shows a riddle that this chapter cannot solve. The DNA is in the cell, so something must hold it together and pay for it. The ball does not shrink by itself: there are far more loose ways to lie than tight ones, and each phosphate pushes. You have met two helpers on these pages: ions with several charges, and winding. Chapter 3 starts here.

## Pull {#sec:dhm-pull}

Pull at the two ends of the ball. At first the thread gives way at almost no force. You are not stretching the material. You are taking away its choice of ways to lie, as you do with a rubber band. The force that matters is $kT/P$, the energy of heat divided by the persistence length:

$$ \frac{kT}{P} = \frac{\qty{4.1}{}\times10^{-21}\ \text{J}}{50\times10^{-9}\ \text{m}} = 8\times10^{-14}\ \text{N} = \qty{0.08}{}\ \text{pN} . $$

This is about the weight of ten cells of *E. coli*. With some piconewtons the thread is nearly straight. Then for a long time nothing much happens. And at 65 pN it gives way at once, and gets 70 percent longer [@smithcui1996].

Is that number in line with our table? Work is force times way. For one pair the way is $0.7 \times 0.332 = 0.23$ nm, and the work is $65\times10^{-12} \times 0.23\times10^{-9} = 1.5\times10^{-20}$ J. For a mole of pairs this is 9.1 kJ. The ten steps lie between 2.5 and 9.4 kJ/mol. *One number comes from heat and the other from a pull, and they have the same size.*

So here is the data sheet of the material. It is held by its stacks. It is kept in peace by its salt. It opens at its weak places, it is stiff for 150 pairs and soft beyond, and a wrong pair costs it a few kilojoules. None of this needs a reader. But each point will be *used* by one.

::: check chk:dhm-thread
1. Is a piece of 30 pairs a rod or a curl?
2. A thread is four times as long as another one. How much wider is its ball?
3. One strand has $P$ below 1 nm, and the helix has 50 nm. What will a long DNA look like if a piece in its middle is open?
4. A drawing of a cell shows its DNA as a small loose knot in the middle, with a lot of free room around it. What is wrong with the picture?
:::
