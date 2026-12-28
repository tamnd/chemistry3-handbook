---
title: The umbrella
---

Now a real molecule. Ammonia has four atoms, so its land has $3 \times 4 - 6 = 6$ directions, and nobody can draw that. But for the question of the first page one number does nearly all the work.

## One number is enough {#sec:sad-one-number}

Lay the three hydrogen atoms on a table. The nitrogen atom hangs over the middle of their triangle, at the height $h$. For $h$ near 38 pm you have the usual ammonia. For $h$ = 0 all four atoms lie on the table. For $h$ near −38 pm the nitrogen atom hangs *under* the table, and you have the umbrella after its turn. At each height a program looks for the best N-H length and prints the energy (@fig:sad-umbrella-curve).

::: figure fig:sad-umbrella-curve {fig=q2-05-umbrella-curve width=1}
The energy of ammonia at each height $h$ of the nitrogen atom, over the energy of the valley. Open circles: computed here, by B3LYP-D4/def2-TZVP. The line goes through them.
:::

Two valleys and one pass. You could find the pass by looking for the highest point of this line, but you do not need the line at all. Turn the picture upside down. The left half and the right half change places, and nothing else happens. A molecule and its mirror image have the same energy, so the curve must be the same on both sides. And now ask how a smooth curve can go through the middle.

::: law law:sad-flat (No slope in the mirror) {lean="none: for a smooth curve this is one line, given below the law"}
If the energy is the same for $h$ and for $-h$, the slope at $h = 0$ is zero:
$$ E(h) = E(-h) \quad\Longrightarrow\quad \Big(\frac{\mathrm dE}{\mathrm dh}\Big)_{h=0} = 0 . $$ {#eq:sad-flat}
The law does not say if the flat place is a hill or a hollow.
:::

The proof is one line. If the curve went up to the right with some slope, its mirror image would have to go up to the *left* with the same slope. At $h = 0$ both must be true at once, and only the slope zero does it.

So the symmetry gives us the pass for nothing. Start an ordinary optimizer, one that only goes downhill, with a *flat* molecule. No force points out of the plane. The program can make the bonds longer or shorter, and that is all. It ends on the lowest flat shape, and this is the pass (@fig:sad-flat-start).

::: figure fig:sad-flat-start {fig=q2-05-flat-start-stays-flat width=1}
Two starts of the same optimizer, by B3LYP-D4/def2-TZVP. The one in the plane settles on the pass. The other one began 3 pm over the plane, 3 % of the length of a bond. Its first steps are too long, and it climbs past the valley to 59 pm. Then it comes back and ends at 37 pm, in a valley.
:::

It is the same thing that annoyed us with the straight water molecule (@sec:min-straight-water). There the program got stuck on a hill, and here we send it there on purpose. The trick is old, and it costs almost nothing. It works for each reaction in which start and product are mirror images of each other.

::: figure fig:sad-umbrella-moves {fig=q2-05-umbrella-moves width=1 interactive=umbrella-moves}
Pull the nitrogen atom through the plane. The ball on the curve goes with it. On a screen you move the height and turn the molecule, and you read the energy and the angle between two bonds.
:::

## The one wave {#sec:sad-one-wave}

Is it a pass? You know what to do: read the list. For the bent shape the program prints six numbers without a minus. For the flat one it prints {{FLAT_I}}i and five others (@fig:sad-arrows).

::: figure fig:sad-arrows {fig=q2-05-arrows-of-the-one-wave width=1}
The motion that belongs to the number with the i, and the list of flat ammonia by B3LYP-D4/def2-TZVP. The length of the arrows is computed too.
:::

A list also comes with a *motion* for each number: an arrow for each atom. Look at the arrows of {{FLAT_I}}i. The nitrogen atom goes up and the three hydrogen atoms go down. That is the umbrella, and no bond breaks. If the arrows had shown a hydrogen atom that leaves, we would have found some other pass.

::: example ex:sad-arrows (Why does the nitrogen atom move so little?)
*In the picture the arrow at nitrogen is short, about a fifth of the others. Is this a property of the bond?*

*No, it is only the balance.* In this motion the molecule as a whole stays where it is. So mass times way must be the same up and down:
$$ 14.003 \times s_\mathrm{N} = 3 \times 1.008 \times s_\mathrm{H}, \qquad \frac{s_\mathrm{N}}{s_\mathrm{H}} = \frac{3.024}{14.003} = 0.216 . $$

*The moving mass.* For the height $h$ between the two parties counts
$$ \mu = \frac{3.024 \times 14.003}{3.024 + 14.003} = 2.49\ \text{u}. $$

*Check the bend.* The program printed {{FLAT_I}}i. With @eq:sad-wave the curvature must be $b = -2.49 \times ({{FLAT_I}}/5140.5)^2 = {{FLAT_B}}\ E_\mathrm{h}/\text{bohr}^2$. The curve of @fig:sad-umbrella-curve is the same method, and its bend at $h = 0$ is {{CURVE_B}}. The two agree, and they come from two different calculations.

*Compare.* Put three deuterium atoms in place of hydrogen. The land does not change at all, and the number falls to {{HEAVY_I}}i. An imaginary wave is about the land *and* about the masses.
:::

So chemists speak of the umbrella of ammonia, and it is mostly the cloth that moves and not the tip.

## How high? {#sec:sad-how-high}

::: example ex:sad-ammonia (The height of the pass, step by step)
*How much energy does the umbrella need for its turn, by B3LYP/cc-pVTZ?*

*The valley.* The optimizer ends at {{BENT_R}} pm and {{BENT_A}}°, with $E$ = {{BENT_E}} $E_\mathrm{h}$.

*The pass.* From a flat start it ends at {{FLAT_R}} pm, with $E$ = {{FLAT_E}} $E_\mathrm{h}$. The bonds are {{SHORTER}} pm shorter now. Three pairs of electrons lie in the plane at 120° and leave each other in peace, and the lone pair stands on both sides of it.

*The difference.*
$$ \Delta^\ddagger E = E(\text{pass}) - E(\text{valley}) = {{DIFF_E}}\ E_\mathrm{h} = {{B3_TZ}}\ \text{kJ/mol}. $$
The double dagger ‡ marks a pass. The energy is for nuclei that stand still, so there is no zero-point energy in it.

*Compare.* The best computed value that we found is 21.1 kJ/mol (@sec:sad-barrier-is-not-the-line). Our error is computed minus reference, {{B3_TZ_ERR}} kJ/mol.
:::

A small error, for a small calculation. Were we good, or only lucky? The way to find out is to change one thing at a time. We did the same sum by five methods and with seven sets of functions (@fig:sad-barrier-sets).

::: figure fig:sad-barrier-sets {fig=q2-05-barrier-by-sets width=1}
The height of the pass of ammonia, for nuclei at rest. Open circles: computed here, each with the best shape of the same method and set. Dashed line and triangle: the best value, computed by others [@klopper2001].
:::

| Set | HF | PBE | B3LYP | MP2 | CCSD(T) |
| --- | ---: | ---: | ---: | ---: | ---: |
{{SETS_TABLE}}

Table: Height of the pass of ammonia in kJ/mol. The reference is 21.1.

Read the figure from left to right. The first three sets have no d functions on nitrogen, and their answers are wild. {{NO_D}} A small set cannot be excused with "small sets give small errors".

Why does this one molecule react so strongly? In the flat shape the lone pair is a clean p orbital, half above and half below the plane. A small set can draw that. In the bent shape the lone pair has to lean to one side and the bonds to the other. For this the p orbital must be bent, and the d functions are the tool for it (@sec:lev-recipes). Take them away, and the *bent* shape is drawn badly, so its energy is too high. The valley rises and the pass stays. Then the pass seems low. STO-3G is a different case. It has only one function for each orbital of the shell, so it draws both shapes badly, and the difference of two large errors can have either sign.

::: law law:sad-both-shapes (Two shapes, one tool) {lean="none: a rule of experience for differences of energies"}
The height of a pass is a difference. It is good if the method and the set describe the valley and the pass *equally well*. If one of the two needs something that the set does not have, the error goes into the difference with its full size.
:::

From cc-pVTZ on the columns come together. We left the two dear methods out in the last row, to save hours. {{WITH_D}}

## The mountain is not the line {#sec:sad-barrier-is-not-the-line}

You would like to compare the number with an experiment. Look into books for "the inversion barrier of ammonia", and you will find 21 kJ/mol in one and 24 or 25 in the next [@wikipedianitrogeninversion2026; @wikipediaammonia2026]. Who is wrong?

Nobody, perhaps. They answer two different questions. The best calculation that we found gives 1767 ± 12 cm⁻¹ for nuclei at rest, and this is 21.1 kJ/mol [@klopper2001]. A second group came to 1774 cm⁻¹ on a different way [@marquardt2013]. The same paper of 2001 has a second number, 2021 ± 20 cm⁻¹ or 24.2 kJ/mol. It belongs to a curve for the umbrella motion *by itself*. While the nitrogen atom goes through the plane, the other five motions go on. Taken together, their zero-point energy is larger in the flat shape. That puts 244 cm⁻¹ on top of the hill.

So when you read a height, ask: does it have the vibrations in it, yes or no?

And what does an instrument see? Not the height. No spectrum has a line with this number. It shows the steps between *levels* (@fig:sad-not-the-line). The nitrogen atom has two valleys, so its levels come in pairs. The wall between them is not thick, and the atom goes through it (@sec:nmd-umbrella).

::: figure fig:sad-not-the-line {fig=q2-05-barrier-is-not-the-line width=1}
The curve of ammonia by B3LYP-D4/def2-TZVP and the four lowest levels of the umbrella motion on it. We computed the levels for this one motion only and left all others out.
:::

| | Computed here | Measured |
| --- | ---: | ---: |
| width of the lowest pair, cm⁻¹ | {{LEV_01}} | 0.79 |
| width of the next pair, cm⁻¹ | {{LEV_23}} | 36 |
| the two lines, cm⁻¹ | {{LINE_A}} and {{LINE_B}} | 931.7 and 968.3 |

Table: The levels from one curve against the spectrum. The measured numbers are those of Volume P5 (@sec:nmd-umbrella).

{{LEVELS_WORDS}} So nobody has *measured* the mountain. People measure the levels, they compute a curve, and they bend the curve until its levels fit. A book that says "measured barrier" has left out one step of the story.

::: misconception mis:sad-barrier-is-measured (The barrier is read off the spectrum)
"The umbrella line of ammonia is at 950 cm⁻¹, so the barrier is 950 cm⁻¹, or 11 kJ/mol." The mind sees a hill and a jump and puts them together. But the line is the way from one level to the next one, and the hill is twice as high (@fig:sad-not-the-line). A molecule in the second pair has only about two thirds of the height, and it still gets to the other side, because it goes through the wall. We know of no study about this idea. Before you compare a height with a line, draw both into one picture (@sec:sad-barrier-is-not-the-line).
:::

::: check chk:sad-umbrella
1. Three motions of flat ammonia are drawn in @fig:sad-check-motion. Which one has the number with the i?
2. Someone starts the optimizer with a flat molecule of $\ce{BH3}$. It ends flat, and the list has no minus. What does @law:sad-flat say, and what does it not say?
3. By one method the flat ammonia comes out *lower* than each bent one. What will its list of waves look like?
4. A paper gives 24.2 kJ/mol for ammonia, and your program gives 21.0. Is your method 3 kJ/mol wrong?
:::

::: figure fig:sad-check-motion {fig=q2-05-check-which-motion width=1}
Three motions of flat ammonia, by B3LYP-D4/def2-TZVP. The red arrows show where each atom goes.
:::
