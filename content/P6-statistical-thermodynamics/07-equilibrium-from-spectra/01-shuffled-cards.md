---
title: Shuffled cards
---

Begin with paper. There are no levels on a card, and no temperature. There is only a count.

## Two cards, then two hundred {#sec:keq-cards}

Take one card HH and one card DD, and cut them. You have four halves: two with H and two with D. Give the halves names for a moment: H1, H2, D1, D2. Now glue. How many ways are there?

H1 can go with H2, with D1 or with D2. Then the other two have no choice left. So there are three ways. One of them gives HH and DD back. *Two* of them give two cards HD.

::: figure fig:keq-why-four {fig=p6-07-why-four width=1}
Left: the three ways to glue four halves. Right: a card has a left half and a right half. Of the four equal corners two say HD, one says HH and one says DD.
:::

The right side of @fig:keq-why-four says the same for a large heap. Draw a left half and then a right half. In a large heap both letters come equally often. So HH, HD, DH and DD have the same chance, one quarter each. HD has two of the four corners, and HH and DD have one each. The cards stand like 1 to 2 to 1.

::: example ex:keq-cards (Two hundred cards)
There are 200 halves with H and 200 with D. Pick one half with H. It has 399 possible partners, and 200 of them say D. So the chance of a D is $200/399 = 0.5013$. This is true for each of the 200 halves with H, and each hit is one card HD. In the mean there are
$$ 200\times\frac{200}{399} = \qty{100.25}{} \text{ cards HD}, \qquad \frac{200 - \qty{100.25}{}}{2} = \qty{49.87}{} \text{ cards HH}, $$
and just as many cards DD. Now build the number that a chemist would build for $\ce{H2 + D2 <=> 2 HD}$:
$$ \frac{\qty{100.25}{}^2}{\qty{49.87}{}\times\qty{49.87}{}} = \qty{4.04}{}. $$

*Look back.* For more cards the 4.04 goes to 4, because 200 of 399 goes to one half. One throw of the cards does not give 100. The spread is seven cards up or down, as for all counts of this size (@law:thr-width).
:::

So the constant of the cards is
$$ K_\mathrm{cards} = \frac{n_\mathrm{HD}^2}{n_\mathrm{HH}\,n_\mathrm{DD}} = \frac{2^2}{1\times1} = 4. $$ {#eq:keq-cards}
Here $n$ is the number of cards of a kind in a large heap.

Where does the 4 come from? Each HD brings a 2, and there are two of them. The 2 says: HD and DH are two different corners, but they are the same card. An HH card has only one corner. You know this 2. It is the symmetry number of @law:stp-symmetry in another dress. A card with equal ends looks the same after half a turn, and a card with unequal ends does not.

::: figure fig:keq-shuffle {fig=p6-07-shuffle-in-frames width=1 interactive=shuffle-in-frames}
Two hundred cards, half of them HH and half DD at the start. In each step two cards are drawn blindly and swap halves. The frames show the heap after 0, 50, 200 and 1000 steps. In the moving figure you choose the step.
:::

@fig:keq-shuffle does it slowly. In each step two cards are drawn and swap one half. At first nearly each swap makes HD. Later just as many swaps unmake one. After some hundred steps the count stays near 100 and only trembles. The heap has not come to rest. It has come to the distribution with the most ways, and that is the picture of equilibrium from Chapter 1.

## What the gas said {#sec:keq-old-points}

Now the gas. In 1934 two groups measured the shares of the three kinds of molecules in gases at equilibrium. A review of 1948 put their constants into one drawing [@woolley1948]. @fig:keq-old-points has the points.

::: figure fig:keq-old-points {fig=p6-07-k-from-the-old-points width=1}
The constant of $\ce{H2 + D2 <=> 2 HD}$, measured between 83 and 741 K by two groups. We read the points from Figure 5 of [@woolley1948]. The broken line is the number of the cards.
:::

What do you see?

- *The gas is not the heap of cards.* In the cold the constant is little more than 2.
- *It climbs.* At 298 K it is near 3.3, and in the heat it comes close to 4.
- *It has scatter.* At 670 K one point stands at 4.20 and another one at 3.35. One measurement of that time cannot be trusted to better than some 10 %.

So the cards are right for a hot gas. In the cold something works against $\ce{HD}$. Its atoms have the same nuclei as before, and the bond is the same bond. But there is a price that paper does not know. You can guess where to look: a card has no levels.

::: check chk:keq-three-letters
Now 100 cards AA, 100 cards BB and 100 cards CC are cut and shuffled (@fig:keq-three-letters). *(a)* How many of the 300 new cards have two equal letters? *(b)* How many say AB? *(c)* What is the constant of $\text{AA} + \text{BB} \rightleftharpoons 2\,\text{AB}$ now?
:::

::: figure fig:keq-three-letters {fig=p6-07-check-three-letters width=1}
Three kinds of cards, and the nine corners of a left half and a right half. Fill in the letters and count.
:::
