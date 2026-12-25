---
title: Nobody Dies
---

What is it that made the liquid red, and that waited? It is a chain with a *pair* of electrons at its end, and not a single one.

## A pair at the end {#sec:ctl-pair}

A carbon atom with three neighbours, a lone pair and a minus charge is a [[carbanion]] (@def:hil-carbanion). Next to a benzene ring such a pair is held better, because it can spread over the ring. It is the same room that the single electron found there (@sec:rad-beside). The red is the colour of these ends. As long as you see it, they are there.

::: figure fig:ctl-pair-adds {fig=m1-10-pair-adds width=1}
One step of growth with a pair. The pair makes the new bond, the two electrons of the π bond become the new pair, and the ring holds them. Two full arrows, no half ones. The metal ion that stands by is left out.
:::

Read @fig:ctl-pair-adds and compare it with the step of a radical (@fig:rdc-one-more). The new unit adds at the same place and in the same way round, head to tail. The end is again an end of the same kind. Only the arrows have changed, from half ones to full ones. So growth is no news. The news is what does *not* happen.

::: figure fig:ctl-nobody-meets {fig=m1-10-nobody-meets-anybody width=1}
Left: two ends with one electron each have what the other one lacks, and they join. Right: two ends with a pair and a minus charge have nothing to give each other.
:::

Two radicals join, because each of them has the electron that the other one lacks. Two carbanions have all that they need. There is no empty place in either of them, and both have the same charge, so they push each other away (@fig:ctl-nobody-meets). The death in pairs, the end of all chains of Chapter 7, does not exist here.

Still, a carbanion is not at peace with the whole world. It takes a proton from water, from an alcohol, from nearly everything that has one to give. It joins with carbon dioxide and with oxygen. One such molecule ends one chain, and the red goes away. So "living" is a property of the flask and not only of the chain. All enemies must be absent. How little of them is enough, you compute in @exr:ctl-water.

::: definition def:ctl-living (Living polymerization) {lean="none: a definition"}
A **living polymerization** is a chain growth in which no chain dies and no chain hands its growing end over to another molecule. If all chains also start at once, their number is the same from the beginning to the end.
:::

## The length is a ratio {#sec:ctl-ratio}

If the number of the chains is fixed, the length is no longer a matter of speeds. It is a division. The monomer that is gone sits in the chains, and there are as many chains as starters.

::: law law:ctl-ratio (Length from a ratio) {lean="none: a count of units and chains"}
If each starter begins one chain, all of them begin at once, and none is lost,
$$ X_\mathrm{n} = \frac{[\mathrm{M}]_0 - [\mathrm{M}]}{[\mathrm{I}]_0} . $$ {#eq:ctl-ratio}
Here $[\mathrm{I}]_0$ is the concentration of the starter, and $[\mathrm{M}]_0$ that of the monomer at the beginning.
:::

Look at what is *missing* in this law. There is no rate constant in it and no temperature. A warmer flask is there sooner, but it arrives at the same length. And compare it with Chapter 7: there more starter made shorter chains by a square root, and only as a mean over a wide crowd. Here twice the starter means half the length, for everybody.

::: example ex:ctl-length (A hundred units, ordered)
There are 100 molecules of styrene for each starter. How heavy are the chains when 25, 50, 75 and 100 percent of the styrene are used up? One unit has 104.15 g/mol. Leave the ends out.

After a quarter each chain has 25 units, and $25 \times 104.15 = \qty{2604}{g/mol}$. Then come 5208, 7811 and 10,415 g/mol.

*Look back.* In the flask of Chapter 7 the first chains were as long as the last ones, and halfway through the reaction half of them were there. Here *all* of them are there from the start, and halfway through the reaction they are half as long as in the end.
:::

There is a small trap in the word "each". Szwarc's starter gave one electron to a styrene molecule, and then two such molecules joined with the ends that had a single electron. What came out was a piece with a carbanion at *both* ends, and it grew to both sides [@wikipedialivingpolymerization2026]. So there two starters made one chain, and the chain was twice as long as @eq:ctl-ratio says. Count chains, not bottles.

## Two straight lines {#sec:ctl-two-lines}

How do you find out whether a growth is living? Nobody can watch one chain. But you can follow how much monomer is left, and you can take out samples and measure their mean length. Two graphs are enough.

::: derivation der:ctl-first-line (The first line) {lean="none: a rate law with a constant factor, integrated"}
Let $[\mathrm{P}^*]$ be the concentration of the growing ends, of whatever kind they are. The monomer goes with the rate
$$ -\frac{\mathrm{d}[\mathrm{M}]}{\mathrm{d}t} = k_\mathrm{p}\,[\mathrm{P}^*]\,[\mathrm{M}] . $$
If the number of the ends does not change, $k_\mathrm{p}[\mathrm{P}^*]$ is one constant, and the monomer decays like any substance with a fixed half-life:
$$ \ln\frac{[\mathrm{M}]_0}{[\mathrm{M}]} = k_\mathrm{p}\,[\mathrm{P}^*]\; t . $$ {#eq:ctl-first-line}
:::

So the logarithm against the time is a straight line through zero *if the number of the growing ends stays the same*. The second line is @eq:ctl-ratio itself: the length against the conversion is straight through zero *if the number of all chains stays the same*. These are two different questions, and you need both answers.

::: law law:ctl-two-lines (Two lines) {lean="none: a count of chains"}
- $\ln([\mathrm{M}]_0/[\mathrm{M}])$ against the time is straight: no growing end is lost, and none is added.
- $X_\mathrm{n}$ against the conversion is straight through zero, with the slope $[\mathrm{M}]_0/[\mathrm{I}]_0$: no chain is added.

A growth is living if both are straight.
:::

::: figure fig:ctl-two-lines {fig=m1-10-two-straight-lines width=1}
The two tests for 100 units of monomer for each starter. Left: the logarithm against the time in units of the half-life of the monomer. Right: the length against the conversion. Computed.
:::

Why is one line not enough? Suppose the chains hand their electron to another molecule, which starts a new chain. The number of the *growing* ends stays the same, and the first line does not notice anything. But there are more and more chains, and the second line bends down. Now suppose that chains die without making a new one, by a trace of water that creeps in. The number of *all* chains stays the same, and the second line is straight. But there are fewer and fewer growing ends, and the first line bends.

::: figure fig:ctl-three-ways {fig=m1-10-three-ways-to-fail width=1}
Three ways to fail, on the two graphs. The thin grey line is the living growth. Death bends the first line down. A transfer bends the second line down. A slow start bends the first line up, and the first chains are longer than they should be. Computed with invented numbers.
:::

The slow start is the third case. If the starters begin one after the other, the first chains take what is there for all. So at a small conversion the chains are too long, and later, when all have started, the second graph comes back to its line (@fig:ctl-three-ways).

::: check chk:ctl-is-it-living (Is it living?)
::: figure fig:ctl-check-living {fig=m1-10-check-is-it-living width=1}
Two samples, each with both graphs. The points are invented.
:::

1. In sample P the first graph is straight, and the second one bends down. What happens in the flask?
2. In sample Q the first graph bends down, and the second one is straight. What happens?
3. A friend shows you only one point: at 100 percent conversion the length is as foretold. Is the growth living?
:::
