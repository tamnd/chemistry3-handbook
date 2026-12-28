---
title: A Matchmaker for Hydrogen
---

Hydrogen and ethene are both gases that burn extremely easily [@pubchem2026]. Together they have a good reason to react, and it is a reaction without fire: ethane has less energy than the two, by 136 kJ for each mole (@sec:which-alkene-is-lower). And yet it does not happen.

## Years in one bottle {#sec:hyg-years}

::: figure fig:hyg-wait {fig=i3-10-hydrogen-and-alkene-wait width=1}
Hydrogen and ethene in one box. The molecules hit each other all the time, and nothing comes of it.
:::

Ethene and hydrogen can stand in one bottle for years (@sec:alk-hydrogen). In every second each molecule is hit billions of times. With few exceptions, hydrogen does nothing to compounds of carbon when no metal is there [@wikipediahydrogenationpage2026].

You can turn this "nothing" into a number. It is a poor number, a limit, and still it tells something.

::: example ex:hyg-how-high-at-least (How high is the wall at least?)
*The question.* Suppose the bottle stands for ten years at 25 °C, and after this less than one molecule of ethene in a hundred has become ethane. How high is the wall at least? And how high is the wall for one rhodium atom that does 700 turns in an hour?

*The bottle.* Ten years are $3.16 \times 10^8$ s. One in a hundred in this time means a rate of less than
$$\frac{0.01}{3.16 \times 10^8\ \mathrm{s}} = 3.2 \times 10^{-11}\ \mathrm{s^{-1}}.$$

*From the rate to a height.* The equation of Eyring (@eq:pas-eyring) has the factor $k_\mathrm{B}T/h = 6.2 \times 10^{12}\ \mathrm{s^{-1}}$ at 25 °C, and $RT = 2.479$ kJ/mol. So the height is at least
$$2.479 \times \ln\frac{6.2 \times 10^{12}}{3.2 \times 10^{-11}} = 2.479 \times 53.6 = 133\ \mathrm{kJ/mol}.$$

*The rhodium.* 700 turns in an hour are 0.19 in a second. This gives $2.479 \times \ln(6.2 \times 10^{12}/0.19) = 77$ kJ/mol.

*Look back.* The first number is a floor and not a result. The bottle could be calm for a hundred years and the wall 6 kJ/mol higher, and we would not know. The second one is the height that *one turn* feels, seen from the place where the metal waits. The metal saves at least 56 kJ/mol. That is a factor of more than a billion in the speed.
:::

::: figure fig:hyg-wall {fig=i3-10-wall-without-a-metal width=1}
One hill without a metal and a path of several low hills with one. The shape is a sketch. The two heights are those of the example, and the left one is only a lower limit. They are Gibbs energies, and the 136 kJ/mol on the way down are heat, so do not subtract one from the other.
:::

## Why they do not meet {#sec:hyg-why-not}

Hydrogen has one pair of electrons, and it sits in the cloud between the two atoms. The alkene has a pair to offer, too, in its flat cloud. So the two meet with full hands, and neither has a place that is empty and low. For a direct exchange both hydrogen atoms would have to touch both carbon atoms at the same moment. Then full clouds lie on full clouds, and this is the high wall. The language of orbitals has a short name for it, and O3 tells why some such meetings are allowed and others not.

A matchmaker needs two talents for this pair. He has to take hydrogen apart, and he has to hold the alkene close to it. A metal has both. It has clouds with electrons, and it can push them into the empty cloud of $\ce{H2}$, which breaks the pair. And it has empty clouds, into which the alkene can put its electrons (@sec:hap-gives).

But all this needs room.

## Two places side by side {#sec:hyg-two-places}

::: figure fig:hyg-places {fig=i3-10-two-places-needed width=1}
What the metal must have to offer. The squares □ are empty places (@def:ctn-empty-place). They must be neighbours, because hydrogen moves over to the alkene only from the side.
:::

Look at the count and it is plain. A complex with 18 electrons is full. If hydrogen shall come as two atoms, the metal needs 2 electrons fewer, that is, at most 16. If the alkene shall come as well, it needs 14. A catalyst for this reaction has to get down to 14 electrons at some moment, or it has to give something away in between.

There is a second condition, and a count does not show it. The hydrogen atom and the alkene must be *neighbours*. If they sit on opposite sides of the metal, they are as far apart as two places can be, and nothing can go over from one to the other.

Now look at the red complex. Rhodium stands in the middle of a square, with one chlorine and three phosphines round it. It has 16 electrons. A flat square of a metal with eight d electrons is content with 16 (@sec:ctn-square). Above and below the square there would be room, but the three phosphines are large. They crowd each other so much that the square is bent.

::: figure fig:hyg-red-complex {fig=i3-10-rhodium-with-three-phosphines width=1 interactive=rhodium-with-three-phosphines}
The complex in space, without the hydrogen atoms. You see the iridium partner, from the record of a crystal in the public domain [@cod4102955]. The rhodium complex has the same build, and its paper calls the two forms of the crystals alike [@goodman2010rhodium].
:::

In crystals of the rhodium complex the two phosphines that stand opposite each other are 233 and 232 pm away from the metal. The third one, opposite chlorine, is nearer, 221 pm [@zaichenko2026]. A phosphine loosens the neighbour that stands opposite it, and chlorine does so much less. Hold on to this small fact. It foretells which phosphine will leave: one of the two that are held less well. And this was found, too. In the liquid the phosphine that leaves is always one of the two beside chlorine, never the one opposite it [@goodman2010rhodium].

::: check chk:hyg-who-needs-what
Four complexes stand in @fig:hyg-check-places. For each one say what it can take in at once: hydrogen as two atoms, an alkene, both, or nothing. Which one would have to send somebody away first?

::: figure fig:hyg-check-places {fig=i3-10-check-who-needs-what width=1}
Four complexes with their counts. L is a phosphine.
:::
:::

One thing follows, and it is odd. To become a catalyst, this complex has to lose a part of itself. That is the seed of the answer to the opening question. We will let it grow.
