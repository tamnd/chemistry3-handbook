---
title: Together or apart?
---

In some reactions one part of a molecule moves to another place in the same molecule. How does it travel? It can hold on with one hand until the other hand has a new grip. Or it lets go, swims off, and comes back.

If it swims, it may come back to the wrong molecule. That is something that you can see, if you colour the molecules before.

## Two kinds in one flask {#sec:evi-two-kinds}

Call the two parts of the molecule the left half and the right half. Make two kinds of the reactant. In the first kind both halves are dark, and in the second kind both are light. Put equal amounts of them into *one* flask, let them react, and look at the products.

::: figure fig:evi-crossover-in-coloured-halves {fig=o3-01-crossover-in-coloured-halves width=1}
Eight pairs in one flask before the reaction, and after it in two cases. If the halves stay together, each product has one colour. If they part and find any partner, half of the products are mixed.
:::

If the halves never part, a dark half cannot meet a light one. You find dark products and light ones and *no mixed one*. If the halves part and join again as chance wants, mixed products must appear.

::: definition def:evi-crossover (Crossover experiment) {lean="none: a definition, with nothing to prove"}
In a **crossover experiment** two reactants that differ in *both* halves react in one flask. A product with one half from each of them is a crossover product. It shows that the halves have been apart.
:::

Why both halves? Mark only the left one, dark or light, and leave all right halves alike. After the reaction you find dark ones and light ones, and you would find the same if everybody had changed partners. A coat with a button is no help if nobody looks at who wears it.

And why in *one* flask? In two flasks nobody could meet a stranger, so the answer would be known before the experiment. It would be a test that cannot fail.

## How many are mixed? {#sec:evi-how-many}

::: example ex:evi-statistical-pairs (A quarter, a half, a quarter)
*The question.* Equal amounts of the dark and the light reactant are in the flask. All halves part, and then they join by chance. Which products do you get?

*One left half.* It looks for a right half. Half of the right halves are dark and half are light, so it finds a dark one with the chance 1/2.

*Multiply.* The left half is dark with the chance 1/2. So dark with dark has $1/2 \times 1/2 = 1/4$, and light with light too. Mixed products come in two kinds, dark with light and light with dark, each with 1/4. Together they are 1/2.

*Answer.* 25 percent dark, 50 percent mixed, 25 percent light. If the halves stay together it is 50, 0 and 50.

*Check.* Count dark halves on the left side. $25 + 25 = 50$ percent in the first case (dark with dark, and dark with light) and 50 in the second. No half was lost.
:::

::: figure fig:evi-twenty-five-fifty-twenty-five {fig=o3-01-twenty-five-fifty-twenty-five width=1 interactive=crossover-by-share}
What each model foretells for equal amounts of the two reactants. The mixed bar in the middle decides. Computed from chance only.
:::

A real case. In some ethers of phenol an allyl group, $\ce{CH2=CHCH2}$, moves from the oxygen atom to the ring. Does it swim? In 1937 Charles Hurd and Louis Schmerling had two such ethers with different halves together in one flask. The product that only a mixing could give was not there [@hurd1937; @stephenson1960]. The way with two free parts is ruled out. (We could not open their paper. A thesis from Oregon of 1960 tells the result.)

In such a test the sign is often a small group at a place that does not take part, and not a heavier isotope. That is a larger change, so it needs a control: does the small group leave the reaction as it was? Somebody has to compare the rates of the two reactants. If one is much faster, its halves are gone before the others come, and few can mix even if all of them swim.

## Neither fifty nor zero {#sec:evi-in-between}

What if you find 30 percent of mixed products? Say that a share $s$ of the pairs part and join by chance, and that the rest stay together. The first group gives half of its products mixed, and the second one gives none. So
$$ \text{mixed} = \frac{s}{2}, \qquad \text{dark} = \text{light} = \frac12 - \frac{s}{4} . $$ {#eq:evi-share}
With 30 percent, $s = 0.60$, and the other two bars have 35 percent each.

::: figure fig:evi-half-and-half-is-hard {fig=o3-01-half-and-half-is-hard width=1}
The mixed share against the share of the pairs that part. A measured 30 percent with an error of 2 gives 0.60 with an error of 0.04. The two stories beside the graph give the same point.
:::

Now be careful with the words. "Sixty percent go one way and forty percent the other way" is one story. Here is another one. *All* pairs part, but in a liquid the two halves are held by the crowd around them, and forty of a hundred find their old partner before they can swim off. This story gives the same three bars. Zero percent does not say "they never part" either. It says that they do not part *for long enough to meet a stranger*.

> **What a crossover test can say.** Mixed products rule out that the halves always stay together. No mixed products rule out that they swim freely. It does not say why the halves part, and a number in between does not say how many ways there are.

::: figure fig:evi-check-mixed-or-not {fig=o3-01-check-mixed-or-not width=1}
For the questions. The products from three flasks, 16 pairs in each. In each flask the two reactants were there in equal amounts at the start.
:::

::: check chk:evi-crossover
1. Count the pairs in the three flasks of @fig:evi-check-mixed-or-not. Which model is ruled out in each?
2. You find 10 percent of mixed products. How large is $s$ in @eq:evi-share?
3. The dark reactant is ten times as fast as the light one, and all halves part. Do you expect 50 percent of mixed products? In which direction is it off?
4. In a flask the halves stay together during the reaction, but the *products* exchange their halves later. What do you see, and what would you conclude? Which control would save you?
:::
