---
title: Too fast to forget
---

A formula with a hill has a silent sentence in it: *before the next pass comes, the molecule has forgotten where it came from.* Most of the time this is true. This section shows how long the forgetting takes, and what you see when there is no time for it.

## Energy needs time to spread {#sec:dyn-spread}

A new bond has been made, and the molecule has fallen down from a pass. Its energy is now in the atoms around the new bond, because these are the ones that moved. The bonds are springs, and the springs are coupled. So the energy goes from one to the next, until each of them has its share by chance (@sec:alo-portions).

::: figure fig:dyn-energy-spreads-in-a-molecule {fig=o3-13-energy-spreads-in-a-molecule width=1}
A model of a chain of six atoms. At the start all the energy is in one end. The darker the ring round an atom, the more energy it has. After a few picoseconds nobody can say where the energy came in.
:::

How long does it take? In many molecules a picosecond or a few of them. It can be much longer when the coupling is weak. The pair of iodide with iodomethane is such a case. When it was given energy, it fell apart in two steps of time, with about 0.75 and 10 ps [@wester2021]. One number would be enough if all the pairs had forgotten equally fast.

Compare this with the time that a molecule stays in a valley. If it stays for nanoseconds, it has forgotten everything, and each way out gets the share that its pass allows. If it stays for a tenth of a picosecond, it leaves with its memory.

## Twins that are not equal {#sec:dyn-twins}

::: figure fig:dyn-twins-that-are-not-equal {fig=o3-13-twins-that-are-not-equal width=1}
The radical cation of an enol becomes the radical cation of acetone. An H atom moves to the $\ce{CH2}$ group and makes it a methyl group. Now there are two methyl groups with equal bonds, one of them new and one of them old.
:::

Here is the finest test that we know. In a vacuum an ion is made that has the skeleton of acetone, but one H atom sits on the oxygen atom. The H atom moves to the $\ce{CH2}$ group. The product is the ion of acetone, and it has two methyl groups (@fig:dyn-twins-that-are-not-equal). On paper nobody can tell them apart. Then the ion loses one of them.

*Say first what the hill foretells.* The two bonds are equal, so the two passes are mirror images. The ratio must be 1 : 1. Heights cannot change this, and the temperature cannot change it either.

*What was found.* The new methyl group is lost more often than the old one. Trajectories on a computed surface gave between 1.4 and 1.9 new ones for one old one, with energies from 4 to 75 kJ/mol above the pass, and the authors write that this agrees with the measurements [@zhou2008].

So the model "it has forgotten" is ruled out for this ion. The energy was set free at the new methyl group, and a part of the ions broke before it had gone elsewhere.

The new group also has another advantage: it is already swinging. In the same ion the angle between the new group and the oxygen atom swings when it is born, and this swing goes on into the breaking of the bond [@nummela2002]. A molecule can remember a *motion*, too. In one family of rings, two starting molecules differ only in the side on which one group stands. On paper both go through the same middle. Still each of them gives its own ratio of products [@hare2016]. Jerome Berson called this a memory effect.

## How to test a memory {#sec:dyn-memory-test}

You think that a middle species M has a memory. What would rule this out? Give the molecule more time or less time, and see if the ratio moves.

In a gas you can do this with the pressure. Each hit by a neighbour takes energy away. A molecule that has been cooled does not react any more. So at a high pressure only the *early* ones give a product, and these remember most.

Here is a small model for twins like those of acetone. The energy is born in the left half. The hot half loses its group with the rate constant $k$. The energy goes from one half to the other with the rate constant $s$, forth and back alike. A hit ends the story with the rate constant $w$, and $w$ grows with the pressure.

::: derivation der:dyn-memory (How much is remembered) {lean="none: the balance of two populations in a model"}
Follow the molecules with the energy in the right half. They come from the left half with the rate $s$ and leave with $k$, $s$ and $w$. Over the whole time as many leave as come. Let $T_\mathrm{L}$ and $T_\mathrm{R}$ be the total times that the energy spends in the left half and in the right half. Then
$$ s\,T_\mathrm{L} = (k + s + w)\,T_\mathrm{R} . $$
Each half gives product at the rate $k$, so the ratio of the products is the ratio of the times:
$$ \frac{\text{left}}{\text{right}} = \frac{T_\mathrm{L}}{T_\mathrm{R}} = 1 + \frac{k + w}{s} . $$ {#eq:dyn-memory}
:::

Read it at both ends. If the energy spreads much faster than all other things happen, $s$ is large, and the ratio is 1. That is the world of the hill. If a hit or a reaction comes faster than the spreading, the ratio is large.

::: figure fig:dyn-memory-test {fig=o3-13-memory-test width=1}
A model with invented numbers: $s = \qty{1}{1/ps}$ and $k = \qty{0.1}{1/ps}$. The ratio of left to right grows with the number of hits in a picosecond. The dashed line is a molecule without a memory. The numbers beside the points are the shares of the molecules that react at all.
:::

With no hits the ratio is 1.1, and hardly anybody would see this. With one hit in a picosecond it is 2.1. But now only one molecule in eleven reacts. A strong memory and a good yield do not go together in this model.

In a liquid you cannot turn the pressure up as easily. There the neighbours are always near, and people change the solvent instead: a thick one, a thin one, a heavier one. If the ratio stays, the memory is ruled out or is too short for this test.

::: figure fig:dyn-check-memory {fig=o3-13-check-memory width=1}
For the questions. Three molecules that were born with energy at the star. Below each stands the time that it has before it reacts.
:::

::: check chk:dyn-memory
1. The energy spreads in 1 ps in all three molecules of @fig:dyn-check-memory. Which one will show a memory, and which one will not?
2. Why are twins such a good test? What can you leave out of the discussion?
3. Use @eq:dyn-memory with $s = \qty{2}{1/ps}$, $k = \qty{0.2}{1/ps}$ and no hits. What is the ratio?
4. Somebody finds the ratio 1.0 for two equal groups. Has the molecule no memory at all?
:::
