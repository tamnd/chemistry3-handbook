---
title: Yield
---

The table of the last section makes a promise. It says how much can form at most. Then somebody does the reaction, puts the product on a scale, and reads less. Is that a mistake?

Most of the time it is not. It happens to good chemists every day. They write down one number for it, and they say honestly where the rest may be.

## Promised and made

::: definition def:lim-yield (Yield) {lean="none: a definition, with nothing to prove"}
The **yield of a product** is the mass that you get, divided by the mass that the limiting reactant can give:
$$ \text{yield} = \frac{m_\text{made}}{m_\text{promised}}. $$ {#eq:lim-yield}
It is mostly given in percent.
:::

You can divide amounts instead of masses, and you get the same number, because it is the same substance above and below the line.

Look at aspirin, a medicine that you know. It is made from salicylic acid, as in @fig:lim-aspirin. The equation is
$$ \ce{C7H6O3 + C4H6O3 -> C9H8O4 + C2H4O2} $$
The first substance is salicylic acid. The second one is acetic anhydride. It gives the first a small group of atoms, and that group is all that changes. Acetic anhydride burns the skin and the eyes, so this is work for a laboratory, and for us it is a count on paper. The products are aspirin and acetic acid, the acid of vinegar.

::: figure fig:lim-aspirin {fig=p1-03-aspirin-3d width=1 interactive=aspirin-turn}
Salicylic acid, on the left, and aspirin. The hydrogen atom on the yellow patch goes away, and the part on the other patch comes in: two atoms of carbon, one of oxygen and three of hydrogen. The shapes are calculated.
:::

::: example ex:lim-aspirin (Aspirin on a scale)
In a teaching laboratory a student starts with 2.00 g of salicylic acid. The other reactant is in excess. At the end she has 2.10 g of dry aspirin. What is the yield?

First the promise. Salicylic acid has the molar mass 138.122 g/mol, so there is $2.00/138.122 = 0.01448$ mol. Each molecule gives one molecule of aspirin, with 180.159 g/mol. The promise is $0.01448 \times 180.159 = 2.61$ g. Then
$$ \text{yield} = \frac{\qty{2.10}{g}}{\qty{2.61}{g}} = \qty{0.805}{}, \text{ or 80.5 percent.} $$
:::

She got more grams than she started with, 2.10 g from 2.00 g. That does not make the yield larger than 100 percent. The molecule of aspirin is heavier, because it got something from the other reactant. So never divide the mass of the product by the mass of a reactant. First ask what was promised.

And do not ask the wrong reactant for the promise. The one in excess promises more than the reaction can keep. If you use it, your yield comes out too small.

## The gap has names

The gap in @fig:lim-yield-bar is 0.51 g. Atoms do not get lost. So the gap has a name, or more than one.

::: figure fig:lim-yield-bar {fig=p1-03-yield-bar width=1}
What the salicylic acid promised, and what lay on the scale. The gap is 0.51 g. The scale does not tell how it is divided among the reasons.
:::

- **It never formed.** The reaction was stopped too early, or it is one of those that do not run to the end. Volume P2 is about both.
- **It became something else.** Many reactions have a neighbour, a second reaction with the same reactants. The flame that is short of air was an example.
- **It was left behind.** Some product stays in the liquid, some on the filter, and some on the wall of the glass.

A good report gives the number and the most likely names. "The yield was 80 percent. A part stayed in the liquid, because the crystals were washed with water." This is better chemistry than a yield of 97 percent and no word.

The five glasses have such a gap too. Part of the gas does not leave. It stays dissolved, and you know it from every bottle of fizzy water. A scale under the glass would miss it.

## A chain of steps

A medicine is seldom made in one step. The product of the first reaction is the reactant of the second, and so on. What is left after five steps, if each step has a yield of 80 percent?

It is not 80 percent. Each step takes its share from what the step before has left:
$$ \qty{0.80}{} \times \qty{0.80}{} \times \qty{0.80}{} \times \qty{0.80}{} \times \qty{0.80}{} = \qty{0.80}{}^5 = \qty{0.33}{}. $$ {#eq:lim-chain}
Two thirds of the work is gone, and no step was bad. @fig:lim-yield-chain has the same count for two other yields.

::: figure fig:lim-yield-chain {fig=p1-03-yield-chain width=0.86}
What is left after each step, for three yields. After ten steps the chain with 95 percent still has 60 percent, and the chain with 60 percent has less than 1 percent.
:::

Read the three curves at step 5. Ninety-five percent looks a little better than eighty. In a chain of five it is 77 against 33 percent. This is why chemists fight for the last few percent, and why they look for a road with fewer steps.

## More than everything

Now a different student. She did the same reaction with 2.00 g of salicylic acid, and her scale shows 2.90 g. The yield is $2.90/2.61 = 1.11$, so 111 percent. Should she be proud?

No reaction makes more than its limiting reactant allows. A yield above 100 percent is a message, and it says: this is not only the product. Her crystals came out of water, and they are still wet, as in @fig:lim-more-than-hundred. After a night in dry air they weigh 2.35 g. The water was 0.55 g, and the true yield is 90 percent.

::: figure fig:lim-more-than-hundred {fig=p1-03-more-than-hundred width=1}
The same crystals, wet and dry. The line is the promise of 2.61 g. A bar above the line has something in it that is not aspirin.
:::

How do you know that a solid is dry? You weigh it, wait, and weigh it again. When two readings agree, the water is gone. That is a habit worth having.

There is a quieter case. A wet product with a yield of 85 percent raises no alarm, though it is as wrong as the other. A number below 100 is not yet a true number. Only a dry and pure product has a yield.

::: check chk:yield
1. A reaction can give 5.00 g of a product, and 4.10 g are found. What is the yield?
2. The yield of aspirin is 90 percent, and 10.0 g of salicylic acid are used. How much aspirin is there at the end?
3. Three steps have the yields 90, 50 and 90 percent. What is the yield of the chain? Which step would you improve first?
4. A friend says: "I got 2.10 g of product from 2.00 g of reactant. My yield is 105 percent." What is wrong?
5. In @sec:the-smallest-quotient, glass 2 can make 0.687 g of gas. Suppose that a scale under it shows only 0.55 g less. Give the yield of gas in the room, and one honest reason for the gap.
:::
