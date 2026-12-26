---
title: Crowded and fast
---

Three million proteins in a rod that no eye can see. Do they float far apart, like fish in a lake? Or do they stand like people in a full lift? One cube root decides.

## Room for each one {#sec:cel-room}

Give each molecule the same share of the room. With $N$ molecules in the volume $V$, the share is $V/N$. Think of this share as a small cube with one molecule in its middle. Then the middle of one molecule is as far from the middle of the next as the cube is wide:
$$ d = \left(\frac{V}{N}\right)^{1/3}. $$ {#eq:cel-spacing}

The formula says nothing about the size of the molecules. It is the same for sugar in tea and for ships on the sea, if you take the square root there. It is a mean, too. Real molecules are not in rows, and some neighbours are nearer than $d$ and some are farther.

::: example ex:cel-spacing (How far is the next protein?)
There are 3.0 million proteins in the 0.9 fL inside the membrane. How far is it from the middle of one to the middle of the next? How much free water is between them?

*Solution.* 1 fL is 1 µm³, and 1 µm is 1000 nm, so the room is $0.9 \times 10^{9}$ nm³. The share of each protein is $0.9 \times 10^{9}/(3.01 \times 10^{6}) = 299$ nm³, and
$$ d = \sqrt[3]{299\ \text{nm}^3} = \qty{6.7}{}\ \text{nm}. $$
How large is a protein? A folded protein is 1.3 to 1.4 times as dense as water [@bionumbersdensity2026], so one gram of it takes up about 0.73 cm³. So one molecule of 33,000 g/mol has $33000/(6.02 \times 10^{23}) \times 0.73 = 4.0 \times 10^{-20}$ cm³, which is 40 nm³. A ball of this volume is 4.2 nm wide, inside the 3 to 6 nm that are common for proteins [@bionumbersproteinsize2026]. The gap from surface to surface is $6.7 - 4.2 = 2.5$ nm.

*Check.* The gap is *smaller than one protein*. In the whole 1 fL, with the wall counted in, the distance would be 6.9 nm, so the choice of the volume hardly matters. A cube root is kind to errors: if the count is wrong by a factor of two, the distance is wrong by only a quarter.
:::

A gap of 2.5 nm has room for about nine molecules of water in a row (@fig:cel-room). That is all the water between one protein and the next. When you hear "a protein in water", do not think of a swimmer in a lake. Think of a dancer on a full floor.

::: figure fig:cel-room {fig=b1-01-room-between-neighbours width=1}
Mean proteins, 4.2 nm wide, with their middles 6.7 nm apart, to scale. The row of small circles is water between two of them.
:::

How much of the room is taken? The proteins fill $3.01 \times 10^{6} \times 40$ nm³ of $0.9 \times 10^{9}$ nm³, that is 13 percent. RNA, DNA and all that is dissolved come on top. Measured values for all large molecules together are 300 to 400 g in a litre of *E. coli* [@wikipediacrowding2026], and with about 0.73 cm³ for each gram this is between 22 and 29 percent. (Our model has 260 g/L. RNA is denser than protein, so its share is a bit smaller than this.) A quarter does not sound like a full house. Look at @fig:cel-square before you decide.

::: figure fig:cel-square {fig=b1-01-same-square-three-ways width=1}
A square of 50 nm from the inside of the cell, three times. Left, only the proteins and one ribosome. In the middle, only the water. Right, both. Drawn by a program from the numbers of this chapter, with places taken at random. The slice is as thick as one protein.
:::

::: definition def:cel-crowding (Crowding) {lean="none: a definition"}
**Crowding** means that large molecules fill so much of the room that another molecule of the same size hardly finds a place. No single kind has to be frequent. What counts is the volume that all of them take together.
:::

"Another molecule of the same size" is the heart of this sentence. Take a small ion, 0.3 nm wide. It finds free room between the proteins almost everywhere. A sugar, 0.8 nm wide, still fits. But a second protein needs a hole that is as large as itself, and its middle must stay 4.2 nm away from every other middle. Then most of the free room is of no use to it (@fig:cel-fits).

::: figure fig:cel-fits {fig=b1-01-what-fits-between width=1}
The same square of a crowd for three guests: an ion, a sugar and a protein. The shaded part is where the middle of the guest can be. Computed for the drawn square.
:::

So one and the same cell is roomy for small molecules and full for large ones. This has consequences that a test tube with a thin solution does not show. In a crowd, two proteins that fit together stay together more often, because the pair takes less room than two single ones [@wikipediacrowding2026]. A folded chain takes less room than an open one, and that helps the fold (Chapter 5). R. John Ellis called his article on crowding "obvious but underappreciated" in 2001 [@ellis2001].

::: figure fig:cel-cube {fig=b1-01-inside-in-space width=0.8 interactive=inside-in-space}
A cube of 30 nm from the inside of the cell with its 90 proteins, all as balls of 4.2 nm. In the reader you can turn it. In print, @fig:cel-room has the same distances in a plane.
:::

## Nobody waits here {#sec:cel-nobody-waits}

Can anything get through such a crowd? A molecule in a liquid does not swim. Its neighbours push it, and it walks at random (@fig:cel-walk). For such a walk Volume P4 has a rule (@rem:cro-diffusion): after the time $t$, a molecule is typically $\sqrt{6Dt}$ away from its start. Solved for the time it reads
$$ t \approx \frac{x^2}{6D}. $$ {#eq:cel-crossing}
Here $x$ is the distance and $D$ the *diffusion coefficient*. It is a rule of thumb, good for the size of the answer and not for its second digit.

::: figure fig:cel-walk {fig=b1-01-random-walk-across width=1 interactive=random-walk}
The walk of one protein, seen from above, with its start and its end. The three pictures show the same walk after 1, 4 and 16 parts of the time. The dashed circle is the typical distance: after four times the time it is only twice as wide. Simulated, and chosen among many walks because its ends lie near the circles. In the reader you take the steps yourself.
:::

What is $D$ in the crowd? For a protein of medium size in pure water it is about 100 µm²/s. In a cell it is about ten times smaller, *10 µm²/s*, and for a large protein it can be 1 µm²/s [@bionumbersdiffusion2026]. Three things slow it down: the liquid itself is a bit thicker, the protein sticks to partners for a while, and it bumps into others and has to go round them. Small molecules feel much less of this. They are about four times slower than in water.

::: example ex:cel-crossing (From one end to the other)
How long does a protein need to go 1 µm through the cell, with $D = 10$ µm²/s?

*Solution.*
$$ t \approx \frac{(1\ \text{µm})^2}{6 \times 10\ \text{µm}^2/\text{s}} = \qty{0.017}{}\ \text{s}. $$
In about a fiftieth of a second it can be anywhere in the width of the cell.

*Check.* For the 2 µm of the length it is four times as long, 0.07 s. A frame of a film lasts 0.04 s. Between two frames most proteins have changed their place.
:::

Now you see why a bacterium needs no roads. Suppose that one protein has to find *one* certain other one in the cell. With the law for meetings in Volume P4 (@law:cro-smoluchowski) and two walkers of 10 µm²/s, they touch about once in each second. If there are a hundred copies of the partner, it takes a hundredth of a second. Nothing carries the molecules and nothing tells them where to go. Chance is fast enough, because the room is so small.

## A square is unkind to large cells {#sec:cel-large-cells}

Look at the $x^2$ in @eq:cel-crossing. A distance that is ten times as long costs *a hundred* times as much time (@fig:cel-time).

::: figure fig:cel-time {fig=b1-01-time-against-size width=0.9}
Time to cross a distance by chance, for a protein with 10 µm²/s. Both scales go in factors of ten. The dashed line is a carrier that walks 1 µm in each second. Where the lines cross, both need the same time. Computed.
:::

| Distance | What it is | By chance | Carried, 1 µm/s |
| ---------- | ------------------------------ | ------------ | ------------ |
| 1 µm | width of a bacterium | 0.017 s | 1 s |
| 10 µm | half the width of a HeLa cell | 1.7 s | 10 s |
| 100 µm | a bit less than a human egg cell | 2.8 min | 1.7 min |
| 1 cm | a short nerve fibre | 19 days | 2.8 h |
| 1 m | from the back to the foot | 530 years | 12 days |

The last line is no joke. Some of your nerve cells are a metre long, and they make their proteins at one end. By chance a protein would reach the other end in 530 years. So a large cell has *roads*: long fibres, on which small machines carry a load step by step, about 1 µm in each second [@bionumbersdiffusion2026]. In a bacterium such a road would be no help. A carrier needs a whole second for the width of the cell, and chance needs a fiftieth of that (@fig:cel-roads).

::: figure fig:cel-roads {fig=b1-01-why-large-cells-have-roads width=1}
Two cells and their longest ways. In the bacterium chance is faster than a carrier. In the nerve cell only the carrier arrives in time. The two are not drawn to one scale.
:::

This is one reason why most cells are small. The way in through the skin of the cell, and the way across it, must not take longer than the work that waits. How a large cell is divided into rooms and how its roads are built belongs to a book of biology. For us the lesson is short. *In a small room, chance is a good postman.*

::: check chk:crowded-and-fast
1. The number of proteins in a cell doubles, and the volume stays. By which factor does the distance between neighbours fall?
2. A drop of a thin solution has one protein in each 1000 nm³. How far apart are neighbours? Is this solution crowded?
3. A small molecule has $D = 200$ µm²/s in a cell. How long does it need for 1 µm? For 10 µm?
4. Why does a small ion not notice the crowd as much as a protein does?
:::
