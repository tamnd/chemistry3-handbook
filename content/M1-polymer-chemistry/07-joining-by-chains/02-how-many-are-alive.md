---
title: How Many Are Alive?
---

Radicals are born all the time, and they die all the time. How many are there now? You cannot see them, and you cannot weigh them. But you can count them, with one idea and one square root.

## A bath with a tap {#sec:rdc-bath}

::: figure fig:rdc-bath {fig=m1-07-bath-with-a-tap width=1}
The living radicals as water in a bath. The tap is the initiator. The drain gets four times as strong when the level is twice as high, because radicals leave in pairs.
:::

Open the tap over an empty bath (@fig:rdc-bath). At first the level rises. With the level the drain gets stronger. Soon as much goes out as comes in, and from then on the level stands still, although water runs through all the time. This is the [[steady-state-approximation]] of @def:nev-steady-state.

Our drain is a strange one. A radical dies only with a second one. So if there are twice as many, each of them meets a partner twice as often, and there are twice as many who can meet. The drain goes with the *square* of the level.

::: derivation der:rdc-living-radicals (The living chains) {lean="none: a steady state is an approximation, and the algebra stands in two lines"}
*What we assume.* The number of living chains does not change. One constant of the end holds for chains of all lengths.

*Births and deaths are equal:*
$$ 2 e k_\mathrm{d} [\mathrm{I}] = 2 k_\mathrm{t} [\mathrm{M}\bullet]^2 . $$

*Solve for the level:*
$$ [\mathrm{M}\bullet] = \sqrt{\frac{e k_\mathrm{d} [\mathrm{I}]}{k_\mathrm{t}}} . $$ {#eq:rdc-living}
:::

The monomer does not stand in it. A flask with much monomer and one with little have the same number of living chains, if all else is the same.

## Numbers for a warm flask {#sec:rdc-numbers}

Now the constants. In 2024 Alghamdi and Russell measured how fast four monomers join in a thin solution [@alghamdi2024]. Three of them go with us through the chapter.

| At 60 °C | $k_\mathrm{p}$, L/(mol s) | $k_\mathrm{t}$, L/(mol s) |
| --- | --- | --- |
| styrene | 341 | $3.95 \times 10^{8}$ |
| methyl methacrylate | 834 | $9.64 \times 10^{7}$ |
| dodecyl methacrylate | 1281 | $1.98 \times 10^{7}$ |

The third one is a methacrylate with a tail of twelve carbon atoms. (It irritates the skin and the eyes and is a strong poison for life in water [@pubchem2026].) In all runs the solution had 0.67 mol/L of the monomer and 0.05 mol/L of AIBN. These two numbers belong to the measurement, and we put them into our sums as they are. For AIBN at 60 °C we have $k_\mathrm{d} = \qty{1.10e-5}{1/s}$ and $e = 0.64$.

One warning belongs to the table. The paper *measured* how fast the monomer went. It took $k_\mathrm{p}$ and $k_\mathrm{d}$ from the measurements of others, and it *computed* $k_\mathrm{t}$ from all three. So if you put the constants together again and get the measured speed, you have tested your arithmetic and not the theory.

::: example ex:rdc-living-radicals (The living chains in a drop)
*What we want.* How many chains are alive in the flask with styrene?

*The births.* $2ek_\mathrm{d}[\mathrm{I}] = 2 \times 0.64 \times 1.10 \times 10^{-5} \times 0.05 = \qty{7.0e-7}{mol/(L s)}$.

*The level.*
$$ [\mathrm{M}\bullet] = \sqrt{\frac{\qty{0.64}{} \times \qty{1.10e-5}{} \times \qty{0.05}{}}{\qty{3.95e8}{}}} = \qty{3.0e-8}{mol/L} . $$

*In a millilitre* these are $3.0 \times 10^{-11}$ mol, or $1.8 \times 10^{13}$ living chains. Eighteen million million sounds like a crowd.

*Look back.* The same millilitre has $4.0 \times 10^{20}$ molecules of styrene. So there is one living chain for 22 million monomers. For methyl methacrylate the level is $6.0 \times 10^{-8}$ mol/L, twice as high, because its $k_\mathrm{t}$ is four times smaller.
:::

::: figure fig:rdc-few {fig=m1-07-a-few-among-many width=1}
What is in one microlitre of the flask with styrene, a cube with an edge of 1 mm. The bars go in steps of ten. Computed from the constants of the paper.
:::

One in twenty-two million. If each monomer were a person, one country of twenty-two million people would have *one* working machine in it, and all of them would wait in front of it. This is the answer to the second half of our question. The change is slow because nearly nobody works.

## How soon does the level stand? {#sec:rdc-how-soon}

The steady state is an assumption, and we should ask when it holds. How long does the bath take to fill?

::: figure fig:rdc-level {fig=m1-07-growth-to-the-level width=1}
The living chains in the first half second after the initiator gets warm, as a share of the final level. Computed for the three monomers.
:::

@fig:rdc-level has the answer. After 0.11 s the flask with styrene has reached 99 percent of its level. For dodecyl methacrylate it takes half a second. Compared with the hours that the reaction takes, this is nothing. So we may forget the first second.

The end is another matter. AIBN gets used up, half of it in 17.5 hours, and the level sinks with it. In one hour only 4 percent of the AIBN go. For sums over an hour we keep it constant, and for sums over a day we may not.

::: derivation der:rdc-rate (The speed) {lean="none: a product of two results above"}
Nearly all monomer goes into the growth, and only a small part into the start. So the monomer disappears with the rate
$$ r = k_\mathrm{p} [\mathrm{M}] [\mathrm{M}\bullet] = k_\mathrm{p} [\mathrm{M}] \sqrt{\frac{e k_\mathrm{d} [\mathrm{I}]}{k_\mathrm{t}}} . $$ {#eq:rdc-rate}
:::

With a constant level the monomer goes down like a first-order reaction (P4 Chapter 2). Its constant is $k_\mathrm{p}[\mathrm{M}\bullet]$.

::: example ex:rdc-half-of-the-monomer (Half of the monomer)
*Styrene.* $k_\mathrm{p}[\mathrm{M}\bullet] = 341 \times 2.98 \times 10^{-8} = \qty{1.02e-5}{1/s}$. So half of it is gone after $0.693/(1.02 \times 10^{-5})$ s, or 18.9 h, if the AIBN stays as it is.

*Methyl methacrylate.* $834 \times 6.04 \times 10^{-8} = \qty{5.04e-5}{1/s}$, and 3.8 h.

*After one hour* 3.6 percent of the styrene has joined, and 17 percent of the methyl methacrylate.

*Look back.* 18.9 h are longer than the 17.5 h in which half of the AIBN goes. So the first number is too good. With the AIBN that fades, half of the styrene needs about 24 h.
:::

::: check chk:rdc-how-many-alive (Who lives here?)
::: figure fig:rdc-check-alive {fig=m1-07-check-how-many-alive width=0.8}
The level of the living chains in three flasks with the same monomer. The numbers are invented.
:::

1. @fig:rdc-check-alive shows three flasks A, B and C. A and B have the same final level. What is different between them, and what must be the same?
2. C has half the level of A. How much initiator does it have, if all else is the same as in A?
3. Somebody adds more solvent, so that all concentrations fall to a half. What happens to the *concentration* of the living chains?
:::
