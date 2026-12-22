---
title: Titration
---

The label on a bottle of vinegar says that it has 5 g of acid in 100 mL. Is that true? The acid has no colour. It does not fall out, and a scale cannot tell it from the water around it. A spoon of this liquid has more than $10^{21}$ molecules of ethanoic acid in it, and you are asked to count them.

Think of a dark cinema. You cannot count the people, but you can hand out tickets, one to each, and count the tickets that are gone. You need two things for this: a ticket that everybody takes once, and a sign that the last person has one.

## One partner for each {#sec:sol-one-partner}

For an acid the ticket is the hydroxide ion. It takes a hydrogen ion from an acid molecule, and the two make water.

::: reaction rxn:sol-neutralize (Hydroxide counts the acid)
$$
\ce{CH3COOH(aq) + OH-(aq) -> CH3COO-(aq) + H2O(l)}
$$
:::

The hydroxide comes from a solution of sodium hydroxide, $\ce{NaOH}$, whose concentration is known. The sodium ions are spectators. But in water most of the acid molecules are whole, as @sec:sol-ask-a-lamp showed. How can this count all of them? The hydroxide takes the hydrogen from whole molecules too. "Weak" says how the acid sits in water by itself, and here it is not by itself.

To count an unknown solution with a known one that reacts with it is a [[titration>|titration]]. @fig:sol-titration-setup shows the tools. The [burette]{.idx} is a long glass tube with a scale and a tap. You read the volume that has left it, and this volume is the [titre]{.idx}. All of this needs a school laboratory, because sodium hydroxide destroys skin and eyes. For the kitchen, the next section has a way to count with light.

::: figure fig:sol-titration-setup {fig=p2-02-titration-setup width=1}
The known solution is in the burette, and the unknown one is in the flask. Read the lowest point of the curved surface, with your eye at the same height. From above or from below you read a wrong number.
:::

## The sign {#sec:sol-the-sign}

@fig:sol-titration-particles shows a small part of the flask. While acid is left, each hydroxide ion that falls in finds a partner and is gone. When the numbers are equal, all the acid molecules have become ethanoate ions. This is the [equivalence point]{.idx}. The next hydroxide ion finds nobody.

::: figure fig:sol-titration-particles {fig=p2-02-titration-particles width=1 interactive=titration-particles}
Eight acid molecules, and hydroxide ions that come one by one. Water is not drawn. On the site you add the ions yourself and choose how many molecules there are.
:::

So free hydroxide is the sign, and an [[indicator>|indicator]] makes it visible. Phenolphthalein, a few drops of it, has no colour while free hydroxide is rare. It turns pink when there is about $5 \times 10^{-6}$ mol/L of it [@pubchem2026].

Would you not see the pink come slowly, over many millilitres? @fig:sol-titration-drops has the answer for our vinegar. The burette gives drops of 0.05 mL. Each drop has $3 \times 10^{18}$ hydroxide ions, and as long as acid is left they vanish. One drop before the end the free hydroxide is still ten times too low for the indicator. One drop after the end it is ten times higher than needed. Two drops, a factor of more than a hundred.

::: figure fig:sol-titration-drops {fig=p2-02-titration-drops width=1}
The last drops, computed for 5.00 mL of vinegar in 50 mL of water, with the acid constant of ethanoic acid from PubChem [@pubchem2026]. In the pink band the indicator turns from clear to pink. The colours are drawn, not measured. Chapter 8 has the equation.
:::

The point where the colour stays is the [end point]{.idx}. It is where you stop, and the equivalence point is where you should stop. With this indicator the two are less than a drop apart. An indicator that changes at a much lower concentration of hydroxide would stop you too early.

## From the titre to the vinegar {#sec:sol-titre-to-vinegar}

::: derivation der:sol-titration (What a titre says) {lean="none: two amounts that are equal, and one division"}
Let $V_1$ be the volume of the acid solution and $c_1$ its concentration, which we want. Let $V_2$ be the titre and $c_2$ the known concentration of the hydroxide. The flask had the amount $c_1V_1$ of acid, and the burette gave the amount $c_2V_2$ of hydroxide. At the equivalence point each acid molecule has had one hydroxide ion, so the two amounts are equal:
$$ c_1V_1 = c_2V_2, \qquad c_1 = \frac{c_2V_2}{V_1}. $$ {#eq:sol-titration}
:::

It has the same letters as the dilution rule, @eq:sol-dilution, and it says something else. There one solution had two volumes and the same molecules. Here two solutions with different molecules meet, and the amounts are equal because the reaction goes one to one. For citric acid, which gives up three hydrogen ions, a third of the hydroxide is the amount of acid.

::: example ex:sol-vinegar (Is the label right?)
$V_1 = \qty{5.00}{mL}$ of vinegar takes $V_2 = \qty{41.6}{mL}$ of sodium hydroxide with $c_2 = \qty{0.100}{mol/L}$. Ethanoic acid has $M = \qty{60.05}{g/mol}$. Then
$$ c_1 = \qty{0.100}{mol/L} \times \frac{\qty{41.6}{mL}}{\qty{5.00}{mL}} = \qty{0.832}{mol/L}. $$
In $V = \qty{0.100}{L}$ of vinegar the mass of the acid is
$$ m = c_1VM = \qty{5.00}{g}. $$
The label is right for this bottle. The numbers are those of a model bottle, and yours will differ.
:::

@fig:sol-titre-chain shows the way in one line. The step in the middle is the only one with chemistry in it. The others are the definition of concentration, used three times, and a molar mass.

::: figure fig:sol-titre-chain {fig=p2-02-titre-chain width=1}
From a reading of the burette to the label of the bottle. In violet, what the hydroxide does. In brown, what this says about the acid.
:::

And the 50 mL of water that went into the flask with the vinegar? It is not in the calculation, and that looks like a mistake. It is none. The water makes the acid thinner, but it brings no acid molecule and takes none away. The burette counts molecules, not concentrations. You may rinse the flask in the middle of the work with as much pure water as you like.

::: pitfall pit:sol-rinse-the-burette (Which glass may be wet?)
The flask may be wet with water. The burette may not. Water in the burette makes the known solution thinner, you need more of it, and the vinegar seems to have more acid than it has. Rinse the burette with the sodium hydroxide itself.
:::

## Do it five times {#sec:sol-five-times}

One titre is one number, and you do not know how good it is. @fig:sol-titration-error has five, made by a computer. We chose a spread of 0.07 mL, a little more than one drop, and the five that came out have 0.057 mL. Their mean is 41.62 mL. The mean of five is better than one of them by a factor of $\sqrt{5}$, so its standard error is $0.057/\sqrt{5} = 0.025$ mL.

::: figure fig:sol-titration-error {fig=p2-02-titration-error width=1}
(a) Five simulated titres, their mean, and one standard error on each side. (b) The same error of 0.05 mL, as a part of each of the two volumes.
:::

That is 0.06 percent, and it is too good to be true. Repeating makes the error smaller only when it changes from one time to the next. A pipette that always gives 0.05 mL too much makes all five results wrong in the same way, and the mean hides it. Look at panel (b): the small volume is the weak point. An error of 0.05 mL is a tenth of a percent of the titre and a full percent of the vinegar. This is why a laboratory first dilutes the vinegar ten times in a volumetric flask, and then takes 25 mL.

Two more things can go wrong, and the colour does not warn you. The hydroxide counts every acid in the flask. If somebody added a little citric acid to the vinegar, the titre has it too, and you report it as ethanoic acid. And the known solution does not stay known. Sodium hydroxide takes up carbon dioxide from the air, so an old bottle has less hydroxide than its label says. Before serious work one titrates it against a weighed solid acid. Volume A1 starts there.

::: check chk:titration
1. You use 10.00 mL of vinegar in the place of 5.00 mL. What happens to the titre, and what to the result?
2. You overshoot, and the flask is strongly pink. Is the result too high or too low?
3. Halfway to the end, which particles are in the flask? Name four, and leave out the indicator.
4. 20.0 mL of sulfuric acid, $\ce{H2SO4}$, takes 30.0 mL of \qty{0.100}{mol/L} sodium hydroxide, and each molecule gives up two hydrogen ions. What is the concentration of the acid?
5. A friend waits after the end point, and after some minutes the pink is gone. What came into the flask?
:::
