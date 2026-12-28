---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the answers. Before each yes or no, ask the two questions of this chapter: *which gate?* and *how rare is the harm?* Every substance, test and library below is invented, and so are its numbers, unless a source stands beside it. No real poison, dose or product is named, because none is needed to do the work.

## First steps

::: exercise exr:dlt-fill-four-fields {level=1 kind=computation}
A screen finds 80 in 100 of the harmful molecules and clears 90 in 100 of the harmless ones. In a library of 1000 molecules, one in ten is harmful.

- *(a)* How many are truly harmful, and how many truly harmless?
- *(b)* Fill the four fields of @fig:dlt-check-four-fields: how many does the screen call harmful and call safe, in each row?
- *(c)* Of all the molecules the screen calls harmful, what share truly are? Is a yes worth more or less than a coin?
:::

::: exercise exr:dlt-gate-to-share {level=1 kind=context views=true}
Use @fig:dlt-window-of-uptake, the window where a molecule is taken up.

- *(a)* A molecule sits well inside the window. As a designer you make it much larger, moving it straight up out of the window's top. Which gate have you worked on?
- *(b)* A second molecule you make far more fat-loving, moving it to the right edge and out. Which gate, and which of the three regions of the figure is it now in?
- *(c)* For each move, say in one line what the molecule's own job might lose.
:::

::: exercise exr:dlt-alert-or-not {level=1 kind=context}
Use @fig:dlt-alerts-on-a-card and @fig:dlt-alert-that-was-wrong.

- *(a)* A new molecule carries the shape on one of the cards. Write the one sentence that may stand on its report, and the one that may not.
- *(b)* A second molecule carries the same shape but is sent out of the body in minutes. Is the alert more or less likely to be borne out? Name the gate.
- *(c)* A third carries no known shape at all. May its report say "safe"? Say why in one line.
:::

::: exercise exr:dlt-three-rates {level=1 kind=computation}
One fixed test finds 80 in 100 and clears 80 in 100. Use @eq:dlt-value-of-a-yes or build the thousand.

- *(a)* Harm is one molecule in five. What is a yes worth?
- *(b)* Harm is one in ten. And one in fifty?
- *(c)* The test never changed. In one sentence, say what did.
:::

## Two ideas

::: exercise exr:dlt-two-in-a-row {level=2 kind=computation}
Two screens each find 80 in 100 of the harmful molecules, and they err in ways that have nothing to do with each other.

- *(a)* You keep only molecules that *both* screens call harmful. What share of the harmful ones do you now catch (@fig:dlt-two-in-a-row)?
- *(b)* Instead you flag a molecule if *either* screen calls it harmful. What share of the harmful ones do you catch now?
- *(c)* The two screens in fact share a blind spot: both miss the same 20 in 100. Redo *(a)*. Why does "independent" matter so much?
:::

::: exercise exr:dlt-move-the-mark {level=2 kind=data views=true}
Use @fig:dlt-where-to-set-the-mark, where one test's mark slides from cautious to eager.

- *(a)* As the mark moves toward eager, which of finds and clears rises, and which falls?
- *(b)* You are screening a huge library and will test every flagged molecule by hand, which is dear. Do you want the mark cautious or eager? Say why in one line.
- *(c)* You are choosing one of two foods for a child and can afford to drop a safe one by mistake but not to pass a harmful one. Which way now?
:::

::: exercise exr:dlt-zero-of-fifty {level=2 kind=computation}
A screen looks at 50 molecules of one kind and flags none.

- *(a)* Use the rule of three (@rem:dlt-rule-of-three) to cap the share of harm that could still hide.
- *(b)* The exact cap is $1 - 0.05^{1/50}$. Work it out and compare.
- *(c)* How many clean tests would you need for the cap to fall to about one in a hundred?
:::

::: exercise exr:dlt-table-to-dots {level=2 kind=computation views=true}
The four fields of a test read: 80 true alarms, 20 misses, 180 false alarms, 720 right clearances.

- *(a)* How many molecules in all, and how many are truly harmful?
- *(b)* Sketch the wall of @fig:dlt-thousand-dots for these numbers: how many filled dots, how many big rings, and how many big rings sit on a filled dot?
- *(c)* What is a yes worth here, and what is a safe worth?
:::

::: figure fig:dlt-problem-three-tests {fig=t3-09-problem-three-tests width=0.96}
For @exr:dlt-three-tests-one-budget. Three screens, each with its finds, its clears and its price in runs. A budget of six runs. Invented.
:::

::: exercise exr:dlt-family-of-six {level=2 kind=context}
Six molecules of one invented family lie on the curve of @fig:dlt-price-in-function, from left to right. The two dots are the second and the fifth of them. @fig:dlt-check-what-was-lost helps with *(c)*.

- *(a)* Which member buys the most safety for the least lost function?
- *(b)* A member is pushed so far toward safety that it barely works. What has the design forgotten?
- *(c)* For a wood stain that must soak deep into the wood, which end of the family is closed to you, and why?
:::

::: exercise exr:dlt-tests-in-a-year {level=2 kind=estimation}
A laboratory tests substances for harm one at a time.

- *(a)* Estimate how many substances one such laboratory could test in full in a year. State every number you assume.
- *(b)* Suppose that a hundred thousand substances wait for such a test. Roughly how many laboratory-years would it take to test them all once?
- *(c)* In one line, say what this tells you about why design (the three gates) and not only testing has to carry some of the weight.
:::

## An evening

::: exercise exr:dlt-derive-value {level=3 kind=derivation}
Let a test find a share $f$ of the harmful molecules and clear a share $c$ of the harmless ones, and let a share $s$ of all molecules be harmful.

- *(a)* In a library of $N$ molecules, write the count of true alarms and the count of false alarms.
- *(b)* Divide to get the worth of a yes, and show $N$ cancels. You should reach @eq:dlt-value-of-a-yes.
- *(c)* Write the matching worth of a *safe*, the share of cleared molecules that truly are harmless.
:::

::: exercise exr:dlt-worse-than-a-coin {level=3 kind=derivation}
Use @eq:dlt-value-of-a-yes.

- *(a)* Find the share $s$ at which a yes is worth exactly a half, in terms of $f$ and $c$.
- *(b)* For a test that finds 80 in 100 and clears 80 in 100, below which share of harm is a yes worth less than a coin toss?
- *(c)* A maker wants a yes to be worth a half while harm is one in a hundred. How good must $c$ be if $f$ is 0.9? Comment on whether that is easy.
:::

::: exercise exr:dlt-three-tests-one-budget {level=3 kind=data}
Use @fig:dlt-problem-three-tests: three screens A, B and C, each with a finds, a clears and a price in runs, and a budget of six runs. Harm is one molecule in twenty.

- *(a)* For each screen on its own, what is a yes worth at this base rate?
- *(b)* You may spend the budget on one screen, or on several screens in a row, where a molecule counts only when every screen flags it. Which plan gives the surest yes, and which catches the most harm? They need not be the same plan.
- *(c)* State the one assumption about the screens that your "in a row" numbers lean on, and what happens to them if it fails.
:::

::: exercise exr:dlt-read-the-claim {level=3 kind=context}
A label reads: "No harmful effects known."

- *(a)* Give three different true states of the world that could lie behind those four words.
- *(b)* For each, name the one question that would tell it apart from the others.
- *(c)* Rewrite the label in one honest sentence for the case where the substance was never tested at all.
:::

::: exercise exr:dlt-what-was-not-counted {level=3 kind=context}
A report tests one substance on its own and finds nothing. The substance is then used in a product that holds twelve substances at once.

- *(a)* Name two things the one-substance test could not have counted.
- *(b)* A buyer reads the clean report and feels safe about the product. Which step of that reasoning is the weak one?
- *(c)* What one further test, hard as it is, would speak to the real use? Say why it is hard.
:::
