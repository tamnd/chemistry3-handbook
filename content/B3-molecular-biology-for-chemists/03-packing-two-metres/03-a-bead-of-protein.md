---
title: A bead of protein
---

Cut the thread of a chromosome here and there with an enzyme, and take the protein off. What do you get? Pieces of *all* lengths, one would think. In fact the pieces are about 200 pairs long, or 400, or 600. Something covers the thread at equal steps. In 1974 Roger Kornberg put this together with the weights of the proteins and wrote what the thing must be: a repeating piece of eight proteins and 200 pairs [@kornberg1974]. In the same year Ada and Donald Olins published pictures of it: beads on a string [@olins1974].

## Eight proteins and a thread {#sec:pkg-eight}

::: definition def:pkg-histone (Histone) {lean="none: a definition, with nothing to prove"}
A *histone* is a small protein with many units of lysine and arginine, round which the DNA of cells with a nucleus is wound. Four kinds make the bead: H2A, H2B, H3 and H4.
:::

A **histone** is an old acquaintance of chemists. Albrecht Kossel found them in 1884, long before anybody knew what DNA is for [@wikipediahistone2026]. All plants, animals and fungi have them, and the four kinds differ little from one to the other.

::: definition def:pkg-nucleosome (Nucleosome) {lean="none: a definition, with nothing to prove"}
A *nucleosome* is the repeating piece of packed DNA: eight histones, two of each of the four kinds, with about 147 pairs of DNA round them, and the free DNA that leads to the next bead.
:::

::: figure fig:pkg-turn-the-bead {fig=b3-03-turn-the-bead interactive=turn-the-bead width=1}
The path of the DNA round a nucleosome, made from the 292 phosphorus atoms and the 974 protein units of entry 1KX5. Turn it, and follow the thread with the slider: it goes round to the left. Atoms: Davey and others 2002, Protein Data Bank, CC0 1.0. We kept two sorts of atoms and turned the whole thing upright.
:::

So a **nucleosome** is a spool with a little less than two turns of thread. Turn the bead of @fig:pkg-turn-the-bead until you look along its axis. The two turns of DNA lie one behind the other, 2.7 nm apart. Now look from the side. The DNA itself is a right-handed screw. The path round the bead goes to the *left*.

::: figure fig:pkg-from-above {fig=b3-03-bead-from-above width=1}
The bead seen along its axis. Each small number stands at a pair, counted from the middle, which is 0. After 79 pairs the thread is once round, so 40 lies at the same place as −39. The tails of the proteins are left out. Places computed from entry 1KX5 [@davey2002], CC0 1.0, seen along the axis that we fitted.
:::

The first sharp picture came in 1997 [@luger1997], and a sharper one in 2002 [@davey2002]. With it you can check each number, and @lab:pkg-round-the-bead lets you do so.

::: example ex:pkg-round-the-bead (How wide is the circle?)
**146 pairs go round 1.67 times. What is the radius of the circle on which the axis of the DNA runs?** *The length first, then one turn, then the radius.*

*Length:* $146 \times 0.332 = 48.5$ nm.

*One turn:* $48.5/1.67 = 29.0$ nm.

*Radius:* $29.0/2\pi = 4.6$ nm.

*Compare.* In the entry, the middles of the pairs lie at 4.2 nm on average. Why less? The number 1.67 leaves out the ends, which run almost straight. If you count all 147 pairs in the entry, the angle is 1.83 turns, and the same sum gives 4.2 nm.

*What does it mean?* One persistence length, 50 nm, goes round almost twice. A piece that would lie nearly straight in water is bent to a tight circle. Somebody pays for this.
:::

## Plus and minus {#sec:pkg-plus-and-minus}

You wrote down a number at the start. Now count.

::: example ex:pkg-charges (The charges of a bead)
**How many more plus than minus have the eight proteins, and how much of the DNA do they balance?** *Count the units in the list of the entry. At pH 7 each lysine and arginine is +1, each aspartic and glutamic acid is −1.*

*Plus:* 114 lysines and 106 arginines make 220.

*Minus:* 24 aspartic and 50 glutamic acids make 74.

*Left over:* $220 - 74 = +146$.

*The DNA:* 292 phosphates, so −292. The protein balances *half* of it. The bead as a whole has a charge of −146.

*And the rest?* It is held by ions from the salt water: $\ce{Na+}$, $\ce{K+}$, $\ce{Mg^2+}$, as a cloud round any DNA (@law:dhm-salt).
:::

Your number was perhaps 300. That is a good thought, and it would make a bead with no charge at all. But a bead without charge would stick to all its neighbours, and the ball would be a lump. A cell needs a thread that is packed *and* can be opened.

::: figure fig:pkg-plus-minus {fig=b3-03-plus-and-minus-of-a-bead width=1}
Where the plus charges of the eight proteins are. Nearly two in five sit on the tails, the loose ends that reach out past the DNA. We took 226 of the 980 units as tails. Counted from the list of units of entry 1KX5 [@davey2002].
:::

The tails deserve a second look. At the end of each histone, some 15 to 35 units have no fixed fold. They hang out between the turns of DNA into the water, and they are full of lysine. The first 20 units of H4 have eight plus charges and not one minus. A thread of plus charges next to threads of minus charges: it reaches for the DNA of its own bead and for the bead next door.

## The price of the bend {#sec:pkg-price}

::: figure fig:pkg-price {fig=b3-03-price-of-a-bend width=1}
The price to bend 146 pairs to a circle, against its radius. Computed from the persistence length of 50 nm at 25 °C. The two crosses mark the two radii of the example.
:::

A stiff thread can be bent, and we know the price from its persistence length $P$ [@geggier2011]. For a length $L$ on a circle of radius $r$ it is

$$ E = RT\,\frac{PL}{2r^2} , $$ {#eq:pkg-bend}

and $RT$ is 2.48 kJ/mol at 25 °C. A problem at the end of the chapter derives it. With 4.6 nm the price is 142 kJ/mol, and with 4.2 nm it is 170 kJ/mol. That is about 1 kJ/mol for each pair, and as much as about three ATP bring in a cell.

Who pays? The path in the entry shows it. Each time the backbone of the DNA turns its inner side to the protein, a few contacts form: a lysine or arginine near a phosphate, and hydrogen bonds from the NH of the protein chain. That happens at 14 places, about ten pairs apart. If the whole bead holds by about 150 kJ/mol more than the bend costs, the 14 places must bring 300 together, some 20 each. This is our estimate. For the 150 we take a computed value of 159 kJ/mol with an uncertainty of 29 [@fenley2010]. Such numbers depend much on the salt.

*Twenty kilojoules is a weak bond.* So the thread can come off at one end, one place after the other, and lie down again. The bead as a whole is firm, and each place is loose. This is what a thread needs that is packed and still read.

Can you take the bead apart with salt? In much salt the ions stand in for the lysines, and the plus charges of the protein are no longer worth much. The DNA then leaves, and when the salt goes away, the bead comes back by itself [@yager1989]. Nobody must fold it.

## The riddle of the missing turns {#sec:pkg-riddle}

One bead takes the thread round almost twice, to the left. How many turns should that cost a ring? The path goes round 1.7 times, and so the writhe should fall by about 1.7. But if you put beads on a ring, let an enzyme calm the rest and take the protein off, you find that only *one* turn is missing for each bead, $-1.04 \pm 0.08$ [@norton1989]. People called this the paradox of the linking number. Part of the answer is in @eq:pkg-lk-tw-wr: on the bead the *twist* is a little different too, and the writhe of a slanted path is less than the count of its rounds [@finch1976; @wikipedianucleosome2026].

What does one turn for each bead mean? A bead has about 200 pairs, or 19 turns. One in 19 is 5 percent. So your DNA has about the same share of missing turns as that of a bacterium. The bacterium keeps them as a strain, and you keep them wound up on beads.

::: check chk:pkg-tail-without-plus
::: figure fig:pkg-check-tail {fig=b3-03-check-tail-without-plus width=1}
Four tails next to a DNA. Each circle with + is a lysine or arginine, each open circle is a unit without charge.
:::

1. Which tail of @fig:pkg-check-tail is held most firmly by the DNA, and which one least?
2. In plain water with little salt, is the hold stronger or weaker than in the cell?
3. The bead has −146 in all. Do two beads attract or repel each other in water without salt?
4. A histone loses three plus charges at its tail. Does the bead fall apart?
:::
