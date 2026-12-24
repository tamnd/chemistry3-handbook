---
title: A Carbon That Is Poor
---

Why should two atoms with a double bond be more special than two other atoms with a double bond? Ethene has one too, $\ce{H2C=CH2}$. Methanal is the same molecule with one $\ce{CH2}$ taken out and an O put in. Hold the two against each other, and you find what the oxygen atom changes.

## One side is rich {#sec:mov-rich-side}

Oxygen holds shared electrons closer to itself than carbon does. In C=O there are two shared pairs, so it has two pairs to pull at. The oxygen side becomes rich in electrons, and the carbon side becomes poor. @fig:mov-charge shows this as a map.

::: figure fig:mov-charge {fig=o2-01-charge-on-methanal width=1}
Methanal with a map of its charge. Red with a minus is rich in electrons, and blue with a plus is poor. The map is a model with two charges in it, and the text below computes them.
:::

Can we say *how* poor? A molecule with a rich end and a poor end has a dipole moment. You know it from P1, where it was charge times distance (@eq:sha-dipole). The dipole moment of methanal has been measured in the gas. It is 2.33 D, with an uncertainty of about 1 % [@nelson1967]. Ethene has none, because its two ends are the same. We turn the number round and ask for the charge.

::: derivation der:mov-charge-from-dipole (From a dipole to a charge) {lean="none: an estimate from a model with two points"}
Suppose that all the charge of the molecule sits in two points, $+q$ at the nucleus of carbon and $-q$ at the nucleus of oxygen. The distance between them is the length $d$ of the bond. Then the dipole moment is
$$ \mu = q\,d, $$
and so
$$ q = \frac{\mu}{d}. $$ {#eq:mov-charge}
With $\mu$ in debye and $d$ in ångström it is useful to know one number. Two whole elementary charges, one plus and one minus, at a distance of 1 Å have the dipole moment 4.80 D. So the charge as a part of the elementary charge $e$ is
$$ \frac{q}{e} = \frac{\mu/\mathrm{D}}{\qty{4.80}{} \times d/\text{Å}}. $$ {#eq:mov-charge-in-e}
*Limit.* A molecule is a cloud and not two points. The number says how large two charges would have to be to give the same dipole moment. It is a size, and it does not say that an electron is missing in part.
:::

@fig:mov-two-points shows the picture behind it, and the example does the arithmetic.

::: figure fig:mov-two-points {fig=o2-01-two-points-and-a-length width=1}
The model with two points. Above, a whole charge at each end would give 5.78 D. Below, the measured 2.33 D needs only 0.40 of it.
:::

::: example ex:mov-charge
**The charge in methanal.** *The dipole moment of methanal is 2.33 D, and its C=O bond is 1.205 Å long [@cccbdbmethanal2022]. How large is the charge at each end in the model with two points? If a whole electron had moved from carbon to oxygen, which dipole moment would you measure?*

*Solution.* With @eq:mov-charge-in-e,
$$ \frac{q}{e} = \frac{\qty{2.33}{}}{\qty{4.80}{} \times \qty{1.205}{}} = \qty{0.40}{}. $$
A whole charge at each end would give $4.80 \times 1.205 = 5.78$ D.

*Check.* The number must lie between 0, which is the case of ethene, and 1. It does. And $0.40 \times 5.78 = 2.31$ D, which is the measured value up to rounding.
:::

So the carbon atom of C=O has lost something like 0.4 of an electron. In O1 a map of the same kind had the charge 0.19 for chloromethane (@fig:sub-poor-end). C=O is about twice as one-sided.

## Two drawings, one molecule {#sec:mov-two-drawings}

There is a second way to say the same thing, and it needs no number. Take the usual drawing of methanal. Now move the pair of the π bond up to oxygen, with one arrow. You get a carbon atom with three bonds and a plus sign, and an oxygen atom with one bond, three lone pairs and a minus sign. @fig:mov-two-drawings has both.

::: figure fig:mov-two-drawings {fig=o2-01-two-drawings-of-methanal width=1}
Two drawings of methanal. The double-headed arrow says that both describe one molecule. The first counts more, because each atom has eight electrons in it. The second shows where the molecule is poor.
:::

In the second drawing the carbon atom has only six electrons around it. By the rules of @sec:lew-two-drawings the first drawing counts more. But the second is not nothing. If it were nothing, the molecule would have almost no π part in its dipole. If it were everything, the dipole moment would be near 5.78 D. The measured value lies between the two.

Take care not to go too far with this. It is tempting to say "40 % of the second drawing". The σ bond is pulled toward oxygen too, and the lone pairs of oxygen and the two C−H bonds have their own part in the dipole. So 0.40 is not the share of a drawing. It is a size for a map, and no more than that.

What the second drawing gives you is a *place*. It puts the plus on carbon, and it shows that a pair is missing there. In the next section a partner brings this pair. The mechanisms of the whole volume can be read from this one drawing.

Turn the map in @fig:mov-map-turn and look at it from the edge and from above. From the edge you see the red end and the blue end. From above the carbon atom, the blue place lies open. Nothing stands in front of it, because the molecule is flat. The darkest blue lies at the end with the two H atoms, because this part of the skin is the farthest from the minus of oxygen. Carbon itself is paler, but it is the atom with an empty place for a pair.

::: figure fig:mov-map-turn {fig=o2-01-methanal-map-turn width=1 interactive=methanal-map-turn}
The charge map of methanal in space. The colours are those of @fig:mov-charge. Look for the side from which a negative partner has a free way to the blue place.
:::

## Not weak, but one-sided {#sec:mov-one-sided}

Many people explain a reaction by saying that a bond is weak. Is C=O a weak bond? @fig:mov-co-cc puts it beside C=C.

::: figure fig:mov-co-cc {fig=o2-01-co-beside-cc width=1}
C=O beside C=C. The lengths are those of methanal and ethene, and the heats belong to acetone and propene, as gases at 25 °C. The dipole is the line with the large difference.
:::

The C=O bond is the shorter one, 1.205 Å against 1.339 Å [@cccbdbmethanal2022; @cccbdbethene2022]. Now look at the heat that comes out when hydrogen adds to the double bond. Propene becomes propane and gives 125.1 kJ for each mole. Acetone becomes propan-2-ol and gives only 55.5 kJ. (Both numbers are differences of heats of formation from one table [@linstrom2026].) So the double bond of acetone is *harder* to open up with hydrogen, if you look at the energy at the end.

And still a hydroxide ion adds to the C=O of an aldehyde or a ketone, and it leaves the C=C of propene as it is. So the strength of the bond is not the reason. The reason is that the bond is one-sided. A negative partner finds a poor place on C=O, and it finds none on C=C, where the π cloud lies on both faces with its electrons outward. From O1 you know that an alkene waits for the opposite kind of partner, one that is poor.

This is a point where a good student goes wrong. "Reactive" is not a property of a bond on its own. It is a property of a bond *and* a partner. C=C is ready for a proton or for bromine. C=O is ready for a pair.

::: check chk:mov-which-end
1. @fig:mov-check-end shows a sodium ion, a chloride ion and a molecule of methanal with two empty places. To which end of methanal does each ion go?
2. The dipole moment of a molecule AB is 1.2 D and its length is 1.25 Å. How large is $q/e$ in the model with two points?
3. In a table you find that a certain molecule with a C=O group has no dipole moment at all, though each C=O in it is poor at carbon. How is this possible? Carbon dioxide helps.
4. A friend says: "The second drawing of methanal is what the molecule looks like for 40 % of the time." Name two faults in this sentence.
:::

::: figure fig:mov-check-end {fig=o2-01-check-which-end width=1}
For question 1. Which ion belongs at which end?
:::
