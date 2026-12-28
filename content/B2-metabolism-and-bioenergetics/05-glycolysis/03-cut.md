---
title: Cut
---

A chain of carbon atoms is strong. A C−C bond costs some 350 kJ/mol if you pull the two atoms apart, and no enzyme pulls like that. But a bond does not have to be torn. It can open if its pair of electrons has a good place to go. Step 4 is about this place.

## Two electrons with a place to go {#sec:gly-place-to-go}

Take fructose 1,6-bisphosphate in its open form. The C=O sits on carbon 2. Carbon 4, two places further, has an OH. Now follow the pairs in @fig:gly-arrows-cut.

::: figure fig:gly-arrows-cut {fig=b2-05-arrows-of-the-cut width=1}
The cut. *Left:* a base takes the proton of the OH on carbon 4. The oxygen makes a double bond to its carbon, the pair between carbon 3 and carbon 4 goes over, and the C=O at the other end takes it up. *Right:* two pieces of three. The lower one is an aldehyde. The upper one is an enolate, and it takes a proton and becomes a ketone.
:::

1. The base takes the proton of the OH on carbon 4. Its pair stays on the oxygen.
2. This pair moves in and makes a C=O on carbon 4. Carbon has room for four bonds only, so another one has to open. It is the one to carbon 3.
3. The pair of the opened bond goes to carbon 3 and on into a new double bond. The pair of the old C=O goes to its oxygen.

At no moment was an electron without a place. That is why the bond may open here and nowhere else in the chain. Between carbon 5 and carbon 6 there is no C=O near enough to take the pair.

If you have read O2, you know this reaction in the other direction. Two C=O molecules join, and the product has an OH two places from its C=O. It is the *aldol reaction*, and step 4 is the aldol reaction run backwards (@sec:ald-cut).

*What remains?* The upper piece has carbon 1, 2 and 3 of glucose. It is *dihydroxyacetone phosphate*, a ketone. The lower piece has carbon 4, 5 and 6. It is *glyceraldehyde 3-phosphate*, an aldehyde. Each has one handle.

## A better place, made by a lysine {#sec:gly-lysine}

A C=O takes the pair, but it does not take it gladly: a minus charge on this oxygen is far from comfortable in water of pH 7. The enzyme of our cells, *aldolase*, helps in a neat way. A lysine of the pocket has an $\ce{NH2}$ group at its end. It makes a bond with carbon 2, and water leaves. Now there is a C=N⁺ where the C=O was [@wikipediaaldolase2026].

::: figure fig:gly-lysine {fig=b2-05-aldolase-lysine width=0.95}
The place for the pair, twice. *Left:* the C=O takes it and gets a minus charge. *Right:* the lysine of the enzyme has made a C=N⁺. It takes the pair, and its plus charge is gone. No new charge has to be made.
:::

A nitrogen with a plus charge pulls the pair much harder than an oxygen without one. When the pair has arrived, the charge is gone. At the end water comes back, sets the lysine free, and the ketone leaves. The enzyme is as it was before. That is what a catalyst has to do.

## A reaction that hates crowds {#sec:gly-dilution}

The standard value of the cut is +23.9 kJ/mol. This is the worst number of the whole path. A student who meets it for the first time may think that glycolysis must stop here. In a red cell the step runs all day.

::: example ex:gly-the-cut (Plus 23.9, and it runs)
The red cell has 0.031 mmol/L of fructose 1,6-bisphosphate, 0.14 of the ketone and 0.019 of the aldehyde. *What is the constant $K'$ of the cut at 37 °C? Does the reaction run in the cell?*

*Solution.* With $\Delta G'^\circ = -RT \ln K'$ we get
<!-- chb:allow N007 the energy is given in the example, from the table that it cites; the volume names no table of its own -->
$$ K' = \mathrm{e}^{-\qty{23.9}{}/\qty{2.579}{}} = \qty{9.4}{} \times 10^{-5}. $$
Two molecules come from one, so the constant has a unit behind it: $\qty{9.4e-5}{mol/L}$. In the cell the quotient is
$$ Q = \frac{(\qty{1.4}{} \times 10^{-4}) \times (\qty{1.9}{} \times 10^{-5})}{\qty{3.1}{} \times 10^{-5}} = \qty{8.6e-5}{mol/L}. $$
This is a little less than $K'$. So $\Delta G = 2.579 \times \ln(8.58/9.45)$, which is about $-0.25$ kJ/mol. (Two numbers so near to each other need one more digit.) The reaction runs forward, but only barely.

*Check.* The concentrations must be put in as mol/L, because the standard state is 1 mol/L. If you put in mmol/L, you find $Q = 0.086$ and a value of $+17.6$ kJ/mol. Then the cell would build sugar and not cut it.
:::

What is the trick? A standard value belongs to 1 mol/L of *each* substance. That is a syrup. In the cell all three are many thousand times thinner. And thin is good for a reaction that makes two from one (@fig:gly-dilution). The two halves have to *meet* to join again. In a thin solution they seldom meet. Falling apart needs no meeting.

::: figure fig:gly-dilution {fig=b2-05-dilution-helps-the-cut width=0.97 interactive=dilution-helps-the-cut}
The share of fructose 1,6-bisphosphate that is cut at equilibrium, against the amount that was there at the start (computed from $K'$ at 37 °C, nothing else in the water). At 1 mol/L it is one in a hundred. At 1 µmol/L it is 99 in a hundred. On the screen you change the amount.
:::

You will derive the curve in @exr:gly-two-from-one. Remember the sentence behind it: *dilution helps the side with more particles*. The rule holds for a weak acid in water in the same way, and for a gas under low pressure.

## Two halves, one door {#sec:gly-one-door}

The next enzyme takes the aldehyde only. What happens to the ketone? Step 5 turns it into the aldehyde (@fig:gly-one-door). Look at the arrows. You know them: a proton beside a C=O leaves, there is an enediol for a moment, and a proton comes back one place further. This is step 2 once more, on a shorter molecule.

::: figure fig:gly-one-door {fig=b2-05-two-trioses-one-door width=1}
Step 5. The ketone from the upper half becomes the same aldehyde as the lower half. The numbers are those of glucose. In the product carbon 3 and carbon 4 have the same place, at the top.
:::

The enzyme is *triosephosphate isomerase*, and it is among the fastest that are known. It works nearly as fast as the substrate can swim to it [@wikipediatim2026].

At equilibrium there is much more ketone than aldehyde. With +7.56 kJ/mol the constant is 0.053, so there are 19 ketones for one aldehyde. How can the path then live on the aldehyde? It does not wait for the equilibrium. Step 6 takes the aldehyde away, and step 5 makes new. In the red cell there are only 7 ketones for one aldehyde, and $\Delta G$ is $7.56 + 2.579 \ln(0.019/0.14) = +2.4$ kJ/mol.

Stop here. A plus sign? Then the step would run backwards! Keep this in mind. It is not the only one, and in @sec:the-stairs we ask what is wrong.

::: figure fig:gly-check-the-cut {fig=b2-05-check-the-cut width=0.95}
For the check below. An invented sugar with seven carbon atoms and a C=O on carbon 2.
:::

::: check chk:cut
1. Where does the sugar of @fig:gly-check-the-cut open? How long are the pieces? Which one is the aldehyde?
2. Why can the bond between carbon 4 and carbon 5 of fructose 1,6-bisphosphate not open in the same way?
3. Somebody makes a solution of the cut mixture ten times thinner. In which direction does it change?
4. A label sits on carbon 1 of glucose. On which carbon atom of glyceraldehyde 3-phosphate do you find it after step 5?
:::
