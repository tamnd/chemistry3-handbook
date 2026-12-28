---
title: Three Cells and Their Doubt
---

## Why there is no home lab {#sec:adp-no-home-lab}

This chapter has no lab with things on a table. ATP and its enzymes belong in a laboratory, and nothing in a kitchen shows them. A thing that only looks like ATP would teach you something wrong. So you get real numbers and a question that every number should be asked: *how sure are you?*

## How sure is a price? {#sec:adp-lab}

**Not yet tested by a person.** An AI agent wrote this lab and made the sums with a program. No person has worked through it yet.

::: lab lab:adp-three-cells (Three cells and the doubt of three numbers) {kind=data data=three-cells}

You need paper, a pencil and something that can take a logarithm. No substance is used, so you need no safety glasses. It takes about 40 minutes.

*The question.* The two real cells of @ex:adp-three-cells have −47.9 and −55.0 kJ/mol. Each number stands on three concentrations, and somebody had to measure them. Is the difference between the two cells safe? And which of the three concentrations should be measured better?

*The doubt.* We take it as follows, and it is our assumption for this lab. ATP and phosphate are known to 10 percent. ADP is known only to a factor of 2. There is a reason for the difference. ADP is rare, and many proteins hold on to it. If you open a cell and count all the ADP, you count the held part as well. But only the free part belongs in $Q$.

1. **Guess first.** Which of the three doubts will move $\Delta G$ most? By how many kJ/mol?
2. Compute $\Delta G$ for the first two cells with @eq:adp-cell-gibbs, and compare with the example.
3. **Move one number at a time.** In the red blood cell raise ATP by 10 percent and compute again. Go back. Raise phosphate by 10 percent. Go back. Double ADP. Then halve it. Write down the four changes.
4. Do the same for *E. coli*. What do you notice?
5. **Put them together.** Three doubts that have nothing to do with each other are added as squares: $u = \sqrt{u_1^2 + u_2^2 + u_3^2}$.
6. **Answer the question.** Draw the two cells as points with their doubt on a line of kJ/mol. Do the bars overlap?

:::

## What we found {#sec:adp-lab-found}

| Change | $\Delta G$ changes by |
| --- | -----: |
| ATP 10 percent higher | −0.25 kJ/mol |
| phosphate 10 percent higher | +0.25 kJ/mol |
| ADP twice as high | +1.79 kJ/mol |
| ADP half as high | −1.79 kJ/mol |

The changes are the same in both cells. A factor in $Q$ gives the same step of energy wherever you start, because the logarithm turns factors into steps. So the doubt is the same, too:

$$ u = \sqrt{\qty{0.25}{}^2 + \qty{0.25}{}^2 + \qty{1.79}{}^2} = \qty{1.8}{kJ/mol}. $$

The two small doubts are gone in the sum. Nearly everything comes from ADP (@fig:adp-data-doubts).

::: figure fig:adp-data-doubts {fig=b2-03-data-doubts width=1}
$\Delta G$ of ATP in the three cells with the doubt from the lab. The bars are computed from the assumed doubt of the concentrations and are no measured errors. The third cell is invented.
:::

- **Is the difference safe?** The two real cells are 7.1 kJ/mol apart, and each has a doubt of 1.8. The bars do not overlap. If the doubt of ADP were a factor of 10, they would.
- **What to measure better?** ADP. A chemist who makes the ATP value twice as good has gained nothing.
- **What if most of the ADP is held?** Then the free ADP is lower than the table says, and the true fall is *larger*. In the resting muscle of @sec:adp-ten-seconds the free ADP is about 0.009 mmol/L. This is far below what the first two cells have in the table.

## What this lab cannot tell you {#sec:adp-lab-limits}

The numbers of the bacterium and of the blood cell come from different sources, and those who measured them did it in different ways. For the bacterium the phosphate was not measured in the same work but taken from an older one [@bennett2009].

We also use −30.5 kJ/mol for 25 °C and for one amount of magnesium in all cells (@sec:adp-four-charges). An open collection of numbers takes −37.6 in the place of −30.5, and with nearly the same concentrations it gets −54 for *E. coli* where we get −48 [@bionumbersatp2026]. This error is larger than all the bars! But it moves them together. It does not change which cell stands lower. So compare two cells only with the same standard value, and do not write −54.97.
