---
title: A Solid That Holds Still
---

What do you want from a substance on which a whole laboratory leans? Imagine that you are looking for a person who holds the other end of a rope.

## Six wishes {#sec:std-wishes}

::: definition def:std-primary-standard (Primary standard) {lean="none: a definition of a word, with nothing to prove"}
A **primary standard** is a substance from whose mass you can calculate its amount, without a comparison with another solution. Its formula and its purity are known, and it keeps both while you store it and weigh it.
:::

Six wishes follow from this (@fig:std-wishes).

::: figure fig:std-wishes {fig=a1-03-six-wishes width=1}
The six wishes for a primary standard. The first three make the amount true. The last three make the work easy and the error small.
:::

- **Pure.** What is on the pan is the substance, and you know how much is not.
- **Of a known formula.** This sounds silly, until you think of water. A salt that may have ten waters or nine or seven in its crystals has no molar mass that you could use.
- **Still in the air.** It takes up no water and no carbon dioxide, it loses nothing, and the oven does not harm it.
- **Heavy.** One mole should weigh much. We come to the reason in a moment.
- **Soluble.** It dissolves in the liquid in which you need it.
- **With one reaction.** It is fast, goes to the end, and has whole numbers that everybody agrees on.

David Harvey's textbook names three of them as conditions: known stoichiometry, known purity, and stability during long storage. Everything that fails is a [secondary standard]{.idx}, and gets its number from a primary one [@harveyac21]. A bottle of sodium hydroxide solution is a secondary standard. It may be a good one, but only after somebody has asked a solid.

## Why heavy is good {#sec:std-heavy}

In a burette of 50 mL, a volume near 25 mL is a good choice. With a base of 0.1 mol/L this is 2.5 mmol, so you need 2.5 mmol of protons. How much do you weigh?

Of the phthalate it is $2.5 \times 204.22 = 511$ mg. If you could weigh sodium hydroxide, it would be 100 mg. The balance does not care. It has the same doubt for both, about 0.15 mg for a portion that was weighed by difference. But 0.15 mg of 511 is 0.03 percent, and of 100 it is 0.15 percent (@fig:std-heavy). The same balance and the same hand, and the heavy salt is five times better.

::: figure fig:std-heavy {fig=a1-03-heavy-is-good width=1}
The part of a weighing that is in doubt, for 2.5 mmol of protons or of hydroxide. The balance has 0.15 mg of doubt for each. Sodium carbonate and borax take two protons, so half a mole of them does the work of one.
:::

Is it always better to be heavy? Look at the ends of the curve. Beyond 500 mg the gain is small, because by then the burette is the weaker part, as you will see in @sec:std-budget. And a salt that you cannot dissolve does not help, however heavy it is.

## The air visits the powder {#sec:std-air}

Now the third wish, the one that people forget. Imagine that you are as small as a molecule and stand on a crystal. Water molecules fall on it from the air, a storm of them, and others leave it all the time. The powder gains if more arrive than leave. It loses if more leave.

How many arrive depends on the air, on its relative humidity. How many leave depends on the crystal and on how well it holds them. So each salt has its own humidity at which the two are equal (@fig:std-air). Above it the salt drinks, and below it the salt gives.

::: figure fig:std-air {fig=a1-03-air-visits-the-powder width=1}
The same air, at 50 percent humidity, over two crystals. The left one has water inside and holds it weakly, and more water leaves than arrives. The right one holds arriving water so well that it dissolves in it. A picture for the idea, not to scale.
:::

Table salt has its limit at 75 percent at 25 °C [@greenspan1977]. In drier air nothing happens. Sugar holds out up to about 85 percent [@farshchi2025]. Sodium hydroxide drinks from nearly any air until it lies in a pool, and it takes up carbon dioxide besides. PubChem has the word for it, *deliquescent*: it melts away in the water that it has drawn from the air [@pubchem2026].

And then there are crystals with water in their formula. For these the other direction is the danger.

## The crystals that weep powder {#sec:std-washing-soda}

[Washing soda]{.idx} is sodium carbonate with ten waters, $\ce{Na2CO3 * 10 H2O}$. The fresh crystals are as clear as ice. @fig:std-washing-soda-crystal counts what is in them. If they stand in the open, they turn white and dull, and at last they fall to a powder. Chemists say that such a crystal *effloresces*, which means that it blossoms.

::: figure fig:std-washing-soda-crystal {fig=a1-03-washing-soda-crystal width=1}
What is in washing soda: for each carbonate ion two sodium ions and ten waters. The bar below shows the masses. It is not the true arrangement in the crystal.
:::

::: example ex:std-washing-soda (How light can it get?)
The molar mass of $\ce{Na2CO3}$ is 105.99 g/mol, and ten waters add 180.15 g/mol. Together this is 286.14 g/mol. So the crystals are

$$ \frac{\qty{105.99}{}}{\qty{286.14}{}} = \qty{37.04}{} \text{ percent sodium carbonate and } \qty{62.96}{} \text{ percent water.} $$

In dry air nine of the ten waters go and one stays. The loss is $9 \times 18.015/286.14 = 56.66$ percent, and 5.00 g become 2.17 g. In an oven the last water goes as well, and 1.85 g are left.

And if somebody weighs the half-dry powder and calculates with 286.14 g/mol? Then the result is too small by a factor that lies between 1 and 2.7, and nobody can say where.
:::

So this is the answer to the prediction. Table salt loses nothing that a pocket scale could see. Washing soda loses more than 30 percent, and if you give it enough time, nearly 57 percent.

When does it lose? A table of energies gives the answer. From the values for the crystals, for the powder with one water and for liquid water [@wagman1982] we calculate that the two solids are in balance with air of 69 percent humidity at 25 °C. (On the way there is also a salt with seven waters. We leave it out.) A living room has seldom so much. Below 69 percent the crystals dry out, and the drier the air, the faster.

You can play with this in @fig:std-weather. The two ends, 5.00 g and 2.17 g, are calculated. The speed is not. It depends on the size of the crystals and on the wind in the room, and we invented it so that a third is gone after a week at 45 percent.

::: figure fig:std-weather {fig=a1-03-weather-slider interactive=weather-slider width=1}
What a week in the open does to 5.00 g of four white powders, for each humidity of the room. The limits of 69, 75 and 85 percent come from the sources in the text. The slopes beside them are invented. In the web edition you move the humidity and the days.
:::

@fig:std-days shows our cupboard again, now with names.

::: figure fig:std-days {fig=a1-03-three-saucers-days width=1}
The four saucers on the first day and on the eighth. The mass of the washing soda is from our model. For the wet crust we give no number, because it depends on the air of the week. Drawings, and there is room here for photographs when somebody has made them.
:::

Harvey's rule for the practical chemist is short: a salt with water in its crystals is usually no primary standard, because even after drying it is hard to say how much water is left [@harveyac21].

## The hero with the long name {#sec:std-phthalate}

Potassium hydrogen phthalate, $\ce{KHC8H4O4}$, is written KHP by chemists who are in a hurry. (The P is for phthalate and not for phosphorus.) @fig:std-three-views looks at it in three ways.

::: figure fig:std-three-views {fig=a1-03-three-views-phthalate width=1}
The standard in three views. You see clear or white crystals. The particles are potassium ions in flat layers, with the hydrogen phthalate ions in double layers between them. The symbols show what one hydroxide ion does to one of these ions.
:::

Why does it hold still? X-ray pictures show layers of potassium ions, and between them the flat anions, held to each other by hydrogen bonds [@mavrin2005]. There is no water in the plan of the crystal. So the salt has no water to lose, and no empty place where water would fit. It has one proton to give for each formula unit, from an acid group with a pKa of 5.4. It dissolves in water. It is heavy.

You can turn the ion in @fig:std-turn. One of its two acid groups has given its proton away already, and the potassium ion stands for it. The other one still has its proton. Potassium does nothing but keep the balance of the charge.

::: figure fig:std-turn {fig=a1-03-phthalate-turn interactive=phthalate-turn width=1}
The hydrogen phthalate ion from three sides, with its one acid proton marked H. In the web edition you turn it. The shape is drawn from usual lengths and angles, and it is not a measured one.
:::

Is it perfect? No. The crystals can lock in tiny drops of the liquid from which they grew. In earlier jars this water was between 0.01 and 0.15 percent of the mass. So the paper of the salt tells you to grind it and to dry the powder, and says that dried but unground crystals gave only 99.94 to 99.99 percent [@srm84l]. Even the hero has a condition.

## A table of solids {#sec:std-list}

@fig:std-solids has eight solids that laboratories use or would like to use, and the wish at which each of them is weak. None has six hooks without a remark.

::: figure fig:std-solids {fig=a1-03-table-of-solids width=1}
Eight solids and six wishes. A hook means yes, a cross means no, and a ring means yes with a condition. The last column says what the condition is.
:::

Potassium dichromate is the standard for oxidation, and it comes back in Chapter 8. It is a warning at the same time. It is poisonous, it can cause cancer, and it burns skin and eyes, so it belongs only to a laboratory that has rules for it [@pubchem2026]. "Safe" is not among the six wishes, but whoever chooses a standard should ask for it as well.

::: check chk:std-which-fails
@fig:std-check-fails has three substances and six empty boxes for each.

1. Sodium hydroxide, iodine and sugar: which wishes does each one fail?
2. Sugar is purer than most things in a kitchen, stays the same in a dry room, and has a molar mass of 342.30 g/mol. Why is it still useless as a standard for a base?
3. For which question could sugar be a standard?
:::

::: figure fig:std-check-fails {fig=a1-03-check-which-fails width=1}
For the check. The boxes are for your hooks and crosses.
:::
