---
title: Not yet free
---

The bond has opened. In the books an arrow points to "R⁺ + X⁻", and the two ions are drawn far apart. But who carried them away from each other? At the moment when the bond opens, the leaving group stands exactly where it stood before.

## Three stops {#sec:ipr-three-stops}

::: definition def:ipr-ion-pair (Ion pair) {lean="none: a definition, with nothing to prove"}
An **ion pair** is a cation and an anion that stay beside each other for a while and move as one particle. In a *contact pair* the two ions touch. In a *separated pair* there is a layer of solvent between them. *Free ions* are so far apart that neither of them knows to whom the other one belongs.
:::

::: figure fig:ipr-three-kinds-of-pairs {fig=o3-11-three-kinds-of-pairs width=1 interactive=ion-pair-by-distance}
Contact pair, separated pair and free ions. Only the free ion is open to partners from all sides. Drawn by hand.
:::

You meet such pairs outside organic chemistry, too. Magnesium sulfate in seawater is there partly as contact pairs and partly as pairs that share a water molecule [@wikipediaionassociation2026]. For organic chemistry the idea came from Winstein, who needed it to explain his rates [@wikipediacageeffect2026].

How tightly does a pair hold? Put in the numbers.

::: derivation der:ipr-pair-energy (The energy of a pair in a liquid) {lean="none: Coulomb's law with a permittivity; the integral is on the page"}
*One.* Two single charges pull at each other with the force $F = e^2/(4\pi\varepsilon_0\varepsilon r^2)$. The liquid enters only through $\varepsilon$. This is a rough model: it treats the solvent as smooth, also between two ions that touch.

*Two.* To part the ions from the distance $r$ to far away costs the sum of all small steps:
$$ W = \int_r^\infty \frac{e^2}{4\pi\varepsilon_0\varepsilon x^2}\,\mathrm{d}x = \frac{e^2}{4\pi\varepsilon_0\varepsilon r}. $$

*Three.* For one mole of pairs multiply by $N_\mathrm{A}$. With $r$ in ångström the constants become one number:
$$ W = \frac{\qty{1389}{kJ/mol}}{\varepsilon\,(r/\text{Å})}. $$ {#eq:ipr-pair-energy}

*Four.* Test the ends. In empty space, $\varepsilon = 1$, and at 3 Å it is 463 kJ/mol, as in O1. At a large distance nothing is left.
:::

::: example ex:ipr-pair (One pair in three media)
Two single charges are 5 Å apart. What does it cost to part them in empty space, in ethanol and in water?

*Solution.* From @eq:ipr-pair-energy it is $1389/5 = 278$ kJ/mol in empty space. In ethanol it is $278/24.3 = 11.4$ kJ/mol, and in water $278/78.4 = 3.5$ kJ/mol.

*Look back.* Compare each with $RT$ = 2.5 kJ/mol. In empty space the pair never parts by itself. In water the pushes of the crowd part it easily. In ethanol it costs four and a half times $RT$: such a pair lives a little, and it parts often. That is the interesting case.
:::

::: figure fig:ipr-energy-of-a-pair {fig=o3-11-energy-of-a-pair width=1}
The energy of two opposite single charges against their distance, in ethanol and in water. The curve for empty space would lie far below the picture. Computed from @eq:ipr-pair-energy.
:::

The smooth curves of @fig:ipr-energy-of-a-pair have no valleys. The real way out has two, because solvent comes in whole molecules (@fig:ipr-road-with-three-stops). To get one molecule between the ions, a hole must open first. That is the small pass between the first and the second stop.

::: figure fig:ipr-road-with-three-stops {fig=o3-11-road-with-three-stops width=1 interactive=return-builder}
From the molecule to free ions, with a contact pair and a separated pair on the way. Model: the heights are drawn by eye.
:::

At each stop there are two ways: back or on. A pair that goes back is a molecule again, and in the flask nothing seems to have happened. How could anybody notice?

## First clue: the hand goes before the product comes {#sec:ipr-first-clue}

Take a molecule RX that is a left or a right hand at the carbon atom that loses X. Follow two things. The product forms with $k_\mathrm{p}$, and you see it by the acid that is set free. The turning of polarised light fades with $k_\mathrm{h}$, and you see it with a polarimeter.

**Without a pair that returns,** each molecule that opens goes on to the product. Then the turning cannot fade faster than the product forms, if the products do not turn light themselves. **With a pair that returns,** some molecules open, turn round and close again. They have lost their hand and are RX as before. So the prediction is $k_\mathrm{h} > k_\mathrm{p}$.

::: figure fig:ipr-hand-is-lost {fig=o3-11-hand-is-lost-before-product width=1}
Model. The turning of light fades with $5\times 10^{-5}$ per second, and the starting compound with $2\times 10^{-5}$ per second.
:::

::: example ex:ipr-return (How many come home?)
In a model run the turning fades with $k_\mathrm{h} = \qty{5e-5}{s^{-1}}$, and the product forms with $k_\mathrm{p} = \qty{2e-5}{s^{-1}}$. Which share of the molecules that open come home again? Assume that each opening loses the hand.

*Solution.* All openings together give $k_\mathrm{h}$, because each of them loses the hand. Only the ones that go on give $k_\mathrm{p}$. So $2/5 = 40$ % go on, and 60 % end where they began.

*Look back.* The rate of the product is two and a half times too small as a measure of the opening. If some pairs close again *before* the cation has turned, we do not count them. So 60 % is a lower limit.
:::

This matters for all of the last sections. You measured $Y$ and $m$ with the rate of the *product*. If a part of the pairs comes home, this rate has two factors in it: how often a bond opens, and how large the share is that goes on. A solvent may change both.

## Second clue: a marked atom changes its place {#sec:ipr-second-clue}

In the first clue the *cation* turned round. Now watch the *anion*. A leaving group with two or three equal oxygen atoms was bonded through one of them. Mark this one with ¹⁸O. In a pair the anion can turn a little, and then it may come home with another oxygen (@fig:ipr-marked-oxygen).

::: figure fig:ipr-marked-oxygen {fig=o3-11-marked-oxygen-in-the-pair width=1}
The oxygen atom in the bond is marked. The pair forms, the anion turns, and the bond closes with the other oxygen.
:::

Such numbers exist. A group in Japan and one in the United States measured them in equal volumes of water and trifluoroethanol at 25 °C. All these esters are substances for a research laboratory. For each 100 molecules that became product they found [@teshima2010; @tsuji2006]:

| Ester | Oxygens have changed places | The hand has changed |
| --- | --- | --- |
| E, a cation with one *p*-methyl group | 15 | 8 |
| F, with a CF₃ group in the cation | 50 | not measured |
| G, with a nitro group on the ring | 31 | 0.4 |

Read ester E first. For 100 molecules of product, 15 molecules came home with exchanged oxygens, and 8 came home as the other hand. Turning the anion is quicker than turning the cation. The authors give the constants of this pair. It closes with $7\times 10^9$ per second, meets the solvent with $6\times 10^9$, and parts with $1.6\times 10^{10}$. Together that is $2.9\times 10^{10}$, so the pair lives about 34 picoseconds.

Now ester G. The oxygens change places, as with a pair. But the hand stays. If a pair were behind it, the hand should have changed at least 4 times for each 100. The measured number is ten times smaller. So for G most exchanges do *not* go through a pair of this kind. The leaving group slides from one oxygen to the next while it stays on its side. *One clue would have fooled us. The second one saved us.*

## Third clue: the front is covered {#sec:ipr-third-clue}

A free flat cation has no front and no back. Partners come from both sides equally often, and the product is half left and half right. In a contact pair the leaving group still stands before the front.

::: figure fig:ipr-front-is-covered {fig=o3-11-front-is-covered width=1 interactive=front-is-covered}
A flat cation with its anion at the front and a water molecule at the back. Turn it and look for the way in. The distances are chosen for the drawing.
:::

So a partner comes a little more often from the back (@fig:ipr-front-is-covered). Then the product has more of the turned form than of the kept form, and this is seen in many SN1 reactions [@wikipediacageeffect2026]. O1 has one with its numbers (@ex:sub-not-quite-half). The clue is weak, because a small share of ordinary SN2 beside the SN1 would give the same excess. Which experiment would tell them apart? A partner that is weak, at several concentrations: SN2 grows with it, and a covered front does not care.

## Which way out? {#sec:ipr-which-way-out}

You can now see why the common ion was not enough. An eager cation in Chapter 5 showed no brake (@sec:hid-no-brake). A chloride from *outside* came too late. But the chloride that belonged to it was there from the first moment. No brake says "no free cation that waits". It does not say "no way back".

| Clue | Which stop it sees | What else could give it |
| --- | --- | --- |
| a common ion slows | free ions | the control with another salt rules out most of it |
| the hand goes before the product comes | a pair that lives long enough for the cation to turn | an attack by the leaving group from another molecule |
| marked atoms change places | a pair that lives long enough for the anion to turn | a slide without a pair, as with ester G |
| more product from the back | a contact pair | a share of SN2 |

::: check chk:not-yet-free
1. How much does it cost to part two single charges from 7 Å to far away in ethanol? And in water?
2. @fig:ipr-check-which-pair has three snapshots. Name each stop. In which one can a chloride from outside take the place of the first one?
3. The turning fades with $9.0\times 10^{-4}$ per second, and the acid comes with $6.0\times 10^{-4}$. Which share comes home at least?
4. In ester E the oxygens change places twice as often as the hand. What does this say about the two ions in the pair?
:::

::: figure fig:ipr-check-which-pair {fig=o3-11-check-which-pair width=1}
For check question 2. Three snapshots of a cation and an anion.
:::
