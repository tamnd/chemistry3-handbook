---
title: A Catalyst That Runs on Light
---

Heat is a rough helper. If you warm a flask to push one bond over its hill, you push all the others too. Now imagine a flask at room temperature in which *one* kind of molecule gets 265 kJ/mol in an instant, and all the others get nothing. Blue light can do it, if only this one molecule takes blue light. *What could one do with such a flask?*

## A loan for a step uphill {#sec:lgt-loan}

Take two substances that have no colour, a giver D and a taker A. We want an electron to go from D to A. We invent their potentials, so that the numbers are easy:

- $E(\ce{A}/\ce{A-}) = -0.60$ V. So A takes an electron only from a strong giver.
- $E(\ce{D+}/\ce{D}) = +0.90$ V. So D gives an electron only to a strong taker.

Will the electron jump? The jump needs $0.90 - (-0.60) = 1.50$ V, or 145 kJ/mol. It does not happen, not in a day and not in a year. And a catalyst of the usual kind is no help. It makes a hill lower, but it cannot make a valley out of a mountain (@def:cat-catalyst).

Now add a pinch of a third substance, the orange complex of ruthenium with three flat rings, $\ce{[Ru(bpy)3]^2+}$. We write Ru²⁺ for the whole ion. It takes blue light of 452 nm, and in water the excited ion lives 650 ns [@wikipediarubpy2026]. Four potentials describe it in acetonitrile, on the scale of the calomel electrode [@bock1979]. The authors give each of them with a doubt of 0.07 V.

| Pair | $E$, V | what it says |
| --- | ---: | --- |
| (Ru³⁺/Ru²⁺\*) | −0.81 | excited: a strong giver |
| (Ru³⁺/Ru²⁺) | +1.29 | after giving: a strong taker |
| (Ru²⁺\*/Ru⁺) | +0.77 | excited: a taker too |
| (Ru²⁺/Ru⁺) | −1.33 | after taking: a strong giver |

The first two rows differ by 2.10 V, and so do the last two. This is what the photon lends, and it is the same on both sides.

## Once around {#sec:lgt-round}

Follow the ion through one round, in @fig:lgt-round.

*Station 1.* The ion is at rest, among A and D. Nothing happens.

*Station 2.* It takes a blue photon. Some of the energy is lost at once as heat, and an excited ion with 2.10 V is left.

*Station 3.* It meets A and gives an electron to it. Is this downhill? $-0.60 - (-0.81) = 0.21$ V, yes. Now there are Ru³⁺ and A⁻.

*Back to Station 1.* Ru³⁺ is a strong taker. It meets D and takes an electron from it. Downhill again: $1.29 - 0.90 = 0.39$ V. The ion is Ru²⁺ as at the start.

::: figure fig:lgt-round {fig=p9-13-round-with-a-photon width=1 interactive=round-with-a-photon}
One round of the complex. It takes a photon, gives an electron to A, and gets one from D. In the end it is what it was. A and D have invented potentials.
:::

What has changed? Not the ion. A has an electron more and D has one less. The electron has gone from D to A, 1.50 V uphill, in two steps that each went downhill.

::: definition def:lgt-photoredox (Photoredox catalyst) {lean="none: a definition, with nothing to prove"}
A **photoredox catalyst** is a substance that takes a photon, gives an electron to one partner and takes one from another partner, and is then the same as before. The light pays for what the partners could not pay by themselves.
:::

The ion could also go around the other way. The excited ion first takes an electron from a giver, becomes Ru⁺, and then hands it on to A. Which way it goes depends on the partners. With our D it would first need $0.77 - 0.90 = -0.13$ V, a small step uphill. So it goes to A first.

## Where the photon pays {#sec:lgt-pays}

Add up the books of one round, in volts for one electron. We count from Station 1.

| Station | What is in the flask | height, V | height, kJ/mol |
| --- | --- | ---: | ---: |
| 1 | Ru²⁺, A, D | 0 | 0 |
| 2 | Ru²⁺\*, A, D | 2.10 | 203 |
| 3 | Ru³⁺, A⁻, D | 1.89 | 182 |
| 1 again | Ru²⁺, A⁻, D⁺ | 1.50 | 145 |

::: figure fig:lgt-energies {fig=p9-13-energies-around-the-cycle width=1}
The heights of the four rows. Light lifts the whole flask by 2.10 V. The two jumps lose 0.21 and 0.39 V. What stays is 1.50 V in A⁻ and D⁺.
:::

The photon lends 2.10 V. The two jumps spend 0.60 V, and this becomes heat. The rest, 1.50 V, sits in the two products. The photon pays *once*, on the way up. All the other steps run by themselves.

::: figure fig:lgt-with-without {fig=p9-13-with-and-without-light width=1}
The same change from the left to the right. Without light it climbs by 1.50 V. With the catalyst and a photon the way leads over two steps down.
:::

But A⁻ and D⁺ stand 1.50 V above the start. If they meet, the electron goes home, and the photon has warmed the flask. This is the way back that Chapter 8 warns of. A chemist needs an A⁻ that does not wait. It must fall apart in a moment, for example into a radical and a small ion. Then nobody is there to take the electron back, and the radical goes on to make a new bond. *The art of the field is to choose partners that burn the bridge behind them.*

::: figure fig:lgt-check-pays {fig=p9-13-check-where-it-pays width=1}
For @chk:lgt-pays. The heights of four stations for another catalyst with another pair of partners. All numbers are invented.
:::

::: check chk:lgt-pays
Read @fig:lgt-check-pays.

1. How much does the photon lend? In which step does it pay?
2. How much heat do the two jumps give, in volts?
3. How much energy is left in the products, in volts and in kJ/mol?
4. Somebody takes a partner A whose potential is 0.40 V lower. Which step fails?
:::

## What is good about it {#sec:lgt-good}

*It is gentle.* The flask can stay at room temperature. Only the molecule with the colour gets the energy.

*It has time.* The excited ion waits for hundreds of nanoseconds. In this time it can meet a partner even if the partner is thin in the liquid. An excited dye that lives for a nanosecond would be back at rest long before.

*It uses the mild end of the light.* Most small molecules of organic chemistry have no colour. So blue light goes past them. With ultraviolet light everything in the flask would be hit.

And what is the gain? Think before you answer. The catalyst goes around thousands of times, but each round needs a new photon. One photon, one electron, at best. So the light is *not* multiplied, and the last column of @fig:lgt-six-tools says "nothing". A radical can start a chain, and then one photon makes many products. A quantum yield above one is the sign for it (@sec:qyd-three-ways). But this gain belongs to the chain and not to the catalyst.

## A slow start {#sec:lgt-history}

The first reaction of this kind that a recent history names is from 1978, by the group of Richard Kellogg. Light and a dye took a sulfur group off a salt. In 1981 a group around Chyongjin Pac used the ruthenium complex to put hydrogen on a double bond. For almost thirty years there were only single papers of this sort [@akita2025].

Then the field woke up. In 2008 David Nicewicz and David MacMillan let the ruthenium complex work side by side with a small organic catalyst. Together they joined a carbon group to the neighbour carbon of an aldehyde, and mostly one of the two mirror forms came out [@nicewicz2008]. From about 2010 on the number of papers grew steeply [@akita2025]. Nothing in the complex had changed since 1978. What had changed was the question that people asked of it.

This section stays with the electrons. It gives no recipe and no conditions for a synthesis, and our A and D are letters and no substances. What one can build in this way belongs to O18.
