---
title: Three Caps
---

What can be a cap? It must hold the end of the chain, but not too well. It must come off, and what comes off must not start chains of its own. Between 1993 and 1998 three answers became known, and today each of them has its own books. On one drawing they are the same thing.

::: figure fig:ctl-three-caps {fig=m1-10-three-caps-one-pattern width=1}
Three caps on one pattern: what sleeps, what opens it, where the cap goes, and what is left in the product.
:::

## A nitroxide {#sec:ctl-nitroxide}

::: figure fig:ctl-nitroxide {fig=m1-10-nitroxide-cap width=1}
The end of a polystyrene chain with the nitroxide TEMPO as its cap. The bond between C and O opens evenly, one electron to each side, and it closes again. The wavy line is the rest of the chain.
:::

The first cap is itself a radical, but a lazy one. In a nitroxide the single electron sits on an oxygen atom and a nitrogen atom together, and bulky groups stand on both sides. It does not join with its own kind, it does not add to styrene, and it can lie in a bottle. (TEMPO burns the skin and the eyes, and it harms life in water [@pubchem2026].) But with the hasty end of a chain it makes a bond, and this C$-$O bond is so weak that it opens again when it is warm enough (@fig:ctl-nitroxide) [@wikipedianitroxidemediated2026].

Michael Georges and three colleagues published this in 1993, with styrene [@georges1993]. The title of the paper promises "narrow molecular weight resins by a free-radical polymerization process". For many readers this was a contradiction in itself.

This is the cap of @sec:ctl-extra in its pure form. Nothing else is in the pattern: chain, cap, and one weak bond.

## A halogen atom and a metal {#sec:ctl-halogen}

::: figure fig:ctl-halogen {fig=m1-10-halogen-and-metal width=1}
A bromine atom goes from the end of a chain to a copper ion and comes back. One electron of the C$-$Br bond stays with the carbon atom. The other one goes with the bromine atom, and copper gives one electron to it. The groups that hold the copper ion are left out.
:::

A bond between carbon and bromine is too strong to open by itself at a mild warmth. But a metal ion that likes to give away one electron can pull the bromine atom off. Copper is such a metal. It has the oxidation number +1 before and +2 after (@def:ele-oxidation-number), and on the way back it takes the old number again (@fig:ctl-halogen). So the copper ion is a catalyst for both directions, and it decides how many chains are awake. (Copper(I) bromide is harmful when it is swallowed, it damages the eyes, and it is a poison for life in water [@pubchem2026].)

In 1995 two groups found this independently, the one of Mitsuo Sawamoto with ruthenium and the one of Krzysztof Matyjaszewski with copper [@wikipediaatrp2026; @wang1995]. Its strength is the choice: many monomers, and nearly any molecule with a loose bromine atom can be the start of a chain, also a big one or a surface. Its weakness is the metal. It must be taken out of the product, and this is tedious.

## A relay with sulfur {#sec:ctl-relay}

::: figure fig:ctl-relay {fig=m1-10-sulfur-relay width=1}
The relay. A growing chain adds to the sulfur end of a sleeping one. For a moment the radical sits in the middle. Then it lets one of the two chains go, and this can be the other one. Z is another group. The groups at the ends of the two chains are left out.
:::

The third way has another logic. Here a chain does not wake up by itself. It is *woken by another chain*, and that one falls asleep (@fig:ctl-relay). The electron moves from chain to chain like the stick in a relay race. This is a chain transfer (@def:rdc-transfer) that can go backwards, again and again. It was found at the CSIRO in Australia, and the paper came out in 1998 [@chiefari1998]. The name is RAFT, from the English words for a reversible transfer by adding and falling apart.

Two things follow from it. First, the relay makes no radicals and takes none away. So it needs a starter as in Chapter 7, and the speed is the one of Chapter 7. Second, the starter brings its own chains with it, a few beside the many that begin with a sulfur molecule. The sulfur molecule is called the *agent*. It stays in the chain, one part of it at each end. Many agents have a strong colour, from pink to red or yellow, some of them stink, and so the product can have both [@wikipediaraft2026].

So the law of the ratio changes a little. Count the agent, and then count what the starter adds:

$$ X_\mathrm{n} = \frac{[\mathrm{M}]_0 - [\mathrm{M}]}{[\text{agent}]_0 + \text{chains from the starter}} . $$ {#eq:ctl-relay-ratio}

## Does it come out? {#sec:ctl-measured}

In 2018 four authors in France published the six samples of a methacrylate with a bulky silicon group that you see in this chapter [@nguyen2018]. Four of them had the same monomer and the same starter, and more and more agent.

::: example ex:ctl-raft-measured (Four samples)
For each molecule of the agent there were 150, 100, 50 and 25 of the monomer. Between 96.9 and 99.3 percent of it were used up. One unit has 200.35 g/mol, and the agent has 221.34. What do you expect, and what was measured?

*The first one.* $150 \times 0.971 = 145.7$ units, so $145.7 \times 200.35 + 221 = \qty{29400}{g/mol}$.

| Monomer for each agent | Used up | Expected in g/mol | Measured in g/mol | Measured / expected | Đ |
| --- | --- | --- | --- | --- | --- |
| 150 | 97.1 % | 29,400 | 24,300 | 0.83 | 1.10 |
| 100 | 96.9 % | 19,600 | 17,700 | 0.90 | 1.12 |
| 50 | 99.3 % | 10,200 | 9600 | 0.94 | 1.11 |
| 25 | 97.5 % | 5100 | 5400 | 1.06 | 1.12 |

*Look back.* You divide two numbers, and you know the mass of a chain that nobody has made yet, to about a sixth. The expected values are ours. The rows are measured data and not a guide.
:::

::: figure fig:ctl-raft-2018 {fig=m1-10-raft-2018 width=1}
Measured against expected mass for all six samples. On the thin line both would be equal. Measured: Nguyen and others 2018; the expected values are computed from the ratio.
:::

Look at the Đ. The law of equal age wants 1.007 for the first sample. They found 1.10. Turns that are not short enough, a few dead chains and the column itself all make the peak wider. It is still far away from 1.93, the value for ordinary radicals of a methacrylate that end mostly one by one (@sec:rdc-flory-again).

And look at the ratio. It is not scattered around 1. It *falls*, step by step, as the chains become longer. Such a tilt always has a reason, and there is more than one candidate (@fig:ctl-why-below).

::: figure fig:ctl-why-below {fig=m1-10-why-below-the-line width=1}
What two reasons would do. If each starter molecule made as many chains as it can, the points would lie on the lower line, and the longest chains would lose the most. If the column read each mass a tenth too low, all of them would lose the same share. The two lines are computed, the first with the constants of Chapter 7. The dots are the four samples of the table, as measured.
:::

*Chains from the starter.* The four samples had the same amount of starter, and the first one had the least agent. So there the extra chains weigh most. This reason gives the tilt.

*The column.* A gel column sorts by size and not by mass, and it was calibrated with another polymer. The authors corrected for this with constants of both polymers. An error in them moves all samples by nearly the same factor, and it gives no tilt.

*What the column does not see.* The authors say themselves that the shortest dead chains may be lost at the edge of the peak. Then the mean comes out too *large*. This would explain a ratio above 1.

You weigh the three against each other in @lab:ctl-four-expected-four-measured.

::: check chk:ctl-which-cap (Which cap?)
::: figure fig:ctl-check-cap {fig=m1-10-check-which-cap width=1}
Three chains, each with its cap.
:::

1. Name the cap of each chain.
2. Which of them needs a metal ion to wake up? Which one needs another chain?
3. In which of the three flasks is there an ordinary starter as in Chapter 7, and why?
:::
