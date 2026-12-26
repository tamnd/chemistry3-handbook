---
title: How to Split a Number
---

Put the two answers side by side, and give both the same molecule, the same orbitals and the same colours.

::: figure fig:eth-both-answers {fig=o3-03-two-explanations-one-frame width=1}
Two questions to the same model orbitals. Above, how much full clouds overlap with full clouds, below, how much full clouds overlap with empty places. The bars are the squares of the overlaps, added up over all nine pairs of bonds, with the gap form as 100.
:::

The answer of @fig:eth-both-answers is annoying. On top the full clouds overlap more: 109 instead of 100. So they push more. And on top the full clouds overlap less with the empty places: 85 instead of 100. So they lend less. *Both* effects exist in the same orbitals, and both speak for the gap.

Nobody has to be wrong, then. But one question stays open, and it sounds so harmless: *how much* of the 12.5 kJ/mol is push, and how much is loan?

## Who pays for the pizza? {#sec:eth-pizza}

Ada and Bo share a large pizza. The receipt says 24 euros. What is Ada's part?

A small pizza costs 14. Suppose that Ada had come without Bo. She would have paid 14. Then Bo joins, and they take the large one for 10 more. So Ada pays 14 and Bo pays 10.

But suppose that Bo had come first. Then Bo pays 14 and Ada pays 10.

::: figure fig:eth-pizza {fig=o3-03-like-the-price-of-a-meal width=1}
One receipt, two rules. The sum is 24 both times. In each row the evening in the middle, with one small pizza, never took place.
:::

Now they quarrel. Each of them has computed without a fault. Each of them has the receipt on their side, for the sum is right both times. Can they send somebody to the kitchen to find out who is right? What should this person measure? The evening with the small pizza never took place.

Look at what is strange here. "24 euros" is a fact about the world. "Ada's part" is not, *before* the two have agreed on a rule. After that it is a number like any other, and you can get it wrong.

## The ethane that nobody can make {#sec:eth-middle}

It is the same with the hill. To say how much of it is lost loan, you need an ethane that does not lend. You need it twice, once in the gap form and once on top. No such molecule exists. You cannot buy it or cool it down and weigh it. It exists only in a program, and somebody has to tell the program what "does not lend" means. Which electrons may go where? May the clouds change their form when they are not allowed to lend?

People of good will answer this in different ways.

::: law law:eth-total-only (Only the total is measured) {lean="none: a statement about what can be measured"}
The energy between two states of a molecule can be measured if both states exist. A *part* of this energy, a push or a loan, gets its value only from a middle step that somebody has chosen. If the middle step cannot exist, no measurement can test the value.
:::

You need not believe this law. You can compute how it works.

::: derivation der:eth-parts-depend (The parts change, the sum stays)
**What we show.** With another rule for the ethane without loans both parts change by the same amount in opposite directions.

**Assumptions.** $E_0$ is the energy of the gap form and $E_1$ the energy on top. Both are real. By rule A the ethane without loans has the energy $S_0$ in the gap form and $S_1$ on top.

**Steps.** Call what is left without loans the *push*, and the change from there to the real molecule the *loan*. The push grows on the way up by
$$ p = S_1 - S_0. $$
The loan is worth $S_0 - E_0$ in the gap form and $S_1 - E_1$ on top. On the way up the molecule loses
$$ l = (S_0 - E_0) - (S_1 - E_1). $$
Add both. $S_0$ and $S_1$ drop out:
$$ p + l = E_1 - E_0. $$
Now somebody takes rule B. It moves the two ethanes that do not exist by $d_0$ and $d_1$. Then
$$ p' = p + (d_1 - d_0), \qquad l' = l - (d_1 - d_0). $$

**Result.** The sum is the hill, for every rule. The parts can have any values at all, as long as their sum is right.

**Check.** If the rule moves both forms by the same amount, $d_1 = d_0$, the parts do not change. So the choice of a rule matters only as far as it treats the two forms *differently*.
:::

::: example ex:eth-two-splits (Two rules, with invented numbers)
*This is a model, and its four energies are invented. The gap form has 0 and the top 12.5 kJ/mol. By rule A the ethane without loans has 64 in the gap form and 56 on top. By rule B it has 30 and 39. How much of the hill is push, and how much is lost loan?*

*Solution.* Rule A: the push is $56 - 64 = -8$. The loan is worth 64 in the gap form and $56 - 12.5 = 43.5$ on top, so 20.5 get lost. Rule B: the push is $39 - 30 = +9$. The loan is worth 30 and 26.5, so 3.5 get lost.

*Check.* $-8 + 20.5 = 12.5$ and $9 + 3.5 = 12.5$. A friend of rule A will write: "The hill is a lost loan. The push even speaks for the top." A friend of rule B will write: "Nearly three quarters of the hill are push." Both have computed correctly, and both have the measured hill on their side.
:::

::: figure fig:eth-chooser {fig=o3-03-middle-step-chooser width=1 interactive=middle-step-chooser}
The model of @ex:eth-two-splits. The two thick levels are real. The dashed ones are the ethane that does not lend, by two rules. In the moving figure you push the dashed levels and see the two parts change, while their sum stays.
:::

You can now see why the papers can be careful and still disagree. It would even be strange if they did agree.

## The same thing with real numbers {#sec:eth-real-split}

The numbers of the model were invented, and you may think that we have made it too easy for ourselves. So we asked ethane. A computed energy of a molecule has four parts that every program can print. The electrons move. The nuclei pull at the electrons. The electrons push each other, and so do the nuclei.

The two ends are the same for everyone, the gap form and the top, each with its best shape. On top the C−C bond is a little longer, by 1.4 pm, about one percent. Such a change is nothing, or so you might think.

::: figure fig:eth-real-splits {fig=o3-03-one-total-two-splits width=1}
The four parts of the hill of ethane, computed by a program of this book. Left, one end is turned and nothing else changes. Right, the molecule may also find its best shape on top. The scales are different. The small bar at the end of each row is the sum.
:::

Look at the second row of @fig:eth-real-splits. Whoever only turns the molecule reports: "On top the nuclei hold the electrons *better*, by 96. So this is not the reason." Whoever lets it find its shape reports: "On top the nuclei hold the electrons *worse*, by 871. This is the reason!" Between the two reports lies a change of one percent in one bond, and it moves the height of the hill by half a unit.

| Part, in kJ/mol | Only turned | Turned, with a new shape |
| --- | --- | --- |
| motion of the electrons | +38.9 | −12.3 |
| pull of the nuclei on the electrons | −95.8 | +870.9 |
| push between the electrons | +53.5 | −401.9 |
| push between the nuclei | +16.6 | −444.0 |
| *sum* | +13.3 | +12.7 |

Our program used one simple method, and a small one. So we asked it to use a second method too. The hill is then 11.2 instead of 12.7, and the pull changes by −83 when the molecule only turns and by +842 when it finds its new shape. The same surprise, twice.

A paper of 2025 has collected about a dozen computations with better methods, and its parts are −69 and +864 for the pull [@schwarz2025]. The largest part, its authors say, need not be the *cause*. And they call three such claims errors, one after the other: the longer bond, the pull of the nuclei, and the loan. They still speak of a push, and they explain it by the motion of the electrons.

## Papers in a row {#sec:eth-papers}

::: figure fig:eth-papers {fig=o3-03-papers-in-a-row width=1}
Six papers about one number. For the papers of 2003 we have only the titles, for those of 2001 and 2007 the abstracts. The two free ones of 2023 and 2025 we opened.
:::

Read @fig:eth-papers from the left to the right, and do not look for the winner. Look at the verbs. In 2001 the loan "leads to" the gap form [@pophristic2001]. In 2003 the push is "causing" it [@bickelhaupt2003]. In 2007 the push "dominates" the hill [@mo2007]. Each paper takes the hill, makes a middle step, and reports two parts. None of them reports that another one got the height of the hill wrong.

And now sort the quarrel in two heaps.

*About nature.* Is the hill 12.5 high? Is the C−C bond longer on top? Has the hill of methylamine two thirds of the height of ethane's? A measurement or a good computation decides this, and all sides accept it.

*About the books.* Is the push 9 or −8? No measurement decides it, not today and not in a hundred years, before the rule is named. With the rule each of the numbers can be checked by anyone.

Is the second heap worthless? By no means. A receipt that is split by a rule is useful if you keep *the same* rule for a year. It tells you who eats more and more pizza. A rule for the hill is useful in the same way. Apply it to twenty molecules, and it may show an order that nobody had seen, or foretell the hill of number twenty-one. *That* one can test. So do not ask of a rule whether it is true. Ask what it foretells.

::: remark rem:eth-what-to-write (What you can write)
"A program that forbids the loans finds almost no hill in ethane" is a clean sentence. "The hill of ethane is caused by loans" is not, for it hides the rule. The first one names what was done.
:::

## Before you go on {#sec:eth-check-four}

::: figure fig:eth-check-nature {fig=o3-03-check-nature-or-books width=1}
Six sentences about ethane, to be sorted into two boxes.
:::

::: check chk:eth-nature
1. Put each sentence of @fig:eth-check-nature into one of the two boxes: "a measurement can decide it" or "first name the rule".
2. In the model of @ex:eth-two-splits somebody takes rule C with 45 in the gap form and 48 on top. What are the push and the lost loan?
3. Ada and Bo agree to pay 12 each. Is this rule the right one?
4. Two programs with the *same* rule give 9 and 14 for the push. What does this mean?
:::
