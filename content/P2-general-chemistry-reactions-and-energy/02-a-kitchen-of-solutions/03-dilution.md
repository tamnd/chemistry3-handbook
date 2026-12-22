---
title: Dilution
---

The vitamin C stands in its bottle, one tablet in 100 mL, \qty{0.0568}{mol/L}. The clock of Chapter 6 needs a liquid ten times thinner, and only half a glass of it. Must you start again with a tenth of a tablet?

You need no scale for this. Take a little of what you have and give it more room.

## The count stays {#sec:sol-the-count-stays}

@fig:sol-dilution-boxes shows a box with eight molecules in it. Pour in water, and the walls move apart. Nobody added vitamin C, and nobody took any away.

::: figure fig:sol-dilution-boxes {fig=p2-02-dilution-boxes width=1}
Water makes the box larger. The eight molecules are the same eight, and each has more room. The concentration falls because $V$ grows, and not because $n$ shrinks.
:::

::: derivation der:sol-dilution (The dilution rule) {lean="none: one step, two products that are equal to the same amount"}
Take the volume $V_1$ of a solution with the concentration $c_1$. The amount of solute in it is $n = c_1V_1$, by @eq:sol-concentration. Add water until the volume is $V_2$, and stir. The amount is still $n$, and now $n = c_2V_2$. So
$$ c_1V_1 = c_2V_2. $$ {#eq:sol-dilution}
:::

::: example ex:sol-stock (From the stock to the clock)
You draw up $V_1 = \qty{5.00}{mL}$ of the stock with $c_1 = \qty{0.0568}{mol/L}$, and fill up to $V_2 = \qty{50.0}{mL}$. Then
$$ c_2 = c_1\,\frac{V_1}{V_2} = \qty{0.0568}{mol/L} \times \frac{\qty{5.00}{mL}}{\qty{50.0}{mL}} = \qty{0.00568}{mol/L}. $$
The volumes stand in a fraction, so you can leave them in millilitres.
:::

This is how laboratories work. One concentrated solution is weighed with care and stands on the shelf, the [stock solution]{.idx}. The thin ones are made from it with a pipette when they are needed. It is easier to measure 5 mL well than to weigh 100 mg well.

::: pitfall pit:sol-ten-parts (Ten parts of water are one too many)
"Make it ten times thinner." You take one spoon of juice and ten spoons of water, and it is wrong. That is eleven spoons in the end, so the juice is eleven times thinner. Ten times needs one spoon and nine of water. The rule has the final volume in it, and not the volume of water that went in.
:::

@eq:sol-dilution counts one kind of particle and asks that none is made or lost. Ethanoic acid breaks this in a quiet way. Dilute it, and a larger share of its molecules splits into ions. The rule still holds for whole and split molecules together. For the ion by itself it is wrong, and Chapter 8 says by how much.

## One tenth, again and again {#sec:sol-again-and-again}

Go back to the row of glasses. Each step gives the solution ten times the room, so each step divides the concentration by ten.

::: derivation der:sol-serial (A row of dilutions) {lean="none: a product of n equal factors"}
In each step the volume grows by the same factor $f$. By @eq:sol-dilution the first step gives $c_1 = c_0/f$, the second one gives $c_2 = c_1/f = c_0/f^2$, and after $s$ steps
$$ c_s = \frac{c_0}{f^s}. $$ {#eq:sol-serial}
For tenths, $f = 10$ and $c_s = c_0/10^s$.
:::

Why seven small steps, and not one large one? Seven steps of ten make the dye ten million times thinner. To do this at once with a full glass of 200 mL, you need two million litres of water. That is a swimming pool 50 m long, 25 m wide and 1.6 m deep. The row of glasses does it with less than two litres.

Now we can count. A molecule of the dye is Brilliant Blue FCF, with \qty{792.8}{g/mol} [@pubchem2026]. We do not know how much of it is in one drop of your bottle, because the label does not say. Take 1 mg, a guess that makes a first glass with a strong colour. Then the first glass has
$$ N = \frac{\qty{0.001}{g}}{\qty{792.8}{g/mol}} \times \const{N_A} = \qty{7.6}{} \times 10^{17} $$
molecules. Each step to the right in @fig:sol-serial-dilution divides by ten. The eighth glass is seven steps away, and it holds $7.6 \times 10^{10}$ of them.

::: figure fig:sol-serial-dilution {fig=p2-02-serial-dilution width=1 interactive=serial-dilution}
The molecules of dye in each glass, for one milligram in the first. The last five glasses look the same. On the site you choose the factor and the number of glasses.
:::

That is 76 billion, and the Earth has about 8.2 billion people [@un2024]. So the third answer to the question at the start of the chapter was right, and by a good margin. If you voted for "none", your eyes misled you, and you had good company.

## Two ends {#sec:sol-two-ends}

A colour in the row ends twice. The first end is in your eye. In @fig:sol-dye-limit it comes between glass three and glass four, for an eye that can see when 2 percent of the red light is missing. Glass four still has $7.6 \times 10^{14}$ molecules in it. @sec:sol-half-of-a-half has the rule that gives this line.

::: figure fig:sol-dye-limit {fig=p2-02-dye-limit width=1}
Computed for one milligram of dye and glasses of 200 mL. The upper line is where an eye gives up, if it can see that 2 percent of the red light is missing. The lower line is one molecule.
:::

The second end is in the dye itself. Go on with the row. Glass 18 has 7.6 molecules, and glass 19 has 0.76. What are three quarters of a molecule?

It is a mean. If a thousand people make the row, about half of them have at least one molecule in glass 19, and the others have none. No single glass holds a part of one. Here the smooth formula stops being about your glass. For a paint with no smallest piece, @eq:sol-serial would hold for ever. Molecules put an end to it, and you can say in which glass.

## A drop is not a unit {#sec:sol-a-drop}

"One drop" started this chapter, and it is a poor measure. A drop falls when its weight is more than the surface of the liquid can carry. The surface holds it along a circle, the edge of the tip, and the force is the length of this circle times the surface tension. For water at 25 °C the surface tension is \qty{72.0}{mN/m} and for ethanol \qty{22.0}{mN/m} [@pubchem2026].

So the same pipette gives small drops of alcohol and large drops of water, and a wide tip gives larger drops than a narrow one, as in @fig:sol-drop-sizes. Count drops only when tip and liquid stay the same. Otherwise use a syringe with a scale.

::: figure fig:sol-drop-sizes {fig=p2-02-drop-sizes width=1}
Three drops at the moment when they fall, to scale, computed from weight and surface tension. A part of each drop stays on the tip, so a real one is smaller than this. We have not weighed them.
:::

How do you find the size of your own drop? Let 50 of them fall into a cup on a kitchen scale, and divide by 50. If the scale shows whole grams, take 200.

::: check chk:dilution
1. You have \qty{0.88}{mol/L} hydrogen peroxide and want 50 mL with \qty{0.10}{mol/L}. How much of the first solution do you take?
2. To make a syrup four times thinner, how many cups of water go with one cup of syrup?
3. You pour a tenth of glass 1 into glass 2 and fill up with water to the same level. What is $c_2/c_1$, and what is $n_2/n_1$?
4. In a row with $f = 2$, how many steps make the liquid about a thousand times thinner?
5. A friend forgot to stir the third glass and took the tenth from the top, where the water was clearer. Which glasses now have the wrong count?
:::
