---
title: How fast, and how large?
---

Close the switch and the lamp is on. If ions carry the current in the liquid, are they that quick? Guess before you go on: how far does a potassium ion walk in one hour, when 1 V lies across each centimetre of water? A metre? A kilometre?

## From a share to a speed {#sec:mob-speed}

An ion in a field is pushed all the time, but it does not get faster all the time. The water holds it back, and it walks with a steady speed. Twice the field gives twice the push and twice the speed. So we need one number, the speed for a field of 1 V/m.

::: definition def:mob-mobility (Ionic mobility) {lean="none: a definition"}
An ion B that walks with the steady speed $v_\mathrm{B}$ in a field of the strength $E$ has the **ionic mobility**
$$ u_\mathrm{B} = \frac{v_\mathrm{B}}{E}. $$ {#eq:mob-mobility}
Its unit is $\mathrm{(m/s)/(V/m)}$, which is $\mathrm{m^2/(V\,s)}$. Speed and mobility are counted as positive for both signs of charge.
:::

Nobody has to watch an ion to find it. The bricks of @sec:mob-bricks have the speed in them.

::: derivation der:mob-mobility (The speed inside a brick) {lean="none: a short count, checked by its units"}
*The question.* One kind of ion has the concentration $c_\mathrm{B}$ and walks with $v_\mathrm{B}$. How much current does it carry through a window of the area $A$?

*Count.* In one second all ions come through that were nearer to the window than $v_\mathrm{B}\cdot\qty{1}{s}$. They fill a block with the volume $A v_\mathrm{B}\cdot\qty{1}{s}$. So the amount that passes in each second is $c_\mathrm{B}Av_\mathrm{B}$.

*Charge.* One mole of ions with the charge number $z_\mathrm{B}$ has $|z_\mathrm{B}|F$ of charge. The current density is
$$ j_\mathrm{B} = |z_\mathrm{B}|F\,c_\mathrm{B}v_\mathrm{B} = |z_\mathrm{B}|F\,c_\mathrm{B}u_\mathrm{B}E. $$

*Compare.* By @eq:mob-field, $j_\mathrm{B}/E$ is the part of the conductivity that belongs to B. By the meaning of the bricks this part is $c_\mathrm{B}\lambda_\mathrm{B}$. The concentration drops out:
$$ \lambda_\mathrm{B} = |z_\mathrm{B}|F\,u_\mathrm{B}. $$ {#eq:mob-lambda}

*Units.* C/mol times m²/(V s) is (C/s)/V times m²/mol. An ampere for each volt is a siemens, so this is S m²/mol.
:::

::: example ex:mob-speed-of-an-ion (One hour on foot)
The system is water at 25 °C with a little potassium chloride. A field of 1 V/cm lies in it, which is 100 V/m. How fast do $\ce{K+}$ and $\ce{H+}$ walk?

*Potassium.* $u = 74.5\times10^{-4}/96{,}485 = \qty{7.72e-8}{m^2/(V s)}$. So $v = 7.72\times10^{-8} \times 100 = 7.7\times10^{-6}$ m/s. In a second that is 7.7 micrometres, a tenth of a hair. In an hour it is 2.8 cm.

*Hydrogen.* $u = 350\times10^{-4}/96{,}485 = \qty{36.3e-8}{m^2/(V s)}$, so 36 micrometres in a second and 13 cm in an hour.

*Compare.* A snail would think that both stand still.
:::

::: figure fig:mob-race-of-an-hour {fig=p7-01-race-of-an-hour width=1}
How far nine kinds of ion walk in one hour at 25 °C in a field of 1 V/cm. Computed from the limiting conductivities of [@fowle1920], and for lithium of [@wikipediamolarconductivity2026]. The order of the start is by charge.
:::

@fig:mob-race-of-an-hour has the whole field of runners. Seven of them stay close together between 1.4 and 2.8 cm. Two run away. We keep these two for the next section.

And the lamp? It does not wait for any ion to arrive. When you close the switch, the *field* builds up through the whole loop almost at once, and all ions start together, those beside the plate too. The first one that meets the metal stood beside it from the start. It is like a full hose: you open the tap, and water comes out at the far end, but not the water from the tap.

## A small drift in a wild dance {#sec:mob-dance}

Do not imagine these ions on a straight march. An ion in water is hit from all sides and jumps about, with or without a field.

::: example ex:mob-push-against-heat (Push against heat)
The system is one $\ce{K+}$ in the same field of 100 V/m. How much energy does the field give it on a way of 1 nm, about three molecules of water? Compare with the energy of heat.

*The field.* $e E \cdot \qty{1}{nm} = 1.602\times10^{-19} \times 100 \times 10^{-9} = \qty{1.6e-26}{J}$.

*The heat.* $k_\mathrm{B}T = \qty{4.1e-21}{J}$ at 25 °C.

*The ratio.* $3.9\times10^{-6}$. The field has four millionths of what the heat has.
:::

So with each step that heat makes, the field turns the odds by a few millionths. In @fig:mob-drift-in-the-dance the field had to be stronger by a factor of about a hundred thousand, if a step is 1 nm. Otherwise you would see no drift within so few steps.

::: figure fig:mob-drift-in-the-dance {fig=p7-01-drift-in-the-dance width=1}
Simulated random walks of twelve ions with equally long steps, all from one point. Left without a field, right with a field so strong that the odds are 60 to 40 in each step. Both halves use the same random numbers. A real field in a cell is far weaker. The cross is the mean place at the end.
:::

How can so weak a push win at all? By patience. A random walk forgets where it goes, so its spread grows only with the root of the time. The drift adds up with the time itself. For $\ce{K+}$ at 1 V/cm the spread in one second is 63 micrometres and the drift only 7.7. After 67 seconds both are half a millimetre. After an hour the spread is 4 mm, and the drift is 28 mm.

## The drag tells the size {#sec:mob-drag}

A steady speed means that two forces are equal. The field pushes with $|z_\mathrm{B}|eE$. The water drags. For a ball of the radius $r$ in a liquid with the viscosity $\eta_\mathrm{v}$ the drag is $6\pi\eta_\mathrm{v}rv$, the law of Stokes that you used in P4 for diffusion (@eq:cro-stokes-einstein). @fig:mob-drag-balance has both. Set them equal and use $v = uE$:
$$ r = \frac{|z_\mathrm{B}|e}{6\pi\eta_\mathrm{v}u_\mathrm{B}}. $$ {#eq:mob-radius}

::: figure fig:mob-drag-balance {fig=p7-01-drag-balance width=0.9}
An ion at its steady speed. The push of the field and the drag of the water are equally long. If the ion were faster, the drag would win and slow it down.
:::

::: example ex:mob-radius-from-drag (Three sizes from three speeds)
Which radius do $\ce{Na+}$, $\ce{K+}$ and $\ce{H+}$ have by their drag at 25 °C? The viscosity of water is $\qty{0.890e-3}{Pa s}$ [@iapws2011].

*Sodium.* $u = \qty{5.28e-8}{m^2/(V s)}$, and
$$ r = \frac{\qty{1.602e-19}{}}{6\pi \times \qty{0.890e-3}{} \times \qty{5.28e-8}{}} = \qty{1.81e-10}{m} = \qty{181}{pm}. $$

*Potassium.* It is faster by $7.72/5.28 = 1.46$, so its radius is smaller by this factor: 124 pm.

*Hydrogen.* $181 \times 5.28/36.3 = \qty{26}{pm}$.

*Look at the results.* A sodium ion in a crystal has a radius of 102 pm, and potassium has 138 pm [@wikipediaionicradius2026]. In water the order is turned round. And 26 pm is smaller than any atom.
:::

The first surprise has a reason that you can see in @fig:mob-ion-with-its-water. A small ion has the same charge as a large one, but its middle is nearer to the water. So it pulls the water molecules harder and keeps some of them. What walks is not the ion of the crystal. It is the ion with its water. Lithium, the smallest of them, has the largest load. @fig:mob-size-that-moves puts both radii side by side.

::: figure fig:mob-ion-with-its-water {fig=p7-01-ion-with-its-water width=0.95}
Lithium and potassium ions with water beside them. The oxygen side of the water points to the ion. The spheres of the ions have the radii of a crystal, and the dashed circle has the radius from the drag. The number of water molecules is a drawing, not a measurement.
:::

::: figure fig:mob-size-that-moves {fig=p7-01-size-that-moves width=0.95}
Two radii of the same ion. The one from crystals grows from lithium to potassium [@wikipediaionicradius2026]. The one from the drag in water at 25 °C falls. Computed from the limiting conductivities.
:::

Now be careful with the number itself. By the drag, potassium has 124 pm, which is *less* than the 138 pm of the crystal, although it cannot be smaller with water than without. The law of Stokes is meant for a ball in a smooth liquid. Here the ball is as large as the pieces of the liquid. So the order of the drag radii is worth something, and also the big differences. The last digits are worth nothing. The second surprise, the 26 pm of $\ce{H+}$, is no size at all. It tells you that $\ce{H+}$ does not walk like a ball.

## The same ion with two reasons to move {#sec:mob-two-jobs}

A drop of ink spreads in still water, and nobody pushes it. An ion spreads as well. In S7 and P4 you had a number for this, the diffusion coefficient $D$. Must one measure it again for each ion? Think of what holds back an ion that spreads: the same water, with the same drag. So the two numbers should be one.

::: figure fig:mob-same-ion-two-jobs {fig=p7-01-same-ion-two-jobs width=1}
One tube, two slopes. The concentration of a positive ion falls to the right, so ions spread to the right. The field points to the left and drives them back. When the two streams are equal, nothing changes any more.
:::

::: derivation der:mob-einstein (From walking to spreading) {lean="none: the argument is a balance of two flows; the algebra is short"}
*Set up.* A tube has a positive ion B in it, with more at the left than at the right, and a field that drives it to the left (@fig:mob-same-ion-two-jobs). Wait until nothing changes.

*Two streams.* By Fick's law the ions spread to the right with $-D_\mathrm{B}\,\mathrm{d}c/\mathrm{d}x$ for each area. The field carries $c\,u_\mathrm{B}|E|$ to the left. At rest both are equal:
$$ -D_\mathrm{B}\,\frac{\mathrm{d}c}{\mathrm{d}x} = c\,u_\mathrm{B}|E|. $$

*The same rest, seen from the energy.* At rest the electrochemical potential of @eq:pot-electrochemical is the same at each place. In a thin solution its part from the concentration changes by $RT\,\mathrm{d}\ln c$, and its part from the voltage by $z_\mathrm{B}F\,\mathrm{d}\varphi$. The sum is zero, and $|\mathrm{d}\varphi/\mathrm{d}x| = |E|$, so
$$ -\frac{\mathrm{d}c}{\mathrm{d}x} = \frac{z_\mathrm{B}F}{RT}\,c\,|E|. $$

*Put it in.* Now $c$ and $|E|$ stand on both sides and drop out:
$$ D_\mathrm{B} = \frac{u_\mathrm{B}RT}{|z_\mathrm{B}|F}. $$ {#eq:mob-einstein}
For a negative ion the field points the other way, and with $|z_\mathrm{B}|$ the formula is the same.
:::

This is the relation of Einstein for ions. It turns a resistance into a speed of spreading. For $\ce{K+}$,
$$ D = \frac{\qty{7.72e-8}{} \times \qty{8.314}{} \times \qty{298.15}{}}{\qty{96485}{}} = \qty{1.98e-9}{m^2/s}. $$
Here is the list for the ions that this volume uses, at 25 °C and in endlessly thin solutions.

| Ion | $u$, $10^{-8}$ m²/(V s) | $D$, $10^{-9}$ m²/s | $r$ from the drag, pm |
| --- | --- | --- | --- |
| $\ce{H+}$ | 36.27 | 9.32 | (26) |
| $\ce{OH-}$ | 19.90 | 5.11 | (48) |
| $\ce{Cl-}$ | 7.83 | 2.01 | 122 |
| $\ce{K+}$ | 7.72 | 1.98 | 124 |
| $\ce{NO3-}$ | 7.32 | 1.88 | 131 |
| $\ce{Ag+}$ | 6.58 | 1.69 | 145 |
| $\ce{Na+}$ | 5.28 | 1.36 | 181 |
| $\ce{CH3COO-}$ | 4.23 | 1.09 | 226 |

Remember "a bit more than $10^{-9}$ m²/s" for a common ion. Chapter 9 needs it on each page, for there the ions have to reach an electrode by spreading.

::: check chk:how-fast-and-how-large
1. The mobility of an ion with *two* charges is computed from $\lambda^\circ = 120\times10^{-4}$ S m²/mol. Is the ion faster than $\ce{K+}$?
2. Water at 0 °C has twice the viscosity of water at 25 °C. What do you expect for the speed of $\ce{Na+}$?
3. A field of 1 V/cm acts for one minute on a thin layer of $\ce{K+}$. Which is larger, the drift or the spread?
4. In a crystal $\ce{Li+}$ is smaller than $\ce{Na+}$. Which of them walks faster in water, and why?
:::
