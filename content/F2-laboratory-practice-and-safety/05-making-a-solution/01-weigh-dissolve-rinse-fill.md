---
title: Weigh, dissolve, rinse, fill
---

Two hundred and fifty millilitres, 0.150 mol/L, sodium chloride. How much salt is that?

::: example ex:mak-salt (Salt for a quarter of a litre)
The solution has a volume of 0.250 L, so it needs the amount
$$ n = c\,V = \qty{0.150}{mol/L} \times \qty{0.250}{L} = \qty{0.0375}{mol}. $$
One mole of $\ce{NaCl}$ weighs 58.44 g, so the mass is
$$ m = n\,M = \qty{0.0375}{mol} \times \qty{58.44}{g/mol} = \qty{2.19}{g}. $$
:::

This is a small heap, less than a teaspoon. Now measure 250 mL of water, tip the salt in and stir. Done?

## A quarter of a percent {#sec:mak-fill-not-add}

You know from P2, @sec:sol-do-not-add-a-litre, why not. The concentration is divided by the volume of the *solution*, and the salt needs room in it. With 342 g of sugar the mistake was 17 percent.

How large is it here? At 20 °C the 2.19 g of salt make 250 mL of water larger by 0.6 mL, as you can find from measured volumes of salt water [@rogers1982, Table A-4]. That is a quarter of one percent. In a jug you would never see it. In a flask with a thin neck you do. @fig:mak-fill-to-not-add shows the two flasks: in the left one the liquid stands 3.5 mm too high.

::: figure fig:mak-fill-to-not-add {fig=f2-05-fill-to-not-add width=1}
The same 2.19 g of salt. (a) Salt and 250 mL of water. (b) Salt, and water up to the ring. The neck is 15 mm wide inside. The small pictures on the right show the two necks at three times the size.
:::

So the flask can see a quarter of a percent, and it would be a pity to lose more than that on the way. For this reason a chemist does not take the short way. There are eight steps, and @fig:mak-eight-steps has them in order.

::: figure fig:mak-eight-steps {fig=f2-05-solution-in-eight-steps width=1 interactive=solution-in-eight-steps}
A solution in eight steps. The words under each picture say what the step protects.
:::

Do not learn them by heart. Ask of each step what would go wrong without it, and the order comes back to you by itself. The first two steps are the balance of Chapter 4 and a beaker of water. So let us start with a question that everybody asks at step two.

## Why not in the flask? {#sec:mak-why-not-in-the-flask}

Why the beaker? The salt has to get into the flask in the end. Tip it in, add water, shake, and save a piece of glass.

Look at @fig:mak-why-not-in-the-flask. The neck was made thin for the ring, and now it is thin for the salt too. Damp grains stick to the glass and build a plug. If they get through, they lie on the floor of a round belly where no rod can reach them. And a lump that is wet on the outside can stay dry inside for a long time.

::: figure fig:mak-why-not-in-the-flask {fig=f2-05-why-not-in-the-flask width=1}
The same portion of salt. (a) It sticks in the neck of the flask. (b) What gets through lies in a lump on the floor. (c) In a beaker a rod reaches every corner.
:::

In a beaker you see when the last grain is gone. You can crush a lump, and you can wait. That is worth more than it sounds, because many solids change the temperature of the water when they dissolve. Some make it warm and some make it cold. In the beaker the liquid has time to come back to the temperature of the room, and in the next section you will see why it must.

People who have done it a hundred times do sometimes tip a small portion through a dry funnel into the flask. It works with a fine powder that dissolves fast. They have learned which powders those are, and mostly the hard way.

How much water goes into the beaker? Enough for the salt to dissolve easily, and no more than about half of the final volume. You are going to need the room.

## Down the rod {#sec:mak-down-the-rod}

Now the clear solution has to go from the beaker into a neck as wide as a finger. You have poured tea, so you know what can happen. If you tilt the pot slowly, the tea does not leave the spout. It turns round the lip, runs down on the outside and makes a ring on the table.

Water wets glass, so it runs along it. A chemist turns this from a nuisance into a tool, as in @fig:mak-rod-and-lip. A glass rod touches the lip, and the water follows the rod. The lower end of the rod leans against the wall of the funnel, so the stream runs down in silence and nothing splashes.

::: figure fig:mak-rod-and-lip {fig=f2-05-rod-and-lip width=1}
(a) A slow pour without a rod: a part of the solution runs down on the outside of the beaker. (b) The rod touches the lip, and the stream follows it into the funnel. The funnel does not sit tight in the neck, so the air can get out.
:::

At the end of the pour the last drop hangs at the lip. Do not take the rod away yet. Stand the beaker upright while the rod still touches it, and the drop goes to the rod or back into the beaker. It does not go down on the outside. Whatever runs down outside is lost, and no later step can bring it back.

## What stays behind {#sec:mak-what-stays}

The beaker is empty. Is it? Hold it against the light. The wall is wet, and there is a small pool in the corner, because glass does not let go of the last of the water. @fig:mak-what-stays-behind makes the film thick enough to see.

::: figure fig:mak-what-stays-behind {fig=f2-05-what-stays-behind width=1}
A beaker after the pour. The film on the wall is drawn far too thick. The number is for half a millilitre on the wet part of a beaker of 100 mL.
:::

You can find out what stays, without any chemistry. Somebody weighs a dry beaker on the balance of the laboratory, fills it with water, pours the water out in the normal way, and weighs it again. Let us say that half a gram is still there. That is half a millilitre, and the film is 0.08 mm thick, about as thick as a sheet of paper.

With pure water nobody cares. But the film in our beaker is not water. It is solution, and every millilitre of it has its share of the salt.

::: definition def:mak-quantitative-transfer (Quantitative transfer) {lean="none: a definition, with nothing to prove"}
In a **quantitative transfer** all of a substance goes from one vessel to another, so that the part left behind is too small to matter for the result. You reach it by rinsing the first vessel and adding each rinse to the second.
:::

"Too small to matter" is not "nothing". There is always some left, and a chemist can say how much. That is a small piece of arithmetic, and it holds a surprise.

Let $r$ be the volume that stays behind when you pour out, half a millilitre in our case. Add the volume $v$ of clean water, and swirl it round until it has wetted all of the wall. The salt from $r$ is now spread evenly over $r + v$. Pour out, and again $r$ stays behind. It has the share $r/(r + v)$ of the salt that was in the beaker before the rinse.

::: law law:mak-rinse (What a rinse leaves)
A vessel keeps the volume $r$ of a solution when it is poured out. You rinse it $k$ times, each time with the volume $v$ of clean solvent that mixes completely with the rest. Then the share of the solute that is still in the vessel is
$$ \left( \frac{r}{r + v} \right)^{k} $$ {#eq:mak-rinse}
of what was in it before the first rinse.
:::

::: example ex:mak-rinse (Two rinses of 10 mL)
A beaker had 50 mL of solution, and 0.5 mL stay on the wall. That is 1.0 percent of the salt. What is left after one rinse with 10 mL, and after two?

One rinse leaves the share
$$ \frac{\qty{0.5}{mL}}{\qty{0.5}{mL} + \qty{10}{mL}} = \qty{0.048}{} $$
of the 1.0 percent, so 0.048 percent of the salt. The second rinse leaves the same share of this: $0.048 \times 0.048 = 0.0023$, so 0.0023 percent of the salt.
:::

From one part in a hundred to one part in more than forty thousand, with two small gulps of water. The factor is the same each time, so on a scale where each step is a factor of ten the rests lie on a straight line. @fig:mak-rinse-again shows it for three sizes of rinse.

::: figure fig:mak-rinse-again {fig=f2-05-rinse-again width=0.8 interactive=rinse-again}
What is still in the beaker after each rinse, as a share of all the salt, for rinses of 5, 10 and 20 mL. Half a millilitre stays on the wall each time.
:::

## Two small ones or one large one? {#sec:mak-two-small}

You have 20 mL of water to spend. Is it better to use it all at once, or in two halves?

Guess first. Then put the numbers into @eq:mak-rinse. One rinse with 20 mL leaves 0.024 percent of the salt. Two with 10 mL leave 0.0023 percent, ten times less, with the same water. And four with 5 mL leave 0.00007 percent. @fig:mak-two-small has the three on one scale.

::: figure fig:mak-two-small {fig=f2-05-two-small-or-one-large width=0.8}
The same 20 mL of water, spent in one, two or four rinses. Each step to the left on the axis is a factor of ten.
:::

Why? The salt that stays is always in the same half millilitre. What counts is how thin that half millilitre is when you stop, and the second rinse thins what the first has thinned already. It is the same with a coffee cup under the tap: fill and empty it twice, and it is cleaner than after one filling with twice the water.

::: lean law:mak-rinse
**A computer checked this.** Lean checked @eq:mak-rinse for any number of rinses. It also checked that the same water in one rinse more always leaves less, for each $r$ and each volume $V$ of water. But there is a floor: no number of rinses with $V$ gets the share down to $e^{-V/r}$. For half a millilitre and 20 mL this floor is so low that no balance will ever see it. One thing went in as it is: each rinse mixes with all of the rest.
:::

Do you then rinse ten times? Look at what the flask can do. A good flask of 100 mL may itself be wrong by 0.08 mL [@grima2003, Table 1], which is 0.08 percent. After one rinse the lost salt is already smaller than that, and after two it is far below anything you can measure here. Two is enough, if they reach all of the wall. A third is for the funnel.

This also tells you when the law fails. It speaks about water that mixes with *all* of the rest. A rinse that runs down one side leaves the other side as it was. So turn the beaker while you rinse it, and let the water run over the rod and down the funnel too.

::: pitfall pit:mak-rinse-dilutes (Does the rinsing not make it weaker?)
It seems so: you worked out the salt, and now you pour in extra water. But is it extra? The flask is filled up to the ring in any case. Each millilitre from a rinse takes the place of a millilitre that would have come from the wash bottle a moment later. The volume at the end is the same, and the salt is the same.

Only one thing can go wrong. If you rinse so generously that the liquid passes the ring, there is no way back. So count: 50 mL and three times 10 mL are 80 mL, and in a flask of 100 mL there is still room.
:::

::: check chk:mak-weigh-dissolve
1. Salt can get lost at five places in @fig:mak-lost-salt. At which of them does a rinse bring it back, and at which does it not?
2. How much sodium chloride do you need for 100 mL with 0.250 mol/L?
3. A glass weighs 212.4 g when it is dry. You fill in 150 mL of a solution, pour it out, and the glass weighs 213.0 g. Take the density as 1.0 g/mL. What share of the solution is still in the glass? What share is there after one rinse with 12 mL?
4. Your partner rinses the beaker with 10 mL, and pours the rinse into the sink, "because it is only water". What do you say?
:::

::: figure fig:mak-lost-salt {fig=f2-05-lost-salt-on-paper width=1}
For the first question: five places where a part of the salt can be when the pour is over.
:::

All of the salt is in the flask now, and the flask is about half full. The rest is only water. But the last centimetre of it takes more care than all the steps before.
