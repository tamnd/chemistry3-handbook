---
title: Collect electrons
---

Between 1905 and 1911 Arthur Harden and William Young worked with juice pressed out of yeast. There were no living cells in it, and still it made gas from sugar. The gas came fast, then it came slowly. They added a little phosphate, and the gas came fast again [@wikipediaglycolysis2026]. A plain salt decided how much gas came out of sugar. *Where does the phosphate go?*

They found a sugar with two phosphate groups in the juice. For years it carried their names. It is fructose 1,6-bisphosphate, and you know it from the cut. But the phosphate that keeps the path going comes on in another place. This is step 6.

## A sulfur atom holds the carbon {#sec:gly-sulfur}

An aldehyde comes in. An acid goes out, joined to a phosphate. Two electrons leave with a proton on NAD⁺. No ATP takes part. The enzyme does all this with a sulfur atom, the end of a cysteine in its pocket. Take the four acts of @fig:gly-sulfur one by one [@wikipediagapdh2026].

::: figure fig:gly-sulfur {fig=b2-05-sulfur-holds-it width=1}
Step 6 in four acts. S is the sulfur atom of a cysteine of the enzyme, B a base of the enzyme, and R stands for the other two carbon atoms with their handle. *1:* the sulfur attacks the aldehyde. *2:* a hydride goes to NAD⁺. *3:* a free phosphate attacks. *4:* the sulfur leaves, and the product is ready.
:::

1. *Attack.* The pair of the sulfur goes to the carbon of the C=O. The oxygen takes up the pair of the double bond, and then a proton. The carbon now has four partners: R, H, OH and S.
2. *Hydride.* A base takes the proton of the OH. The oxygen makes its C=O again, and pushes the hydrogen out *with its pair of electrons*. This hydride H⁻ lands on NAD⁺, and a tray is loaded. Carbon and sulfur stay together. This is a *thioester*, a C=O with a sulfur beside it.
3. *Attack again.* The NADH leaves, and a new NAD⁺ takes its place. A free phosphate comes. One of its oxygen atoms attacks the C=O, just as the sulfur did in act 1.
4. *The sulfur leaves.* The O⁻ pushes back, and this time the sulfur goes. The product is *1,3-bisphosphoglycerate*. The enzyme is as before.

So the free phosphate is in, and it came from the water. This is the salt of Harden and Young. The yeast juice stood still when all free phosphate was used up, for step 6 had no partner any more.

## Why without the sulfur nothing is won {#sec:gly-split-the-fall}

An aldehyde could also give its electrons to NAD⁺ and take up water. It would become an ordinary acid. That runs far downhill. To join an acid with a phosphate afterwards goes far uphill. Can we say how far?

::: example ex:gly-split-the-fall (One fall, cut in two)
Step 7 gives off 18.9 kJ/mol, and ATP + water → ADP + $\mathrm{P_i}$ gives off 30.5 (standard values). *How much does it cost to join 3-phosphoglycerate with a free phosphate? And how far downhill is the way from the aldehyde to the plain acid?*

*Solution.* Take step 7 backwards, +18.9, and add ATP + water, −30.5, also backwards, +30.5. The ATP drops out. What is left is
$$ \text{3-phosphoglycerate} + \mathrm{P_i} \to \text{1,3-bisphosphoglycerate} + \ce{H2O}, \qquad \Delta G'^\circ = \qty{18.9}{} + \qty{30.5}{} = \qty{+49.4}{kJ/mol}. $$
Step 6 as a whole has +6.3 kJ/mol. So the other part, the aldehyde with NAD⁺ and water to the plain acid, has
$$ \qty{6.3}{} - \qty{49.4}{} = \qty{-43.1}{kJ/mol}. $$

*Check.* Another page gives −50 and +50 for the two parts [@wikipediagapdh2026]. The sizes agree. The difference of 7 kJ/mol is about as large as the doubts of such tables, and you will meet these doubts again.
:::

If an enzyme let the aldehyde run down to the plain acid first, the 43 kJ/mol would go into the water as heat. No other molecule could get them back. The sulfur stops the fall half way (@fig:gly-split-fall). The thioester lies much higher than the acid. From up there the step to the phosphate is small.

::: figure fig:gly-split-fall {fig=b2-05-split-the-fall width=0.97}
Two ways from the aldehyde to the acid with a phosphate (standard values). *Grey:* down to the plain acid, and then up by 49 kJ/mol. *Green:* over the thioester. We have no measured height for the thioester. The dashed line says only that it lies between.
:::

This is the general trick of the cell, and you will meet it in Chapter 7 twice more. Electrons go down. The carbon that has lost them is not let go but *held by a sulfur atom*. What is held in this way can be handed to a partner.

## The tray decides {#sec:gly-the-tray-decides}

::: example ex:gly-step-six (When does step 6 run?)
In the red cell there are 0.019 mmol/L of the aldehyde, 1.0 of phosphate and 0.001 of the product. The standard value is +6.30 kJ/mol. *What is $\Delta G$ if there is as much NADH as NAD⁺? What is it if there is a thousand times as much NAD⁺?*

*Solution.* In mol/L the first part of the quotient is
$$ \frac{\qty{1.0}{} \times 10^{-6}}{(\qty{1.9}{} \times 10^{-5}) \times (\qty{1.0}{} \times 10^{-3})} = \qty{52.6}{}. $$
With equal amounts of NADH and NAD⁺ this is all, and
$$ \Delta G = \qty{6.30}{} + \qty{2.579}{} \ln \qty{52.6}{} = \qty{6.30}{} + \qty{10.22}{} = \qty{+16.5}{kJ/mol}. $$
The step does not run. With 1000 times as much NAD⁺ we add $2.579 \times \ln(1/1000) = -17.8$, and
$$ \Delta G = \qty{16.5}{} - \qty{17.8}{} = \qty{-1.3}{kJ/mol}. $$

*Check.* A factor of ten is worth 5.94 kJ/mol at 37 °C, so a factor of a thousand is worth 17.8.
:::

So step 6 runs only if nearly all the trays are empty. The page from which our numbers come gives a ratio of about 1000 for the water of the cell [@wikipediaglycolysis2026]. This is a strong demand. Each run of the step fills a tray, and there are few trays. *Somebody has to empty them, or glycolysis stops at step 6.* Oxygen can do it in the end, and so can a cell without oxygen. The next chapter begins with this problem.

::: figure fig:gly-check-six {fig=b2-05-check-step-six width=0.95}
For the check below. Yeast juice with sugar: the gas that has come, against the time. At the arrow something is added. (Invented curves, drawn after the words of the report.)
:::

::: check chk:collect-electrons
1. In @fig:gly-check-six the gas slows down and then comes fast again. What was added at the arrow, and which step takes it up?
2. Which act of step 6 changes the book of electrons, and which one the book of phosphate?
3. Why does the hydrogen of the OH leave as a proton, but the hydrogen of the carbon as a hydride?
4. The ratio of NAD⁺ to NADH falls from 1000 to 100. By how much does $\Delta G$ of step 6 change? Does the step still run?
:::
