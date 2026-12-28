---
title: Hold It and Let It Go
---

## A short column that keeps one guest {#sec:pre-hold}

Eight times shaking and eight times waiting is a long afternoon. And at the end X is in 120 mL of B, thinner than before. What we wish for is the opposite: little work, and a *stronger* solution at the end.

The idea is to nail the second liquid down. Think of a short tube, as long as a finger, with a layer of fine grains in it. The grains have a coat that likes X. Now nobody has to shake two layers apart. The water with X runs through, and X stays on the grains. It is the [[stationary-phase]] of a thin layer (@def:tlc-stationary-phase), but with another aim. On a thin layer everybody walks, and some walk faster than others. Here X should not walk at all. And later, with another liquid, it should walk at once.

::: definition def:pre-solid-phase-extraction (Solid-phase extraction) {lean="none: a definition of a way of working, with nothing to prove"}
In a **solid-phase extraction** a liquid sample runs through a short layer of grains that holds the wanted substance. A second liquid washes away what is held badly. A third one, in which the substance likes to be, takes it off the grains in a small volume.
:::

::: figure fig:pre-load-wash {fig=a3-12-load-wash-let-go width=1}
Load, wash, let go. The dots are X, and the hatched squares are what would disturb the instrument. A drawing without sizes.
:::

It also works the other way round. The grains can hold the company and let X run through. Then the company stays in the tube, and X is as thin as before, but clean.

Who stays and who goes depends on the liquid as much as on the grains. In @fig:pre-hold-and-go you choose the liquid and watch the two guests.

::: figure fig:pre-hold-and-go {fig=a3-12-hold-and-let-go interactive=hold-and-let-go width=1}
The same grains with three liquids. In the first one both guests are held, in the second one only X, and in the third one nobody. In the web edition you choose the liquid. A model.
:::

## A litre into two millilitres {#sec:pre-litre}

Let a litre of water run through the tube. All of its X is now on the grains. Then let it go with 2 mL of the third liquid. The amount is the same, and the volume is 500 times smaller. So the solution is 500 times as strong, less what got lost:

$$ c_\mathrm{end} = R \, \frac{V_\mathrm{sample}}{V_\mathrm{end}} \, c_\mathrm{sample} . $$ {#eq:pre-enrich}

With a recovery of 0.90 this is a factor of 450 (@fig:pre-litre).

::: figure fig:pre-litre {fig=a3-12-litre-into-a-drop width=1}
How much stronger the solution gets when a volume of water is held and let go in 2 mL. The upper line is for a recovery of 1, the lower one for 0.90. Computed.
:::

What does it do for a detection limit? The instrument in Chapter 6 sees manganese from 1.4 µg/L on. A litre held and let go in 2 mL would bring this down to $1.4/450 = 0.003$ µg/L in the lake. No machine can be bought that is 450 times better, and here is a tube with grains.

But do not celebrate yet. The tube does not know what you want. It holds *everything* that likes its coat, and makes all of it 500 times stronger. This includes the company that disturbs, if the wash does not take it. It includes the traces in the acid, in the wash liquid and in the tube itself. So a limit that was set by the noise of the instrument is now set by the blank, and the blank has to be made with a litre of the cleanest water that there is.

And the tube can be full. Its grains have only so many places. If a sample brings too much, the last part of X runs through as if there were no grains, and the number is too low. Nobody sees this on the screen. You see it if you catch what has run through and send it through a second tube. The second tube should be empty.

## Shares multiply {#sec:pre-chain}

The tube takes X in, is washed, and gives X back. Each of the three costs a little.

::: example ex:pre-chain (Three good steps)
95 percent of X are held. The wash leaves 90 percent of these. The last liquid takes 98 percent of what is still there. What is the recovery of the chain?

Each step gets only what the last one has left. So the recoveries are multiplied:
$$ R = R_1 R_2 R_3 = \qty{0.95}{} \times \qty{0.90}{} \times \qty{0.98}{} = \qty{0.838}{} . $$ {#eq:pre-chain}

If the report finds 4.2 µg/L and nobody corrects it, there were $4.2/0.838 = 5.0$ µg/L.

*Is it sensible?* The chain is worse than its worst member. It cannot be otherwise, because each number is smaller than 1.
:::

::: figure fig:pre-chain {fig=a3-12-chain-of-recoveries width=1}
What is left of X after each step. The wash costs most. A model.
:::

Where would you work? On the wash. If it kept 98 percent and not 90, the chain would have 0.912. And the same work on the last step could only bring it from 0.838 to 0.855, even if that step became perfect.

A1 showed how one finds $R$: a known amount goes in at the start and is looked for at the end. For instruments there is a witness that walks along. Before the first step the chemist adds a substance that behaves nearly like X but that the instrument can tell from it. It is an [[internal-standard]] (@def:cal-internal-standard). It walks beside X, is lost where X is lost, and at the end its own number says how much came through. It works for each sample, and not only on the average.

*When does it lie?* Whenever it walks another way than X. X may sit inside a crumb of a leaf, while the witness was only poured over it (@sec:sep-witness).

## When the sample has to burn {#sec:pre-burn}

Up to now we took great care that X stays whole. For some questions this is not needed. If you want to know how much *iron* is in a leaf, the leaf may go. Heat, or acid, or both take the carbon away as gas, and the metals stay behind in a clear solution. A1 has the four doors for this (@sec:sep-four-doors).

And if you want to count the carbon, then it is the gas that you catch. A small amount of a pure substance burns in a stream of pure oxygen. Its carbon becomes carbon dioxide, and its hydrogen becomes water. Two traps take one gas each, and both get heavier (@fig:pre-burn-weigh). Justus von Liebig made this way of working into a standard after 1822, and automatic machines still do it today with less than a milligram [@wikipediacombustionanalysis2026]. In pure oxygen things burn that hardly burn in air, so this happens inside a closed instrument and nowhere else.

::: figure fig:pre-burn-weigh {fig=a3-12-burn-and-weigh width=1}
The idea of burning and weighing: a sample in a stream of oxygen, and two traps that get heavier. A sketch without sizes. It is no plan for building one.
:::

::: example ex:pre-caffeine-burned (Two milligrams of caffeine)
Caffeine is $\ce{C8H10N4O2}$, with a molar mass of 194.19 g/mol. By how much do the two traps get heavier when 2.00 mg burn?

2.00 mg are $2.00/194.19 = 0.01030$ mmol. Each molecule gives 8 molecules of $\ce{CO2}$ and 5 of $\ce{H2O}$.

- Carbon dioxide: $8 \times 0.01030 \times 44.01 = 3.63$ mg.
- Water: $5 \times 0.01030 \times 18.02 = 0.93$ mg.

Together this is 4.56 mg, more than twice the 2.00 mg that we burned.

*Is it sensible?* The traps weigh the oxygen of the gas stream as well. Of the 3.63 mg only 0.99 mg are carbon. This is 49.5 percent of the caffeine, as its formula demands: $8 \times 12.011/194.19 = 0.495$.
:::

Look at what this sum does. It needs no line of standards and no light. It needs a balance and a formula. In return it asks for a sample that is *pure*. A pinch of sugar in the caffeine burns just as well, and the traps cannot tell whose carbon they caught.

::: check chk:pre-recovery
@fig:pre-check-recovery is a page from the notebook of a laboratory. A known amount of X went the whole way, and after each step somebody measured what was left.

1. Compute the recovery of each step and of the chain.
2. Which step would you repair first?
3. A colleague proposes to use a litre and not half a litre, "to make up for the loss". Does this change the recovery?
:::

::: figure fig:pre-check-recovery {fig=a3-12-check-recovery width=0.9}
For @chk:pre-recovery. What was left of 10.0 µg of X. A model.
:::
