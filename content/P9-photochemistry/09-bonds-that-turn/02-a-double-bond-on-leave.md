---
title: A Double Bond on Leave
---

A double bond is stiff. That is why there are bent and straight forms at all, and why one can keep them in two bottles (@sec:eli-e-or-z). *So how can it turn within 200 fs?* For a short time, it is no double bond.

## Two electrons, two boxes {#sec:ret-boxes}

A double bond has two pairs of electrons. The first pair sits on the line between the atoms. The second pair sits above and below the plane, and only it holds the molecule flat. When you turn one end by 90°, the two halves of the second pair no longer meet.

::: figure fig:ret-boxes {fig=p9-09-boxes-of-a-double-bond width=1}
The two boxes for the second pair. Below is the box that binds, $\pi$, and above the one that pulls apart, $\pi^*$. Light lifts one electron. Then one electron binds and one loosens, and nothing holds the plane any more. In the turned shape the two boxes have come together. A simple picture with two electrons in two boxes.
:::

A photon lifts one of the two electrons from the lower box to the upper one. The lower one binds, the upper one does the opposite, and about nothing is left over. The first pair is still there, so the molecule does not fall apart. But the hinge is free.

It is even better than free. In the flat shape the lifted electron sits in a high box. Turn the bond, and the high box comes down while the low one goes up, until they meet at 90°. The excited molecule has *less* energy when it is turned. The flat molecule in its ground state has *more*. What is a mountain for one is a valley for the other.

## Mountain below, valley above {#sec:ret-hinge}

Now draw both energies over the angle. This picture has a real axis to the right, and that is new in this volume: the maps of Chapter 2 have none.

::: figure fig:ret-hinge {fig=p9-09-a-hinge-in-light width=1 interactive=a-hinge-in-light}
Two curves over the angle of one double bond. At 0° the molecule is bent and at 180° it is straight. A photon lifts it to the upper curve, and from there it goes downhill to 90°. Move the angle and look at the gap. Both curves are a model with numbers that we chose, and no real molecule has them.
:::

Read it like a story, from the left.

1. *The bent molecule sits in its valley*, at 50 kJ/mol. The hill in front of it is 100 kJ/mol high. At room temperature nothing moves for hours.
2. *A photon comes.* The arrow goes straight up, because the nuclei have no time to move (@sec:fcp-lands). In our model it brings 275 kJ/mol. That is light of 435 nm.
3. *The molecule lands on a slope.* The upper curve falls toward 90°, so the ends begin to turn. Nobody pushes. It rolls.
4. *At 90° the two curves come close.* In our model the gap is 11 kJ/mol. Here the molecule falls to the lower curve.
5. *Below it stands on top of the hill*, and from a hilltop there are two ways down. One leads to the straight form and one back to the bent one.

Point 5 answers why the yield is not 1. The light brings the molecule to the pass and not over it. On which side it comes down is decided at the pass, and @sec:ret-funnel is about this place.

Do you see what the light did *not* do? It did not lift the molecule over the hill of the lower curve. It took the molecule off this curve. While it turns, there is no hill at all.

::: example ex:ret-beat (Faster than ten swings)
*Question.* Atoms in a molecule swing. How many times does a C=C bond swing while the dye of the eye turns?

*Plan.* A swing with the wavenumber $\tilde\nu$ takes the time $1/(c\,\tilde\nu)$. The C=C bond of ethene swings at 1623 cm⁻¹ [@shimanouchi1972].

*Work.* $c\,\tilde\nu = 2.998 \times 10^{10}\ \mathrm{cm\,s^{-1}} \times 1623\ \mathrm{cm^{-1}} = 4.87 \times 10^{13}\ \mathrm{s^{-1}}$. One swing takes 20.6 fs. In 200 fs there are $200/20.6 = 9.7$ of them.

*Check.* A chain of alternate bonds has softer double bonds than ethene, so its swings are a little slower and fewer. "Less than ten" stays true.

*What it means.* This reaction is as fast as the atoms can go. There is no waiting in it, no try and try again. A reaction over a hill in the dark is a long wait and a short jump. This one is only the jump.
:::

## The same bond in the dark {#sec:ret-dark}

What if no photon comes? Then the bond waits for warmth. The law of Eyring gives the rate from the height of the pass (@law:pas-eyring).

::: example ex:ret-dark (A switch that forgets overnight)
*Question.* A bent molecule has a pass of 100 kJ/mol before it. How long does it take at 25 °C until half of the molecules are straight again?

*Plan.* Compute $k = (k_\mathrm{B}T/h)\,\mathrm{e}^{-\Delta G^\ddagger/RT}$, then the half-life $0.693/k$.

*Work.* $k_\mathrm{B}T/h = 6.21 \times 10^{12}\ \mathrm{s^{-1}}$. The power of e is $\mathrm{e}^{-100/2.479} = \mathrm{e}^{-40.34} = 3.0 \times 10^{-18}$. So $k = 1.9 \times 10^{-5}\ \mathrm{s^{-1}}$, and the half-life is $3.7 \times 10^4$ s, about ten hours.

*Check.* The light way takes 200 fs. The ratio is $3.7 \times 10^4/2 \times 10^{-13}$, about $2 \times 10^{17}$. If you find a factor of a thousand, you have mixed up minutes and seconds somewhere.

*What it means.* In the evening the switch is bent, and in the morning half of it has forgotten.
:::

A pass of 100 kJ/mol is no invented number. An encyclopedia gives about 100 for azobenzene, the dye of the next section [@wikipediaazobenzene2026], and a review about 23 kcal/mol, which is 96 [@merino2012]. Feel what these four kilojoules do: for 96 the half-life is 2.0 hours. *Small steps in a barrier are large steps in time.*

::: figure fig:ret-barrier {fig=p9-09-barrier-in-the-dark width=1}
Half-lives in the dark at 25 °C against the height of the pass, computed with the law of Eyring. The scale of time goes in factors of ten thousand. Each 5.7 kJ/mol more makes the wait ten times longer.
:::

And the eye? Turn the question round. The two groups of the opening found half-lives of 420 and 3700 years. The law of Eyring gives passes between 130 and 137 kJ/mol for them. The free ethene molecule needs 272 [@douglas1955]. So the long chain and the pocket have made the hill much lower than in ethene, and it is still high enough for a life of a person.

That is a lucky number for you. A rod cell of your eye has about a hundred million of these molecules. With 420 years for one half, one molecule somewhere in the cell turns by itself about every three minutes, and the cell reports a light that is not there. In toads one has measured such false alarms, one in about 50 seconds for one cell at 20 °C [@baylor1980].

::: note {for=teachers}
The activation energy of the false alarms in toads was measured as well, 22 kcal/mol or 92 kJ/mol [@baylor1980]. That is much less than 130. A pass with such a long wait and such a small dependence on warmth does not fit the simple formula with $k_\mathrm{B}T/h$ in front. People have argued about it for decades. Another team measured many pigments and found strong signs that the false alarms come from the same turn as the one in light [@luo2011]. We use the law of Eyring here for the size of the number and not as an explanation.
:::

::: check chk:ret-place (Place the photon)
@fig:ret-check-place shows two curves over an angle and four arrows with letters.

1. Which arrow is light that the bent molecule takes?
2. Which one would be a glow, and why do you hardly ever see it?
3. Which one is the way of the dark?
4. Which one cannot happen, because the atoms would have to jump?
5. Your friend wants the straight form to turn back with the *same* light. Is the arrow long enough?
:::

::: figure fig:ret-check-place {fig=p9-09-check-place-the-photon width=1}
For @chk:ret-place. The curves are those of @fig:ret-hinge, a model.
:::
