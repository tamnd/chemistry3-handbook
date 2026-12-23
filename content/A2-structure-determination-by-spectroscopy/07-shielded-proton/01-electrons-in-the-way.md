---
title: Electrons in the Way
---

## One kind of nucleus, two answers {#sec:shi-two-answers}

Take cyclohexane, $\ce{C6H12}$. Its proton spectrum has one signal, at 1.43 ppm. All twelve hydrogens have the same surroundings, so that is no surprise. Now take 1,4-dimethylbenzene (p-xylene), $\ce{C8H10}$. It has two signals, at 7.07 and at 2.31 ppm.

A proton is a proton. The ones on the ring are not heavier than the ones in the $\ce{CH3}$ groups, and they are no better magnets. They stand in the same magnet at the same time. And yet they answer at two different frequencies. Where can the difference come from?

It cannot come from the proton. So it has to come from the field that the proton feels. Something stands between the big magnet and the nucleus, and it stands there in every molecule: electrons.

::: figure fig:shi-look-here-first {fig=a2-07-look-here-first width=1}
Where to look first: at the crowd round the proton. On the left the crowd is thick. On the right a neighbour has pulled a part of it away, and the proton stands more in the open.
:::

## A cloud that answers {#sec:shi-cloud}

Push a magnet towards a ring of copper, and for a short time a current runs round the ring. This current makes a field of its own, and that field points against the change. With copper the current dies out in a moment, because the metal has a resistance.

The electrons round a nucleus do something like it when a molecule goes into a magnet. They get an extra motion round the direction of the field. Nothing slows them down, so the motion stays as long as the molecule stays in the magnet. The moving charge makes a small field, and at the nucleus this field points *against* the big one.

::: figure fig:shi-cloud-against-field {fig=a2-07-cloud-against-field width=1}
The field of the magnet goes up. The cloud answers with a current round this direction, and the current makes a small field that goes down in the middle. The nucleus sits there and feels the difference. The small field is drawn far too large.
:::

So the nucleus never feels the whole field. It feels what the cloud leaves.

::: definition def:shi-nuclear-shielding (Shielding of a nucleus) {lean="none: a name for a measured ratio"}
The electrons round a nucleus make a small field against the field $B_0$ of the magnet. The nucleus feels only
$$ B = B_0\,(1 - \sigma) . $$ {#eq:shi-shielded-field}
The number $\sigma$ is the **shielding of a nucleus**. It has no unit, and it belongs to one place in one molecule. For a proton, more electrons round it mean a larger $\sigma$.
:::

How large is it? For the protons in water the shielding is known well: $25.67 \times 10^{-6}$ [@codata2022]. In a magnet of 9.40 T the cloud takes away 0.00024 T, about five times the field of the Earth. A compass needle would notice it, and it is only 26 millionths of the magnet. Now you see why Chapter 6 needed an instrument that can tell parts of a million, and why it gave the shift in ppm.

There is one more thing in the definition, and people often miss it. The current is there *because* the magnet is there. In a field that is twice as strong, the cloud answers twice as strongly. That is why $\sigma$ is a plain number, and @sec:shi-same-number lives from it.

## Fewer electrons, more to the left {#sec:shi-left}

Now follow the chain step by step, and do it slowly, because this is the place where people turn round.

1. A neighbour pulls electrons away from the proton. The cloud is thinner.
2. The thin cloud makes a smaller field against the magnet. $\sigma$ is smaller.
3. The nucleus feels more of the big field.
4. In a stronger field a proton answers at a *higher* frequency.
5. Higher frequency means a larger shift, and larger shifts stand on the left.

So a proton that has *lost* some of its electrons moves to the *left*. One with a thick cloud stands on the right, near zero. There, by agreement, stands tetramethylsilane, $\ce{Si(CH3)4}$. Silicon holds electrons less strongly than carbon does, so its $\ce{CH3}$ groups are well covered.

::: figure fig:shi-three-views {fig=a2-07-three-views-shift width=1}
Three views of one fact. The signal moves, the cloud gets thinner, and the formula has a smaller $\sigma$. If you change one of the three, the other two have to follow.
:::

You can write the last step as a formula. The shift $\delta$ compares the frequency of a proton with the one of the reference. Both frequencies go with the field at the nucleus, so
$$ \delta = \frac{\sigma_\mathrm{ref} - \sigma}{1 - \sigma_\mathrm{ref}} \approx \sigma_\mathrm{ref} - \sigma , $$ {#eq:shi-shift-from-shielding}
because $1 - \sigma_\mathrm{ref}$ is 1 to better than one part in ten thousand. *The shift is the shielding that is missing.*

Test it with water. In heavy water its signal stands at 4.79 ppm [@fulmer2010]. So the protons of the reference have a shielding of about $25.7 + 4.8 = 30.5$ ppm. A proton with no electron at all would then stand near 30 ppm, far outside the sheet. No neighbour takes the whole crowd away, and nearly all protons stay below 12 ppm.

You will meet two old words in papers. In the first instruments people changed the field and kept the frequency. A well shielded proton needed a stronger field, so the right side was called *upfield* and the left side *downfield*. The instruments have changed, and the words have stayed. This book says "to the right" and "to the left".

## The neighbour pulls {#sec:shi-neighbour-pulls}

Which neighbours pull? You know it from P1. The electronegativity says how strongly an atom draws the electrons of a bond towards itself (@def:pul-electronegativity). O1 calls the pull along a chain of single bonds the inductive effect (@def:whe-inductive-effect). Four molecules can test the idea. Each has a $\ce{CH3}$ group and one halogen atom [@wikipediahnmr2026]:

| Molecule | Electronegativity of the halogen | Shift of the $\ce{CH3}$ in ppm |
| --- | --- | --- |
| $\ce{CH3I}$ | 2.66 | 2.2 |
| $\ce{CH3Br}$ | 2.96 | 2.7 |
| $\ce{CH3Cl}$ | 3.16 | 3.0 |
| $\ce{CH3F}$ | 3.98 | 4.3 |

::: figure fig:shi-halogens {fig=a2-07-halogens-in-a-row width=1 interactive=pull-of-the-neighbour}
More pull, more to the left. The four halogens lie on a straight line. Oxygen lies close to it, and carbon lies far from it. On the screen you change the pull, and the signal walks along the axis.
:::

The four points lie on a line. Do you trust it? Then ask it for something that it has not seen. For a $\ce{CH3}$ beside another carbon atom (electronegativity 2.55) the line gives 2.0, and the measured value on a chain is 0.8. For oxygen (3.44) it gives 3.4, and an alcohol has 3.3. So the direction is right in every case, and the straight line is a gift of the four halogens. Electronegativity is not the whole story. The electrons of the neighbour itself also move in the field of the magnet, and a large atom like iodine has many of them.

The pull also gets weaker with the distance. In a chain of single bonds the $\ce{CH3}$ beside a chlorine atom is at 3.0. In ethyl ethanoate the $\ce{CH2}$ next to the oxygen atom is at 4.12, and the $\ce{CH3}$ one carbon further away is only at 1.26 [@fulmer2010]. *A proton knows much about its nearest neighbour, a little about the next one, and almost nothing about the rest.*

::: check chk:shi-order-of-four
@fig:shi-check-four shows four molecules, and each has one $\ce{CH3}$ in colour.

1. Put the four coloured groups in order, from the left of the sheet to the right.
2. Which step from one to the next do you expect to be small? Why?
3. Which nucleus has the largest $\sigma$?
:::

::: figure fig:shi-check-four {fig=a2-07-check-order-of-four width=1}
Four $\ce{CH3}$ groups in four kinds of company.
:::
