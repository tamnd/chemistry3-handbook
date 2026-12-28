---
title: Twelve shapes of alanine
---

Now back to the cold beam. Two shapes were seen, and twelve stand on the list of the calculation. We go through the case in the order of a real piece of work: draw the shapes, compute their energies, compare with a number that was measured, and only then say what happened.

## One molecule in the gas {#sec:cnf-free-molecule}

In a crystal and in water alanine is a pair of charges. The $\ce{COOH}$ group has given its hydrogen ion to the nitrogen (@sec:ami-two-charges). In the gas there is no neighbour that could hold the two charges, and the hydrogen ion goes back. The free molecule is neutral, $\ce{CH3CH(NH2)COOH}$.

::: figure fig:cnf-gas-crystal {fig=q2-07-gas-shape-is-not-the-crystal width=1}
Alanine in the crystal and in the gas. In the crystal the charges of the neighbours hold the pair of charges. In the gas the molecule is neutral, and its own parts hold each other. Drawing.
:::

So the shape in the gas is not the shape in the crystal, and not the shape in water. A calculation of one molecule without neighbours answers a question about the gas.

What decides the shape of the free molecule? The nitrogen has two hydrogen atoms and a lone pair. The acid group has one hydrogen atom and two oxygen atoms. They can hold each other in two good ways.

::: figure fig:cnf-two-bonds {fig=q2-07-two-bonds-to-hold width=1}
The two shapes that were seen. In shape I both hydrogen atoms of the nitrogen look at the double-bonded oxygen. In shape IIa the hydrogen atom of the acid group looks at the nitrogen. The lengths in ångström are measured [@blanco2004]. The drawn places are from GFN2-xTB, computed here.
:::

In *shape I* the $\ce{NH2}$ group holds the oxygen with two long and weak hydrogen bonds. In *shape IIa* the acid group holds the nitrogen with one short bond. For this it must turn its hydrogen to the side where an acid does not like to have it, and that costs energy. The two shapes pay in different ways for nearly the same gain. Such a balance is hard for a method: it must get two large and different things right to give a small difference.

## Three lists {#sec:cnf-three-lists}

::: figure fig:cnf-shapes {fig=q2-07-shapes-of-alanine width=1}
The nine valleys of GFN2-xTB, sorted by their energy, with their hydrogen bonds as dashed lines. The numbers are those of our list. Computed here.
:::

Our own search had nine different shapes at the end. The study of 2023 has twelve [@barone2023]. Our search did not forget three places. Some shapes come in pairs that differ by a small twist to the left or to the right of a flat arrangement. A tiny hill lies between the two, and one method has this hill and another has not.

In the study itself one of the twelve split into two when it was optimized. The hill in between was so small that the authors count the two as one. This is the answer to the question why there are twelve, and not thirteen: somebody had to decide. **How many shapes a molecule has depends on the method and on a limit that a person sets.**

::: figure fig:cnf-energies {fig=q2-07-energies-of-the-shapes width=1}
The shapes of alanine by two cheap methods, counted from shape I. Orange squares: MMFF94. Teal circles: GFN2-xTB. Both computed here. The triangles are the values of the study of 2023 [@barone2023], where the paper has the same shape.
:::

Look first at the shapes III and I′. They hold themselves in the same way as shape I, with the $\ce{NH2}$ group at an oxygen. Here GFN2-xTB and the study agree within 0.6 kJ/mol. Now look at II and IIa, which have the other kind of bond. The force field puts them 17 kJ/mol *under* shape I. GFN2-xTB puts them 10 and 13 kJ/mol *over* it. The triangles lie near zero.

An error falls away when both shapes have it. Between two different kinds of hydrogen bond it stays. Our own runs with better methods are still to come (@rem:cnf-to-come), so for II and IIa we go on with the study.

The study gives us a scale. Its best energies are 1.2 kJ/mol for shape II and 0.4 kJ/mol *less* than zero for shape IIa: by the energy IIa is the lowest valley. Two of its good methods do not agree about the sign. Then the vibrations come in, and they change the picture.

::: example ex:cnf-eighty (From the energy to the measured share)
*With one of its good methods the study has IIa at 0.35 kJ/mol over I by the energies, and at 2.89 kJ/mol by its Gibbs energies at room temperature. What is the share of I, if only these two shapes are in the gas?*

*With the energy.* $1/(1 + \mathrm e^{-0.35/2.479}) = 54$ percent.

*With the Gibbs energy.* $1/(1 + \mathrm e^{-2.89/2.479}) = 76$ percent.

*The measurement.* The signals of the two shapes gave about 80 percent for I.

*Read it.* The vibrations of the two shapes differ, because one has a short and stiff hydrogen bond. This shifts the balance by 2.5 kJ/mol. For butane we could leave the vibrations out. Between shapes with different hydrogen bonds one cannot.
:::

## Who is it? {#sec:cnf-who}

Energies do not prove which shape is in the beam. For this one needs a fingerprint. A molecule that turns in the gas sends out lines, and their places give three rotational constants (@def:rgd-rotational-constant). They depend on how far the masses lie from the centre, and each shape has its own three.

::: figure fig:cnf-rotation {fig=q2-07-rotation-from-a-shape width=1}
Three rotational constants in MHz for the two shapes that were seen: measured [@blanco2004], computed by the study of 2023 [@barone2023], and computed here with GFN2-xTB. The last column has the largest error of the three.
:::

The study is right to 1.2 percent in all six numbers. The measured constants of the two shapes differ by 2 to 4 percent. So the study can tell them apart.

Our cheap shapes cannot do this. For shape I the largest error of GFN2-xTB is 1.5 percent. For shape IIa it is 3.6 percent, and two wrong shapes of our own list fit the measured numbers better. Shape III has errors of 1.5 percent at most, and number 9 has 2.0. With GFN2-xTB we would have given the measured lines the wrong name. A method that is good enough for a list of places need not be good enough for a fingerprint.

The group in Spain did not stop there. The nucleus of nitrogen splits each line into a small pattern, and the pattern depends on where the $\ce{NH2}$ group points. They also measured alanine with heavier atoms at single places. Each heavy atom shifts the lines by an amount that says how far it is from the centre. So they found the places of the atoms one by one. The calculation gave the names to the lines, and the measurement gave the lengths.

## Where the others went {#sec:cnf-went}

Now we can answer the opening. There are three answers for the ten shapes, and each holds for some of them.

*Too high.* Four of the twelve have the hydrogen atom of the acid group on the far side without a nitrogen to hold it. Their Gibbs energies lie 20 to 25 kJ/mol over shape I. The factor for 20 kJ/mol is $3 \times 10^{-4}$. They are there, and nobody hears them.

*Slid away.* The other six are not so high. At room temperature some of them have several percent. But they do not stay. The beam starts warm, and then it cools within a short time, because the molecules bump into the atoms of a light gas. While the gas is cooling, the shapes still change into each other wherever the pass is low. Each molecule slides into the deepest valley that it can reach over low passes [@barone2023]. By the study five of the six run together into shape I in this way, and the last one runs into IIa.

::: figure fig:cnf-slides {fig=q2-07-third-shape-slides-away width=1}
The turn of the bond between the middle carbon and the acid group, computed here with GFN2-xTB. A molecule in one of the higher valleys gets over the low pass and ends in shape I.
:::

We held this bond at one angle after the other, as in @sec:cnf-held for butane, and let the rest go free. From the valley of the third shape the lowest pass is only 2.0 kJ/mol high, and behind it the curve falls to shape I. The other way round costs 2.9 kJ/mol. These numbers are from a cheap method, and they carry an error of the same size. But a pass of 2, 4 or even 6 kJ/mol is low, and the answer stays the same.

*Held.* Between shape I and shape IIa the hydrogen of the acid group must turn over. This pass is high. In the cold beam nobody gets over it, and so two shapes are left, and not one.

::: example ex:cnf-pass (Low and high passes in the cold)
*How often does a molecule at 100 K cross a pass of 4 kJ/mol, and how often one of 40 kJ/mol?*

*The step.* The formula of Eyring gives $k = (k_\mathrm BT/h)\,\mathrm e^{-E/RT}$ (@law:pas-eyring). At 100 K the first factor is $2.1 \times 10^{12}$ in one second, and $RT = 0.831$ kJ/mol.

*The low pass.* $2.1 \times 10^{12} \times \mathrm e^{-4.81} = 1.7 \times 10^{10}$ in one second.

*The high pass.* $2.1 \times 10^{12} \times \mathrm e^{-48.1} = 3 \times 10^{-9}$ in one second. This is about once in twelve years.

*Read it.* In the beam a millisecond is a long time. The low pass is open, and the high pass is closed.
:::

So nobody was wrong. The calculation gave twelve valleys, and they are valleys. The measurement gave two shapes, and they are the two that are left in the cold. The list of valleys and the list of lines answer two different questions. **To compare them, you need the passes too.**

::: check chk:cnf-alanine
1. @fig:cnf-check-who has the measured constants of an unknown shape and the computed ones of two candidates. Who is it?
2. A beam of a heavier gas cools faster. Would you expect more shapes or fewer?
3. A paper computes the shape of alanine in the gas and says that proteins have this shape. What do you say?
:::

::: figure fig:cnf-check-who {fig=q2-07-check-who-is-it width=1}
For question 1 of @chk:cnf-alanine. One measured line and two computed lines, in MHz.
:::
