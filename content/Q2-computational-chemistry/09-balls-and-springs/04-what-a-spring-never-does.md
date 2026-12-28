---
title: What a spring never does
---

Pull the two atoms of a hydrogen molecule apart. At first they pull back, stronger and stronger. Then, somewhere, the bond gives up, and two free atoms are left. What does a spring do in the same test?

## No bond breaks {#sec:spr-no-break}

At the floor the two curves of @fig:spr-no-break are one. The bond has its valley at 74 pm, and the spring has $k_r = 0.173$ kJ/mol for each square picometre. At twice the length the computed curve is at 272 kJ/mol. It flattens and comes to rest at 454, and there the bond is broken. The spring is at 953 kJ/mol and goes on climbing.

::: figure fig:spr-no-break {fig=q2-09-spring-that-cannot-break width=1}
The energy of two hydrogen atoms against their distance. Open circles: computed with all configurations in the set aug-cc-pVTZ, from Q1, Chapter 14. Orange line: the spring that has the same valley floor.
:::

*A spring has no place where it ends.* However far you pull, there is always a force that brings the two back. So a program with @eq:spr-terms never breaks a bond. It does not matter how hot you make the box or how long you wait.

It never makes one either. The list of bonds is written down before the run begins. If two atoms meet that would form a bond in the world, the program treats them as a far pair, and they bounce.

::: remark rem:spr-reactive (Can one not repair this?)
One can write a curve that flattens, in place of the spring. Then this one bond can break. But when a bond breaks, much else changes: the angles beside it, the charges, the twists. All these constants would have to know about it. There are force fields that try this, and there are others that learn all of it from calculations. The end of this section has a picture of the second way.
:::

## No charge moves {#sec:spr-no-charge}

The charges stand in the table, too. When acetic acid meets ammonia, a proton can go over, and two charged molecules are left. In the force field the proton cannot go, for its bond is a spring. And the charges stay what they were in the table.

A smaller change is also missing. When a water molecule comes near a charge, its electrons move a little towards it. The dipole moment grows. In @sec:spr-charges the makers of the water model put a mean value for this into the charges. The mean is right for a molecule in the middle of the liquid. It is less right at the surface, and wrong for a molecule by itself.

## No new kind of atom {#sec:spr-kinds}

The force field asks you a question before it begins: what kind of atom is this? For it, carbon is not carbon.

MMFF94 has 95 numbered kinds of atoms [@tosco2014]. The carbon atom of methane is kind 1. The one in a double bond is kind 2, and in a benzene ring it is kind 37 (@fig:spr-kinds). Each kind has its own springs. This is sensible, because a bond of ethyne is much shorter than one of ethane. But it means two things. An atom keeps its kind during the whole run. And an atom that fits no kind has no constants. Then a good program stops. A bad one takes the constants of a kind that looks similar, and says nothing.

::: figure fig:spr-kinds {fig=q2-09-kinds-of-one-atom width=1}
Five molecules, and the kind that MMFF94 gives to their carbon atoms in the program RDKit.
:::

## Fitted here, used there {#sec:spr-outside}

Even for butane a force field can leave the ground on which it stands.

Here we did a fit on one half of the curve, to seven points 15° apart (@fig:spr-outside). Inside the strip the error is 0.05 kJ/mol. This is five times better than the fit to the whole curve. Then we went to the other half. At 0° the three cosines say 13.2 kJ/mol, and the program has 20.7. The gauche valley at 60° is 0.7 kJ/mol above anti, instead of 2.9.

::: figure fig:spr-outside {fig=q2-09-fitted-here-used-there width=1}
Three cosines, fitted only to the points between 90° and 180° (red strip), and used from 0° to 90°. Open circles: the points of GFN2-xTB.
:::

*A small error where you fitted says nothing about the error elsewhere.* So the first question to a force field is this one: what was it fitted to?

- The charges of one well-known force field for proteins come from Hartree-Fock calculations with the set 6-31G*. Its far pairs were set by simulations of liquids, and its springs by measured waves and structures [@cornell1995].
- Another one took its twists from Hartree-Fock curves of more than 50 molecules and ions. Its far pairs were set by 34 pure liquids. Their densities and heats of vaporization come out with a mean error of 2 % [@jorgensen1996].

So the second one is a good first choice for the density of a liquid like the 34. For a metal in a solution, the paper gives you no reason to trust it.

## How far to trust it {#sec:spr-trust}

Now a test with numbers. Butane and cyclohexane were measured, and we have computed both. @fig:spr-disagree has the curves of butane.

::: figure fig:spr-disagree {fig=q2-09-where-shapes-disagree width=1}
Butane by the force field MMFF94, by GFN2-xTB, and the curve that others fitted to the measured light of the gas (O1, Chapter 5).
:::

| kJ/mol above anti | 0° | gauche | 120° |
| --- | ---: | ---: | ---: |
| from measurements | 16.6 | 2.8 | 15.2 |
| MMFF94 | 21.8 | 3.3 | 16.6 |
| GFN2-xTB | 20.7 | 2.5 | 10.7 |

Table: Two hills and a valley of butane.

Neither program wins everywhere. Both have the gauche valley within 0.5 kJ/mol. Both make the hill at 0° too high by 4 or 5. At 120° the force field is only 1.4 too high, and GFN2-xTB is 4.5 too low. This is worth a second look: *a method with electrons is not better than one without them in each case.* MMFF94 has constants for the twist of this same chain. GFN2-xTB has to serve all elements up to radon with one set of rules [@bannwarth2019].

For cyclohexane (@fig:spr-rings) the two programs agree with O1 to 4 kJ/mol. All three put the chair lowest and the boat highest. If your question is which shape wins, this is enough. If you want the share of a shape at 300 K, it may not be, because 2.5 kJ/mol change a share by a factor of 2.7.

::: figure fig:spr-rings {fig=q2-09-chair-by-two-roads width=1}
Cyclohexane: the energy of the twist form and of the boat above the chair by MMFF94 and GFN2-xTB, beside the values that O1, Chapter 5 uses.
:::

## A field that learns {#sec:spr-learning}

What if the formula had not twenty constants for a molecule, but a hundred thousand? Then it could follow a surface with electrons much more closely. Nobody can choose so many constants by hand. A program can match them to thousands of computed shapes. Such a formula is a force field too, because it gives an energy for places. Its price lies between those of B3LYP and MMFF94, and Q10 has the numbers.

@fig:spr-learning shows the part that is easy to forget, station 4. A learned field is a fit like all others, and it can leave its ground like the three cosines of @fig:spr-outside. So a careful run asks at each step if the shape is like those that went in. Q10 tells how one asks this.

::: figure fig:spr-learning {fig=q2-09-field-from-learning width=1 interactive=field-from-learning}
The round trip of a force field that learns, drawn. On the web page you go through it station by station.
:::

::: check chk:spr-use
@fig:spr-check-use has six tasks for a force field of the kind in this chapter.

1. For which of them can you take one?
2. For each of the others: which sentence of this section forbids it?
:::

::: figure fig:spr-check-use {fig=q2-09-check-may-i-use-it width=1}
Six tasks.
:::
