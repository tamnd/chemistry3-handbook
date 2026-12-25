---
title: One molecule in a cell
---

You know what 1 mol/L means in a bottle. What does a concentration mean in a room so small that you could write down each molecule by hand?

## A hundred copies {#sec:cel-hundred-copies}

::: example ex:cel-one-copy (The concentration of one molecule)
There is one molecule of a kind in a bacterium of 1 fL. What is its concentration?

*Solution.* One molecule is $1/(6.02 \times 10^{23})$ mol, and the room is $10^{-15}$ L.
$$ c = \frac{1}{\qty{6.02}{} \times 10^{23} \times 10^{-15}\ \text{L}} = \qty{1.7}{} \times 10^{-9}\ \text{mol/L} = \qty{1.7}{}\ \text{nmol/L}. $$

*Check.* Turn it round. A solution with 1 nmol/L has $10^{-9} \times 10^{-15} \times 6.02 \times 10^{23} = 0.6$ molecules in 1 fL. So in a bacterium 1 nmol/L is *about one molecule for each cell*, a rule that people who work with bacteria know by heart.
:::

Now the question of the first page answers itself. A hundred copies are 170 nmol/L, or 0.17 µmol/L. Of the three choices, *1 µmol/L* is the nearest, and even that is six times too much. If you guessed 1 mmol/L, you are in good company. A hundred of a thing sounds like plenty. But 1 mmol/L would be 600,000 copies, and 1 mol/L would be 600 million (@fig:cel-copies).

::: figure fig:cel-copies {fig=b1-01-copies-to-concentration width=0.9}
From copies to concentration, for a bacterium of 1 fL and for a human cell of 2000 fL. The same number of copies is 2000 times thinner in the larger cell. Computed.
:::

The volume in the formula matters as much as the count. A human cell in a dish, the kind called HeLa, has about 2000 fL [@bionumberscellsize2026]. A hundred copies are 0.083 nmol/L there. A large cell needs many more copies of everything to have the same concentration, and this is why it has about ten billion proteins and not three million. In @fig:cel-size you can let the cell grow and watch.

::: figure fig:cel-size {fig=b1-01-cell-size-slider width=1 interactive=cell-size}
The same hundred copies in cells of four sizes. In the reader you set the volume, and the number below the cell changes. In print, @fig:cel-copies has the same result on one line.
:::

What do low copy numbers mean for a cell? Think of a protein with three copies. When the cell divides, each copy goes to one side or to the other. In one of four divisions a daughter gets three copies and her sister gets *none*. You find the one in four by counting: each copy has two ways, so there are $2^3 = 8$ cases, and in two of them all copies are on one side. A smooth curve of concentration does not show this. Small numbers jump.

## Thirty-four protons {#sec:cel-thirty-four}

Here is a count that surprises nearly everybody. The pH in a cell of *E. coli* is between 7.2 and 7.8 [@bionumbersph2026]. Take 7.2, and count.

::: example ex:cel-few-protons (How many free protons make a pH?)
How many free $\ce{H+}$ are in the 0.9 fL inside the membrane at pH 7.2? How many at pH 7.8? As always, $\ce{H+}$ in water stands for a proton that some water molecules hold.

*Solution.* At pH 7.2 the concentration is $10^{-7.2} = 6.3 \times 10^{-8}$ mol/L.
$$ N = \qty{6.3}{} \times 10^{-8} \times \qty{0.9}{} \times 10^{-15} \times \qty{6.02}{} \times 10^{23} = 34. $$
At pH 7.8 the concentration is four times smaller, and the number is 9.

*Check.* By the rule above, 63 nmol/L in 1 fL are about $63 \times 0.6 = 38$ molecules, and 0.9 of that is 34.
:::

Thirty-four. You could count them on your fingers and toes, twice. A single molecule of acetic acid that gives up its proton would seem to raise the number to 35 and shift the pH. One bite of an acid should ruin the cell (@fig:cel-34).

::: figure fig:cel-34 {fig=b1-01-thirty-four-protons width=1}
Left, all the free protons of the cell at pH 7.2: 34 of them. Right, one small corner of the cell. Each group that can take a proton or give one is a circle, and a filled circle has its proton. For one free proton there are many hundred thousand of these.
:::

It does not, and you know the reason from Volume P2. The free protons are the small change of a rich owner. Phosphate, the side chains of proteins and many small molecules hold protons and give them back: they are a *buffer*. How much can the cell take up? For one whole step of pH, one has to bring 10 to 100 mmol of acid for each litre of cell [@bionumbersph2026]. In our cell this is 5 to 54 *million* protons, for a change that the free ones count as $34 \to 340$. So for each new free proton about 20,000 to 200,000 others vanish into the buffer.

What then does the pH measure in a cell? It does not measure a stock. It measures how ready all the groups are to give a proton. Each of the 34 is free for a moment only, then a group takes it and another group lets one go. At one moment there may be 28 free ones and at the next 40. If they come and go at random, a count around 34 swings by its square root, about 6. A pH that you computed from one snapshot would jump by almost 0.1. What stays steady is the mean, and the mean is held by the millions that you do not see (@fig:cel-ph).

::: figure fig:cel-ph {fig=b1-01-ph-by-the-count width=1}
The free protons in the cell at pH 7.2, 7.5 and 7.8: 34, 17 and 9. A step of 0.3 in the pH halves the number. The buffer molecules are not drawn. There would be millions of dots.
:::

This is the first use of a pattern that comes back in this volume. *A small number that is free, and a large number that is bound and answers for it.* Oxygen in blood works like this (Chapter 6), and so does a metal ion that an enzyme needs.

::: check chk:one-molecule-in-a-cell
1. In @fig:cel-check-hundred each row has a count of copies, a volume and a concentration. In which row does the concentration not fit?
2. A protein has 2000 copies in a bacterium of 1 fL. Give its concentration without a calculator, by the rule of this section.
3. The pH in a cell rises from 7.2 to 7.5. What happens to the number of free protons?
4. A friend says: "With 34 protons in the cell, one molecule of an acid must change the pH." What does the friend forget?
:::

::: figure fig:cel-check-hundred {fig=b1-01-check-hundred-copies width=0.9}
For check question 1. Three rows fit and one does not.
:::
