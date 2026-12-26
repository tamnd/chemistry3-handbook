---
title: Water and Fat
---

## A stand-in for fat {#sec:mvl-octanol}

Drop some oil into a soup, and it floats on top in round eyes. Shake as you like, after a minute the eyes are back. Now ask the question of this chapter: a molecule that is dissolved in the soup, does it go into the eyes?

If you want to know where a molecule goes in a living thing, this is the question to ask. A fish is a bag of water with some fat in it, and it swims in water. A penguin has a thick layer of fat below its skin. So we would like to have a table with the ratio of fat and water. But which fat? The fat of a herring, of a cow, of a penguin in spring? They are mixtures, and no two are the same.

So chemists agreed on a stand-in. It is a pure liquid that you can buy in the same quality everywhere: octan-1-ol. Its molecule is a chain of eight carbon atoms with an OH group at one end (@fig:mvl-octanol).

::: figure fig:mvl-octanol {fig=e2-02-octanol-molecule width=1 interactive=octanol-molecule}
Octan-1-ol, $\ce{C8H17OH}$, with its two ends. Turn it. The long end has only carbon and hydrogen, and the short end can form hydrogen bonds. A model, computed from usual bond lengths and angles.
:::

It has two natures, and so has a fat (@fig:mvl-fat-and-octanol). In both there are long chains without any charge, and in both there are a few oxygen atoms. That makes octanol a better stand-in than petrol, which has no oxygen at all.

::: figure fig:mvl-fat-and-octanol {fig=e2-02-fat-and-octanol width=1}
Above, one molecule of a fat, with its three chains. Below, octanol. The parts with oxygen are marked. The chains are what the two have in common.
:::

::: definition def:mvl-octanol-water-ratio (Octanol-water ratio) {lean="none: a definition"}
The **octanol-water ratio** of a substance is its partition coefficient between octan-1-ol and water:
$$ K_\mathrm{ow} = \frac{c_\mathrm{octanol}}{c_\mathrm{water}}. $$ {#eq:mvl-kow}
Because it goes over many powers of ten, tables give its logarithm, $\log K_\mathrm{ow}$.
:::

::: figure fig:mvl-two-layers {fig=e2-02-two-layers width=1}
How the ratio is found. Octanol floats on water. The substance is in both layers, and after a long time a sample is taken from each. Here are ten dots above for each one below, so $\log K_\mathrm{ow} = 1$. A drawing with invented numbers.
:::

Other books write $P$ or $\log P$ for the same thing. The makers of medicines have this number for each molecule that they think about, because a pill must go through the fatty skin of a cell and must still dissolve in the blood. E1 needs it for this. Here we need it for a fish.

## What 6.9 means {#sec:mvl-six-point-nine}

::: figure fig:mvl-kow-ladder {fig=e2-02-kow-ladder width=1}
The octanol-water ratio of seven substances, on a scale of powers of ten. Values as printed in the profiles of the ATSDR, an agency of the United States that collects what is known about dangerous substances [@atsdrddt2022; @atsdrhexachlorobenzene2015; @atsdrtetrachloroethylene2019; @atsdrnaphthalene2025; @atsdrbenzene2024; @atsdrphenol2008; @atsdracetone2022]. The values were measured by many laboratories.
:::

| Substance | $\log K_\mathrm{ow}$ | $K_\mathrm{ow}$ | In plain words |
| --- | ---: | ---: | --- |
| propanone | $-0.24$ | 0.58 | twice as much in the water |
| phenol | 1.46 | 29 | |
| benzene | 2.13 | 135 | |
| naphthalene | 3.30 | 2000 | |
| tetrachloroethene | 3.40 | 2500 | |
| hexachlorobenzene | 5.73 | 540,000 | |
| DDT | 6.91 | 8,100,000 | hardly anything in the water |

A logarithm hides how large the thing is. So let us say it in plain words. For DDT, $K_\mathrm{ow} = 10^{6.91} = 8.1$ million. One litre of octanol holds as much DDT as eight million litres of water. This is the water of three large swimming pools, against one bottle.

That is also why such a number is hard to measure. Suppose that after shaking a tiny droplet of octanol has stayed in the water, a thousandth of a millilitre in a litre. You cannot see it. But it holds as much DDT as eight litres of water, eight times more than the whole litre in which it floats. Your sample of the "water" is then wrong by a factor of nine. Read the last digit of 6.91 with this in mind.

*Why does a molecule go into the fat at all?* It is a bad picture to say that oil and DDT are fond of each other. The water is the cause. Its molecules hold on to each other with hydrogen bonds. To make room for a large molecule without any charge, water must give some of them up, and it gets little in return. In octanol the same molecule disturbs hardly anything. So the more carbon, hydrogen and chlorine a molecule has, and the fewer places where water can hold on to it, the further right it stands. P3 has the bookkeeping for this, in Gibbs energies. Compare benzene with phenol: one OH group more, and the ratio falls to a fifth.

## From octanol to a fish {#sec:mvl-fish}

::: example ex:mvl-fish-fat (From the lake to the fat)
A lake has 1 ng of a substance in each litre. It is a billionth of a gram, and only a good instrument finds it. The substance has $\log K_\mathrm{ow} = 6$. What do you expect in the fat of a fish, if it exchanges with the water for a long time? Take the density of the fat as 1 kg/L for this guess.

A guess first: a million times more than next to nothing. That could be something.

The sum: $c_\mathrm{fat} = 10^{6} \times 1\ \mathrm{ng/L} = 10^{6}$ ng/L, and this is 1 mg in a litre, or about 1 mg/kg.

*What this means:* the water passes every test for the eye, the nose and the tongue, and in the fat of the fish the substance is a million times thicker. You find it in the fish long before you find it in the lake.
:::

How good is such a guess? It has been tested. Khawar and his colleagues took 305 substances for which the ratio of storage fat and water is known, and compared it with an estimate from $K_\mathrm{ow}$ only [@khawar2022]. The typical error was 0.61 in the logarithm, and this is a factor of four. That is a poor measurement and a good guess. It is far better than not to know if the answer is ten or ten million. With the ratio of air and water as a second number, the error fell to 0.375, a factor of a little more than two.

And there are things that octanol cannot know. A fish does not only bathe, it eats, and then it can get more than the water by itself would give it. It also has enzymes that change some molecules and send them out again. What becomes of the substance on the way from the water to the fish and to the bird is the subject of Chapter 11.

*A molecule with a charge is another matter.* An ion is at home in water. A weak acid has two forms, one with a proton and without a charge, and one without a proton and with a charge. Only the first one goes into the octanol. So the number in the table, which is for the form without charge, tells the truth only when the water is acid enough. @exr:mvl-charge computes how it changes with the pH.

::: check chk:mvl-kow
@fig:mvl-check-kow shows three molecules, A, B and C.

1. Order them by their octanol-water ratio, the smallest first. Give your reason with the structures.
2. Molecule D has $\log K_\mathrm{ow} = 3$, and molecule E has $\log K_\mathrm{ow} = 6$. "So E goes into the fat twice as much." What is wrong?
3. You shake one litre of water with one litre of octanol. A substance has $\log K_\mathrm{ow} = 0$. Where is it?
:::

::: figure fig:mvl-check-kow {fig=e2-02-check-kow width=1}
For @chk:mvl-kow. Three molecules with six carbon atoms each: A is glucose, B is hexane, C is hexan-1-ol.
:::
