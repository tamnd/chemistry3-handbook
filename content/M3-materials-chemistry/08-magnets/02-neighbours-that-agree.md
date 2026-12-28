---
title: Neighbours that agree
---

Take a crystal with single electrons on each atom. As a rule its moments point anywhere, and warmth turns them about all the time. In iron it is different. Without any field from outside, tens of thousands of atoms in a row point the same way. Who gives the order?

## Agree or disagree {#sec:dom-agree-or-disagree}

Two neighbours have two choices. They can point the same way, or they can point against each other. Which one costs less depends on the atoms and on what lies between them.

::: definition def:dom-ferromagnetism (Ferromagnetism) {lean="none: a definition, with nothing to prove"}
A solid shows **ferromagnetism** when the moments of its atoms line up in the same direction without any field from outside.
:::

Iron, cobalt and nickel do this at room temperature. Many oxides do the opposite: in MnO each moment has neighbours that point against it, and nothing is left. The ferrites stand between, with two groups that point against each other and are not equal.

::: figure fig:dom-agree-or-disagree {fig=m3-08-agree-or-disagree width=1}
Three kinds of order. All agree, as in iron. Neighbours cancel, as in MnO. Two groups are not equal and a rest stays, as in a ferrite.
:::

## Not by magnetism {#sec:dom-not-by-magnetism}

The first idea of almost everybody is this. Atoms are small magnets, and small magnets pull each other into line. It is a good idea, since you can test it with a number. We know the moment of an atom of iron and its distance to the next one.

::: example ex:dom-not-by-magnetism (Two atoms as two small magnets)
*Question.* Two atoms of iron sit side by side at 248.2 pm, one behind the other in the direction of their moments. How much energy holds them in line, if they are nothing but small magnets?

*The rule.* Two small magnets with moment $m$ at the distance $r$, one behind the other, have the energy
$$ U = \frac{\mu_0m^2}{2\pi r^3}. $$

*The numbers.* With $m = 2.17\,\mu_\mathrm{B} = \qty{2.01e-23}{J/T}$ this gives $U = \qty{5.3e-24}{J}$. Divide by $k_\mathrm{B}$, and it is the warmth of 0.4 K.

*Compare.* Iron keeps its order up to 1043 K. The magnetism of the atoms is weaker than this by a factor of 2700.

*Look back.* An atom has eight near neighbours and many far ones. Even if all of them helped, a factor of ten or twenty would not close a gap of 2700. The idea is dead.
:::

::: figure fig:dom-two-forces-compared {fig=m3-08-two-forces-compared width=1}
Three energies as temperatures, on a line of powers of ten. If atoms were nothing but small magnets, iron would keep its order only below one kelvin, far colder than liquid air.
:::

So magnetism does not make the magnet. What does?

## The forces between charges {#sec:dom-push-of-charges}

The answer has two parts, and you know both. The first is the ordinary push between electrons, which all carry a negative charge. The second is the rule of Pauli: two electrons with the same spin are never at the same place.

Put them together. Two electrons with the same spin keep out of each other's way. Turn one of the spins, and this care for distance is lost. So the clouds of the two electrons have another shape, and all the electric energies between electrons and nuclei change with it. The energy of two electrons depends on their spins, although no magnetic force appears anywhere. This difference comes from exchange (@eq:spi-exchange-integral). In a helium atom with one lifted electron it is measured as 0.80 eV, and equal spins win. Volume Q1 follows this energy part by part (@ex:spi-helium-pair), and there the common short story, "they push each other less", turns out to be too short.

Between neighbours in a solid there is a second player. Electrons with the same spin need different orbitals, and this can cost energy. In most solids this price wins, and neighbours pair up or point against each other. In iron, cobalt and nickel the gain wins. How this comes out cannot be seen from the periodic table with bare eyes. It has to be computed or measured.

What you should keep is the size. Exchange comes from the electric forces between charges, which hold matter together. Magnetism between atoms is a whisper beside it. For iron the gain for one atom is of the size $k_\mathrm{B}T_\mathrm{C}$, about $\qty{1.4e-20}{J}$ or 9 kJ/mol. That is less than a tenth of a chemical bond, and thousands of times more than the whisper.

Exchange has a short arm. An atom feels its near neighbours and hardly anybody else. The whisper has a long arm: it gets weaker with distance, but all the atoms of a large piece add up. Remember these two arms. The next section is about the fight between them.

## When it gets too hot {#sec:dom-too-hot}

Warmth shakes the moments. With each step in temperature some more of them stray, and the sum of all gets smaller. At first the loss is small, because each atom that strays is held by eight that do not. But when many stray, the neighbours no longer hold anybody. So the order breaks down faster and faster, and at one temperature it is gone.

::: law law:dom-curie (Curie temperature) {lean="none: a rule from measurements; the model of the next figure shows it and does not prove it"}
Each ferromagnet has a Curie temperature $T_\mathrm{C}$. Below it the moments of neighbours line up without a field. Above it this order is gone, and the solid is pulled only weakly by a magnet. On cooling, the order comes back.
:::

| Solid | $T_\mathrm{C}$ in K | in °C |
| --- | ---: | ---: |
| Cobalt | 1400 | 1127 |
| Iron | 1043 | 770 |
| SmCo₅ | 1020 | 747 |
| Ferrite, BaFe₁₂O₁₉ | 742 | 469 |
| Nickel | 631 | 358 |
| Nd₂Fe₁₄B | 585 | 312 |

The values for the metals are from [@jones2022], the others from [@skomski2001].

A small model shows the shape of the loss. Let each moment have two directions only, up or down. And let each one feel the average of all the others, as if the whole crystal were its neighbour. If the share of order is $m$, with $m=1$ for complete order, the model says
$$ m = \tanh\!\left(\frac{m\,T_\mathrm{C}}{T}\right). $$

::: figure fig:dom-heat-against-order {fig=m3-08-heat-against-order width=1 interactive=heat-against-order}
Share of order against temperature in the model. Both axes are shares, so one curve serves all solids. Two measured points stand beside it.
:::

The model is right about the main thing. There is one sharp temperature, and the curve falls down to it like the edge of a cliff. At 61 percent of $T_\mathrm{C}$ still 90 percent of the order is there. At 91 percent of $T_\mathrm{C}$ it is half.

It is wrong about the details. For iron at 21 °C the model gives 0.998. The measured share is $218.0/221.7 = 0.983$ [@jones2022; @danan1968]. For nickel it gives 0.969, and measured is 0.943. In a real crystal many neighbours can lean a little together, like grass in the wind. This costs less than turning a single one, and the model does not know it.

Iron does not melt at 770 °C. Its atoms sit where they were. Only the agreement is lost.

::: figure fig:dom-check-hot-magnet {fig=m3-08-check-hot-magnet width=1}
For the second question below. The model curve for four solids. The dashed line marks 500 °C.
:::

::: check chk:neighbours-that-agree
1. Two magnets on a table pull each other strongly over some centimetres. Two atoms of iron pull each other as magnets with next to nothing. Why is this no contradiction?
2. A sensor must work at 500 °C. In @fig:dom-check-hot-magnet, which of the four solids can still be a magnet there? Which of them has more than half of its order?
3. Gadolinium has $T_\mathrm{C} = 293$ K, which is 20 °C [@wikipediacurietemperature2026]. What does a piece of it do beside a magnet in a cold cellar, and what on a hot day?
:::
