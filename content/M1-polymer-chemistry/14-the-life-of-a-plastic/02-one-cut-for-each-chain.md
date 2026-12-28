---
title: One Cut for Each Chain
---

The peg on the line lost no guest, and no mass that you could weigh. It lost *bonds*. How many must break before a peg snaps? Guess first. Half of them? A tenth?

## One cut makes two {#sec:lif-one-cut}

::: definition def:lif-chain-scission (Chain scission) {lean="none: a definition"}
A **chain scission** is a reaction that breaks a bond in the backbone, so that one chain becomes two.
:::

The word is a learned one for "cut". There are two kinds. A chain can lose one unit after the other at its *end*, like a zip that opens. This was the way of Chapter 8 (@def:cei-depolymerization). Or a bond breaks somewhere in the *middle*, at a place that nobody has chosen [@wikipediachainscission2026]. Sun, water and the screw of a machine mostly do the second thing. So this chapter speaks of cuts by chance.

Think first what a cut does *not* do. It changes the formula of the plastic so little that no table shows it. The units are the same. The mass is the same. Only the number of the chains goes up by one. And this is just the number for which the rule of the volume asks.

::: derivation der:lif-cuts (The law of the cuts) {lean="none: a count of chains"}
A sample has $N$ chains and the mass $m$. Each chain gets $q$ cuts *in the mean*. Some get none, some get two. Then there are $qN$ cuts. Each cut adds one chain, so afterwards there are $N + qN = N(1+q)$ chains. The mass is still $m$. The number average is mass divided by number:
$$ M_\mathrm{n}' = \frac{m}{N(1+q)} = \frac{M_\mathrm{n}}{1+q} . $$ {#eq:lif-cuts}
:::

It does not matter where the cuts are, and it does not matter how the lengths were spread before. You need no chance for this law. You only count.

You can turn it round: $q = M_\mathrm{n}/M_\mathrm{n}' - 1$. Who measures the number average before and after knows how many bonds have broken in each chain, though nobody could ever see one of them.

::: example ex:lif-one-cut (One bond in 1300)
SRM 1475 has $M_\mathrm{n} = \qty{18310}{g/mol}$ [@nbs1475]. Each chain gets one cut in the mean. What is the number average now? Which share of the bonds in the backbone is broken?

With $q = 1$ the average is $18310/2 = \qty{9155}{g/mol}$. A CH₂ group has 14.03 g/mol, so a mean chain has $18310/14.03 = 1305$ of them, and as many bonds between them. One of 1305 is broken, or 0.08 percent.

*Look back.* One wrong bond in 1300, and the mean length is half. Whoever looks at the bonds says "as good as new". Whoever counts the chains says "ruined". Both have looked at the same bag.
:::

::: example ex:lif-one-in-a-thousand (One bond in a thousand)
Now one of a thousand bonds breaks in the same sample. How long are the chains?

Here $q = 1305 \times 0.001 = 1.305$, and $M_\mathrm{n}' = 18310/2.305 = \qty{7940}{g/mol}$.

*Look back.* Take a sample with chains ten times shorter. The same share of broken bonds gives $q = 0.13$, and the average falls by 12 percent only. Long chains suffer more, because they have more places where they can break.
:::

::: figure fig:lif-cut-at-random {fig=m1-14-cut-at-random interactive=cut-at-random width=1}
Ten chains of 40 beads. Chance chooses the places of the cuts. On the screen you choose how many cuts there are. Printed: ten cuts, that is $q = 1$ in the mean, but not one for each chain.
:::

## Both averages {#sec:lif-both-averages}

The number average is now easy. But your guess at the beginning also had to say what happens to Đ. For this we need chance.

Look at @fig:lif-cut-at-random. The cuts fall on the places and not on the chains. A chain with twice as many bonds gets twice as many cuts. So the crowd loses its giants first. A sample that was wide gets *narrower*.

But a sample of chains that are all equal gets *wider*. From one length you make many: short pieces, long pieces, and some chains that were not hit at all.

So one kind of sample comes down and the other kind goes up. Where do they meet? Follow a chain after many cuts from one of its ends. After each unit comes a bond, and it is whole with some chance $p$ and cut with the chance $1 - p$. The same chance stands at each bond, and it does not remember anything. You know this lottery. In Chapter 5 it made the curve of Flory, where Đ is near 2. There chains grew by it. Here they fall apart by it, and the crowd cannot know in which direction it came.

::: law law:lif-towards-two (Towards two) {lean="none: the lottery of Flory, run backwards"}
Cuts at random places bring Đ towards 2, from above and from below. A crowd with the curve of Flory keeps this curve: it only gets shorter, and both averages fall by the same factor $1 + q$.
:::

For chains that were all equal before the first cut one can add up all pieces. The mass average is then
$$ M_\mathrm{w}' = 2\,M_\mathrm{n}\; \frac{\mathrm{e}^{-q} - 1 + q}{q^2} . $$ {#eq:lif-equal-chains}

@fig:lif-one-cut-per-chain shows this case and two others.

::: figure fig:lif-one-cut-per-chain {fig=m1-14-one-cut-per-chain interactive=one-cut-per-chain width=1}
Both averages and Đ against the cuts for each chain, for samples that begin with Đ = 1, 2 and 3. The wide one has the hill shape that chemists call a Schulz distribution. On the screen you move the cuts from 0 to 10. Computed.
:::

Now to your guess. The number average falls from 20,000 to 10,000 g/mol, for every sample there is. And Đ goes from 3 to 2.3, *down*. (This second number needs the shape of the first crowd. Ours is the one that the caption names. Another wide crowd with a Đ of 3 can end at 2.1.) If you had started with equal chains, it would have gone up from 1 to 1.47. So an old plastic does not get "more mixed". All old plastics get more alike.

::: figure fig:lif-curves-after-cuts {fig=m1-14-curves-after-cuts width=1}
The mass curve of a Flory crowd after 0, 1, 3 and 10 cuts for each chain. The shape stays, and the hill moves to the left. Computed.
:::

## Why it breaks so early {#sec:lif-so-early}

What holds a peg together? Not the bonds along the chains only. A plastic holds because long chains are tangled. Each chain is held by its neighbours at several places, and if you pull at it, the force goes through all these knots (Chapter 13, @sec:hrd-length). A chain that is too short for a few knots slips out. It carries nothing.

So the strength does not hang on the *mean* chain. It hangs on the long ones. And who is hit first? The chance that a chain with the molar mass $M$ has got at least one cut is
$$ 1 - \mathrm{e}^{-qM/M_\mathrm{n}} . $$ {#eq:lif-hit}

::: figure fig:lif-long-ones {fig=m1-14-long-ones-are-hit-first width=1}
The chance to have at least one cut, against the length in units of the mean chain, for three values of $q$. Computed.
:::

Take only one cut for four chains, $q = 0.25$. A chain of the mean length is still whole with a chance of 78 percent. A chain that is four times as long has been cut with a chance of 63 percent. Now count what this does to the giants. In a Flory crowd 9.2 percent of the mass sits in chains longer than four times the mean. After one cut for four chains it is 4.0 percent, and after one cut for each chain it is 0.3 percent. In the same time the number average has gone down to 80 and to 50 percent.

There is your peg. After one cut for each chain the mean looks only a bit worse, but of the mass in the longest chains one part in thirty is left. In Chapter 3 we said that the number average does not see the long chains. Here it costs somebody a clothes peg.

(How many cuts a plastic can bear before it gets brittle differs from plastic to plastic. It hangs on the number of the knots, on the crystals, and on where the cuts are. Our numbers show the direction and are no rule for the day of death.)

## The sun begins, and oxygen goes on {#sec:lif-sun}

Who cuts? In the open air it is light together with oxygen. You know each step from @sec:whl-take.

::: figure fig:lif-sun-oxygen {fig=m1-14-sun-oxygen-chain width=1}
The circle of oxidation in a plastic. P is a chain. One turn takes in one O₂ molecule and leaves one peroxide group, and the radical comes back as new. The peroxide breaks later, in light or heat, and its RO• radical can cut the chain.
:::

Light must begin it. Here is a puzzle. A pure row of CH₂ groups takes up only light with waves shorter than about 250 nm. But the sunlight at the ground begins at 280 to 290 nm. So sunlight should go through polyethylene and do no harm. It does harm because no plastic is pure. Rests of the catalyst, some oxidized groups from the hot press, a dye: these take up the light and give the first radicals [@wikipediaphotooxidation2026].

Then the circle turns without any more light. A radical in a chain takes up O₂. The peroxide radical takes a hydrogen atom from the next chain, and there is a new radical. In polypropylene each second carbon atom has three carbon neighbours. The hydrogen atom on it is held less tightly than others, and there the attack goes on most easily [@wikipediaphotooxidation2026]. That is why pegs of polypropylene need good guards.

What remains behind is a chain with an O$-$O$-$H group. The bond between the two oxygen atoms is weak. When it breaks, an oxygen atom with a single electron sits on the chain. It makes a C$=$O group and lets go of the next carbon atom. *This* is the cut. It also makes two radicals from none, and each of them can begin a new circle. So the ageing gets faster while it goes on.

Two things follow. First, light and oxygen come from outside, so the damage begins at the surface [@wikipediaphotooxidation2026]. The skin of the peg gets short chains, shrinks, cracks and rubs off as white powder, while the inside is still good. But a crack in the skin is where the next break begins. Second, one can help with things that keep the light out. Black carbon in a pipe or a cable takes up the harmful light in a thin layer. That is why so much of what lies outside for years is black.

## Water cuts what water made {#sec:lif-water}

Polyethylene does not mind water. A polyester does. In Chapter 4 an acid and an alcohol made an ester and set a water molecule free (@sec:stg-wet-melt). The arrow points in both directions. So water can cut an ester.

::: figure fig:lif-water-cuts {fig=m1-14-water-cuts-an-ester width=1}
Water at the ester group, in a chain of PET (above) and of polylactide (below). The oxygen atom of the water goes to the carbon atom of the C$=$O group. In the end one piece has an acid end and the other one an alcohol end.
:::

One water molecule makes one cut. How much water is that? A chain of PET with 28,200 g/mol is cut once if one water molecule comes to it. For a kilogram this is \qty{0.0355}{mol} or 0.64 g of water. So half a gram of damp in a kilogram of flakes would be enough to ruin it. The makers dry their PET before they melt it, and they dry it well (@ex:stg-damp-pellets).

In a cold, dry bottle this reaction does nearly nothing for many years. The water does not get at the groups, and it is slow. Polylactide is easier to cut, but even that needs warmth and time (Chapter 12). "It has ester groups" does not mean "it goes away".

::: check chk:lif-after-the-cut (After the cut)
::: figure fig:lif-check-after {fig=m1-14-check-after-the-cut width=1}
Mass curves of four samples. The grey one is the sample before the cuts, a Flory crowd. Computed.
:::

1. Which of P, Q and R is the grey sample after one cut for each chain?
2. In one of the others only the long chains were cut, each in the middle. Which one? How do you see it?
3. In the third one units were lost from the *ends* only, and the mass that left is gone from the sample. Which one is it, and why does the hill hardly move?
:::
