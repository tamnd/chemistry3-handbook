---
title: Make them take the wire
---

In a school laboratory the zinc is in one glass and the blue solution in another, half a metre apart. Now the zinc has no copper ion beside it, and nothing happens. The electrons of the zinc would go down in energy if they could reach the copper ions. There is no road.

So the teacher builds one. The zinc strip hangs in zinc sulfate, and a copper strip hangs in the copper sulfate. A wire joins the two strips, with a small lamp in it. Metal carries electrons, so the road is open from end to end. The lamp stays dark. Something is still missing, and it is not in the wire.

Now comes a bent glass tube, filled with a solution of potassium sulfate and plugged with cotton at its ends. One leg stands in each beaker, as in @fig:ele-cell-section. A strip of paper soaked in the same solution does the job as well. The lamp lights up. This tube is the [salt bridge]{.idx}.

::: figure fig:ele-cell-section {fig=p2-11-cell-section width=1 interactive=cell-in-pieces}
A running cell with everything that moves in it. Electrons go from zinc to copper in the wire. Ions move in the liquid. The arrow *I* is the current as electricians draw it, and it points against the electrons. On the site you change the metals and take the bridge away.
:::

::: definition def:ele-galvanic-cell (Galvanic cell) {lean="none: a definition, with nothing to prove"}
A **galvanic cell** is a device in which the two halves of a redox reaction that runs by itself happen in two places. A wire carries the electrons between the places, and ions in a liquid carry charge back.
:::

The name remembers Luigi Galvani, whose frog legs jumped between two metals. A battery in the shop is one such cell or a row of them.

## At the two metals {#sec:ele-at-the-metals}

Go close to the zinc, to the left side of @fig:ele-cell-zoom. An atom at the surface steps into the water as $\ce{Zn^2+}$ and leaves two electrons in the metal. In the single beaker they jumped to the nearest copper ion. Now there is none, so they push into the wire. Far away, at the copper strip, two other electrons come out of the wire to the surface. A $\ce{Cu^2+}$ that touches it takes them and stays as an atom.

::: figure fig:ele-cell-zoom {fig=p2-11-cell-zoom width=1}
The two surfaces, atom by atom. The zinc strip loses atoms and gets thinner. The copper strip gains atoms. No electron enters the water on either side. The atoms are far too large for the strips.
:::

These two halves are the ones that you know from the beaker of @fig:ele-zinc-in-copper. No atom has a new job. What changed is the road between them, and on this road the electrons can do work for you.

Each metal has a name. The place where electrons are given, by oxidation, is the [anode]{.idx}. The place where they are taken, by reduction, is the [cathode]{.idx}. Here zinc is the anode and copper is the cathode. The names tell you what happens there, and not which sign is printed beside it. Zinc is the minus pole of this cell, because zinc gives its electrons more easily than copper does. In Chapter 12 you will force a cell to run backwards, and the signs and the names will part ways. Then the names will still be right.

## What the bridge is for {#sec:ele-the-bridge}

The teacher takes the bridge out while the lamp shines. It goes dark at once. The wire is still there, the zinc is still there, and so are the copper ions. Why does it stop?

Count charge. For each atom of zinc that steps into the left beaker, two plus charges come in. On the right a $\ce{Cu^2+}$ becomes metal, and its sulfate stays behind with two minus. After a moment the left beaker is plus and the right one is minus. The plus holds the electrons back, and the minus pushes new ones away. How long can that go on?

::: example ex:ele-no-bridge (The shortest current)
Think of the two beakers as two balls with a radius of \qty{4.0}{cm}, far from each other. Real beakers are not balls, but the size of the answer is right. Let one ball have the charge $+Q$ and the other $-Q$. By Coulomb's law the voltage between them is twice the charge, times \qty{8.99e9}{N m^2/C^2}, divided by the radius. The electrons stop when this is as large as the 1.10 V of the cell:
$$ Q = \frac{\qty{1.10}{V} \times \qty{0.040}{m}}{2 \times \qty{8.99e9}{N m^2/C^2}} = \qty{2.4e-12}{C}. $$
At a current of \qty{10}{mA} this takes \qty{2.4e-10}{s}, a quarter of a nanosecond. It is the charge of 15 million electrons, and no balance in a laboratory notices the zinc that gave them.
:::

So the lamp has no time to flash. What a meter would draw is in @fig:ele-no-bridge. This is the strength of electricity: a tiny heap of charge stops a whole beaker of chemistry.

::: figure fig:ele-no-bridge {fig=p2-11-no-bridge width=1}
Without the bridge the zinc side has too much plus and the copper side too much minus. The signs are drawn, and the real excess is far too small to see or to weigh. The graph on the right is simulated.
:::

The bridge keeps both sides neutral. It is full of ions that take no part in the redox reaction, here $\ce{K+}$ and $\ce{SO4^2-}$. In @fig:ele-bridge-zoom the minus ions drift to the zinc side, where plus comes in. The plus ions drift to the copper side, where plus goes missing. No ion must run the whole way. Each one moves a little, as people do in a queue, and charge comes out at both ends.

::: figure fig:ele-bridge-zoom {fig=p2-11-bridge-zoom width=1}
Inside the bridge. Potassium ions move toward the copper side and sulfate ions toward the zinc side. There is no electron in this picture, because there is none in the water.
:::

Now open your answer to the question under *Predict*. In the wet card between two coins the current is carried by ions, by the plus and the minus ones together, and by nothing else.

::: pitfall pit:ele-electrons-swim (Electrons do not swim)
"A current is a flow of electrons, so electrons must flow through the liquid as well." It sounds right, and students at the end of school told it to Pamela Garnett and David Treagust [@garnett1992]. The first half of the sentence is wrong. A current is a flow of *charge*. In a metal the moving charges are electrons. In salt water they are ions. An electron that came into the water would be taken by an ion or a molecule almost at once.
:::

The whole cell is one closed loop with two kinds of traffic, and @fig:ele-circuit-of-charge draws it. The traffic changes at exactly two places, the surfaces of the two metals. All the chemistry of the cell is there.

::: figure fig:ele-circuit-of-charge {fig=p2-11-circuit-of-charge width=1}
One loop, two kinds of traffic. Electrons run in the metal and ions in the liquid. The current *I* goes around in one direction, from zinc to copper in the liquid and from copper to zinc in the wire, against the electrons.
:::

## An hour of light {#sec:ele-an-hour}

In the opening you computed that \qty{10}{mA} for one hour is a charge of 36 C. You can now say what it costs.

::: example ex:ele-one-hour (What does an hour of light cost in zinc?)
The charge of one mole of electrons is $F = N_\mathrm{A} e = \const[4]{F}$. This is the [Faraday constant]{.idx}, and you will meet it on nearly every page from here on. So 36 C are
$$ \frac{\qty{36}{C}}{\const[4]{F}} = \qty{3.73e-4}{mol} $$
of electrons. Each zinc atom gives two of them, so \qty{1.87e-4}{mol} of zinc go into the water. With \qty{65.38}{g/mol} this is \qty{12.2}{mg}. The copper strip gains the same amount in moles, and with \qty{63.546}{g/mol} it gets \qty{11.9}{mg} heavier.
:::

Twelve milligrams is about half a grain of rice. You can test this at school with a good balance: weigh both strips, let the cell run for an hour, dry them and weigh them again. A meter counts electrons, a balance counts atoms, and the two must agree.

## A number for the push {#sec:ele-the-push}

Put a voltmeter in the place of the lamp. It lets almost no current pass, so the cell rests and shows its full push. With zinc on the left and copper on the right, and 1 mol/L of both ions, the display shows close to 1.10 V. Swap the wires and it shows −1.10 V. A number with a sign needs a rule about what is left and what is right.

::: definition def:ele-cell-voltage (Cell voltage) {lean="none: a definition, with nothing to prove"}
Draw or write a cell with one half on the left and one on the right. The **cell voltage** $E$ is the electric potential of the right metal minus that of the left metal, while no current flows. If $E$ is positive, electrons go from left to right through the wire as soon as you let them.
:::

Chemists have a short way to write a cell, so that nobody must draw beakers:

$$ \ce{Zn} \;|\; \ce{Zn^2+} \;\|\; \ce{Cu^2+} \;|\; \ce{Cu} \qquad E = \qty{1.10}{V} $$

Read it like a walk through the cell from left to right. One bar is a surface between a metal and a solution. Two bars are the bridge. In @fig:ele-three-views-cell the beakers, the particles and the equations stand side by side.

::: figure fig:ele-three-views-cell {fig=p2-11-three-views-cell width=1}
The same cell three times: what you see, what the particles do and what the symbols say. The dashed line in the middle is the bridge.
:::

A larger beaker with larger strips shows 1.10 V too. The voltage is an energy for each coulomb, and an electron falls equally far in a large cell and in a small one. More zinc gives more electrons, so the lamp shines longer. It does not make the voltage higher. If you need more volts, you must put cells in a row, and then each electron falls several times.

This is what the coins do. In the stack at the start of the chapter each wet card lies between zinc and copper, and each such layer is one cell. The card is the liquid and the bridge in one piece. But look for the copper ions. There are none in salt water and vinegar. The copper face is only a place where something else takes the electrons, and the usual suspects are the $\ce{H+}$ of the vinegar and the oxygen of the air. This is one reason why a layer gives about 0.6 V and not \qty{1.10}{V}.

::: check chk:the-cell
1. In which direction do the sulfate ions move in the bridge, and why does neither beaker become charged while the lamp shines?
2. A cell gives 5.0 mA for four hours. How much copper does the copper strip gain? Use the example, and no new calculation with $F$.
3. "Zinc is the minus pole. The cathode is minus. So zinc is the cathode." Which sentence is wrong?
4. Silver takes electrons from copper. Write the short form of a cell from the two metals and their ions, with a positive voltage. Which way do the electrons go?
:::

A voltage for zinc with copper is one number for one pair. With twenty metals and other halves there are 190 pairs. Must somebody build and measure all of them?
