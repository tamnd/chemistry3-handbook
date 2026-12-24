---
title: Two Balls and a Spring
---

A small bag hangs on a rubber band. Somebody pulls it down a little and lets go. It goes up and down in its own time. After a slightly longer pull it moves faster, but it takes the same time for one swing. Two things decide about this time: how stiff the band is, and how heavy the bag. You do this in @lab:ifr-rubber, with safety glasses and an adult.

Two atoms with a bond between them do the same.

## A note, counted in one centimetre {#sec:ifr-wavenumber}

The bond C=O swings about $5 \times 10^{13}$ times in a second. Light is a wave too, and light with this frequency is 5.83 µm long. This is about ten times longer than the waves of green light, and our eyes do not see it. It is [infrared light]{.idx}.

Nobody likes to write $5.1 \times 10^{13}$ many times a day. So the people who measure such light count something else. They lay the wave along a ruler and ask: how many waves fit into one centimetre? For light of 5.83 µm it is 1715.

::: definition def:ifr-wavenumber (Wavenumber) {lean="none: a definition of a measured quantity"}
The **wavenumber** $\tilde{\nu}$ of light is the number of its waves in one centimetre. With the wavelength $\lambda$ and the frequency $\nu$ of the light in empty space, and the speed of light $c$,
$$ \tilde{\nu} = \frac{1}{\lambda} = \frac{\nu}{c}. $$ {#eq:ifr-wavenumber}
Its unit is one per centimetre, cm⁻¹.
:::

Read "1715 cm⁻¹" as "1715 waves in a centimetre". The number has one more good side. A packet of light has the energy $E = h\nu$ (@law:lin-photon), and this is $hc\tilde{\nu}$. So a wavenumber that is twice as large belongs to a packet with twice the energy. For a wavelength it is the other way round.

## How the spring makes the note {#sec:ifr-spring}

Between two bonded atoms there is a distance with the lowest energy (@mod:bon-curve). Push the atoms closer together, and they push back. Pull them apart, and they pull back. Close to the lowest point the force grows in step with the change of the length, as with a good spring.

::: definition def:ifr-force-constant (Force constant) {lean="none: a definition of a measured quantity"}
For small changes $s$ of the length of a bond, the force that brings it back is $-k_\mathrm{f}\, s$. The number $k_\mathrm{f}$ is the **force constant** of the bond. Its unit is newton per metre, N/m.
:::

A single bond has about 300 to 800 N/m, a double bond 900 to 1300, and a triple bond 1500 to 2300. You will compute these numbers from spectra yourself. A spring with 500 N/m gets one centimetre longer when half a kilogram hangs on it. You can buy one in a shop. So a bond is no strange thing as springs go. What is strange is how little hangs on it.

But which mass counts, when a ball hangs at *each* end? Not the sum, and not the larger one. It is the [[reduced-mass>|reduced mass]]
$$ m_\mathrm{r} = \frac{m_1 m_2}{m_1 + m_2}. $$ {#eq:ifr-reduced-mass}

::: theorem thm:ifr-spring (The note of two balls on a spring) {lean="none: mechanics of two points, derived in the text"}
Two atoms with the masses $m_1$ and $m_2$ are joined by a spring with the force constant $k_\mathrm{f}$, and nothing else acts on them. Then they swing with the wavenumber
$$ \tilde{\nu} = \frac{1}{2\pi c}\sqrt{\frac{k_\mathrm{f}}{m_\mathrm{r}}}. $$ {#eq:ifr-spring}
:::

::: derivation der:ifr-spring (From Newton's law to the note)
Let $x_1$ and $x_2$ be the places of the two atoms on a line, and $s$ how much the bond is longer than at rest.

*The force on each.* When $s$ is positive, the spring pulls atom 1 to the right with $k_\mathrm{f}\, s$, and atom 2 to the left with the same force. Force is mass times acceleration, so $m_1 a_1 = k_\mathrm{f}\, s$ and $m_2 a_2 = -k_\mathrm{f}\, s$.

*Only the length counts.* The change $s$ grows when atom 2 goes to the right and atom 1 to the left. So its acceleration is
$$ a_2 - a_1 = -k_\mathrm{f}\, s \left( \frac{1}{m_1} + \frac{1}{m_2} \right) = -\frac{k_\mathrm{f}}{m_\mathrm{r}}\, s . $$
In the last step we used that $1/m_1 + 1/m_2 = (m_1 + m_2)/(m_1 m_2)$, and this is $1/m_\mathrm{r}$. The two atoms have become *one* ball with the mass $m_\mathrm{r}$ on a spring that is fixed to a wall.

*The swing.* Try $s = A\cos(2\pi\nu t)$, a swing with the frequency $\nu$. Take its rate of change twice, and you get the acceleration $-(2\pi\nu)^2 s$. It fits if $(2\pi\nu)^2 = k_\mathrm{f}/m_\mathrm{r}$. The size $A$ of the swing has dropped out: a wide swing and a narrow one have the same note.

*To the wavenumber.* Take the root and divide by $2\pi c$.
:::

Test it at its ends before you trust it. If both atoms are the same, $m_\mathrm{r}$ is half of one mass. That is right: the middle of the spring stands still, and each atom hangs on half a spring, which is twice as stiff. If one atom is far heavier than the other, $m_\mathrm{r}$ is the mass of the light one. The heavy atom is a wall.

For work with a pencil, put all the units into one number. With $k_\mathrm{f}$ in N/m and $m_\mathrm{r}$ in atomic mass units,
$$ \tilde{\nu} = \qty{130.28}{}\ \text{cm}^{-1} \times \sqrt{\frac{k_\mathrm{f}}{m_\mathrm{r}}} . $$ {#eq:ifr-pencil}
The number is $\sqrt{1/(1.66054 \times 10^{-27})}$ divided by $2\pi \times 2.99792 \times 10^{10}$, the speed of light in centimetres per second.

::: example ex:ifr-c-o (One, two and three)
Carbon and oxygen can be joined by one, two or three pairs of electrons. The masses are 12.000 and 15.995 u each time, so
$$ m_\mathrm{r} = \frac{\qty{12.000}{} \times \qty{15.995}{}}{\qty{27.995}{}} = \qty{6.856}{u}. $$

*C-O* with 500 N/m: $130.28 \times \sqrt{500/6.856} = 130.28 \times 8.540 = 1113$ cm⁻¹.

*C=O* with 1200 N/m: $130.28 \times \sqrt{1200/6.856} = 130.28 \times 13.23 = 1724$ cm⁻¹.

*Carbon monoxide* with 1860 N/m: $130.28 \times \sqrt{1860/6.856} = 130.28 \times 16.47 = 2146$ cm⁻¹.

*Check.* For the gas carbon monoxide 2143 cm⁻¹ is measured [@nistcovib2026]. The springs are round numbers that we chose to fit. What the formula gives you is the order, and the distance between the three.
:::

::: example ex:ifr-ch-and-cd (The same spring, another ball)
A C-H bond has about 500 N/m, as much as C-O. Why does it not sing at the same place? Its reduced mass is $12.000 \times 1.0078/13.0078 = 0.9297$ u. That is seven times less, so
$$ \tilde{\nu} = \qty{130.28}{} \times \sqrt{\frac{500}{\qty{0.9297}{}}} = \qty{130.28}{} \times \qty{23.19}{} = 3021\ \text{cm}^{-1}. $$

Now take heavy hydrogen, with 2.0141 u. The electrons do not feel the extra neutron, so the spring is the same. Only the ball changes: $m_\mathrm{r} = 12.000 \times 2.0141/14.0141 = 1.7246$ u, and
$$ \tilde{\nu} = \qty{130.28}{} \times \sqrt{\frac{500}{\qty{1.7246}{}}} = \qty{130.28}{} \times \qty{17.027}{} = 2218\ \text{cm}^{-1}. $$

*Check.* The ratio must be the root of the two reduced masses, $\sqrt{1.7246/0.9297} = 1.362$. And $3021/2218 = 1.362$.
:::

You find both effects in one picture in @fig:ifr-mass-against-note. Go up from curve to curve, and the spring gets stiffer. Go to the right along a curve, and the atoms get heavier.

::: figure fig:ifr-mass-against-note {fig=a2-05-mass-against-note width=1}
The wavenumber against the reduced mass, for springs of 500, 1000 and 1500 N/m, computed with @eq:ifr-spring. The bonds with hydrogen all lie at the steep left end. That is why heavy hydrogen moves a band so far, and heavy carbon hardly at all.
:::

::: figure fig:ifr-spring-slider {fig=a2-05-spring-slider interactive=spring-slider width=1}
Choose a spring and two atoms, and read the note below. On paper you see the bond C=O with 1200 N/m.
:::

## The answer to the prediction {#sec:ifr-heavy-hydrogen}

::: example ex:ifr-oh-od (O-H and O-D)
An O-H bond that no neighbour pulls has about 770 N/m. With the masses 15.995 and 1.0078 u the reduced mass is 0.9481 u, and the note is $130.28 \times \sqrt{770/0.9481} = 3713$ cm⁻¹. For O-D it is 1.7888 u, and the note is $130.28 \times \sqrt{770/1.7888} = 2703$ cm⁻¹.

The ratio is 1.374. So the wide valley of the alcohol, near 3340 cm⁻¹, should move to about $3340/1.374 = 2430$ cm⁻¹.
:::

The valley goes down, to the right, by nine hundred units and more. If you chose "the same place", you said something true about the bond: its spring *is* the same. But a note is made by the spring and the balls together.

Does nature agree? Water and heavy water have been measured as gases. The three notes of water lie at 3657, 1595 and 3756 cm⁻¹, and those of heavy water at 2671, 1178 and 2788 [@nistwatervib2026; @nistheavywatervib2026]. The ratios are 1.369, 1.354 and 1.347. The two balls on a spring say 1.374. They are right to two percent, and the rest comes from things that the model leaves out. In water the oxygen atom swings with *two* hydrogen atoms. And a real bond is no perfect spring, because it gets softer when it is long.

A chemist can use this. When a sample has been in touch with heavy water, the hydrogen atoms on oxygen and nitrogen have changed places with heavy ones, but those on carbon have mostly stayed. The band that has moved was an O-H or an N-H.

## Why does one part sing, and not the whole molecule? {#sec:ifr-one-part}

A molecule is not two balls. Propanone has ten of them, and all springs are tied together. Why should the bond C=O have a note of its own?

Think of a row of swings on one bar. Push one of them. If the next one has the same length, it soon begins to swing too. If its length is different, it hangs almost still. Things that swing with the same note pass their motion on, and things with different notes leave each other in peace.

The spring of C=O has 1200 N/m, and its neighbours, the C-C bonds, have about a third of this. Their notes lie far away, near 1000 cm⁻¹. So the C=O bond keeps its motion nearly for itself. This is so in propanone, and it is so in a molecule with a hundred atoms. The rest of the molecule is only a wall on which the bond hangs, and a wall does not change the note much. That is the second half of the question of this chapter.

Bonds to hydrogen keep to themselves for the other reason. The hydrogen atom is so light that the rest hardly moves at all.

But put four or five C-C bonds in a row, with C-O bonds between them. All of them have nearly the same spring and nearly the same masses. Now each motion runs through the whole chain, and no note belongs to one bond. The result is a crowd of bands below 1500 cm⁻¹ that depends on *all* of the molecule. You will meet it as the forest in @sec:ifr-forest.

## Three ways to swing {#sec:ifr-ways}

Two atoms can only stretch the bond between them. With three atoms there is more. Turn the water molecule in @fig:ifr-stretch-and-bend. In one motion both bonds get longer at the same time. In the second motion one gets longer while the other one gets shorter. In the third the bonds keep their length, and the angle opens and closes.

::: figure fig:ifr-stretch-and-bend {fig=a2-05-stretch-and-bend interactive=stretch-and-bend width=1}
The three vibrations of a water molecule, with the measured notes of the gas [@nistwatervib2026]. The arrows are far too long: in a real swing an atom moves by about a tenth of the bond or less.
:::

To bend an angle is easier than to stretch a bond, so the bend has the low note: 1595 cm⁻¹ against 3657 and 3756. A molecule with $N$ atoms has $3N - 6$ ways to swing, or $3N - 5$ if all its atoms lie on one line. Each atom can go in three directions, which makes $3N$ motions. In three of them the whole molecule moves away, and in three it turns, and these are no swings. A molecule on a line has only two ways to turn. So water has 3, and propanone has already 24.

## Who is silent? {#sec:ifr-silent}

Light is an electric field that points up, then down, then up again. What can it take hold of in a molecule? Only of something with charge. If one end of a bond is a little positive and the other a little negative, the field pulls the two ends in opposite directions, and half a swing later it pushes them together. If the light has the note of the bond, each push comes at the right moment, and the swing grows. The light has lost a packet, and the bond has it.

In the molecule nitrogen, $\ce{N2}$, both ends are the same, and they stay the same while it swings. The field finds nothing to hold. The molecule swings, but no infrared light sets it going. So the rule is: a motion takes up infrared light only if the [[dipole-moment|dipole moment]] of the molecule *changes* in it (@fig:ifr-dipole-must-change).

::: figure fig:ifr-dipole-must-change {fig=a2-05-dipole-must-change width=1}
Four motions. Nitrogen near 2330 cm⁻¹ gives no band, hydrogen chloride near 2885 does. In carbon dioxide the two pulls cancel when both bonds stretch together, 1333, and they do not when one stretches and the other shrinks, 2349 [@nistn2vib2026; @huberherzberg2026; @nistco2vib2026].
:::

Look at carbon dioxide again. The molecule has *no* dipole moment at rest. Still it takes up light at 2349 cm⁻¹. When one bond gets long and the other gets short, the two arrows no longer cancel. What counts is the change, not the moment at rest.

Three things follow, and you will use all of them:

- a bond with two unlike ends, as C=O or O-H, has a loud voice;
- a bond with equal ends in a molecule with equal halves is silent;
- the bonds between these two are weak or strong, and it is hard to foretell which.

## What the instrument draws {#sec:ifr-valley}

The instrument sends light of all these wavenumbers through a thin layer of the sample. For each wavenumber it compares how much comes out with how much went in. The share that comes out is the *transmittance* $T$. Where no bond swings with the note of the light, all of it comes through, and the line runs at the top, near 100 %. Where a bond takes the light away, the line falls (@fig:ifr-how-light-is-lost).

::: figure fig:ifr-how-light-is-lost {fig=a2-05-how-light-is-lost width=1}
Light of three notes falls on a layer. Two pass, and at the third one a bond takes most of it. Below is the curve that the instrument draws: the valley is the light that is missing. Invented for this page.
:::

A curve of this kind is an **infrared spectrum**. The wavenumber goes from 4000 at the *left* to 400 or 600 at the *right*. This is an old habit, and you will get used to it. And a band is a *valley*. People still speak of a "strong band" or even of a "peak" and mean a deep valley.

The depth needs care. How deep a valley is depends on the bond, but also on how thick the layer is. In a small instrument the sample lies on a crystal, and the depth depends on how well it touches. So you compare the depths of two valleys in *one* spectrum, and you do not compare a valley in one spectrum with a valley in another.

::: check chk:ifr-higher-lower
@fig:ifr-check-higher-lower has five pairs of bonds.

1. Which one of each pair has the higher note? Give a reason with one word, *spring* or *mass*.
2. For which pair are both reasons at work, and do they pull in the same direction?
3. The molecule oxygen, $\ce{O2}$, is in the air of the instrument. Does it give a band?
4. The instrument is full of ordinary air. Near 2350 cm⁻¹ there is a valley, although no sample lies on the crystal. Who sings there?
:::

::: figure fig:ifr-check-higher-lower {fig=a2-05-check-higher-lower width=1}
Five pairs of bonds with their springs and their balls. Decide for each pair before you compute anything.
:::
