---
title: Two labels
---

Enzymes ask what can be destroyed. In 1952 Alfred Hershey and Martha Chase asked something else: *who goes in?* They did it with a virus that is so simple that it has only two suspects.

## A coat and a thread {#sec:tfp-coat-and-thread}

::: definition def:tfp-bacteriophage (Bacteriophage) {lean="none: a definition, with nothing to prove"}
A **bacteriophage**, or *phage*, is a virus that attacks only bacteria. It is a coat of protein around a thread of nucleic acid. It cannot grow or divide. It gets new copies of itself only inside a bacterium.
:::

::: figure fig:tfp-phage {fig=b3-01-phage-in-parts width=1}
A phage, drawn as a plan. Sulfur is only in the coat, and phosphorus only in the thread.
:::

A phage sits down on a cell with its tail. For one well-known kind, T4, it takes about 30 minutes until the cell breaks, and then 100 to 150 new phages come out [@wikipediat4phage2026]. So something of the phage must have told the cell what to build. Is it the coat, the thread, or both?

Here the atoms of @fig:tfp-phage help. The coat has sulfur, from cysteine and methionine, and no phosphorus. The thread has phosphorus in every link and no sulfur. So let the phages grow where the sulfur is radioactive, and their coats carry a label. Let other phages grow where the phosphorus is radioactive, and their threads carry a label. A counter then finds the coat or the thread, wherever it goes, as a bell on a cat tells you where the cat is.

## The blender {#sec:tfp-blender}

The labelled phages sat down on the cells. Then came the famous step. The mixture went into a common kitchen blender. The blades did not break the cells, but the fluid pulled so hard that much of what stuck outside came off. A spin in a centrifuge brought the cells to the bottom, and what had come off stayed in the water above.

::: figure fig:tfp-blender-books {fig=b3-01-blender-books width=1}
The books of the two labels. A hundred parts of each go in. The two numbers for the water are from the abstract of 1952, and the two for the cells are what is left.
:::

Now you can look at your guess. The blender took 75 percent of the sulfur off the cells, and only 15 percent of the phosphorus [@hershey1952]. And the cells went on and made new phages.

::: example ex:tfp-books-of-two-labels (The books of two labels)
What stays with the cells? Of the sulfur $100 - 75 = 25$ percent, and of the phosphorus $100 - 15 = 85$ percent. If every phage brought one coat and one thread, there is now for each coat with the cells
$$ \frac{85}{25} = \qty{3.4}{} $$
threads. The thread goes in, and most coats can be taken away.

*But read the numbers with care.* One quarter of the coats stayed. Do they stick outside so well that the blender cannot take them, or are they inside? These numbers do not say. And 15 percent of the threads were outside. Perhaps they came from phages that had not yet let go of them.
:::

Now you see that this was no clean cut. The school books often say "all of the sulfur stayed outside, and all of the phosphorus went in". The paper does not say it. In fact its authors were careful. They wrote that nobody had tested whether some stuff *without* sulfur, other than DNA, also goes in. Their last word was that the DNA has some function, and that one should not draw more from it [@hershey1952].

There was a second result, and it is stronger than the first one. Look at the *children*. The new phages had 30 percent or more of the phosphorus of their parents. Of the parents' sulfur they had less than one percent [@hershey1952]. Whatever the quarter of coats did with the cells, it did not become part of the next generation. The thread did.

## A label fades {#sec:tfp-label-fades}

A radioactive label has a clock in it. Each nucleus that has fired is gone from the count. Phosphorus-32 has a half-life of 14.27 days [@wikipediaphosphorus322026] and sulfur-35 one of 87.37 days [@wikipediasulfurisotopes2026]. So if you count both today and again in a month, the phosphorus seems to go away, and nothing has moved.

::: figure fig:tfp-labels-fade {fig=b3-01-labels-fade interactive=labels-fade width=1}
What is left of the two labels, day by day. Both begin at 100. On the screen you choose the day.
:::

::: example ex:tfp-labels-fade (Back to day zero)
Four weeks after the experiment, what part of each label is left? With the half-life $T$ and the time $t$ the share is $2^{-t/T}$.
$$ \ce{^{32}P}\!: \quad 2^{-28/\qty{14.27}{}} = \qty{0.257}{} , \qquad \ce{^{35}S}\!: \quad 2^{-28/\qty{87.37}{}} = \qty{0.801}{} . $$
About 26 percent of the phosphorus and 80 percent of the sulfur.

*Back.* A tube with phosphorus gives 1520 counts in a minute on day 28. On day 0 it would have given $1520/0.257 = 5900$. Forget this step, and you lose three quarters of your DNA on paper.
:::

In @lab:tfp-two-labels you do this for a whole page of counts.

## What the two experiments have in common {#sec:tfp-in-common}

Put them side by side. The first one takes the suspects *away*. The second one follows them *to the place*. The first one could go wrong through dirt in the glass, and the second one through coats that stick. These are different mistakes. When two witnesses who never met tell the same story, you begin to believe it. That is how the matter was settled in the 1950s, slowly, and for each person at another moment.

::: check chk:tfp-new-phages
::: figure fig:tfp-check-new-phages {fig=b3-01-check-new-phages width=1}
Two glasses. On the left the coats of the parents carry a label, on the right their threads.
:::

1. The cells and their food have no label. In which glass of @fig:tfp-check-new-phages do some of the *new* phages carry one?
2. A new phage in that glass has a label. Can both strands of its thread be all from the parent, all new, or something between? What do you guess?
3. Why can no more than a part of the new phages carry a label, even if no thread is lost?
:::
