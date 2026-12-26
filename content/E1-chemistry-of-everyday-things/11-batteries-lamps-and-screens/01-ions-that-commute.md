---
title: Ions that commute
---

Your phone is at 100 percent in the morning and at 15 percent in the evening. It looks as if something ran out of it, like water out of a tank. Most people think of a battery in this way, and most of our words help them: a battery is *full*, it is *empty*, and we *fill it up* at night.

But nothing runs out. A good scale shows the same weight in the morning and in the evening. So what is it that changes?

::: remark rem:led-from-zero (From zero: ions and electrons)
An ion is an atom or a group of atoms with an electric charge, plus or minus. A lithium atom that has lost one electron is the lithium ion, $\ce{Li+}$.

Electrons are the small negative particles at the outside of every atom. An electric current in a wire is a stream of electrons. A substance that loses electrons is oxidized, and the one that takes them is reduced.
:::

## A loop, not a tank {#sec:led-loop}

@fig:led-tank-or-loop has the two ideas side by side. A tank gets empty because the water leaves. In a loop nothing leaves. A pump pushes water round, the water turns a wheel, and the same water comes back to the pump.

::: figure fig:led-tank-or-loop {fig=e1-11-tank-or-loop width=1}
Left: a tank loses its water. Right: a loop loses none. The battery pushes electrons through the lamp, and the same number of electrons comes back to it. What leaves the loop is energy.
:::

A battery is the pump in such a loop. For each electron that leaves it at the minus end, another one comes in at the plus end. An empty battery holds as many electrons as a full one. The loop loses only one thing, and that is energy. It leaves as light, as sound and as a warm phone.

::: misconception mis:led-battery-is-a-tank (A battery stores electricity)
You hear that a full battery is full of electricity, or full of charge, and that the lamp uses it up. This idea has a good reason, for something does come to an end. But the electrons are not used up, and their number in the battery does not change.

What comes to an end is a *difference*. In a full battery the lithium is in a place from which it can still go down to a better one. In an empty battery it has arrived. Think of a clock with weights. Winding it up adds no weights to it. It lifts the ones that are there. @sec:led-two-ways shows what is lifted in a phone.
:::

A picture of a clock helps, but it says nothing about chemistry. What are the weights in a phone?

## What is inside, so that you need not look {#sec:led-inside}

::: pitfall pit:led-never-open (Nobody opens a lithium cell)
In the cell two layers lie less than a hair apart. If something bends, presses or cuts the cell, they can touch. Then all the energy comes out in one place, and the cell can burn. So nobody opens, bends, crushes or heats a lithium battery, also not an old one or a small one. This chapter shows you what is inside, and that is why it has so many drawings.
:::

Two long strips and a thin sheet of plastic between them: that is the whole plan (@fig:led-battery-unrolled). They are rolled up or folded so that they fit into a flat box. Each strip is a sheet of metal with a dark layer on it. In one layer there is carbon, in the other one there is an oxide of a metal, often of cobalt. Between the two lies the plastic sheet, full of fine holes, and a liquid fills it. The first such cell for the shops came in 1991 [@nobelchemistry2019].

::: figure fig:led-battery-unrolled {fig=e1-11-battery-unrolled width=1}
A lithium-ion cell, unrolled. Such a strip is long, and it is rolled or folded until it fits. The layers are drawn much too thick. Do not look for yourself: see the warning above.
:::

We call the two layers the *carbon side* and the *oxide side*. Both are built in the same way. The carbon is graphite, as in a pencil, and it is made of flat sheets of atoms. The oxide has sheets too. Between the sheets there is room, and the lithium ions fit into it (@fig:led-ions-in-layers). In graphite there is room for one lithium for every six carbon atoms [@nobelchemistry2019background].

::: figure fig:led-ions-in-layers {fig=e1-11-ions-in-layers width=1}
Two solids with rooms for lithium ions. Left: sheets of carbon. Right: sheets of cobalt and oxygen. The plus on each ball is the charge of the ion. The electron that belongs to it is somewhere in the solid.
:::

In a full battery the lithium is on the carbon side, and in an empty one it is on the oxide side. There lie the weights of the clock. Lithium on the oxide side is lower in energy than lithium on the carbon side. The step between the two is what drives your phone.

## Two ways to the other side {#sec:led-two-ways}

Now use the phone. A lithium on the carbon side goes over to the oxide side. It does so in two parts, and the two parts take two ways. Follow them in @fig:led-commuting-ions.

- The *ion* goes out of the carbon into the liquid, through a hole in the plastic sheet, and in between the layers of the oxide.
- The *electron* cannot take this way. The liquid carries ions and no electrons. So the electron goes along the metal, out at the minus end, through the phone, and in at the plus end. On its way it does the work.

Both arrive at the oxide side. For each ion that crosses inside, one electron goes round outside. Never more and never less, because no side may collect a charge.

::: figure fig:led-commuting-ions {fig=e1-11-commuting-ions width=1 interactive=commuting-ions}
Above: the phone is in use. Below: it is charged. Ions go through the liquid, electrons through the wire, and both change direction. The number of ions in the cell is the same in all pictures.
:::

At night the charger turns everything round. It takes electrons from the oxide side and pushes them to the carbon side. The ions must follow, inside. In the morning the lithium is upstairs again. The people who found this cell compared it with a rocking chair. You may think of people who go to work by train in the morning and home at night. They *commute*, and so do the ions.

::: definition def:led-lithium-ion-cell (Lithium-ion cell) {lean="none: a definition, with nothing to prove"}
A **lithium-ion cell** has two solids with room for lithium ions and a liquid between them that carries ions but no electrons. When it is used, lithium ions go through the liquid from one solid to the other, and the same number of electrons goes through the wire outside. When it is charged, both go back.
:::

A *battery* is one such cell or several of them in one case. In daily speech the two words mean the same.

::: misconception mis:led-electrons-swim (The electrons swim through the liquid)
"The current must flow in a circle, so the electrons also flow through the liquid in the battery." The first half is right. The circle is closed. But inside the battery it is closed by ions, not by electrons. A study with students of the last school years found this belief in several forms [@garnett1992]. We could read only its title and short descriptions of it.

You can check it with the warning above. If electrons could cross inside, they would take the short way and not the way through your phone. The battery would get hot and be empty at once. That is what happens in a cell that was crushed. The two ways are drawn in @sec:led-two-ways.
:::

@fig:led-battery-in-three-views puts the three views together. The last row has the equations of a cell in use:

$$ \ce{LiC6 -> C6 + Li+ + e-} \qquad\text{and}\qquad \ce{CoO2 + Li+ + e- -> LiCoO2}. $$

Read the first one aloud. A lithium that sat with six carbon atoms goes away as an ion, and its electron, $\ce{e-}$, goes another way. In the second line an oxide with an empty room takes both of them in. Add the two lines, and the ion and the electron are gone from the sum. They were only on the road.

::: figure fig:led-battery-in-three-views {fig=e1-11-battery-in-three-views width=1}
The same event three times: what you see, what the particles do, and what the chemist writes.
:::

## One gram {#sec:led-one-gram}

How much lithium goes to work each day? The battery tells you. On many phones, or in their papers, there are two numbers such as 4000 mAh and 3.85 V. The first one counts the electrons, the second one says how much energy each of them has with it.

::: example ex:led-phone (What goes to and fro in a phone)
A battery has $4000$ mAh, which is 4 ampere hours, and 3.85 volts. How much energy is that, and how much lithium moves?

*Energy.* Ampere hours times volts are watt hours:
$$ \qty{4.00}{} \times \qty{3.85}{} = \qty{15.4}{}. $$
One watt for one hour is 3600 joules, so 15.4 Wh are $15.4 \times 3600 = 55{,}440$ joules, or 55 kJ.

*Lithium.* One ampere for one hour is 3600 coulombs of charge. So the charge is $4.00 \times 3600 = 14{,}400$ coulombs. One electron has $\const[4]{e}$:
$$ \frac{\qty{14{,}400}{C}}{\const[4]{e}} = \qty{8.99e22}{}. $$
As many electrons go round, and as many lithium ions cross over. The Avogadro constant, $\const[4]{N_A}$, says how many particles are in a mole, and a mole of lithium weighs 6.94 g. So this is 0.1492 mol, and its mass is $0.1492 \times 6.94 = 1.04$ g.

About *one gram* of lithium goes over in the day and comes back at night. @fig:led-one-gram-of-lithium puts this gram beside the rooms that it needs.
:::

::: figure fig:led-one-gram-of-lithium {fig=e1-11-one-gram-of-lithium width=1}
What the one gram of lithium needs as a home. The masses are computed from the two formulas, with a lithium in every room. A real battery also has metal sheets, plastic, liquid and a case.
:::

One gram is little, and 55 kJ is not much either. It would heat a small cup of water, 166 g, from 20 °C to boiling. But it would also lift a person of 60 kg by 94 metres, as high as a house of thirty floors.

So does the full battery weigh more? On the carbon side it does, by one gram, and on the oxide side it weighs one gram less. All in all nothing has come in and nothing has gone out. (Energy has a mass of its own, as Einstein found. For 55 kJ it is less than a millionth of a milligram.)

## Why lithium? {#sec:led-why-lithium}

A traveller should have little luggage. @fig:led-why-lithium shows how many grams of a metal must move to bring the same number of electrons to work. For lithium it is 6.9 g, for sodium 23 g, for zinc 33 g and for lead 104 g. None of the other three comes near it. Lithium also gives its electrons away easily, so each electron brings much energy with it.

::: figure fig:led-why-lithium {fig=e1-11-why-lithium width=1}
Grams of metal for one mole of electrons. Zinc and lead atoms give two electrons each, so their atomic mass is divided by two.
:::

This has a price. Lithium metal reacts with water and with air, and so both must stay outside for the whole life of the cell [@nobelchemistry2019background]. The liquid in it is no water either.

Other batteries work differently. @fig:led-old-cell-new-cell compares three. In a plain zinc cell the zinc itself is used up. In the lead battery of a car both sides turn into the same new solid, and the charger turns them back. In a lithium-ion cell no solid is used up. The ions move in and out, and the rooms stay.

::: figure fig:led-old-cell-new-cell {fig=e1-11-old-cell-new-cell width=1}
Three batteries and what becomes of their insides. The entries come from the background paper of the Nobel Prize of 2019 [@nobelchemistry2019background].
:::

## What the percent sign measures {#sec:led-percent}

@fig:led-volts-while-it-empties shows a real cell while it is emptied at a steady current. The voltage falls quickly at first, then slowly for a long time. Near the end it falls off as over the edge of a table. A phone switches itself off before that edge, because a cell that is emptied too far is harmed.

::: figure fig:led-volts-while-it-empties {fig=e1-11-volts-while-it-empties width=1}
The voltage of a new cell, as big as a finger, that is emptied in about an hour at 25 °C. Its oxide has nickel, cobalt and manganese. Measured data [@zhu2022].
:::

So the percent sign on your phone is a computed number. Nobody can count the ions in there. The phone counts the current that went out and looks at the voltage. When the last 15 percent go faster than the ones before, the count was a little wrong. No electrons were lost.

::: check chk:ions-that-commute
1. Draw a cell as a box with two halves, a carbon side and an oxide side. Put in one arrow for the ions and one for the electrons, first for use and then for charging.
2. A friend says: "My battery is empty, all its electrons are gone." What do you answer in two sentences?
3. Why does the plastic sheet have holes, and why must it have no large ones?
4. A battery has 2000 mAh. About how many grams of lithium go to and fro in it?
:::
