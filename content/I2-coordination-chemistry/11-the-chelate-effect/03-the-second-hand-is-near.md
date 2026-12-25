---
title: The Second Hand Is Near
---

You can explain the chelate effect without the word entropy. Take a dog on a short lead. The dog is free, but it is never far from the post.

## A hand on a cord {#sec:che-tied-arm}

::: figure fig:che-tied-arm {fig=i2-11-tied-arm width=1}
Left, one ammonia holds, and the second place waits for a molecule that swims somewhere in the glass. Right, one hand of en holds, and the second hand hangs on a chain of two carbon atoms, near the place.
:::

The first hand of en takes a place like an ammonia does. Now the second place. If the next ligand is a free ammonia, it has to come by from somewhere in the glass. If it is the other hand of the en, it is already there, 300 or 400 pm away, and it cannot swim off.

For the second place, then, the glass looks full of hands. How full? That can be measured, because constants tell it.

::: example ex:che-first-arm (How strong would the ammonia have to be?)
*The question.* One en holds nickel with two hands, and $\log K = 7.32$. Two ammonia hold it with two hands, and $\log\beta_2 = 5.06$ [@phreeqcllnl2026]. At which concentration of ammonia would the second step be as good as the closing of the ring?

*The idea.* Both begin with one hand on the metal. For the second hand, ammonia offers its concentration $c$, and the en offers whatever is there on the cord. They are equal when $c$ is as large as the ratio of the two constants.

*The number.* $7.32 - 5.06 = 2.26$, and $10^{2.26} = 182$. So 182 mol/L.

*Other tables.* The two other files have 4.89 and 4.76 for the two ammonia. They give 269 and 363 mol/L.

*The size.* Pure water has 55.5 mol/L of water molecules. No glass can hold 180 mol/L of ammonia. The cord does what no solution can.
:::

::: definition def:che-effective-concentration (Effective concentration) {lean="none: a definition, with nothing to prove"}
The **effective concentration** of a hand on a cord is the concentration that free hands of the same kind would need in order to fill the same place equally well. It is measured in mol/L, and it can be larger than any real concentration.
:::

But is it really the *place* that is so full? Let us look with a ruler.

## Where can the hand be? {#sec:che-where}

Hang one end of an en on the metal and let the chain turn round its bonds. The nitrogen at the other end goes round in a space not much larger than the molecule. The rough guess first: one molecule in a ball of 350 pm radius is

$$c = \frac{1}{N_\mathrm{A}\,\tfrac43\pi r^3} = \frac{1}{6.022 \times 10^{23} \times 1.80 \times 10^{-25}\ \mathrm{L}} = 9.2\ \mathrm{mol/L}$$

<!-- chb:allow N007 computed here from the radius and the constant of Avogadro -->

So a ruler gives about 10, and the constants gave about 200. A better picture does not change that much. We let a program throw the chain 600,000 times, and then once more. It knows only the measured lengths, angles of 109.5°, and that a chain can stand in three positions at each bond. It throws away each form in which two atoms sit in each other. Then it counts how often the second nitrogen is at the free place of the metal.

::: figure fig:che-where-hand {fig=i2-11-where-can-the-hand-be width=1}
How far from the metal the second nitrogen is, for chains of two, four and six carbon atoms. The grey band is where it must be to hold. Computed from a model with lengths and angles only, no measurement.
:::

The model says 8 mol/L for a chain of two carbon atoms. Do not trust the digit. When we let the bonds turn a bit more or a bit less, or ask for the place a bit more or less exactly, we get values from 5 to 11. If we ask for a place at 90° with hardly any freedom, it falls below 1, because en is a little short and bites at 82° (@sec:lig-bite). But we get nothing like 200.

Where is the rest? In the heat. The first ring of nickel gives off 7.9 kJ/mol more than the two ammonia of the same file, and 7.9 kJ/mol is a factor of 24. Eight times 24 is about 190.

That this comes out so near to 182 is luck in part, and the model is crude. What you may keep is the size of the two parts: *nearness is worth a solution of about 10 mol/L, and the better nitrogen gives another factor of ten or twenty.*

::: figure fig:che-let-go {fig=i2-11-let-go-and-hold-again width=1}
What happens when a bond opens. Above, an ammonia lets go and is gone. Below, one hand of en lets go, stays near, and most often takes the place again.
:::

Bonds between metal and ligand open now and then, all by themselves. An ammonia that has let go swims away. A hand that has let go hangs at the metal and gets the next chance too. For the whole en to leave, both hands must be open *at the same time*, and that is rare. This is a story about rates, and the constant does not need it. It helps to see why the ring lasts. Chapter 12 is about such times.

## How long may the cord be? {#sec:che-how-long}

If the cord is the reason, its length must matter. Make it longer, and the hand has more space to be elsewhere.

::: figure fig:che-tie-longer {fig=i2-11-tie-it-longer width=1 interactive=tie-it-longer}
The concentration of the second hand at the place, for chains of two to eight carbon atoms, from the model with lengths and angles. The scale is in powers of ten. The dashed line is a free ligand at 1 mol/L.
:::

In the model each carbon atom more costs about a factor of two at first, and with seven the hand is thinner at the place than a free ligand in a solution of 0.3 mol/L. Then the free end of *another* molecule may well be nearer. Chapter 2 showed a crystal in which that is what happens: butane-1,4-diamine takes one silver ion with its left hand and the next silver ion with its right (@sec:lig-rings, [@cod2203000]).

And the real numbers? The best series that we found in a free table is one of acids with two charged ends. Oxalate, malonate, succinate and adipate are $\ce{^{-}O2C-(CH2)_n-CO2^{-}}$ with $n = 0$, 1, 2 and 4, and the rings would have 5, 6, 7 and 9 atoms.

::: figure fig:che-ring-size {fig=i2-11-ring-size-and-strength width=1}
Constants of acids with two arms, against the size of the ring, for calcium, magnesium and nickel, at an ionic strength of 0 [@phreeqcsit2026]. The short lines on the left are acetate, with one arm [@phreeqcminteq2024].
:::

| Ligand | Atoms in the ring | Ca | Mg | Ni |
| --- | --- | --- | --- | --- |
| oxalate | 5 | 3.19 | 3.56 | 5.19 |
| malonate | 6 | 2.43 | 2.86 | 4.39 |
| succinate | 7 | 2.34 | 2.27 | none in the file |
| adipate | 9 | 2.19 | none in the file | none in the file |
| acetate, one arm | no ring | 1.18 | 1.27 | 1.37 |

From five to six the constant falls for all three. After that calcium hardly cares. Now be careful: does calcium hold adipate with a ring of nine atoms? The constant does not say so. Adipate has two charges and acetate has one, and a double charge is held better, ring or no ring. A constant counts complexes. It does not see how they look. For that one needs a crystal or a spectrum.

::: check chk:che-which-ring
@fig:che-check-ring shows four ligands with two nitrogen atoms each. One of them cannot hold one metal with both hands at all. Which one, and why? Put the other three in the order of the ring size.
:::

::: figure fig:che-check-ring {fig=i2-11-check-which-ring width=1}
Four molecules with two hands. Ethane-1,2-diamine, propane-1,3-diamine, butane-1,4-diamine, and 4,4'-bipyridine, a stiff stick with a nitrogen atom at each end.
:::

## The trap in the unit {#sec:che-unit}

Now an objection that you should take seriously. "The chelate effect does not exist. It comes from the unit." There is a point in it.

Look at the constant of the exchange once more. It has $[\ce{NH3}]^6$ above and $[\ce{en}]^3$ below, so three concentrations are left over. A number with mol/L in it, three times, needs a choice: we count in mol/L. If we count in another unit, the number changes.

::: law law:che-unit-is-a-choice (The gain needs its unit) {lean="none: follows in one line from the definition of the constant, checked by the script of the chapter"}
When a reaction sets $n$ more particles free than it binds, its $\Delta G^\circ$ depends on the concentration $c^\circ$ that counts as 1. With another choice $c'$ in place of $c^\circ$ it changes by $n\,RT \ln (c'/c^\circ)$. The heat does not change. All the change falls on the entropy.
:::

::: example ex:che-other-unit (Count in units of pure water)
*The question.* What is left of the 50.6 kJ/mol if 55.5 mol/L counts as 1, the concentration of water in water?

*One particle.* $RT\ln 55.5 = 2.479 \times 4.016 = 9.96$ kJ/mol.

*Three particles.* 29.9 kJ/mol.

*The gain.* $-50.6 + 29.9 = -20.7$ kJ/mol. The heat is still −29.2, so the part of the freedom is now $+8.4$: it works against the chelate.

*The answer.* With this choice the entropy of the nickel case has changed its sign, and nothing in the glass has changed.
:::

::: figure fig:che-trap-unit {fig=i2-11-trap-of-the-unit width=1}
The gain of the nickel exchange against the concentration that counts as 1. The heat is a flat line. Two choices are marked: 1 mol/L, and 55.5 mol/L as in pure water.
:::

So is it all a trick? Ask a question that has no choice in it. *How strong would both solutions have to be until neither wins?* Let the free ammonia and the free en have the same concentration $c$. Then

$$\frac{[\ce{Ni(en)3}]}{[\ce{Ni(NH3)6}]} = 10^{8.87}\,\frac{c^3}{c^6} = \frac{10^{8.87}}{c^3}$$

with $c$ in mol/L. The two are equal when $c^3 = 7.3 \times 10^8$, so $c = 900$ mol/L. This number is the same whatever unit you count in, and no solution on earth is so strong. In each glass that one can fill the chelate wins.

And look at the $c^3$ below the line. When you thin the solution ten times, the lead of the chelate grows a thousand times. At 1 mol/L of each the ratio is 700 million, and at 0.01 mol/L it is $7 \times 10^{14}$. The effect is not a trick of the unit. *Its size at 1 mol/L is a choice, and its growth in thin solutions is a fact.*

That is why it matters for a plant root, for blood and for a washing powder. There all ligands are thin, and a single hand holds nothing.

**Look back.** Three ways to see the same thing: more free particles, a full place at the metal, and a factor that grows when you add water. Try to say in one sentence why these three are one.
