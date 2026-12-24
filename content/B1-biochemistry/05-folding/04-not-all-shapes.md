---
title: Not all shapes
---

The native shape is the one with the lowest Gibbs energy. That says where the chain ends. But how does a chain *find* this shape? It cannot see it. It can only move, because the water pushes it from all sides.

## A sum that cannot be right {#sec:fld-levinthal}

In 1969 Cyrus Levinthal made a sum that every student of proteins should do once. It begins with the idea that sounds most natural: the chain tries one shape after the other until it hits the right one.

::: example ex:fld-levinthal (How long does it take to try all shapes?)
A chain has 100 residues. Each pair of angles has three windows on the map of @sec:pep-measured. The chain tries $10^{13}$ shapes in each second, which is about as fast as atoms can shake. How long does it need for all of them?

*Solution.* There are $3^{100} = 5.2 \times 10^{47}$ shapes. At $10^{13}$ in a second they take $5.2 \times 10^{34}$ s. A year has $3.16 \times 10^7$ s, so this is $1.6 \times 10^{27}$ years.

*Check.* Use factors of ten. $\log_{10} 3 = 0.477$, so $3^{100}$ is $10^{47.7}$. Take away 13 for the tries and 7.5 for the seconds in a year, and $10^{27.2}$ is left. The universe is about $1.4 \times 10^{10}$ years old, which is nothing beside it.
:::

And real chains? Many small proteins fold in some thousandths of a second, and the fastest ones need only a few millionths [@wikipediafolding2026]. So the sum is wrong by more than thirty factors of ten. This is known as *Levinthal's paradox*. No careful change of the numbers can repair it. With two windows for each residue in place of three you still get billions of years (@fig:fld-count-time).

::: figure fig:fld-count-time {fig=b1-05-count-against-time width=0.95}
The time to try all shapes of a chain at $10^{13}$ tries in a second, for two and for three windows at each residue. The band at the bottom shows how fast real small proteins fold.
:::

When a sum is so wrong, an idea in it must be wrong. Which one? Levinthal did not believe that proteins do magic. He wanted to show that *a chain does not try all shapes* [@wikipedialevinthal2026].

## Downhill {#sec:fld-funnel}

Think of a lock with a hundred wheels, and each wheel has three letters. If only the whole word opens it, you must try $3^{100}$ words. Now change one thing: a wheel clicks when it stands right, and then you leave it alone. You need at most three tries for each wheel, and 300 tries for the lock. The number of words is the same as before. What has changed is that a *partly right* answer is already better than a wrong one.

A chain has something like this click. A turn of a helix is made of neighbours, so it can form at once, in about a ten-millionth of a second [@wikipediafolding2026]. It is not firm, and it opens again. But when two such pieces touch with their oily faces, both last longer. Each right contact makes the next one easier. The click is soft, and a right wheel can slip back. Even so, the search is no longer blind.

A picture for this is the *folding funnel* (@fig:fld-funnel). The width shows how many shapes the chain still has. The depth shows the energy of a shape together with the water around it. High up the funnel is wide: a loose chain with a huge number of shapes. Going down it gets narrow, because fewer and fewer shapes have so many good contacts. *There is no fixed path.* Each chain comes down on a way of its own, as drops of rain on all sides of a valley reach the same lake.

::: figure fig:fld-funnel {fig=b1-05-folding-funnel width=0.95}
A funnel for folding, drawn to explain and not measured. Many ways lead down. A pit at the side holds a chain for some time in a wrong shape. The floor is the native state.
:::

The walls are not smooth. There are pits at the side: shapes with some wrong contacts that must open again before the chain can go on. A pit makes folding slow. A wrong S-S bridge is a deep pit, and this is why ribonuclease needed hours. A proline whose peptide link stands on the wrong side is another one (@sec:pep-flat).

## A chain that you can count to the end {#sec:fld-lattice}

A real chain has too many shapes for a list. So take a toy. Put six beads on squared paper, each bead on a corner of the squares, and each one next to the bead before. Two beads cannot have the same place. How many shapes are there? If we count a shape and its mirror image once, and do not count the turned ones, there are 36.

Now give the beads letters. Beads 1, 4 and 6 are oily, the others polar. Two oily beads that lie side by side and are not neighbours in the chain make a *contact*. Look at all the 36 shapes in @fig:fld-lattice. 28 have no contact, 7 have one, and **a single one has two**. This toy has a native state, and the letters have chosen it.

::: figure fig:fld-lattice {fig=b1-05-little-lattice-chain width=1}
All 36 shapes of a chain of six beads on squares. The oily beads are ochre. The thick frame marks the only shape with two contacts.
:::

Let each contact be worth 10 kJ/mol, as one square nanometre of oily surface is. Then at 25 °C the best shape alone has 88 percent of the chains, and the other 35 shapes share the rest. At 100 °C it has 76 percent. You can see here what was hidden in the formulas of the last section: *one* good shape stands against *many* poor ones, and heat gives weight to the many.

The toy also shows how fast the count grows. For 4, 6, 8, 10 and 12 beads there are 5, 36, 272, 2034 and 15,037 shapes. Each new bead gives nearly three times as many.

## In a crowd {#sec:fld-helpers}

A cell is not a thin solution. You have seen in Chapter 1 how full it is. A new chain with its oily side chains outside could stick to the next one before it is done, as in egg white. Cells have proteins that help against this. They are called *chaperones*.

One of them, found in bacteria and in the power stations of our own cells, is a barrel. Two rings of seven large chains form it, and each ring has a hollow inside (@fig:fld-helpers). An open chain holds on to the oily rim of the hollow. Then ATP binds, a lid closes the barrel, and the wall inside now has polar groups. The chain falls off the wall into a small room of its own. There it can fold with no other chain near it. After a while the lid opens again [@wikipediagroel2026].

::: figure fig:fld-helpers {fig=b1-05-helpers-of-folding width=1}
A barrel that gives a chain a room of its own, in three steps. The barrel has no knowledge of the right shape. It only keeps other chains away.
:::

Note what the barrel does *not* do. It holds no mould and no plan, and the same barrel serves many different chains. So Anfinsen's result stands. The letters decide the shape, and the helper gives them time and room.

And if nobody helps? At the end of @sec:pep-sheet a question was left open. A sheet has two edges that can still bond, and another strand can always come. If the strands of many opened chains lie down on each other, edge on edge, nothing ends the row. Long, thin fibres form, and they do not dissolve. They are called *amyloid*, and they are found in some diseases of the brain and of other organs [@wikipediafolding2026]. How these diseases begin is still being studied. For questions about them a doctor is the right person, and not a book on proteins.

::: check chk:not-all-shapes
1. What is wrong in the sentence "The chain tries all shapes, but it does so very fast"?
2. In the funnel, what do the width, the depth and a pit at the side stand for?
3. The toy chain has one shape with two contacts and 35 others. Why is the share of the best shape smaller at 100 °C?
4. A barrel helps a protein to fold. Somebody says: "So the shape comes from the barrel." What do you answer?
:::
