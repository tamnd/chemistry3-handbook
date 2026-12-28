---
title: Pairs that keep the charge
---

Take one sodium ion out of a crystal of salt and put it on the surface. You have made a vacancy (@def:vac-vacancy), and it looks like the smallest fault there is. Now do it a million times, and always with sodium. The surface fills with positive charge, and the inside is left with a million chloride ions too many. Each further ion has to be pulled away from an inside that is more and more negative. This crystal does not go on.

So the crystal pays in pairs. There are two ways to do it, and salt takes one and silver chloride the other.

## Out of the inside, onto the surface {#sec:vac-schottky-pair}

In @fig:vac-take-out a sodium ion goes to the end of an unfinished row on the surface. Then a chloride ion goes the same way. Count afterwards. No ion was lost and none was added. But the crystal now has one more place for sodium and one more place for chloride, for the surface has grown. And inside there are two places that nobody fills.

::: figure fig:vac-take-out {fig=m2-09-take-out-and-put-on-top width=1 interactive=take-out-and-put-on-top}
A pair of ions leaves the inside and builds the surface. In the moving figure the ions go one after the other, and you see the charge of the inside at each step.
:::

::: definition def:vac-schottky (Schottky defect) {lean="none: a definition, with nothing to prove"}
A **Schottky defect** is a set of vacancies on the places of the positive and the negative ions, in the ratio of the formula. The ions that are missing have built more crystal at the surface.
:::

In salt one Schottky defect is a pair: one empty sodium place and one empty chloride place. The two need not be neighbours. In magnesium chloride, $\ce{MgCl2}$, it would be one empty magnesium place and *two* empty chloride places.

Nobody carries an ion through a crystal. An ion beside the surface steps out, the next one steps into the empty place, and the empty place walks inward. Chapter 11 follows this walk.

What does a pair cost? From the conductivity of salt crystals two physicists found 2.12 electronvolts (eV), with an uncertainty of 0.06 [@dreyfus1962]. The electronvolt is a handy unit for a *single* particle. For a *mole* of particles, 1 eV is 96.485 kJ/mol. So the enthalpy of one mole of Schottky pairs in salt is
$$ \Delta H_\mathrm{S} = \qty{2.12}{} \times \qty{96.485}{kJ/mol} = \qty{205}{kJ/mol} . $$
Keep this number. Section 9.3 needs it.

## One step aside {#sec:vac-frenkel-pair}

Silver chloride has the same pattern as salt, but it goes the other way. Here a silver ion leaves its place and stays inside, squeezed in between the others (@fig:vac-frenkel). It sits in the middle of a small cube with four silver ions and four chloride ions at its corners.

::: figure fig:vac-frenkel {fig=m2-09-frenkel-moves-aside width=1}
A silver ion moves aside in silver chloride. Its neighbours make a little room. Right: the small cube, one eighth of the unit cell, with the extra ion in its middle.
:::

::: definition def:vac-frenkel (Frenkel defect) {lean="none: a definition, with nothing to prove"}
A **Frenkel defect** is a vacancy together with an ion of the same kind that sits between the places.
:::

Nothing goes to the surface this time. The number of places stays the same, and so does the number of ions. The charge is right without any partner, because the ion has never left the crystal.

Positive ions are often the ones that move aside, since they are small. But this is no law. In calcium fluoride, $\ce{CaF2}$, it is the *negative* ion that goes [@jacobs1976]. Look at the pattern from Chapter 4 and you see why: the fluoride ions form little cubes, and only every second cube has a calcium ion in it. The other half are empty rooms.

## How do you know which one it is? {#sec:vac-ruler}

You cannot see one empty place among a hundred thousand. But the two defects leave different traces, and a ruler finds them.

A Schottky pair sends two ions to the surface. So the whole crystal grows a little, although its cells do not. A Frenkel pair sends nothing to the surface. If the crystal grows, it is because its cells grow, and by exactly as much.

In 1964 this was tried with silver chloride. The crystal was measured from outside, and at the same temperature X-rays gave the edge of its cell. From −62 °C to 4 degrees below the melting point, both grew alike within 3 parts in 100,000. So there were fewer than 9 Schottky defects for every 100,000 places [@fouchaux1964]. Yet silver chloride conducts well when it is hot, and so it must have many defects. They are Frenkel defects. For silver bromide the same reasoning had pointed to the same answer in 1951 [@berry1951].

## A sign for nothing {#sec:vac-signs}

Chemists write equations, and an equation needs signs. How do you write "nothing"? And what is its charge?

::: figure fig:vac-sign {fig=m2-09-sign-taken-apart width=1}
A sign for a defect answers three questions. Below, three more signs to read aloud.
:::

::: definition def:vac-kroger-vink (Kröger-Vink notation) {lean="none: a convention, with nothing to prove"}
In the **Kröger-Vink notation** each particle in a crystal has a sign with three parts.

- The *letter* says what is there: Na, Cl, Ca, or V for a vacancy.
- The *lower index* says on whose place it is. The place has the name of the ion that belongs there in the perfect crystal. An i stands for a site between the places.
- The *upper index* is the charge against the perfect crystal: a dot $\bullet$ for each positive one, a stroke $\prime$ for each negative one, a cross $\times$ for none.
:::

The letter V has nothing to do with vanadium here. In a crystal that contains vanadium one has to say so.

The upper index is where most people stumble. It is *not* the charge of the particle. It is the difference:
$$ \text{charge in the sign} = \text{charge that is there} - \text{charge that belongs there} . $$ {#eq:vac-charge}

A calcium ion on a sodium place has the charge $+2$, and $+1$ belongs there. The difference is one positive, so the sign is $\mathrm{Ca_{Na}^{\bullet}}$ with *one* dot. A potassium ion on this place makes no difference to the charge: $\mathrm{K_{Na}^{\times}}$. And a sodium ion at home is $\mathrm{Na_{Na}^{\times}}$, although it is as positive as ever.

Now your prediction. You took a sodium ion out. What is there? Nothing, with the charge 0. What belongs there? $+1$. So the empty place counts as $0 - 1 = -1$, and its sign is $\mathrm{V_{Na}^{\prime}}$. In the same way an empty chloride place counts as $0 - (-1) = +1$, and we write $\mathrm{V_{Cl}^{\bullet}}$.

Is this only bookkeeping? No. Take a perfect crystal and add one charge of $-1$ at a sodium place, on top of the ion. The charges at this place then add up to zero, as if the ion were gone (@fig:vac-nothing). So a crystal with an empty place acts on every other charge like a perfect crystal with one negative charge in it. An empty sodium place attracts a calcium ion and an empty chloride place, and it pushes away another one of its own kind.

::: figure fig:vac-nothing {fig=m2-09-charge-of-nothing width=1}
Why nothing counts as minus one. For all other charges the crystal with an empty place is the perfect crystal and one charge of $-1$.
:::

## Three balances {#sec:vac-balances}

With these signs you can write how a defect forms. For the Schottky pair in salt the left side is the perfect crystal, and a 0 stands for it:
$$ 0 \rightarrow \mathrm{V_{Na}^{\prime}} + \mathrm{V_{Cl}^{\bullet}} . $$ {#eq:vac-schottky}
For the Frenkel pair in silver chloride it is
$$ \mathrm{Ag_{Ag}^{\times}} \rightarrow \mathrm{Ag_i^{\bullet}} + \mathrm{V_{Ag}^{\prime}} . $$ {#eq:vac-frenkel}

In a flask you check an equation twice, for atoms and for charge. In a crystal there is a third thing to count, and it comes first.

::: law law:vac-three-balances (Three balances of an equation with defects) {lean="none: the first balance is the definition of a crystal pattern, the others are the conservation of atoms and of charge"}
An equation for defects in a crystal is right only if it passes three checks.

1. *Places.* The places that appear or disappear are in the ratio of the formula. A new place for sodium comes with a new place for chloride. Sites between the places do not count.
2. *Mass.* Each kind of atom is there as often on the left as on the right. A vacancy has no mass.
3. *Charge.* The upper indices have the same sum on both sides.
:::

Why the first one? Because the pattern belongs to the crystal. You can build a longer row or one layer more, but you cannot build a crystal of salt in which there are more places for chloride than for sodium. That would be another crystal.

Try it on @eq:vac-frenkel. Places: one place for silver on the left and one on the right, so none was made. Mass: one Ag on each side. Charge: 0 on the left, $+1 - 1 = 0$ on the right. It passes.

::: example ex:vac-balances (Calcium chloride enters salt)
A little calcium chloride is built into a crystal of salt. The calcium ion takes a sodium place. A first try is
$$ \ce{CaCl2} \rightarrow \mathrm{Ca_{Na}^{\bullet}} + 2\,\mathrm{Cl_{Cl}^{\times}} . $$

*Places.* The right side has one place for sodium and two for chloride. This is not the ratio of salt, 1 to 1. We need one more place for sodium. There is no ion for it, and so it is empty:
$$ \ce{CaCl2} \rightarrow \mathrm{Ca_{Na}^{\bullet}} + \mathrm{V_{Na}^{\prime}} + 2\,\mathrm{Cl_{Cl}^{\times}} . $$ {#eq:vac-calcium}

*Mass.* One Ca and two Cl on each side.

*Charge.* The left side has none. The right side has $+1 - 1 + 0 = 0$.

The first check gave us the vacancy, and the third one confirms it. *Each calcium ion brings one empty sodium place.*
:::

::: figure fig:vac-three-balances {fig=m2-09-three-balances width=1}
The two tries of the example. An equation has to pass all three checks.
:::

Look back at what happened. We put in calcium, and we got *nothing*, in an exact amount. Section 9.4 makes use of it.

One warning. The three balances tell you whether an equation *can* be true. They do not tell you whether it *is*. The equation $\ce{CaCl2} \rightarrow \mathrm{Ca_{Na}^{\bullet}} + \mathrm{Cl_{Cl}^{\times}} + \mathrm{Cl_i^{\prime}}$ passes all three as well. It says that the second chloride ion squeezes in between the others. Only a measurement can decide.

::: figure fig:vac-check-sign {fig=m2-09-check-write-the-sign width=0.75}
One layer of a crystal of salt with four faults.
:::

::: check chk:vac-write-the-sign
1. Write the signs for a, b, c and d in @fig:vac-check-sign.
2. Magnesium oxide has the pattern of salt, with $\ce{Mg^2+}$ and $\ce{O^2-}$. Write the equation for one Schottky pair, and check all three balances.
3. Somebody writes $\mathrm{Na_{Na}^{\times}} \rightarrow \mathrm{Na_i^{\bullet}}$. Which balances fail, and what is missing?
4. In a piece of salt there are 5 empty chloride places and 3 strontium ions on sodium places, and no other defect except empty sodium places. How many of those are there?
:::
