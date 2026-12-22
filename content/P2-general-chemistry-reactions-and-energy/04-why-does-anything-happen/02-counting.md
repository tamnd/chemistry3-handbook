---
title: Counting
---

Which row of ten coins is less likely, HHHHHHHHHH or HTTHTHHTTH? Neither. The first coin shows its side with a chance of one half, the second too, and so on for ten coins. Each row has the chance $1/2^{10}$, which is 1 in 1024.

If you chose the first row, there was a good thought behind the wrong answer. You saw that the second row is one of a crowd. It has five heads, and 252 of the 1024 rows have five heads. Only one row has ten. The *row* is as rare as the other. The *kind of row* is not. We need two words to keep the two apart.

::: definition def:why-ways (Arrangement, split and ways) {lean="none: words for a count; the count itself comes with the rule for ways"}
An [arrangement]{.idx} says for each coin which side it shows, or for each particle where it is. A split says only how many there are of each sort. The number of ways $W$ of a split is the number of its arrangements.
:::

## Four particles in two halves {#sec:why-four-particles}

Now particles in place of coins. Four of them move about in a box, and we ask only if each is in the left half or in the right half. @fig:why-four-particles shows every case. There are $2 \times 2 \times 2 \times 2 = 16$ arrangements and five splits.

::: figure fig:why-four-particles {fig=p2-04-four-particles-two-halves width=1}
All 16 arrangements of four numbered particles in the two halves of a box. A column is a split. Six arrangements have two particles on each side, and one has all four on the left.
:::

Nothing draws the particles to the middle column. They do not know about each other. Look into the box at many moments, and you find the even split in 6 cases of 16, because there are six boxes in its column. All four are on the left in 1 case of 16. This count rests on one assumption.

::: model mod:why-equal-arrangements (Each arrangement counts the same) {lean="none: an assumption about nature, not a theorem"}
Nothing enters or leaves a system, and its particles and its energy can move about inside. After some time each arrangement that has the same total energy is as likely as any other.
:::

The assumption is a guess about nature. It does not hold at once: a gas that has not yet crossed the box is still on one side. And nobody can look at each arrangement of a real gas to test it. We test what follows from it, and there it has passed for more than a century.

## The peak gets narrow {#sec:why-narrow-peak}

With four particles you see each split sooner or later. With more particles this changes, as @fig:why-ways-against-split shows.

::: figure fig:why-ways-against-split {fig=p2-04-ways-against-split width=1 interactive=ways-against-split}
The number of ways of each split, for 4, 20 and 100 particles. Each graph is drawn as high as its largest number, which stands above it. The peak becomes narrow.
:::

::: example ex:why-coins (One hundred coins)
One hundred coins have $2^{100} = 1.268\times10^{30}$ arrangements. All heads is one of them. The split with 50 heads can happen in
$$ W = \frac{100!}{50!\;50!} = 1.009\times10^{29} $$
ways, and that is 8 of every 100 throws. If you add up the splits from 40 to 60 heads, you have 96 of every 100 throws.

How long must you wait for 100 heads? One throw takes ten seconds. You need about $1.268\times10^{30}$ throws, or $1.268\times10^{31}$ seconds. A year has $3.156\times10^{7}$ seconds, so this is about $4\times10^{23}$ years. Let a billion people help you, each with a throw every second. It still takes them $4\times10^{13}$ years, which is 40 million million.
:::

Compare this with your guess from the start of the chapter. Perhaps you wrote a few years. No law forbids 100 heads. It is one row among so many that nobody will see it.

The width of the peak has a rule, which statistics gives and we only use here. For $N$ particles the number on the left differs from one half of $N$ by about $\tfrac{1}{2}\sqrt{N}$. For 100 particles this is 5. For $10^{22}$ particles, the air in a small bottle, it is $5\times10^{10}$. That is a large number, but it is only five parts in a million million of the whole. No gauge can measure such a small difference. So with a real gas you do not see a peak. You see one result, each time.

## Why the gas fills both flasks {#sec:why-gas-expands}

@fig:why-gas-expands takes 40 particles in the left half of a box and removes the wall. Each one flies straight on until it hits a side. In the last picture they are spread over the whole box.

::: figure fig:why-gas-expands {fig=p2-04-gas-expands width=1}
Forty particles after the wall is taken away. The number below each half says how many are there. Computed: each particle keeps its speed and does not meet the others.
:::

No force pulled them to the right. The place where they were is one arrangement of halves, and $2^{40}$ are open to them now, about a million million. As they fly, they come from one arrangement to the next, and nearly all of those have about 20 on each side.

What about the film that runs backward? It breaks no rule of motion. Turn around the velocity of each particle in the last picture, and all 40 fly back to the left. But you must turn all of them, and exactly. If nobody helps, the gas has a chance of 1 in $2^{40}$ to be on the left at a given moment. With four particles the chance is 1 in 16, and you soon see the false film. With 40 particles you can look a million times a second and wait about 13 days. With $10^{22}$ there is no point in waiting.

The dye in the glass of film A is the same story, with places in the water as the thing to count. @fig:why-mixing-dye shows a glass and a crowd of ten molecules at three times.

::: figure fig:why-mixing-dye {fig=p2-04-mixing-dye width=1}
A drop of dye in water, and ten dye molecules among 200 places. At each step a dye molecule changes places with a neighbour, in a direction chosen by chance. Computed; the glasses are drawings.
:::

At the start the ten dye molecules of the drop sit side by side in ten places, and for this there is one way. If they may sit anywhere in the 200 places, there are $2.2\times10^{16}$ ways. The steps go left as often as right. The dye spreads because there is so much more to find outside the drop than inside.

## Energy has arrangements too {#sec:why-packets}

Hot coffee cools, and nothing moves from the cup to the table but energy. Can we count that? Yes, because an atom in a solid cannot hold any amount of energy that you like. It takes energy in packets of one size. We use this here as a fact, and volume P3 shows where it comes from.

Think of a solid as a row of places, each of which can hold 0, 1, 2 or more packets. Two packets on three places can lie in six ways: 200, 020, 002, 110, 101 and 011.

::: example ex:why-packets (Four packets in two small solids)
Solid A has three places and solid B has three. Together they hold four packets. Three places hold 0, 1, 2, 3 or 4 packets in 1, 3, 6, 10 or 15 ways. Each way of A goes with each way of B, so the numbers of ways multiply:

| packets in A | packets in B | ways of A | ways of B | $W$ |
| --- | --- | --- | --- | --- |
| 4 | 0 | 15 | 1 | 15 |
| 3 | 1 | 10 | 3 | 30 |
| 2 | 2 | 6 | 6 | 36 |
| 1 | 3 | 3 | 10 | 30 |
| 0 | 4 | 1 | 15 | 15 |

The sum is 126. Start with all four packets in A, which is the hot solid. Bring B into touch with it, and wait. In 36 cases of 126 you now find two packets on each side.
:::

Again the even split has the most ways, and again its lead is small in a small system. So let the solids grow.

::: simulation sim:why-two-blocks (Two solids that touch) {sim=two-blocks}
Solid A has 25 places and 40 packets. Solid B has 25 places and 10 packets. At each step the program takes two of the 50 places at random and moves one packet from the first to the second, if the first has one. It does not look which solid a place belongs to, or which one has more.
:::

Which way do the packets go? @fig:why-quanta has the answer of the program.

::: figure fig:why-quanta {fig=p2-04-quanta-in-two-solids width=1 interactive=quanta-in-two-solids}
Two solids share 50 packets of energy. Left: the start, and the same places after 1000 steps. Right: the packets in solid A in three runs. Computed with `two-blocks`.
:::

The packets go from A to B, though no step has a preference. At the start 21 places of A have a packet to give, and only 9 places of B. So more steps begin in A. When both solids have about the same number for each place, as many packets go one way as the other. The numbers still jump up and down, but they stay near 25.

## What equal temperature is {#sec:why-equal-temperature}

Let the program run for a long time and note how often each split occurs. @fig:why-ways-of-sharing compares this with the count of the ways. The two agree, and this is a check of the program, because it starts from steps and the count starts from arrangements.

::: figure fig:why-ways-of-sharing {fig=p2-04-ways-of-sharing width=1}
How often solid A holds a given number of the 50 packets. Bars: 100 runs of `two-blocks` with 20,000 steps each. Dots: the number of ways of the split, divided by all ways. Left: 25 and 25 places. Right: 10 and 40 places.
:::

On the right solid A has 10 places and B has 40. Now the peak is not at one half of the energy. It is near 10 packets for A and 40 for B, and that is one packet for each place in both. The small solid has less energy than the large one, and still no more heat flows between them.

You know this state from daily life. A spoon left in a pot of soup has the temperature of the soup, though it has far less energy. When two bodies touch, energy goes over until the split with the most ways is reached. Then we say that they have the same [temperature]{.idx}. For two solids of one kind it means the same number of packets for each place. For two different substances the packets have different sizes, and we need a better measure. @sec:why-cold-counts-more makes one.

@sec:why-shared says that no cup of coffee "has ever" become hotter than the room by itself. The count gives this sentence its exact meaning. Our small solids do go back at times. In 1 of about 860 looks solid A has 40 packets or more again, as at the start. For 250 and 250 places with 500 packets, the usual distance from the middle is 3 in 100 of the energy. For a spoon with $10^{22}$ places it is less than one part in a hundred thousand million. A cup that heats itself above the room is not forbidden. It is a throw of $10^{22}$ coins that all show heads.

::: check chk:counting
1. Draw or list the arrangements of three particles in two halves. How many splits are there, and how many ways has each?
2. You throw 20 coins and get 10 heads. A friend gets 20 heads. How many times more likely was your split? @fig:why-ways-against-split has the number.
3. A wall divides a box into two equal halves, and 40 particles are in the left half. You take the wall away. Before, each particle had one half to be in. By what factor does the number of arrangements grow?
4. In @fig:why-ways-of-sharing, on the right, solid A starts with 40 packets on 10 places. How many packets does it lose, about, and which solid gets warmer?
:::
