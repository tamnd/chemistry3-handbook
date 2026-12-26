---
title: What the rate law rules out
---

The cheapest witness is the clock. You mix, you measure how fast the ester goes, and you do it again with twice as much of one partner. What does such a witness know?

## A list of atoms {#sec:evi-list-of-atoms}

Double the ester, and the rate doubles. Double the hydroxide, and the rate doubles too. So
$$ r = k\,[\text{ester}]\,[\ce{OH-}] . $$ {#eq:evi-ester-law}

Think of the slow pass, the one that nearly all the time is spent on. Whatever stands on it has been put together from what is in the flask. If the rate grows with the ester and with the hydroxide, once each, then the atoms of one ester and of one hydroxide have come together up there, and nothing else that you varied.

::: figure fig:evi-rate-law-as-a-list-of-atoms {fig=o3-01-rate-law-as-a-list-of-atoms width=1}
From a law to a crowd on the pass. The law names the members, one A and one B. It does not say how they stand.
:::

::: law law:evi-composition (The rate law gives the atoms on the pass) {evidence=lab:ste-counters lean="none: a statement about nature, for a reaction with one slow pass and with steps before it that are fast"}
When one pass is slow and every step before it is fast in both directions, the rate law tells which atoms are together on this pass, as long as nearly all of each partner is still free. A species with the order 1 brings its atoms once, with the order 2 twice. A species with the order −1 has *left* before the pass, and its atoms are missing there. The solvent does not appear in the law.
:::

The order −1 surprises many readers. Suppose that A gives off a particle X in a fast step and that the rest goes over the pass. If you add X, less of the rest is there, and the rate falls. The law is $r = k[\mathrm{A}]/[\mathrm{X}]$. Take the atoms of A, take away those of X, and you have the crowd on the pass. You will use this in Chapter 5.

Why must the partners be free? The law counts from the form in which most of a substance is. Suppose that nearly all of A already sits in a species together with B. More B can then do nothing, and the rate stops following it. The atoms of B are on the pass all the same, because they came along with A.

So the law kills every mechanism with another crowd on its slow pass. That can be a large catch.

::: example ex:evi-ten-times (Ten times as much hydroxide)
*The question.* A compound RCl loses its chloride in water that has a little hydroxide in it. Model 1 says that RCl opens by itself in the slow step. Model 2 says that hydroxide pushes the chloride out in one step. What do you do, and what kills which?

*First what each one foretells.* Make the hydroxide ten times as strong and leave everything else. Model 1 has the law $r = k[\text{RCl}]$ and foretells the factor 1. Model 2 has $r = k[\text{RCl}][\ce{OH-}]$ and foretells the factor 10.

*Then the look.* Say that the measurement gives $1.0 \pm 0.1$. (This is a model number. You have met compounds of both kinds in Volume O1.) Model 2 is $(10 - 1.0)/0.1 = 90$ errors away and is ruled out.

*What is left?* Model 1, and every other mechanism without hydroxide on its slow pass. One of them could have a water molecule there.
:::

## The solvent is silent {#sec:evi-silent}

A water molecule? Would the law not show it? Do the sum. A litre of water has 55.3 mol. If a reaction uses 0.01 mol of it, 55.29 mol are left. The concentration of the water has not moved, so no rate can follow it.

::: figure fig:evi-solvent-is-silent {fig=o3-01-solvent-is-silent width=1}
The rate against the concentration of a substance A in water, computed for two models. In one of them two water molecules stand on the pass, in the other none. The two lines lie on each other.
:::

The law for a step with water would be $r = k_2[\mathrm{A}][\ce{H2O}]$. With a concentration that does not change, you only ever see the product $k_2[\ce{H2O}]$, and you call it $k$. You cannot tell it from the $k$ of a step without water. Even two molecules of water, or ten, would not show.

Now go back to the four sentences of the prediction. "C has nothing to do with the reaction" is not safe, because C may come in after the slow pass. "C is not a part of the product" fails for the same reason. "C is not needed" fails, too: without C the last step may have no partner, and the reaction stops with something else. The third sentence is the safe one, and it leans on something that stood in front of it: nearly all of A and B is free. If most of A already sat in a species with C, more C would change nothing either, and C would be on the pass. Even then it needs an addition: *in the range that you tried*. A witness speaks about what he has seen.

## Three ways to one law {#sec:evi-three-ways}

Here is the heart of the chapter. For the law $k[\mathrm{A}][\mathrm{B}]$ you can write at least three mechanisms, and you can do it on one line each.

::: figure fig:evi-three-mechanisms-one-law {fig=o3-01-three-mechanisms-one-law width=1}
Three profiles for one rate law. One step. A fast balance with a hidden species I and a slow step after it. One step with a dead end D beside it, which leads nowhere.
:::

::: derivation der:evi-three-into-one (Three mechanisms give k[A][B]) {lean="none: three short sums with the law of a step and one balance"}
*One step.* $\ce{A + B -> P}$ with the constant $k_1$. By @law:ste-rate-of-a-step the rate is
$$ r = k_1[\mathrm{A}][\mathrm{B}] . $$

<!-- chb:allow Q002 A, B, C, I and P are letters for substances here and not chemical elements -->
*A balance, then a slow step.* $\ce{A + B <=> I}$ is fast in both directions, with the constant $K$, and only a little I is ever there. Then $\ce{I -> P}$ is slow, with $k_2$. The balance says $[\mathrm{I}] = K[\mathrm{A}][\mathrm{B}]$, so
$$ r = k_2[\mathrm{I}] = k_2K\,[\mathrm{A}][\mathrm{B}] . $$

*A dead end beside the way.* $\ce{A + B -> P}$ with $k_1$, and in addition the fast balance $\ce{A + B <=> D}$ with a little D. Nothing comes of D. It only goes back. The product is made by the first step only, so
$$ r = k_1[\mathrm{A}][\mathrm{B}] . $$

In each case a constant stands before $[\mathrm{A}][\mathrm{B}]$, and the clock measures this one number. It does not say whether the number is a $k_1$ or a $k_2K$.
:::

The third case deserves a second look, because it is a trap for clever people. Suppose that you have a sharp instrument and *see* a new species in the flask. You are happy: "I have found the intermediate!" Perhaps you have found D. A species that is there need not be on the way. It can sit in a side street and wait.

::: figure fig:evi-three-mechanisms-by-steps {fig=o3-01-three-mechanisms-by-steps width=1 interactive=three-mechanisms-by-steps}
What each species does with time, for the same three mechanisms with invented constants. The hidden species is drawn ten times too high, because there is so little of it. The three curves for the product lie nearly on each other.
:::

And our three books? B is the first case: one step. C is the second one, with the ion that has lost its proton as I. A has an intermediate too, the one with four single bonds of @def:acy-tetrahedral-intermediate, which does not live long. And in the flask of book A the ion of book C may well be there, as D. A chemist who sees it has not decided anything.

So the clock says: one ester, one hydroxide. All three books nod.

## Which test splits them? {#sec:evi-which-test}

A law that three models share cannot choose between them. You need a place where they *differ*.

::: figure fig:evi-which-test-splits-them {fig=o3-01-which-test-splits-them width=1}
Three models, and on each line between two of them the experiment that parts them. If you do not know such an experiment, you have one model with two names.
:::

- *One step or a balance?* If I is there, enough B will push a large part of A into it. Then the rate stops growing with B. The line of the rate against $[\mathrm{B}]$ bends. With only one step it never does.
- *One step or a dead end?* The same bend comes, because D also takes A away.
- *A balance or a dead end?* Now the bend does not help. Both models give it, with the same formula. You must look at the first moments. If the product comes *from* I, it has to wait until I is there. If the species is only a dead end, the product starts at once, at its full speed.

You see how the question decides what you do on Monday morning. "Let us measure the rate once more, with a better clock" would not split any of these pairs.

::: figure fig:evi-check-atoms-at-the-pass {fig=o3-01-check-atoms-at-the-pass width=1}
For the questions. Three rate laws, and a frame for the crowd on each pass.
:::

::: check chk:evi-crowd
1. Fill the three frames of @fig:evi-check-atoms-at-the-pass.
2. A reaction in ethanol has the law $k[\mathrm{A}]$. May a molecule of ethanol stand on the slow pass?
3. You see a new species in the flask, and it goes away before the end. Give two roles that it can have.
4. Which of the three mechanisms of @der:evi-three-into-one gives the product a late start?
:::
