---
title: The same two ends
---

A teaspoon has no job in the chemistry of tea. It goes in, the sugar dissolves faster, and the spoon comes out as it was. Is there a molecule that behaves like this?

## The one that comes back {#sec:enz-comes-back}

You met one in Volume P2. *Invertase*, a protein from yeast, splits cane sugar in water, and afterwards it is there as before and takes the next molecule (@sec:cat-pocket). Such a protein is so useful that a cell of a bacterium has hundreds of kinds of it. Now we give the word its exact meaning.

::: definition def:enz-enzyme (Enzyme) {lean="none: a definition"}
An **enzyme** is a protein that is a catalyst: it makes a reaction faster, and after each round it is again what it was at the beginning. The molecule that it changes is its *substrate*. A few catalysts in cells are made of RNA and do the same job.
:::

Four letters save us many words from here on. E is the enzyme, S is its substrate, ES is the two of them together with S in the pocket, and P is the product. So one round is
$$ \ce{E + S <=> ES -> E + P} . $$
The letter E stands on both sides. That is the whole definition in one line.

*How often does one enzyme go round?* People have collected such numbers for about two thousand enzymes. The one in the middle of the list does about ten rounds in a second [@milo2015e]. The fastest do more than a million, and the slowest need more than ten seconds for one. Keep "ten in a second" in mind as a common enzyme. The records are what books like to print, and they are rare.

## A lower top {#sec:enz-lower-top}

Why does a link of a protein last so long in water? Opening it goes *downhill*. The pieces are more stable in water than the chain is. So nothing holds the link except the hill in front of it.

You know how to draw this from Volume O1 (@def:hil-energy-profile). The valley on the left is S, the valley on the right is P, and the top between them is the *transition state*. The enzyme opens another path from the same valley to the same valley, and its top is lower (@fig:enz-same-ends).

::: figure fig:enz-same-ends {fig=b1-07-same-ends-lower-hill width=1}
One reaction with and without its enzyme. The two ends are the same, and only the way between them differs. With the enzyme there is a small valley, the substrate in the pocket, and behind it a lower top. Drawn, not measured.
:::

How much lower must the top be for the 400 years to become a second? You need only the half-life, and the rule that each piece of the hill counts in the exponent (@sec:hil-height-to-time).

::: example ex:enz-four-hundred-years (From 400 years to one second)
In water at 25 °C half of the links are open after 400 years. The enzyme opens one in a second. How many times faster is this, and how much lower is the hill?

*Solution.* A half-life $t_{1/2}$ belongs to the rate constant $k = \ln 2/t_{1/2}$ (@eq:fas-half-life). One year has \qty{3.16e7}{s}, so
$$ k_\mathrm{un} = \frac{\qty{0.693}{}}{400 \times \qty{3.16e7}{s}} = \qty{5.5e-11}{1/s} . $$
The index "un" is short for *uncatalysed*, without the enzyme. One act in a second is $k_\mathrm{cat} = \qty{1}{1/s}$. The factor is
$$ \frac{k_\mathrm{cat}}{k_\mathrm{un}} = \frac{1}{\qty{5.5e-11}{}} = \qty{1.8e10}{} . $$
A hill that is lower by $\Delta$ makes a step $e^{\Delta/RT}$ times faster. So
$$ \Delta = RT \ln (\qty{1.8e10}{}) = \qty{2.479}{kJ/mol} \times \qty{23.6}{} = \qty{58.6}{kJ/mol} . $$

*Check.* The other way: a factor of ten costs \qty{5.7}{kJ/mol} at this temperature. The factor $1.8 \times 10^{10}$ has a bit more than ten factors of ten, so the energy must be a bit more than \qty{57}{kJ/mol}. It is.
:::

The whole hill in water is about \qty{132}{kJ/mol} high. The enzyme takes off less than half of it, and this is enough for twenty billion.

## Faster in both directions {#sec:enz-both-ways}

Now to your prediction. The reaction goes both ways. If the enzyme makes S into P faster, what about P into S?

Look at @fig:enz-same-ends once more, and this time walk from the right to the left. It is the same top. If it is lower for one who comes from S, it is lower *by the same amount* for one who comes from P.

::: theorem thm:enz-same-equilibrium (One factor for both directions) {lean="none: two lines of algebra, given here"}
Let S and P turn into each other over one top, with the rate constants $k_\mathrm{f}$ and $k_\mathrm{r}$. An enzyme makes this top lower by $\Delta$ and leaves S and P as they are. Then both rate constants grow by the same factor $e^{\Delta/RT}$, and the equilibrium constant $K = k_\mathrm{f}/k_\mathrm{r}$ does not change.

::: proof
The height of the hill is $G_\mathrm{top} - G_\mathrm{S}$ for the way there and $G_\mathrm{top} - G_\mathrm{P}$ for the way back. A lower top makes both differences smaller by $\Delta$. By the equation of Eyring (@eq:hil-from-height-to-k) both constants grow by $e^{\Delta/RT}$. In the ratio this factor cancels:
$$ \frac{k_\mathrm{f}\, e^{\Delta/RT}}{k_\mathrm{r}\, e^{\Delta/RT}} = \frac{k_\mathrm{f}}{k_\mathrm{r}} = K . $$
:::
:::

Volume P2 has a proof that needs no picture of a hill at all. If a catalyst helped one direction only, one could build a machine that runs for ever (@der:cat-same-k, @sec:cat-one-side). That proof is stronger. It also holds when the pockets are full, and when the way has many tops. Our proof is for a few substrate molecules and many free pockets, where the hill begins at the free S.

::: example ex:enz-both-ways (Two days and a blink)
S turns into P with $k_\mathrm{f} = \qty{4e-6}{1/s}$ and back with $k_\mathrm{r} = \qty{1e-6}{1/s}$. An enzyme makes this a million times faster. Where does it end, and when? (Invented for this page.)

*Solution.* Without the enzyme $K = 4/1 = 4$, so in the end there are four P for each S, 80 percent P. With the enzyme the constants are \qty{4}{1/s} and \qty{1}{1/s}. The ratio is 4 again, and the end is 80 percent P *again*. What changes is the time. The distance from the end is halved in $\ln 2/(k_\mathrm{f} + k_\mathrm{r})$. That is \qty{1.4e5}{s} or 39 hours without the enzyme, and \qty{0.14}{s} with it.

*Check.* Begin with pure P. The enzyme now makes S from it, until the mixture has 80 percent P. So the same enzyme that "makes P" also takes P apart. It is not on anybody's side.
:::

::: figure fig:enz-field {fig=b1-07-field-both-ways width=1}
The example, in four runs. Two start with pure S and two with pure P. All four end at 80 percent P. The enzyme moves them along the time axis and not along the other one. Computed.
:::

::: figure fig:enz-slide {fig=b1-07-same-ends-lower-hill width=1 interactive=slide-the-hill}
Lower the top yourself. The reader has a slider for the height of the top, and it shows both rate constants and their ratio. In print, compare the two tops of the drawing. The arrows from the left and from the right are shorter by the same length.
:::

Why then do so many reactions in a cell go in one direction? Not because of their enzymes. The product is taken away by the next enzyme before it can go back, or the reaction is tied to another one that goes steeply downhill. Chapter 14 of this volume counts the cost. The enzyme opens the door, and the free energy says in which direction the crowd walks.

::: check chk:the-same-two-ends
1. @fig:enz-check-changed has four profiles. The grey one is a reaction in water. Which of the other three can be the same reaction with an enzyme, and what is wrong with the other two?
2. An enzyme lowers a hill by \qty{11.4}{kJ/mol} at 25 °C. By what factor does the reaction get faster?
3. Pure S gives 30 percent P in the end, after a year. You add an enzyme. How much P do you get in the end?
4. One molecule of a common enzyme works for an hour. How many molecules of substrate has it changed, if there was always enough of it?
:::

::: figure fig:enz-check-changed {fig=b1-07-check-what-changed width=1}
For check question 1. The grey curve is the reaction in water. The curves *a*, *b* and *c* are three claims about an enzyme.
:::
