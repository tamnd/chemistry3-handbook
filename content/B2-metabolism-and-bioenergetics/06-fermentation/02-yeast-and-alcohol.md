---
title: Yeast and Alcohol
---

Yeast has pyruvate and full trays, two of each. It could put the electrons onto the pyruvate at once. It does something else first: it lets a carbon atom go.

## First the gas leaves {#sec:fer-gas-leaves}

An enzyme, *pyruvate decarboxylase*, takes CO₂ off the pyruvate [@wikipediapyruvatedecarboxylase2026]. The rest is ethanal, with the old name acetaldehyde:

$$ \ce{CH3COCOO- + H+ -> CH3CHO + CO2} $$ {#eq:fer-ethanal}

It looks like an easy cut, but the electrons make it hard. When CO₂ leaves, it leaves *without* the pair of the bond. The pair must go somewhere. In Chapter 5 a cut had a place for the pair (@sec:gly-place-to-go). The carbon atom that kept the pair had a C=O as its *neighbour*, and the neighbour shared it. In pyruvate the carbon atom that keeps the pair is the C=O carbon itself. No neighbour can share. You get a carbon atom with a pair and a minus sign, and that lies high up.

So the enzyme brings a helper, *thiamine diphosphate*, which your body makes from vitamin B₁ (@fig:fer-gas-leaves). The helper binds to the C=O carbon. Now there is a C=N⁺ at the right distance, and it can take the pair for a moment. CO₂ leaves. Then the pair comes back, picks up an H⁺, and the ethanal lets the helper go. The helper comes out as it went in.

::: figure fig:fer-gas-leaves {fig=b2-06-carbon-dioxide-leaves width=1}
CO₂ leaves pyruvate. *Above:* without a helper the pair of the bond has no place. *Below:* the helper, drawn as a box with its C=N⁺, takes the pair for a moment. Then ethanal is free.
:::

You will meet the same helper in the next chapter. There it cuts CO₂ off the same pyruvate, but the piece that stays has another fate.

The gas goes through the wall of the cell and makes a bubble. This is what lifts a dough. And with the CO₂ gone, the step cannot run back.

## Then the tray is emptied {#sec:fer-tray-emptied}

Ethanal has a C=O at its end, and nothing negative stands beside it. A second enzyme, *alcohol dehydrogenase*, puts the hydride of NADH on the carbon (@fig:fer-hydride):

$$ \ce{CH3CHO + NADH + H+ -> CH3CH2OH + NAD+} $$ {#eq:fer-ethanol}

::: figure fig:fer-hydride {fig=b2-06-hydride-to-aldehyde width=1}
The hydride goes from NADH to the carbon of ethanal, with its pair of electrons. The pair of the double bond takes an H⁺. The tray is empty again.
:::

You know this move from the last chapters. It is step 6 of glycolysis, read from right to left. There an aldehyde *lost* its hydride and the tray was loaded. Here an aldehyde *gets* one. The two trays that step 6 has loaded are empty now. And this is all that the last step is for. *It makes no ATP.*

Which carbon atoms of the sugar are in the gas? You can follow them (@fig:fer-which-carbon). In glycolysis the chain of six is cut in the middle, between C3 and C4. The two atoms at the cut become the ends with the charge, $\ce{COO-}$, of the two pyruvate ions. And this end is the one that leaves.

::: figure fig:fer-which-carbon {fig=b2-06-which-carbon-is-gas width=1}
C3 and C4 of glucose go into the bubbles. The other four carbon atoms stay in the two ethanol molecules. The numbers are those of glucose.
:::

## Close the books of alcohol {#sec:fer-alcohol-books}

Add glycolysis and two times both steps. The trays cancel, and so does the pyruvate:

$$ \ce{C6H12O6} + 2\,\text{ADP}^{3-} + \ce{2HPO4^2-} + \ce{2H+} \to \ce{2C2H5OH} + \ce{2CO2} + 2\,\text{ATP}^{4-} + \ce{2H2O} $$ {#eq:fer-alcohol}

- *Carbon:* 6 in, and $2 \times 2 + 2 \times 1 = 6$ out.
- *Electrons:* 24 in, and $2 \times 12 + 0 = 24$ out. *All* of them are in the ethanol. The gas has none.
- *Charge:* $2(-3) + 2(-2) + 2 = -8$ on the left, and $2(-4) = -8$ on the right.
- *ATP:* 2.

Now you can answer the question of the opening page. The ethanol is good fuel, because it holds every electron of the sugar. But a fuel gives its energy only if somebody takes the electrons. That is oxygen, and there is none in the dough. For the cell the ethanol is a parcel with 12 electrons that nobody accepts. The cell needs its tray back, and it pays with the parcel.

::: example ex:fer-gas-of-ten-grams (The most that ten grams can give)
*How much CO₂ and how much ethanol can come from 10 g of glucose at most?*

*Solution.* The molar mass of glucose is 180.16 g/mol, so 10 g are 0.0555 mol. By @eq:fer-alcohol they give 0.111 mol of each product:
$$ \qty{0.111}{} \times \qty{44.01}{} = \qty{4.9}{g}\ \text{of CO}_2, \qquad \qty{0.111}{} \times \qty{46.07}{} = \qty{5.1}{g}\ \text{of ethanol}. $$
A mole of gas fills 24.79 L at 25 °C and 1 bar. So the CO₂ fills $0.111 \times 24.79 = \qty{2.8}{L}$.

*Check.* 4.9 g and 5.1 g are 10.0 g. No atom is missing. The water in @eq:fer-alcohol belongs to the phosphate that goes onto ADP, and not to the sugar.
:::

This is a limit and no forecast. Living yeast builds a part of the sugar into new cells, and it makes a little of other things, such as glycerol. So the gas stays under the limit. @lab:fer-four-cups uses this number as a ceiling, and it is why the cups have no lid.

::: check chk:fer-alcohol-books
A fermentation makes glycerol, $\ce{C3H8O3}$, beside the ethanol. @fig:fer-check-books has the books of one such glucose, with three empty fields.

1. Fill in the fields.
2. Half a glucose becomes glycerol. Does this load a tray or empty one?
3. The yeast has one ethanal for each glycerol, and no loaded tray is left for it. Why not?
4. Why does yeast make some glycerol when it builds new cells, which load trays?
:::

::: figure fig:fer-check-books {fig=b2-06-check-alcohol-books width=1}
For @chk:fer-alcohol-books. One glucose becomes one glycerol and other products. Three fields are empty.
:::
