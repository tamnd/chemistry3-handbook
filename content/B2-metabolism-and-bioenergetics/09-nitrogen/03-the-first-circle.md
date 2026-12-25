---
title: "The First Circle"
---

## A molecule that helps and is not used up {#sec:ure-catalyst}

In 1932 Hans Krebs and Kurt Henseleit worked in Freiburg with thin slices of liver, which still make urea from ammonia and CO₂. An old fact was on the table. Since 1904 people knew an enzyme that cuts arginine into urea and ornithine. So the last step was known. But where does the arginine come from, day after day?

They gave two relatives of arginine to the slices: ornithine, which is arginine without the part that becomes urea, and citrulline, which lies between the two. The slices made more urea. And here is the strange part: citrulline worked like a catalyst [@wikipediahanskrebs2026]. It helped, and it was *not used up*.

::: figure fig:ure-history-1932 {fig=b2-09-history-1932 width=1}
Three facts and one drawing. What does a molecule do that helps and is still there at the end?
:::

What would you conclude? A substance that makes a reaction faster and comes out unchanged is a catalyst. But citrulline is no enzyme. It is a small molecule that takes part, and so something must make it again. The path has to come back to where it began.

Put the facts together and you have a circle: ornithine, citrulline, arginine, and ornithine again. Urea falls off at the last step. This was the first metabolic cycle that anybody found. The citric acid cycle came five years later, from the same Krebs [@wikipediaureacycle2026]. A man who has seen one circle looks for the next.

::: definition def:ure-urea-cycle (Urea cycle) {lean="none: the name of a path"}
The **urea cycle** is the path in the liver that makes urea from ammonium, hydrogencarbonate and the amino group of aspartate. Ornithine is taken at its start and set free at its end.
:::

## Five steps {#sec:ure-five-steps}

@fig:ure-the-first-circle shows all of it. Follow only one end of the molecule. The rest, marked R, is the same from the first step to the last.

::: figure fig:ure-the-first-circle {fig=b2-09-the-first-circle width=1 interactive=where-each-n-comes-from}
The urea cycle. R is the part of ornithine that never changes. The end grows by one C and two N, and then the C with both N is cut off. On the web page you follow the two N step by step.
:::

1. *A parcel of one C and one N.* Ammonium and hydrogencarbonate become carbamoyl phosphate, $\ce{H2N-CO-OPO3^2-}$. This costs two ATP. One gives the phosphate that you see, and the other one makes the acid ready.
2. *The parcel is handed over.* Carbamoyl phosphate gives its C and N to the end of ornithine, and phosphate leaves. The product is citrulline. The end is now $\ce{-NH-CO-NH2}$.
3. *The second N comes.* It does not come as ammonia. Citrulline and aspartate are tied together by the N of aspartate. A third ATP is used, and this time it is cut to AMP.
4. *The helper goes.* The long molecule, argininosuccinate, breaks. The carbon part of aspartate leaves as fumarate. Its N stays. What is left is arginine, with one C between three N.
5. *Water cuts.* Arginine takes up water, and the C with two N comes off. This is urea. Ornithine is back.

Look at step 3 and 4 together. Aspartate comes with an N and leaves without it. This is a new way to give an amino group: not a swap with =O, but tie and tear.

Where does all this happen? The first two steps are inside the mitochondrion and the other three outside (@fig:ure-two-places). Free ammonia is set free inside by @eq:ure-set-free, and it is caught inside. It never has to cross the cell. Ornithine goes in and citrulline comes out, through a gate in the inner membrane.

::: figure fig:ure-two-places {fig=b2-09-two-places width=1}
Two steps inside the mitochondrion, three outside. The step that takes up free ammonia sits beside the step that sets it free.
:::

## Two nitrogen atoms, two ways {#sec:ure-two-nitrogens}

Urea has two N, and they look alike. Are they alike in their history?

No. One came as free ammonium in step 1. The other one came on aspartate in step 3. And how does aspartate get its group? From glutamate, by a swap with oxaloacetate. So both come from the same collector, on two roads:

- glutamate $\to$ free ammonium $\to$ carbamoyl phosphate $\to$ urea;
- glutamate $\to$ aspartate $\to$ argininosuccinate $\to$ arginine $\to$ urea.

::: figure fig:ure-where-each-n {fig=b2-09-where-each-n-comes-from width=1}
One collector, two roads, one urea. The upper road goes through free ammonium. The lower one does not.
:::

The second road never has a free ammonia on it. Half of the nitrogen of urea was at no time dangerous.

And the fumarate that is left over in step 4? It is a molecule of the citric acid cycle. It takes up water and becomes malate, gives two electrons to NAD⁺ and becomes oxaloacetate, takes a group from glutamate and is aspartate again. A second small circle hangs on the first one, like two gears.

::: figure fig:ure-check-urea-atoms {fig=b2-09-check-urea-atoms width=1}
For the question below. The end of arginine, and four atoms with letters.
:::

::: check chk:ure-atoms
In @fig:ure-check-urea-atoms the end of arginine has three N and one C, with letters. W, Y and Z are N, and X is C.

1. Which letter stands at the atom that never leaves the circle?
2. Which one came as free ammonium, and which one from aspartate? Can you tell the two apart in this drawing?
3. Where did the C come from?
4. Water comes in step 5. Which atom of urea is from water?
:::

## The sum {#sec:ure-sum}

Add all five steps, and add the small circle that makes aspartate again. All molecules that are made and used cancel. What is left is

$$ \ce{2 NH3} + \ce{CO2} + \text{3 ATP} + \ce{3 H2O} \to \ce{CO(NH2)2} + \text{2 ADP} + \text{AMP} + 4\,\mathrm{P_i} $$ {#eq:ure-urea}

This is no law of its own. It is the sum of the steps, as the bill at the end of a meal is the sum of the plates. It does not tell you the order, and it does not show that one N came on aspartate.

> **The same with charges.** The molecules are ions at pH 7.4. Then the sum is $\ce{2 NH4+} + \ce{HCO3-} + \ce{3 ATP^4-} + \ce{2 H2O} \to \ce{CO(NH2)2} + \ce{2 ADP^3-} + \ce{AMP^2-} + \ce{4 HPO4^2-} + \ce{5 H+}$. Count the charge: $2 - 1 - 12 = -11$ on the left and $-6 - 2 - 8 + 5 = -11$ on the right. We have left out Mg²⁺, which sits on most of the ATP, and we have written only one form of the phosphate.

::: example ex:ure-seventy-grams (Seventy grams of protein)
A person eats 70 g of protein in a day and keeps none of it. How much urea is made?

*Nitrogen.* Protein has about 16 percent N by mass [@wikipediaurea2026]. So there are $70 \times 0.16 = 11.2$ g of N, and this is $11.2/14.007 = 0.80$ mol.

*Urea.* Each urea takes two N: 0.40 mol. The molar mass is 60.06 g/mol, and so the mass is 24 g.

This is the middle one of the three guesses, about two tablespoons of white grains. It dissolves easily in the water that a person gives off in a day.

*What we left out.* Not all nitrogen leaves as urea. Some leaves as ammonium, as creatinine and in other forms. So the true number is a little below 24 g.
:::

A short form of this sum is worth keeping. Divide the mass of protein by 6.25, and you have the mass of N. Multiply it by 2.14, and you have the mass of urea. In one step: the urea is about a third of the protein.
