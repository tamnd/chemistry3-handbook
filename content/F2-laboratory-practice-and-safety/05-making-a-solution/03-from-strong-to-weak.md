---
title: From strong to weak
---

A bottle of fruit syrup stands in the fridge for weeks and makes thirty glasses. Nobody mixes thirty glasses of juice on Monday and keeps them in a row on the shelf. You keep one strong bottle, and you make each glass when somebody is thirsty.

A laboratory does the same, and it has one more reason than you have. It is a question of small numbers.

## Too small to weigh {#sec:mak-too-small}

You need 100 mL of salt water with 0.0150 mol/L, ten times weaker than the solution that you have made. The salt for it is
$$ m = \qty{0.0150}{mol/L} \times \qty{0.100}{L} \times \qty{58.44}{g/mol} = \qty{0.0877}{g}. $$
Your balance has steps of 0.01 g. It can show 0.08 g or 0.09 g and nothing between them. One step is 11 percent of the portion, and @fig:mak-too-small shows how fast this gets worse.

::: figure fig:mak-too-small {fig=f2-05-too-small-to-weigh width=0.8}
One step of a balance, 0.01 g, as a share of the portion on the pan. The first portion is the salt of the last two sections. Each of the others is ten times less.
:::

But you have a flask with 0.150 mol/L, and its salt was weighed with a step of 0.5 percent. The small portion is in there already. You only have to take it out, not as a solid but as a volume.

::: definition def:mak-stock (Stock solution) {lean="none: a definition, with nothing to prove"}
A **stock solution** is a strong solution of known concentration that is kept and from which weaker solutions are made. To make one, you take a measured volume of the stock and bring it with solvent up to a larger volume. This is called **dilution**.
:::

How much do you take? P2 has the rule for it, @eq:sol-dilution, and there is only one thought in it: the salt that you take out is the salt that is in the new flask.

::: example ex:mak-stock (How much of the stock?)
You want 100 mL with 0.0150 mol/L from a stock with 0.150 mol/L. The volume of the stock is
$$ V_1 = \frac{c_2 V_2}{c_1} = \frac{\qty{0.0150}{mol/L} \times \qty{100}{mL}}{\qty{0.150}{mol/L}} = \qty{10.0}{mL}. $$
And for 250 mL with 0.0120 mol/L from the same stock:
$$ V_1 = \frac{\qty{0.0120}{mol/L} \times \qty{250}{mL}}{\qty{0.150}{mol/L}} = \qty{20.0}{mL}. $$
Now look at the volumes once more. There are pipettes for 10 mL and for 20 mL. If the sum had given 8.7 mL, you would have changed the plan, and not the pipette: another volume of the new solution, or another stock.
:::

## Pipette and flask {#sec:mak-pipette-and-flask}

The two tools fit together. The pipette is made to deliver, and the flask is made to contain. So the pipette lets out 10.00 mL, the flask holds 100.0 mL, and the film that stays in the pipette has been counted. @fig:mak-pipette-to-flask shows the four steps.

::: figure fig:mak-pipette-to-flask {fig=f2-05-pipette-to-flask width=1}
From strong to weak in four steps. The flask is empty, but it does not have to be dry.
:::

Does the flask have to be dry? No, and this saves time. A few drops of water from the washing do no harm, because water comes in anyway. For the pipette it is the other way round. Water in it takes the place of stock and makes the stock weaker, so a wet pipette is rinsed first with a little of the stock. Before you dry a piece of glass, ask what the water in it would do.

And there is no beaker to rinse this time. The salt went from one tool to the other in one move. So a dilution has fewer places where something can go wrong than a solution from a solid.

## Not into the bottle {#sec:mak-not-into-the-bottle}

The stock bottle is open, and the pipette is in your hand. It would be quick to put the one into the other. Why is this forbidden in every laboratory that takes care of its bottles?

One flask that goes wrong is one flask. A stock that goes wrong spoils all the flasks that will ever be made from it, and nobody can see it. Say that a wet pipette leaves 1 mL of water in a bottle that has 20 mL left. The number on the label does not change, and the solution is 5 percent too weak from now on.

So a little more than you need goes from the bottle into a small beaker, and the bottle is closed again. The pipette drinks from the beaker, as in @fig:mak-never-into-the-bottle. The beaker is dry, or it was rinsed with a little of the stock.

::: figure fig:mak-never-into-the-bottle {fig=f2-05-never-into-the-bottle width=1}
(a) A pipette in the bottle brings in whatever was on it. (b) A portion goes into a small beaker, and the bottle is closed. What is left in the beaker goes to the waste.
:::

What about the rest in the beaker, 3 mL of a good solution? Back into the bottle? You know that it was clean. But the next person cannot know it, and the bottle is worth more than 3 mL. Take little, so that there is little to throw away.

## Three in a row {#sec:mak-three-in-a-row}

Now go further down. You want 0.000150 mol/L, a thousand times weaker than the stock. In one step you would have to put 0.1 mL into the flask of 100 mL. That is two drops, and no pipette that you have met does it well.

So take three steps, with 10.00 mL into 100.0 mL each time. The new flask becomes the stock of the next one, as in @fig:mak-three-in-a-row. The concentrations are 0.150, 0.0150, 0.00150 and 0.000150 mol/L. P2 has the general rule, @eq:sol-serial.

::: figure fig:mak-three-in-a-row {fig=f2-05-three-in-a-row width=1}
A stock and three flasks. Each flask is the stock for the next. The boxes have the same size, and the dots stand for the salt in them. Of the last solution you need ten boxes to find one dot.
:::

What does a row cost? Each step has its own small error, and the next flask inherits it. There are two kinds of error, and they walk along the row in different ways. Chapter 4 has them both at the balance, as drift and spread.

The first kind always leans to the same side. Suppose that your pipette lets out 1 percent too little, each time, because its ring sits a little too low. The first flask is too weak by 1 percent, the second one by 2 percent, the third one by 3 percent, because $0.99^3 = 0.970$. It adds up, step after step.

The second kind goes up one time and down another time. The list of 1959 allows a pipette of 10 mL to be wrong by 0.02 mL, and a flask of 100 mL by 0.08 mL [@hughes1959]. These are 0.2 percent and 0.08 percent. Nobody knows to which side, so you cannot add them up. A part of them cancels. F3, Chapter 5, has the rule: you add the squares and take the root. One step then has 0.22 percent, and three steps have 0.37 percent and not 0.65, as you see in @fig:mak-error-walks.

::: figure fig:mak-error-walks {fig=f2-05-error-walks-along width=0.8}
The error of the concentration after each step of a row. For the upper line the pipette lets out 1 percent too little each time. The lower line has the limits of 1959 for good glass, put together with the rule of F3 [@hughes1959].
:::

There is a lesson in this for the bench. Three careful steps are still much better than one step with two drops. And if your row gives a strange result, do not look for bad luck. Look for the thing that you did in the same way each time.

## The acid and the water {#sec:mak-acid-and-water}

Until now the order of pipette and water did not matter much. With salt water you can put the water into the flask first and the stock second. There is one case where the order decides whether somebody gets hurt.

Sulfuric acid comes to a laboratory as a heavy, oily liquid that is nearly pure acid. A trained chemist who has to dilute it stands at a hood, with goggles, gloves and a coat. Its label says "Danger: Causes severe skin burns and eye damage". And there is one rule that every trained person knows: the acid goes into the water, slowly and with stirring, and never the water into the acid.

Why? Because the two give out heat when they meet. It is not a little warmth. The record of the acid says that the heat can make the liquid boil at one spot and spatter [@pubchem2026]. So the question is where this heat goes, and @fig:mak-acid-into-water has the two cases.

::: figure fig:mak-acid-into-water {fig=f2-05-acid-into-water width=1}
A drawing of the reason and not of a method. This is work for a trained person at a hood. (a) A drop of acid in much water. (b) A drop of water on much acid.
:::

Look at (a) first. A drop of acid falls into much water. The acid is almost twice as dense as water, so it sinks, and it is mixed in while it sinks. All of the water around it takes up the heat. In (b) a drop of water falls on much acid. The water is lighter, so it stays on the top. Now one drop has to take the heat of all the acid that it touches.

A small sum shows what this means. To bring 1 g of water from 20 °C to its boiling point you need about 330 J. Give the same 330 J to 100 g of water, and it gets warmer by less than one degree. The heat is the same, and only the amount of water that shares it is different. In (b) the drop can turn to steam at once, and the steam throws the acid around it into the air.

What is it that gives out the heat? @fig:mak-heat-at-the-drop goes down to the molecules. A molecule of the acid gives a hydrogen ion to a molecule of water. What is left are ions, and water molecules turn round and gather at each ion. The new places are much better than the old ones, and that is where the energy comes from. Every molecule of acid does this, one after the other, for as long as it finds fresh water.

::: figure fig:mak-heat-at-the-drop {fig=f2-05-heat-at-the-drop width=1}
(a) A molecule of sulfuric acid and molecules of water. (b) A hydrogen ion has gone over, and the water molecules point to the ions with the side that is pulled. The energy that comes free is heat.
:::

So the rule is not a custom. If you forget the words, ask who has to take the heat, and let it be the large one. There is no version of this for a kitchen, and you do not need one: every solution that you make at home begins with something harmless.

::: check chk:mak-strong-to-weak
1. You need 50.0 mL of salt water with 0.0300 mol/L. The stock has 0.150 mol/L. How much of the stock do you take?
2. Somebody pours 10 mL of water by mistake into a stock bottle that has 200 mL of 0.150 mol/L in it. What is the concentration now? Which of the flasks that were made from this bottle are wrong?
3. A row starts with 0.200 mol/L, and each step takes 20.0 mL up to 100.0 mL. What are the first three concentrations? The pipette lets out 2 percent too much each time. By how much is the third flask wrong, and to which side?
4. A friend says: "Water or acid first, in the end the same things are in the glass." What does he leave out?
:::

You can make a solution now, and you can make a weaker one from it. Next week you find the flask again, or somebody else finds it. What does this person have to know?
