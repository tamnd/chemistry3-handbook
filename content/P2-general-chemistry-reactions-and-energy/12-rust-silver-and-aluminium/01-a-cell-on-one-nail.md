---
title: A cell on one nail
---

What is rust, before we ask where it falls? Scrape some off a nail and you have a brown powder. It is iron with the oxidation number +3, with oxygen and some water. It has no single formula. Much of fresh rust is $\ce{FeOOH}$, and dry old rust has much $\ce{Fe2O3}$. For counting we take one of the two and say which.

::: example ex:cor-rust-mass (Does a nail get lighter when it rusts?)
A gram of iron rusts away. How heavy is the rust?

One gram of iron is $\qty{1.00}{g} / \qty{55.845}{g/mol} = \qty{0.0179}{mol}$. In $\ce{Fe2O3}$ each iron atom has 1.5 oxygen atoms with it. They weigh $\qty{0.0179}{mol} \times 1.5 \times \qty{15.999}{g/mol} = \qty{0.43}{g}$. The rust weighs \qty{1.43}{g}.

If it is $\ce{FeOOH}$, one iron atom brings along two O and one H, and the rust weighs $\qty{1.00}{g} \times 88.85 / 55.85 = \qty{1.59}{g}$.

So a nail with all its rust still on it is heavier than before. Brush it, and it is lighter. A balance cannot tell you how much a nail has rusted, unless you say which of the two you weighed.
:::

## Two halves on the same metal {#sec:cor-two-halves}

Iron that goes from 0 to +3 loses electrons, and the first two go together:

$$ \ce{Fe(s) -> Fe^2+(aq) + 2e-} $$

Who takes them? In Chapter 11 it was a copper ion. In a drop of salt water there is no copper. There are $\ce{Na+}$ ions, but sodium stands far above iron on the ladder of Chapter 11, so its ions take nothing from iron. There is the $\ce{H+}$ of the water. At pH 7 its half stands at −0.414 V, so close to iron that the electrons fall almost nowhere. And there is the oxygen that dissolved from the air:

$$ \ce{O2(aq) + 2H2O(l) + 4e- -> 4OH-(aq)} $$

At pH 7 this half stands at 0.815 V. From iron the electrons fall $0.815 - (-0.409) = 1.22$ V. That is nearly as much as in a torch battery. So oxygen is the taker, and water takes part in the reaction. Without water iron and oxygen can sit side by side for years, as in a dry cupboard.

In Chapter 11 the two halves stood in two beakers. Do they have to? The electrons need a way from one to the other, and iron is a metal, so any piece of it is a wire. The ions need a way too, and the salt water is a bridge. Everything is there. The two halves can sit on the same nail, a few millimetres apart, and @fig:cor-three-views-rust shows them.

::: figure fig:cor-three-views-rust {fig=p2-12-three-views-rust width=1}
The drop from above, in section and in symbols. The section shows the drop from its middle to its rim. Electrons go through the iron and never through the water. Drawn, not measured, and not to scale.
:::

Damage to a metal by a reaction with what is around it is called **corrosion**. For iron it has the old name rust. Here it is a cell without a lamp: the electrons fall 1.22 V, and all of it becomes heat.

## Why the middle pays {#sec:cor-middle}

At the start the drop is the same everywhere. Iron could give electrons at any place and oxygen could take them at any place. Why do the two halves move apart?

Because oxygen has a long way to go. Little of it dissolves in water. From the table of Chapter 11 one computes 0.28 mmol in a litre, when the water stands under air at 25 °C. Measurements give 0.26 mmol [@usgs2011], and in salt water it is less again. The metal soon uses up what is near it. New oxygen must come from the surface of the drop, and molecules in water that nobody stirs only wander about.

How long does the way take? A molecule that wanders needs a time of about $h^2/2D$ for the distance $h$. For oxygen in water at 25 °C the constant $D$ is $\qty{2.0e-9}{m^2/s}$ [@han1996]. For 0.1 mm this gives 2.5 seconds, and for 1 mm it gives 250 seconds. Ten times the distance takes a hundred times as long, because a wanderer goes back as often as forward.

A drop is thin at the rim and thick in the middle. @fig:cor-oxygen-in-drop shows what follows. We computed it for a drop 8 mm wide, and we supposed that the iron uses all the oxygen that arrives. The lines of equal oxygen come together at the rim. A place at nine tenths of the way out gets 5.3 times as much oxygen as the middle.

::: figure fig:cor-oxygen-in-drop {fig=p2-12-oxygen-in-drop width=1 interactive=oxygen-under-drop}
Above: oxygen in a drop on iron, as a part of the oxygen at its surface. Below: the oxygen that reaches each place on the metal. Computed for a long drop with a round section, 8 mm wide and 1.7 mm high, with water at rest. The height and the width have the same scale.
:::

So the rim is where the taking is easy. Now the metal is one wire, and it does not matter to an electron where it was given. The rim takes electrons from the whole piece of iron. Each oxygen molecule that comes in at the rim pulls four of them, and somewhere under the drop two iron atoms must go. At the rim itself something hinders them. The taking makes $\ce{OH-}$ there, the water becomes basic, and in basic water iron grows a thin film of oxide that slows the giving. This has been measured on steel in wet soil that was made to take electrons [@martinelliorlando2024]. In the middle no $\ce{OH-}$ is made and hardly any oxygen comes. There the iron goes.

::: model mod:cor-drop-cell (A drop as a cell) {lean="none: a list of assumptions about a real drop, with nothing to prove"}
1. The iron under the drop is one good wire. An electron that is given at one place can be taken at any other.
2. Oxygen reaches the metal only through the water, faster where the water is thin.
3. Electrons are taken mostly where oxygen comes in, at the rim. Iron is given mostly where little oxygen comes, in the middle.
4. No charge piles up. For each $\ce{O2}$ that takes four electrons, two Fe leave as $\ce{Fe^2+}$.

The model leaves out that the water moves when it dries or cools, that the drop spreads, and that rust gets in the way. It does not say where exactly the giving starts. In a real drop it starts at a few single points.
:::

You can test the model with a thought. If it is right, the pit must grow fastest where you cannot see it: under a bolt, in a crack, below a crust of dirt, everywhere that is wet and has no air. The simple rule "more oxygen, more rust" says the opposite. Next time you pass an old fence, look at the places where two pieces overlap. Which of the two rules does it follow?

::: pitfall pit:cor-two-oxygens (Where there is the most oxygen, there is the most damage)
This sentence mixes two places. More oxygen for the whole nail does mean more damage. But on one nail the damage goes to the places with the *least* oxygen, because the electrons travel. Oxygen sets how fast the cell runs. The lack of oxygen sets who pays.
:::

## Where the rust falls {#sec:cor-where-rust-falls}

$\ce{Fe^2+}$ is nearly without colour and stays dissolved. So the middle is clean. The ions wander outward. From the rim $\ce{OH-}$ ions wander inward. Somewhere between them the two meet, as in @fig:cor-drop-section, and a solid falls out:

$$ \ce{Fe^2+(aq) + 2OH-(aq) -> Fe(OH)2(s)} $$

There is enough oxygen at this place to take one more electron from each iron, and the solid turns brown:

$$ \ce{4Fe(OH)2(s) + O2(aq) -> 4FeOOH(s) + 2H2O(l)} $$

::: figure fig:cor-drop-section {fig=p2-12-drop-section width=1}
The whole cell. Iron ions and hydroxide ions come from two places and meet between them, and there the rust falls. The drop is drawn too high, and the pit too large.
:::

Now add up all steps. The $\ce{OH-}$ and the $\ce{Fe^2+}$ cancel, and what is left is

$$ \ce{4Fe(s) + 3O2(aq) + 2H2O(l) -> 4FeOOH(s)}. $$

Count it: four iron, eight oxygen and four hydrogen on both sides, and twelve electrons that went from iron to oxygen. The sum has no trace of the rim, the middle and the ring. It tells how much, and only the halves tell where.

And the place matters. Look at the iron after the drop has gone, in @fig:cor-where-the-metal-goes. If rust fell where the iron leaves, it could plug the hole and stop the reaction. Other metals do this, as you will see. But the rust of iron falls beside the hole, as loose crumbs. It covers what needs no cover.

::: figure fig:cor-where-the-metal-goes {fig=p2-12-where-the-metal-goes width=0.8}
The iron in section after the drop has gone. The dashed line is the old surface. The depth is drawn much too large.
:::

::: simulation sim:cor-rust-drop (A drop in the computer) {sim=rust-drop}
The program puts a drop on iron and follows its oxygen, the two currents and the ions for six hours. It prints where the iron goes and where most rust falls. The film in basic water is a number that you choose.

- Take the film away with `-film 1`. In salt water the iron now goes everywhere at nearly the same speed. So it takes both to make a pit: thin water at the rim, and something that protects the rim.
- Put tap water in place of salt water with `-salt 0.003`. How much of the lost iron still comes from the middle?
- Make the drop twice as wide with `-radius 8 -height 2`. Guess first where the ring will be.
:::

::: estimate est:cor-how-fast (How fast can a wet sheet rust?)
Let a sheet of steel be under a film of still water, 1 mm thick, and let the iron use all oxygen that comes through. The oxygen falls from $\qty{0.28}{mol/m^3}$ to zero over $\qty{1.0e-3}{m}$, so the flow of oxygen to the metal is
$$ \frac{\qty{2.0e-9}{m^2/s} \times \qty{0.28}{mol/m^3}}{\qty{1.0e-3}{m}} = \qty{5.6e-7}{mol/(m^2 s)}. $$
Each $\ce{O2}$ takes two Fe into the water. From one square metre that is \qty{1.12e-6}{mol} or \qty{6.3e-5}{g} of iron in each second, and \qty{2.0}{kg} in a year of $\qty{3.16e7}{s}$. A layer of one square metre with this mass is \qty{0.25}{mm} thick, because a cubic metre of iron has \qty{7870}{kg}.

Here the iron goes only as far as $\ce{Fe^2+}$. If all of it becomes $\ce{FeOOH}$ inside the film, three $\ce{O2}$ serve four iron atoms and not six. Then the layer is \qty{0.17}{mm} thick.
:::

Is a quarter of a millimetre in a year right? Steel in the air of a city loses between 25 and 50 thousandths of a millimetre in a year, and in the aggressive air of a coast or of heavy industry 80 to 200 [@galvanizers2026]. So our 250 is five to ten times the loss in the city, and a little above the range for the coast. Two reasons are easy to see. The street is not wet all year, and old rust slows the oxygen down.

## Four jars {#sec:cor-four-jars}

Now the jars from the start of the chapter. @fig:cor-four-nails shows what the halves let us expect.

::: figure fig:cor-four-nails {fig=p2-12-four-nails width=1}
Four nails after a week, as the two halves let us expect. Drawn from the argument in the text, not from an experiment.
:::

The nail in salt water has the most rust. Salt does not eat iron, and neither $\ce{Na+}$ nor $\ce{Cl-}$ is in the equation. But a cell needs its bridge. In tap water few ions carry the current, so giver and taker must stay close together and the cell runs slowly. Salt water lets the whole nail work as one large cell.

Boiling drives the dissolved air out of the water, and oil slows its way back. A nail there has water and hardly a taker. It stays nearly as it was. Oil does not stop oxygen completely, so give this jar a month and it will show some brown.

And vinegar? Here the acid itself is a taker. Vinegar has a pH of about 2.4, and there the half of $\ce{H+}$ stands at −0.14 V, well below iron. Iron goes into the water and hydrogen bubbles off:

$$ \ce{Fe(s) + 2H+(aq) -> Fe^2+(aq) + H2(g)} $$

An acid has no $\ce{OH-}$ to spare, so we expect no brown crust on the nail. It gets thinner. The jar is open, and oxygen from the air can take a third electron from the dissolved iron, so the liquid may turn yellow or brown after some days. We have not tested this. If you wrote "vinegar: no rust, so it is safe", you met the trap in the question. Rust is what you see. The damage is the iron that has gone.

How much water does rust need? A wet film too thin to see is enough. The chemist W. H. J. Vernon hung steel in air with a fixed humidity and let a little sulfur dioxide in, as from the chimney of a coal fire. A thesis from Maryland reports his results [@park2004], and @fig:cor-rust-against-humidity has them. In clean air there was little corrosion below 100 percent relative humidity. With one hundredth of a percent of sulfur dioxide it began at 60 percent.

::: figure fig:cor-rust-against-humidity {fig=p2-12-rust-against-humidity width=0.9}
The loss of steel in moist air with 0.01% of sulfur dioxide, compared with the loss in clean air at 100% humidity, which is 1. Tests of Vernon, three values as reported in [@park2004]. The limit for salt is from [@greenspan1977].
:::

Salt works in the same way. A crystal of table salt stays dry in dry air. Above 75 percent relative humidity it draws water out of the air and becomes a drop of brine [@greenspan1977]. On a damp night by the sea, a grain of salt on a car door can become the drop of this chapter without any rain.

::: check chk:a-cell-on-one-nail
1. In the drop, which place is the anode and which is the cathode? Where are the wire and the bridge?
2. A drop sits on iron in a box that is filled with nitrogen, and the water has no oxygen in it. What happens?
3. A friend cleans the rust ring away and says that the damage is repaired. What did the friend not see?
4. Two nails are in salt water. One jar is stirred with air, the other stands still. Which nail loses more iron, and why?
:::

So rust is a cell with four parts: a giver, a taker, a wire and a bridge. Take one part away and it stops. The next section goes through the parts and asks which one is the cheapest to remove.
