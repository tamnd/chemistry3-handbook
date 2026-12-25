---
title: One Electron at a Time
---

## A box of iron and sulfur {#sec:nad-iron-sulfur}

A hydride is a clumsy thing. It drags a proton along, and it needs the two carbon atoms to come within three ångströms of each other. What if you only want to move the electron, and nothing else, through a wall of protein?

Then take a metal. An iron ion can be $\ce{Fe^3+}$ or $\ce{Fe^2+}$. The difference is one electron, and no atom has to move far.

::: definition def:nad-iron-sulfur (Iron-sulfur cluster) {lean="none: a definition, with nothing to prove"}
An **iron-sulfur cluster** is a group of iron ions with sulfide ions, $\ce{S^2-}$, between them. As a rule, sulfur atoms of the amino acid cysteine tie it to a protein. In the proteins of this volume it takes and gives **one** electron.
:::

@fig:nad-clusters has the two common kinds. The small one is a flat rhomb of two irons and two sulfides. The large one is a cube, with iron and sulfide taking turns at the corners [@wikipediaironsulfur2026].

::: figure fig:nad-clusters {fig=b2-04-cluster-shapes width=1}
Two clusters, 2Fe−2S and 4Fe−4S. Orange is iron, and yellow is sulfur. The four outer sulfur atoms belong to cysteines of the protein. A drawing of the bonds, and not to scale.
:::

Four irons in the cube, so four electrons? No, one! In the common kind the empty cube has two $\ce{Fe^3+}$ and two $\ce{Fe^2+}$, and the full one has one $\ce{Fe^3+}$ and three $\ce{Fe^2+}$ [@wikipediaferredoxin2026]. The next electron would have to squeeze in beside charges of its own kind, and that costs far too much. The one electron that comes does not sit on one iron atom, either. The cluster shares it. So each atom changes only a little, and little has to be rearranged. This is why the exchange is fast.

As with flavins, the protein sets the potential. One protein machine of photosynthesis has three clusters of the same kind, all of them cubes. Two of them were measured at −0.22 and −0.23 V. The third one is below −0.55 V [@richardson2021]. The same box, and more than 0.3 V between them, only because the surroundings differ!

## Haem, again {#sec:nad-haem}

You know haem from the blood, where it carries $\ce{O2}$. There the iron stays $\ce{Fe^2+}$, and the oxygen sits on it like a bird on a branch. In a **cytochrome** the same kind of ring has another job. The protein closes both sides of the iron, so that no $\ce{O2}$ gets on. What changes is the iron itself:

$$ \ce{Fe^3+ + e- <=> Fe^2+} . $$ {#eq:nad-haem}

::: figure fig:nad-haem {fig=b2-04-haem-electron width=1}
One ring, two jobs. Left, the haem of the blood binds $\ce{O2}$ and lets it go. Right, the haem of a cytochrome takes an electron and lets it go.
:::

**Cytochrome c** is a small protein with one such haem and a potential of +0.25 V [@wikipediacytochromec2026]. It carries *one* electron. Now count: $\ce{O2}$ needs four, to become two molecules of water. So four cytochromes must come, one after the other. What happens to an $\ce{O2}$ that has got only one or two of its four electrons? Chapter 10 has a machine that does not let it go before it has them all.

## How far can an electron jump? {#sec:nad-how-far}

Between two clusters there is protein, and protein conducts no current. Yet the electron comes across. It is so light that it does not need a path. It can vanish here and turn up there, without ever being in between. This is tunnelling (@sec:pas-tunnel), and it has a price. With each additional ångström it becomes less likely, and after some distance it is hopeless.

For proteins the limit is about **14 Å**, from the edge of one group to the edge of the next one [@martinmatyushov2017; @lienemann2021]. This is less than the thickness of a membrane, and much less than the size of the big enzymes.

*What do you do if the river is too wide for a jump?* You put stones into it. That is what a chain of clusters is.

::: example ex:nad-stepping-stones (Seven stones)
In Complex I of the breathing chain, electrons go from a flavin over seven clusters to ubiquinone [@wikipediacomplexi2026]. The longest hop on this way is 14.1 Å from edge to edge [@martinmatyushov2017]. How many hops does an electron make, and what would happen without the third stone?

*Solution.* Flavin, seven clusters, ubiquinone: these are nine stations and 8 hops. If one stone is missing, one hop must cover the way of two. Even two short hops of 8 Å would become more than 16 Å, because the width of the missing cluster is added. That is beyond the limit, and the chain is cut.

*Check.* The longest hop is just at the limit. This fits, for more would not work, and less would need more clusters. For the whole way, 90 to 200 µs are reported [@martinmatyushov2017]. Even with 200 µs, 5000 electrons a second could go through, one after the other.
:::

So this is what a cluster can do that NADH cannot. NADH must *travel*, turn round and fit into a pocket. A cluster stays where it is, and only the electron travels. A hydride has to be handed over at 3 Å. An electron jumps 14.

::: remark rem:nad-not-a-wire (Is it a wire?)
Not quite. In a wire many electrons move together, and each metal atom shares them with all others. Here one electron sits on one stone at a time, and it needs a stone that is free. It goes where the next potential is lower *for it*, or nearly so. A small climb between two stones is allowed, if a long fall comes after it.
:::

::: check chk:nad-one-or-two
@fig:nad-check-one-or-two is a table with five carriers and empty boxes.

1. Fill the boxes: how many electrons does each carrier take at one time?
2. Which of them swim in water, which swim in a membrane, and which stay in one place?
3. How many full cytochromes c are needed for one $\ce{O2}$, and how many NADH?
:::

::: figure fig:nad-check-one-or-two {fig=b2-04-check-one-or-two width=1}
For @chk:nad-one-or-two. Five carriers of this chapter.
:::
