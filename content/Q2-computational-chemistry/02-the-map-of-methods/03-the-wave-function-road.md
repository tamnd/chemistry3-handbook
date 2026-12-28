---
title: The wave function road
---

One road upwards keeps the determinant and adds others to it. Q1 did this for two electrons and two functions: one more determinant brought half an electronvolt (@ex:mis-h2-with-two). Real molecules have millions of further determinants. Which of them do you take?

## Lift a pair {#sec:lev-lift}

The determinant of HF has the lowest levels full and all the others empty. You get a new determinant when you lift electrons from full levels into empty ones (@fig:lev-lifted).

::: figure fig:lev-lifted {fig=q2-02-pairs-lifted-into-empty-levels width=1}
The determinant of HF, and four others made from it: one electron lifted, a pair, two pairs, three electrons. Three electrons lifted at once are the hard part of the most expensive method of this chapter.
:::

What does such a lift mean for an electron? The empty levels have more nodes, so they let two electrons sit on different sides of a node. A mixture with a little of a lifted pair is a cloud in which the two avoid each other. No single lift does much. Water in the set 6-31G has 1 656 369 determinants, and one of them, that of HF, has most of the weight.

If you take all of them, you have the best answer that the set can give. For 13 functions and ten electrons this is possible (@sec:mis-all-of-them). For anything larger you have to choose.

## A small correction for each pair {#sec:lev-mp2}

The first way asks: how much would each lifted pair bring if there was no other? Q1 has the answer for one lift (@prop:mis-two-by-two). With $K_{12}$ for the tie and $E_2 - E_1$ for the gap it is

$$ E = \frac{E_1 + E_2}{2} - \sqrt{\Bigl(\frac{E_2 - E_1}{2}\Bigr)^2 + K_{12}^2} . $$

::: derivation der:lev-small-tie (A weak tie over a wide gap) {lean="none: the first two terms of a square root, whose home is F1"}
*What does one lifted pair bring if its tie is weak?*

*Step 1.* Write $a = (E_2 - E_1)/2$ for half the gap. The square root is $a\sqrt{1 + K_{12}^2/a^2}$.

*Step 2.* For a small $x$ the root $\sqrt{1 + x}$ is close to $1 + x/2$. So the square root is close to $a + K_{12}^2/(2a)$.

*Step 3.* The mean of $E_1$ and $E_2$ minus $a$ is $E_1$. What is left is
$$ E \approx E_1 - \frac{K_{12}^2}{E_2 - E_1} . $$ {#eq:lev-small-tie}

*Read it.* The energy goes down by the square of the tie, divided by the gap.

*Limits.* The tie must be small against the gap. When the gap goes to zero, the formula gives minus infinity, and the exact square root does not.
:::

::: example ex:lev-small-tie (Hydrogen with the short formula)
*How good is @eq:lev-small-tie for $\ce{H2}$ at 1.4 bohr?*

*The numbers.* Q1 found $E_1 = -1.1167$, $E_2 = 0.4606$ and $K_{12} = 0.1813$ $E_\mathrm{h}$ (@ex:mis-h2-with-two).

*The calculation.* $0.1813^2 / (0.4606 + 1.1167) = 0.03287/1.5773 = 0.0208$ $E_\mathrm{h}$.

*Compare.* The exact square root gave 0.0206 $E_\mathrm{h}$. The short formula is wrong by one part in a hundred.

*What was left out.* Only one lift exists here, because there is only one empty level. A real set has hundreds of them.
:::

Now do this for every pair and every pair of empty levels, and add it all up. This is the method of Møller and Plesset in the second order, *MP2* for short.

::: figure fig:lev-mp2 {fig=q2-02-mp2-in-one-picture width=1}
MP2 in one picture. Each lift has a tie and a gap, and brings the square of the tie over the gap. MP2 adds all of them as if each was the only one. The numbers are an example, in hartree for the ties and the gaps.
:::

One thing is different from the example. The gap in MP2 comes from the levels of HF, those of the two empty places minus those of the two full ones. This is what makes it cheap: one HF run, and then one long sum with no further rounds. Q3 shows where the formula comes from.

## Let the lifts know of each other {#sec:lev-coupled}

In MP2 each lift acts as if it was the only one. But a pair that is lifted already cannot be lifted again, and a lift of one pair changes the gap for the next. *CCSD* takes this into account. It looks for the sizes of all single and double lifts together, round by round, until they fit each other. From the double lifts it also makes the products: two pairs lifted at the same time, each with its own size. The name means coupled cluster with singles and doubles.

What is still missing are lifts of three electrons that are not a product of smaller ones. One can put them into the rounds too, but this costs far too much for most molecules. So one computes them once at the end, with a formula like that of MP2. The round brackets in *CCSD(T)* say this: what stands in brackets comes from such a formula and not from the rounds [@wikipediacoupledcluster2026].

::: figure fig:lev-towards-all {fig=q2-02-towards-all-configurations width=1}
How much of the missing energy of water each method finds, in the set STO-3G with 7 functions. The exact answer for this set is known, because here all 441 determinants can be mixed. Computed here, one shape of the molecule, all electrons.
:::

@fig:lev-towards-all is a test with a known answer. HF misses 186.1 kJ/mol of the best energy in this set. MP2 finds 129.0 of them, about two thirds, and leaves 57.1. CCSD leaves 0.58 kJ/mol and CCSD(T) only 0.32. For MP2, CCSD and the triples our numbers agree with the printed output of the Crawford Programming Projects in all digits [@crawfordh2o2026].

But look at what "all" means here. It means the exact answer *for 7 functions*. Five of them are full, so there are only two empty levels to lift into. With the 13 functions of 6-31G HF misses 359.4 kJ/mol, about twice as much, and a larger set lets the electrons avoid each other still better. The energy that a small set cannot see is no part of this test.

## When the gap closes {#sec:lev-gap-closes}

@eq:lev-small-tie divides by a gap. What happens to a molecule whose gap goes to zero? Pull the two atoms of $\ce{H2}$ apart.

::: figure fig:lev-gap {fig=q2-02-when-the-gap-closes width=1}
The energy of $\ce{H2}$ against the distance of the nuclei, by HF, by MP2 and with all determinants, in the set STO-3G. This set has two functions here, so "all" means two determinants. The zero is two hydrogen atoms far apart. Computed here.
:::

Near the valley, at 74 pm, the three curves run side by side. HF lies 54 kJ/mol above the lowest curve, and MP2 lies 19 above it. Then they part. HF climbs on, and at 529 pm it is 885 kJ/mol too high. MP2 climbs with it at first, turns round between 212 and 318 pm and falls. At 529 pm it lies 607 kJ/mol *below* two free atoms. On the way from 74 to 529 pm the gap in the sum of MP2 has shrunk from 2.5 to 0.2 $E_\mathrm{h}$, and MP2 divides by it. The curve with both determinants does what the molecule does. It becomes flat, and it ends at zero.

This is not a fault of a program. It is the wrong start, the case of @law:lev-one-determinant. Two determinants are equally good for the stretched bond, and MP2 treats one of them as the truth and the other one as a small correction.

## Gold, with a label {#sec:lev-gold}

People call CCSD(T) the *gold standard*. The words promise more than the authors of careful papers do. Bursch and others write that it is better than 1 kcal/mol, which is 4.2 kJ/mol, and add for what: for well-behaved molecules with one leading determinant [@bursch2022]. And a small error of the method does not help when the set is small.

::: figure fig:lev-gold {fig=q2-02-gold-with-a-label width=0.95}
What should stand on the label. CCSD(T) is good for one leading determinant, with a large set, for a molecule that is small enough to pay for.
:::

So the word "gold" is no property of the number. It is a property of the method *and* the molecule *and* the set.

::: check chk:lev-safe
1. Look at @fig:lev-safe. For which of the four may you start from one determinant?
2. A lift has a tie of 0.05 $E_\mathrm{h}$ and a gap of 1.0 $E_\mathrm{h}$. What does it bring by the short formula, in kJ/mol?
3. Why does MP2 need no rounds after HF, but CCSD does?
:::

::: figure fig:lev-safe {fig=q2-02-check-which-is-safe width=0.95}
For question 1 of @chk:lev-safe. Four molecules, each in one shape.
:::
