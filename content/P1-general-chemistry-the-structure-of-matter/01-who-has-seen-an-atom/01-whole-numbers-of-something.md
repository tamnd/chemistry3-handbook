---
title: Whole numbers of something
---

Baking soda is a white powder. In the oven it gives off the gas that makes a cake rise, and a white powder is left. How much of its gas has it lost: all of it, or some part? And if a part, which part?

On 28 January 1808 the Royal Society in London heard how to find out.

::: experiment xp:ato-wollaston (Half of the gas, 1808)
William Hyde Wollaston had worked with carbonate of potash and with carbonate of soda, the powder that we call baking soda. He took two grains of the fresh powder, about 0.13 g, let an acid drive out all its gas, and marked on a glass tube how much there was. Then he took four grains of the same powder, held them for a short time in a red heat, and drove out what gas was left. @fig:ato-wollaston shows the two tubes. The gas of the heated grains, he told the Society, "will be found to occupy exactly the same space" as the gas of the fresh ones [@wollaston1808].
:::

::: figure fig:ato-wollaston {fig=p1-01-wollaston width=1}
The experiment of 1808 [@wollaston1808]. The gas pushes the mercury down in a closed tube. Four grains that were heated give the same gas as two fresh grains. The length of the gas is not to scale. Mercury is poisonous, and nobody does this at home.
:::

So the heat had taken half. It was not 47 percent, and not 61 percent. Potash gave a half, and soda gave a half.

A half is a strange answer. A wet towel on a line loses more or less water, and you can take it down at any time. Why should a powder give away exactly one half of its gas and then stop?

## The same recipe every time

Wollaston's half was not the first sign. In 1799 Joseph-Louis Proust dissolved copper and turned it into a green powder, a carbonate of copper. A hundred pounds of copper gave him 180 pounds of the powder, "invariably" [@proust1799]. When he heated 180 pounds of it, 125 pounds of a black oxide stayed. Then he did the same with malachite, a green stone from a mine in Aragon. The stone gave the same share of black oxide as his own powder, as @fig:ato-definite-proportions shows.

::: figure fig:ato-definite-proportions {fig=p1-01-definite-proportions width=1}
What stays of 100 parts of green copper carbonate after heating. The first two bars are Proust's [@proust1799]. For the stone he took off the clay that was in it. The last bar is computed from the formula $\ce{Cu2CO3(OH)2}$ of today. He was about three percent low.
:::

Compare this with a cook. You can put one spoon of salt in a pot of water, or two, or two and a half. The soup is a mixture, and any recipe is allowed. The green powder allows one recipe only. It does not matter who made it, in what glass, or whether the Earth made it without any chemist. A substance that is made of two or more elements and always has the same shares by mass is a *compound*, and that is how you tell it from a mixture.

## Twice, and not one and a half

Now take two compounds of the *same* elements. Carbon that burns with too little air gives carbon monoxide. This gas has no colour and no smell, and it kills [@pubchem2026]. That is why charcoal never burns inside a house, a garage or a tent. With plenty of air it gives carbon dioxide, the gas in your breath and in Wollaston's tube. Both are made of carbon and oxygen and nothing else. How much oxygen goes with 1 g of carbon in each? The two bars in @fig:ato-carbon-oxides-bars have the answer.

::: figure fig:ato-carbon-oxides-bars {fig=p1-01-carbon-oxides-bars width=1}
The oxygen that goes with 1 g of carbon in two gases. The numbers come from the atomic masses of today [@ciaaw2026], which rest on many careful analyses.
:::

Divide the two numbers. $2.664 / 1.332 = 2.000$. Neither number is simple. Their ratio is, and it is again a two.

::: law law:ato-multiple-proportions (Law of multiple proportions) {evidence=xp:ato-wollaston lean="none: an empirical law; the derivation der:ato-whole-atoms says what whole atoms have to do with it"}
Let two elements form more than one compound. Take the same mass of the first element in each compound, and compare the masses of the second. They stand to each other as small whole numbers. This is the **law of multiple proportions**.
:::

John Dalton, a teacher in Manchester, saw what the law could mean. Suppose that carbon is made of tiny pieces, all alike, and oxygen too, and that the pieces do not break in chemistry. He called them *atoms*. Then a compound is made by putting pieces together. One piece of carbon can take one of oxygen, or two. It cannot take one and a half.

Let us see that whole numbers must come out, whatever the atoms weigh.

::: derivation der:ato-whole-atoms (Whole atoms give a ratio of whole numbers)
Let one atom of A have the mass $m_1$ and one atom of B the mass $m_2$. We know neither of them. In the first compound $b$ atoms of B go with $a$ atoms of A. The mass of B for each gram of A is then
$$ x_1 = \frac{b\,m_2}{a\,m_1}. $$
In the second compound $d$ atoms of B go with $c$ atoms of A, so $x_2 = d\,m_2 / (c\,m_1)$. Divide:
$$ \frac{x_1}{x_2} = \frac{b\,m_2}{a\,m_1} \times \frac{c\,m_1}{d\,m_2} = \frac{b\,c}{a\,d}. $$ {#eq:ato-whole-atoms}
Both masses cancel. What is left are numbers that somebody could count.
:::

::: lean der:ato-whole-atoms
**A computer checked this.** Lean is a program that checks a proof, step by step. It took any two masses above zero and any whole numbers of atoms, and it checked @eq:ato-whole-atoms. So whole atoms always give whole numbers. The other way round is not proved: whole numbers do not show that there are atoms. Lean cannot help with that. Experiments have to.
:::

That is the strength of the argument. Dalton did not know the mass of one atom, and he did not need it. Try it on two solids whose formulas you do not know.

::: example ex:ato-tin-oxides (Two oxides of tin)
An analysis finds 11.88 percent of oxygen in a black oxide of tin, and 21.23 percent in a white one. The rest is tin. Are these numbers what whole atoms would give?

Percentages hide the answer, because the tin is not the same in both. So take 1 g of tin each time. In 100 g of the black oxide there are 11.88 g of oxygen and $100 - 11.88 = 88.12$ g of tin:
$$ x_1 = \frac{\qty{11.88}{g}}{\qty{88.12}{g}} = \qty{0.1348}{}. $$
In 100 g of the white oxide there are 21.23 g of oxygen and 78.77 g of tin:
$$ x_2 = \frac{\qty{21.23}{g}}{\qty{78.77}{g}} = \qty{0.2695}{}. $$
The ratio is $0.2695 / 0.1348 = 2.00$. The white oxide has twice as much oxygen for the same tin. The formulas are $\ce{SnO}$ and $\ce{SnO2}$.
:::

Wollaston's half has the same reason. In today's symbols the powder is $\ce{NaHCO3}$, and in the fire this happens:

$$ \ce{2 NaHCO3 -> Na2CO3 + CO2 + H2O} $$

Count the atoms of carbon, in the equation or in @fig:ato-half-of-the-gas. There are two on the left. One of them leaves with the gas, and one stays in the solid. One of two is exactly a half, and no third choice lies near it.

::: figure fig:ato-half-of-the-gas {fig=p1-01-half-of-the-gas width=1}
Two portions of baking soda in the fire. A ring marks each atom of carbon. No atom is lost: count sodium, hydrogen, carbon and oxygen on both sides. The drawing shows which atoms belong together, and not how they lie in the powder.
:::

## A right idea with wrong numbers

In 1808 Dalton printed a list of twenty bodies that he took for elements, each with a sign and a weight compared with hydrogen, and below them the first pictures of molecules. You can read them in @fig:ato-dalton-plate. He called them "arbitrary marks", so he did not claim that atoms look like this.

::: figure fig:ato-dalton-plate {fig=p1-01-dalton-plate width=1}
From plate 4 of John Dalton's book of 1808 [@dalton1808]. Number 1 is hydrogen, 3 carbon and 4 oxygen. Number 21 is his water, with one atom of hydrogen and one of oxygen. The three labels are ours. The page is in the public domain.
:::

Numbers 25 and 28 are our two gases, with one and two atoms of oxygen. He gave them the weights 12 and 19, because he had 5 for carbon and 7 for oxygen. The idea is right, and today the weights are 28 and 44.

Now look at number 21, his water. It has *one* atom of hydrogen. How did he know? He did not. He had a rule: "When only one combination of two bodies can be obtained, it must be presumed to be a binary one" [@dalton1808]. It was a guess, chosen because it was simple. @fig:ato-two-readings-of-water shows what hangs on it.

::: figure fig:ato-two-readings-of-water {fig=p1-01-two-readings-of-water width=1}
One analysis of water and two ways to read it. The mass that goes with 1 g of hydrogen is measured. The weight of an atom of oxygen follows only when somebody says how many atoms of each there are. The number 7.94 is from today's atomic masses [@ciaaw2026]. Dalton had 7.
:::

The weighing cannot decide between the two halves of the picture. For about fifty years after Dalton, chemists used different weights for the same atom. The volumes of gases settled it in the end, and @sec:counting-a-gas tells how.

## What a doubter can still say

Your friend has listened. "I agree that the shares are whole," she says. "Perhaps nature comes in portions. A shop sells eggs in boxes of ten, and nobody concludes that hens lay boxes. Where are the atoms?"

She has a point, and @fig:ato-two-explanations shows how far the argument goes. If elements were smooth, like water, and mixed in any amount, the found points could lie anywhere on the line. They lie at one and two. So smooth matter has to explain a wonder, and whole atoms do not. This speaks for atoms. It does not show one.

::: figure fig:ato-two-explanations {fig=p1-01-two-explanations width=1}
Oxygen for 1 g of carbon. Smooth matter allows the whole upper line. Whole atoms allow separate places, with one, two or three atoms of oxygen for each atom of carbon. The two gases lie on the first two places.
:::

Here is the list of what the masses do *not* tell. They do not say how large an atom is. They do not say how much one weighs in grams, or how many there are in a spoon. They do not even give a formula without a further guess. To count atoms, somebody had to find an effect of single molecules that can be seen. The next section has it.

::: remark rem:ato-small-numbers (How small is small?)
The word *small* in the law is a weak spot. Octane is $\ce{C8H18}$ and heptane is $\ce{C7H16}$, two liquids in petrol. For the same carbon, their hydrogen stands as $(18 \times 7)$ to $(16 \times 8)$, which is 63 to 64. These are whole numbers, and nobody would find them from a weighing. Some solids are worse, because they lack a few atoms here and there and have no fixed recipe at all. The law was found because the first compounds that chemists knew were simple ones.
:::

::: check chk:whole-numbers-of-something
1. Methane has 0.336 g of hydrogen for each gram of carbon, and ethylene has 0.168 g. What is the ratio? Name two different pairs of formulas that would give it. Which of your pairs can the masses rule out?
2. A grey powder has 30 percent of iron in one sample and 45 percent in the next. Is it a compound?
3. In ammonia 4.63 g of nitrogen go with 1 g of hydrogen. How many times as heavy as an atom of hydrogen is an atom of nitrogen, if you follow Dalton and take one atom of each? And how many times if ammonia is $\ce{NH3}$?
4. "Wollaston found a half, so atoms exist," says a friend. Answer in two sentences.
:::
