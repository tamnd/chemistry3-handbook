---
title: Conversion, selectivity, yield
---

Two people run two plants. "Nine tenths of our raw material react," says the first one. "Nineteen of twenty molecules that react become what we want," says the second one. Who has the better plant? You cannot say yet, because each of them has answered a *different* question.

## Three questions {#sec:rxb-three-questions}

::: figure fig:rxb-three-questions {fig=t1-04-three-questions width=1}
Three questions about one feed. How much reacted? How much of *that* became our product? How much of the *whole* became our product?
:::

In most plants more than one reaction runs. The raw material can become what you want, it can become something else, or it can come out as it went in. So there are three questions (@fig:rxb-three-questions), and each has a name of its own. Take one reactant A, and count only what becomes of A.

::: definition def:rxb-conversion (Conversion) {lean="none: a definition, with nothing to prove"}
The **conversion** $X$ of a reactant A is the share of A that has reacted:
$$ X = \frac{\dot n_\mathrm{A,in} - \dot n_\mathrm{A,out}}{\dot n_\mathrm{A,in}} . $$ {#eq:rxb-conversion}
:::

::: definition def:rxb-selectivity (Selectivity) {lean="none: a definition, with nothing to prove"}
The **selectivity** $S$ for a product P is the share of the A *that has reacted* that has become P:
$$ S = \frac{\text{A that became P}}{\text{A that reacted}} . $$ {#eq:rxb-selectivity}
:::

The third one is the *yield* $Y$: the share of the A *that went in* that has become P. You know it from Volume P1 (@def:lim-yield), where it was the mass that you get, divided by the mass that the limiting reactant can give. For the limiting reactant this is the same number.

::: figure fig:rxb-hundred-propanes {fig=t1-04-hundred-propanes width=1}
A hundred molecules of propane went in, and each dot is one of them. 60 came out unchanged, 36 became propene, and 4 became something else.
:::

Count in @fig:rxb-hundred-propanes. Of a hundred, forty have reacted: the conversion is 40 percent. Of these *forty*, thirty-six have become propene: the selectivity is 36 out of 40, or 90 percent. Of the *hundred*, thirty-six have become propene: the yield is 36 percent. The three numbers differ because the number under the stroke differs. When you hear one of the three words, ask at once: "percent of what?"

::: example ex:rxb-propane (A plant for propene)
*The question.* 100 mol of propane, $\ce{C3H8}$, go into a box. Two reactions run:
$$ \ce{C3H8 -> C3H6 + H2} , \qquad \ce{C3H8 -> C2H4 + CH4} . $$
Behind the box (@fig:rxb-propane-sheet) there are 60 mol of propane, 36 mol of propene $\ce{C3H6}$, 36 mol of hydrogen, 4 mol of ethene $\ce{C2H4}$ and 4 mol of methane. Find the three numbers, and check the account. The numbers are ours.

*The three numbers.* $100 - 60 = 40$ mol have reacted, and 36 mol of them became propene.
$$ X = \frac{40}{100} = \qty{0.40}{} , \qquad S = \frac{36}{40} = \qty{0.90}{} , \qquad Y = \frac{36}{100} = \qty{0.36}{} . $$

*Check with the atoms.* Carbon in: $3 \times 100 = 300$. Carbon out: $3 \times 60 + 3 \times 36 + 2 \times 4 + 4 = 300$. Hydrogen in: 800. Hydrogen out: $8 \times 60 + 6 \times 36 + 2 \times 36 + 4 \times 4 + 4 \times 4 = 800$. Both close.

*Look back.* 100 mol went in, and 140 mol came out. Both sides weigh 4.41 kg.
:::

::: figure fig:rxb-propane-sheet {fig=t1-04-propane-sheet width=1}
The box of the example with its streams, in moles. The dotted line is crossed by six streams, and the atoms close.
:::

## A square with an area {#sec:rxb-square}

Multiply the first two numbers of the example: $0.40 \times 0.90 = 0.36$. This is the third one, and it is no accident.

::: theorem thm:rxb-yield (Yield is conversion times selectivity) {lean="none: a fraction of a fraction, one line of algebra from the three definitions"}
If $X$, $S$ and $Y$ belong to the same reactant and the same product, then
$$ Y = X\,S . $$ {#eq:rxb-yield}
When $\nu_\mathrm{P}$ molecules of P come from $\nu_\mathrm{A}$ molecules of A (both taken as positive numbers here), then "A that became P" is $\dfrac{\nu_\mathrm{A}}{\nu_\mathrm{P}}$ times the P that was made.
:::

The reason is short. The A that reacted stands under the stroke in $S$ and over the stroke in $X$, and it cancels:
$$ \frac{\text{A that reacted}}{\text{A that went in}} \times \frac{\text{A that became P}}{\text{A that reacted}} = \frac{\text{A that became P}}{\text{A that went in}} . $$

::: figure fig:rxb-x-s-y-square {fig=t1-04-x-s-y-square width=1 interactive=rxb-x-s-y-slider}
A square with the side 1. Its width is cut at the conversion and its height at the selectivity. The area in the corner is the yield. In the moving version you move the two cuts, and you can try to make the yield larger than the conversion.
:::

@fig:rxb-x-s-y-square makes a picture of it. The whole square is the feed. What reacted is a strip on the left. The lower part of this strip is the good product, the upper part is lost, and all that lies on the right came through unchanged. An area can never be larger than the strip in which it lies. So the yield is never larger than the conversion, and never larger than the selectivity.

Take care of the counting numbers. If one molecule of A gives *two* molecules of P, then 100 mol of A can give 200 mol of P. A plant that makes 120 mol of P has used 60 mol of A for it, and the yield is 60 percent and not 120. This is what the fraction $\nu_\mathrm{A}/\nu_\mathrm{P}$ in the theorem does.

You will meet other customs in other books. Some of them divide the good product by the *bad* one and call this the selectivity, and then it can be 9 or 20. Some of them count in kilograms and others in atoms of carbon. This is no error, as long as they say so.

## Which plant is better? {#sec:rxb-two-plants}

::: figure fig:rxb-high-conversion-low-yield {fig=t1-04-high-conversion-low-yield width=1}
Two plants with the same feed. In the first one much reacts, and half of that is lost. In the second one little reacts, and almost nothing is lost.
:::

Back to the two people. The first plant has a conversion of 90 percent, and its selectivity is 50 percent. Of 100 mol of A, 45 become product, 45 become waste, and 10 come out unchanged. The second plant has a conversion of 30 percent and a selectivity of 95 percent: 28.5 become product, 1.5 become waste, and 70 come out unchanged (@fig:rxb-high-conversion-low-yield).

If you look at the yield, the first plant wins with 45 against 28.5. But look at what is *lost*. For each 100 mol of product, the first plant spoils 100 mol of A, and the second one spoils 5. And the 70 mol that came through are not spoiled. They are A, as good as before. Could you not send them back to the beginning?

You can, and most large plants do. Then the numbers change so much that you have to say each time what you mean: the conversion *in one pass* through the box, or the conversion *of the whole plant*. Chapter 5 is about this. Until then the box has one pass, and each number of this chapter is meant so.

A conversion that is pushed to the end often costs selectivity, because the good product stays in the hot box for a longer time and reacts on. The balance does not tell you why. It only tells you what it costs.

::: figure fig:rxb-check-three-words {fig=t1-04-check-three-words width=1}
Check question. One table, and three fractions made from it. Which one is the conversion, which one the selectivity, and which one the yield?
:::

::: check chk:rxb-three-words
1. Answer the question of @fig:rxb-check-three-words.
2. A plant has a conversion of 80 percent and a yield of 60 percent. What is its selectivity?
3. In a plant all of A reacts, and none of it becomes P. What are $X$, $S$ and $Y$?
4. "Our selectivity is 95 percent, so 95 percent of the raw material becomes product." What is wrong with this sentence?
:::
