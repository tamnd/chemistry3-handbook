---
title: Steps in a Row
---

A medicine is seldom made in one step. The product of the first step is the reagent of the second, and so on, until the last bottle is full. Each step has its own bin. How many bins belong to one kilogram of the *last* product?

## Three bins, one bottle {#sec:cta-add-the-steps}

Your first idea may be to add the E factors. Try it on the shortest road there is.

::: example ex:cta-two-steps (Five and five is not ten)
The first step of an invented road has $E = 5$. The second step has $E = 5$ too. For one kilogram of the last product the second step takes 1.2 kg of the first product. Find E of the whole road.

A guess first. Is it 5, 10, or something else?

*The sum.* The second step makes 1 kg of product and 5 kg of waste. For it, the first step must make 1.2 kg and not 1 kg. So the first bin gets
$$ 5 \times \qty{1.2}{}\ \text{kg} = \qty{6.0}{}\ \text{kg}. $$
Together the two bins hold $6.0 + 5.0 = 11.0$ kg for one kilogram of the last product, and $E = 11$.

*Check it at the gate.* The first step takes in $1.2 + 6.0 = 7.2$ kg. The second takes in 6 kg, but 1.2 kg of this come from the first step and not through the gate. So $7.2 + 4.8 = 12.0$ kg are bought. One kilogram is product, and 11 are waste.

*Look back.* The first step must work a little more than you thought, because some of its product gets lost later. The earlier a step stands, the more often this happens to it.
:::

So the rule is simple. Before you add the bins, ask how much each step must make for *one kilogram at the end*.

::: figure fig:cta-river {fig=t3-03-route-as-a-river width=1}
A road of three steps. Each heap belongs to one kilogram of the last product. The first step makes 1.5 kg, the second 1.2 kg, the third 1 kg. All squares have one scale.
:::

::: theorem thm:cta-steps-add (The bins of a road add) {lean="none: the mass balances of the steps added up; the products in the middle cancel"}
A road has the steps $1, 2, \ldots, k$. For one kilogram of the last product, step $i$ makes $m_i$ kilograms of its own product, so that $m_k = 1$. Step $i$ by itself has the E factor $E_i$. If each product in the middle goes completely into a later step, then
$$ E = E_1 m_1 + E_2 m_2 + \ldots + E_k m_k. $$ {#eq:cta-steps-add}
:::

*Why.* Step $i$ makes $m_i$ kilograms, and with each kilogram come $E_i$ kilograms of waste. So its bin holds $E_i m_i$. The bins stand beside each other, nothing lies in two of them, and so their masses add. That is all.

For the road of @fig:cta-river the E factors of the steps are 2, 5 and 3. The sum is $2 \times 1.5 + 5 \times 1.2 + 3 \times 1 = 3 + 6 + 3 = 12$. Note that the middle step makes half of the waste. That is the bin where one should begin.

Sheldon writes this rule as a plain sum, $E_1 + E_2 + E_3$ [@sheldon2018]. This is true too, if each of the three numbers is *already* counted for one kilogram of the last product. When you read such a sum, look which kilogram is meant.

## What must not be counted twice {#sec:cta-counted-twice}

Why do we add bins, and not what goes in? With the PMI the same sum goes wrong.

::: figure fig:cta-counted-twice {fig=t3-03-counted-twice width=1}
The road of the example, added up at the doors. The 1.2 kg of the first product go through the second door as well, but they never came through the gate a second time.
:::

The first step takes in 7.2 kg, the second one 6 kg. The sum is 13.2 kg. But only 12 kg were bought. The 1.2 kg in the middle were counted twice: once in the 7.2 kg, as atoms that somebody bought, and once more as the reagent of step 2. A bin cannot make this mistake, because a kilogram lies in one bin only. So add the waste, and find the PMI at the end from $E + 1$.

There is a way to make E small without a single gram less waste. *Buy* the first product from another firm. Then your own gate sees only the second step, and E falls from 11 to 5. The 6 kg are still there. They lie behind another fence. For this reason Sheldon asks that a road begins with things that one can buy cheaply everywhere, and that the waste of a bought product in the middle is added to the account [@sheldon2018]. Chapter 10 makes a whole method out of this question: where does the account begin?

## Two roads to one tablet {#sec:cta-two-roads}

Here is a real pair. Ibuprofen is a medicine against pain, and there is a good chance that some of it is in your house. The older road to it had six steps. In 1992 a plant began to work with another road that has three, and in 1997 the environment agency of the United States gave a prize for it [@epaaward1997]. We need nothing about the steps. The sum of all formulas is enough.

::: example ex:cta-two-routes (Six steps and three)
One mole of ibuprofen weighs 206.3 g. On the older road the formulas of all reagents add up to 515.0 g for one mole of it, on the road of 1992 to 266.3 g. Let us take a yield of 90 percent for each step. This is our round number and not the number of a plant. Compare the two.

*Atom economy.* $206.3/515.0 = 40.1$ percent, and $206.3/266.3 = 77.5$ percent.

*Yield of all steps.* $0.9^6 = 53.1$ percent, and $0.9^3 = 72.9$ percent.

*What goes in for one kilogram.* If all reagents went in at the first step, this would be
$$ \frac{1}{\qty{0.401}{} \times \qty{0.531}{}} = \qty{4.70}{}\ \text{kg}, \qquad \frac{1}{\qty{0.775}{} \times \qty{0.729}{}} = \qty{1.77}{}\ \text{kg}. $$
So $E = 3.70$ and $E = 0.77$, without solvent and water.

*Look back.* The new road wins twice: fewer atoms leave, and fewer steps lose something. But the two masses are upper limits. A reagent that comes in at the fifth step meets only the losses of the last two. If every step took the same share of the reagents, we would find 3.67 and 1.60 kg. The order stays, the numbers do not. In both counts the newer road needs less than half of the reagents.
:::

::: figure fig:cta-two-circles {fig=t3-03-two-circles width=1}
The waste of the two roads for one kilogram of ibuprofen. The area is the mass. This is an upper limit, with 90 percent for each step, without solvent and water.
:::

The agency gives nearly the same shares: less than 40 percent for the older road, and about 80 percent for the newer one [@epaaward1997]. And it adds a third number, 99 percent. Where does this one come from? You find the answer in @sec:cta-same-salt.

Is the newer road greener? With this line and this kilogram it makes less waste. We have not yet asked for the solvent, the heat and the metal. Chapter 10 puts all of them into one table.

## One row or two arms {#sec:cta-two-arms}

There is one more way to save, and it changes no reaction. It only changes the *order*.

::: figure fig:cta-arms {fig=t3-03-straight-and-branched width=1}
Seven equal pieces are joined in six steps, each with a yield of 90 percent. Above, one after the other. Below, in two arms that meet at the end. The number at a piece says how many steps it must live through.
:::

In a row the first two pieces go through all six steps, and only $0.9^6 = 53$ percent of them arrive. With two arms no piece goes through more than four steps, and $0.9^4 = 66$ percent of the worst one arrive. The number of steps is the same. But the losses hit smaller things: when a flask is spilled at the end of a short arm, half of the work is safe in the other arm.

And the mass? For one kilogram at the end, 1.53 kg of pieces go in above, and 1.38 kg below. E falls from 0.53 to 0.38, only by drawing the road in another way. People who plan long roads look for such arms first, and @sec:yld-five-steps shows the same thing with the yield only.

::: figure fig:cta-check-steps {fig=t3-03-check-add-the-steps width=1}
A road of two steps, and three ways to add. Two of them are wrong.
:::

::: check chk:cta-steps (Check yourself)
1. Which of the three sums in @fig:cta-check-steps gives the E factor of the road? What went wrong in the other two?
2. Find the PMI of the road, and check it at the gate.
3. The firm of step 2 now buys the first product. Which E can it print, and which words must stand beside the number?
:::
