---
title: What Came Through
---

You have dried, opened, filtered and washed. The instrument shows a number. But how much of the analyte has made it to the instrument? You cannot see what is missing. You need a witness who went the same way.

## A chain of small losses {#sec:sep-chain}

Nobody loses half of a sample. People lose 2 percent here and 5 percent there, and each time they think that it does not matter. @fig:sep-chain follows one hundred particles through four steps that each let 95 of a hundred pass.

::: figure fig:sep-chain {fig=a1-02-chain-of-shares width=1}
One hundred particles start, and about 81 arrive. No step looks bad by itself. The crossed squares are the ones that stayed behind at each step.
:::

::: example ex:sep-chain-of-steps (Four steps, or five)
One method has four steps, and each of them lets 95 percent pass. Another one has five steps with 98 percent each. How much arrives?

Shares of shares multiply:
$$ \qty{0.95}{}^4 = \qty{0.815}{}, \qquad \qty{0.98}{}^5 = \qty{0.904}{} . $$
So 81.5 percent arrive with the first method and 90.4 percent with the second one.
:::

The second method has one step more and still brings more home. And note the direction. Scatter goes up and down, so it gets smaller when you take a mean. A loss goes only down. Ten careful repeats of the first method give a steady mean that is almost a fifth too low.

@fig:sep-loss-builder lets one step get worse while the others stay.

::: figure fig:sep-loss-builder {fig=a1-02-loss-builder interactive=loss-builder width=1}
Three methods with four steps. The bars show what is left after each step. One bad step is enough, and no good step after it brings anything back. In the web edition you can set each step yourself.
:::

## A known amount goes along {#sec:sep-recovery}

You know the witness from F3: a known addition (@sec:tru-known-addition). There it was a test for the measurement. Here it walks the whole way. The chemist weighs two equal portions of the sample. To one of them, *before the first step*, comes a known amount of the analyte. From then on, both are treated the same (@fig:sep-twin).

::: figure fig:sep-twin {fig=a1-02-known-addition-twin width=1}
Two equal portions on the same way. One gets a known addition at the start. What is different at the end can only come from the addition.
:::

::: definition def:sep-recovery (Recovery) {lean="none: a definition, with nothing to prove"}
The **recovery** $R$ of a method is the share of a known amount of the analyte that is found at the end, when this amount has gone through all steps:
$$ R = \frac{\text{found with the addition} - \text{found without it}}{\text{amount that was added}} \times 100\,\%. $$ {#eq:sep-recovery}
:::

In @eq:qst-relative the letter $R$ was a relative scatter. From here on it is the recovery.

::: example ex:sep-spike (How much of the addition comes back?)
A portion of a sample gives 4.10 mg. An equal portion with 5.00 mg added gives 8.60 mg. (Invented numbers.) What is the recovery, and how much was in the portion?

The addition has raised the result by $8.60 - 4.10 = \qty{4.50}{mg}$, so
$$ R = \frac{\qty{4.50}{}}{\qty{5.00}{}} = 90\,\%. $$
If the sample's own analyte was lost in the same way, then 4.10 mg are 90 percent of what was there, and the portion held
$$ \frac{\qty{4.10}{mg}}{\qty{0.90}{}} = \qty{4.56}{mg}. $$
:::

One addition gives one number, and one number has no scatter that you could see. With several additions you get a line (@fig:sep-recovery-line). Its *slope* is the recovery, because it says how much of each added milligram is seen. Its height at zero is the sample as it was found, before any correction.

::: figure fig:sep-recovery-line {fig=a1-02-recovery-on-a-line width=1}
Found against added, with invented numbers. The dashed line would be a method without loss. The real line rises by 0.90 for each milligram and starts at 4.10 mg.
:::

There is a second kind of addition in this volume. In Chapter 11 the known amount goes into the *finished* solution, and it heals an instrument that is disturbed by the matrix. It says nothing about the losses, because it was not there when they happened.

## The witness can be wrong {#sec:sep-witness}

In @ex:sep-spike there was an "if". It is the weakest point of the whole idea. The added iron comes as a solution. It is drops on the outside of the leaf. The leaf's own iron sits inside, in molecules, behind walls (@fig:sep-added).

::: figure fig:sep-added {fig=a1-02-added-is-not-grown width=1}
The added analyte lies on the grain, and the native one sits inside. A short wash takes the first and leaves the second. The recovery says 100 percent, and most of the sample is still on the filter.
:::

So the recovery of an addition is a one-way test. *If it is bad, the method is bad. If it is good, the method may be good.* The European guide for pesticides in food says the same in the words of its trade: residues that the plant took up in the field may come out less easily than the ones that were added to a sample [@sante2021]. The better witness is a real sample whose content is known, a reference material (@def:man-reference-material). Then the analyte is where nature put it. The laboratory with the cat food (@sec:sep-cat-food) could find out in just this way.

## An empty vessel goes along {#sec:sep-blank}

Losses are half of the story. The other half comes in by itself. Iron is in dust, in the acid, in the steel of the mill and on your fingers. The witness for this is the blank, and it has to walk the *whole* way: into an empty vessel come the same acid, the same water, the same filter, the same hours in the same oven (@fig:sep-blank-walks).

::: figure fig:sep-blank-walks {fig=a1-02-blank-walks-along width=1}
An empty vessel goes through each step and collects its own iron, with invented numbers. A blank that starts at the instrument would see only the last 0.1 µg of the 1.6.
:::

::: example ex:sep-blank (Take off what came in)
A portion of 0.50 g of a powder gives 12.4 µg of iron. The blank of all steps gives 1.6 µg. (Invented numbers.) What is the content?

$$ \frac{\qty{12.4}{µg} - \qty{1.6}{µg}}{\qty{0.50}{g}} = \qty{21.6}{µg/g}. $$
Without the blank it would be 24.8 µg/g, which is 15 percent too much.
:::

Which comes first, the blank or the recovery? Think of what the two mean. The found amount is what came through of the sample, plus what came in. So first take off what came in, and then divide by the share that came through:
$$ \text{content} = \frac{\text{found} - \text{blank}}{R \times \text{mass of the portion}} . $$ {#eq:sep-correct}
In @eq:sep-recovery the blank needs no thought. It is in both portions, and it goes away in the difference.

## Is it honest to correct? {#sec:sep-honest}

A result was 4.10, and the report says 4.56. Is this science or make-up?

It depends on three things. Is the recovery *known*, from several additions, or from one? Is it *steady*, about the same on Monday and on Friday, in salad and in cheese? And does the reader *see* it? A corrected result with the words "corrected for a recovery of 90 percent" tells more than an uncorrected one, because each reader can go back. A corrected result without these words is a small lie.

How low may a recovery be? No number holds for everything, because it depends on what will be decided. For traces of pesticides in food, a method may be used in the European Union when its mean recovery lies between 70 and 120 percent, and a result does not have to be corrected when the shift is less than 20 percent and the uncertainty stays within the 50 percent that the guide allows [@sante2021]. That sounds generous. But the question there is whether a farmer stayed far below a limit. For a tablet, 80 percent would be a disaster: a good tablet would be thrown away, or a bad one sold.

And a recovery *above* 100 percent? Something has come in, or something else answers. The method did not become better than perfect. A scatter of a few percent around 100 is normal, though, so do not search for a ghost behind 101.

::: check chk:sep-correct-it
1. @fig:sep-check-correct has two portions and a blank. Find the recovery, and what the report should say for the portion.
2. The same blank of 0.6 µg stands in both portions. Does the recovery change if you forget it? And the content?
3. A method gives 99 percent for iron that was added to flour. What do you know about the iron that grew in the flour?
:::

::: figure fig:sep-check-correct {fig=a1-02-check-correct-it width=1}
For the check. Three bars from one afternoon. The numbers are invented.
:::
