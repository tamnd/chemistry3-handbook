---
title: Two Electrons, Two Orders
---

Many people think of the triplet as a rare thing, a special state with a special energy that a few odd molecules have. So let us begin with a count. Take *any* molecule whose electrons are all in pairs. Take *any* photon that lifts one of these electrons into an empty orbital. The excited state has a twin.

::: figure fig:aft-three-views {fig=p9-04-three-views-triplet width=1}
One afterglow in three views. On the left what you see: a hard, clear glass that shines in the dark. In the middle one molecule that holds its energy, with neighbours that stand still. On the right what we write: two electrons, two orbitals, two arrows that point the same way.
:::

## The same orbitals, another order {#sec:aft-same-orbitals}

Look at the electron that has gone up. It has left a partner behind. So there are now two orbitals with one electron each, the old one below and the new one above. Each electron has a spin, and the two spins can stand in two ways.

- *They point in opposite directions.* This is the singlet, S₁.
- *They point in the same direction.* This is the triplet, T₁.

::: figure fig:aft-same-orbitals {fig=p9-04-same-orbitals-other-spin width=1 interactive=same-orbitals-other-spin}
The same two boxes in three states. S₀: both electrons in the lower box, and they must have opposite spins. S₁: one electron above, the spins opposite. T₁: the *same* two boxes, the spins equal. Between S₁ and T₁ no electron has moved to another orbital.
:::

Compare S₁ and T₁ in @fig:aft-same-orbitals. The boxes are the same. The electrons are in the same places on the drawing. Only one arrow has turned over. *A triplet is no special orbital and no special molecule. It is the other order of two spins.* So every excited singlet of this kind has a triplet beside it.

The state S₀ has no twin. There both electrons sit in one orbital, and Pauli's rule lets them do so only with opposite spins (@sec:spi-spin-functions). This is why most molecules spend their days as singlets. One famous molecule does not, and you will meet it in the fifth section.

Where does the name come from? A singlet is one state. A triplet is three states with almost the same energy, for the two equal spins together can stand in three ways to a magnet. In the paper lab @lab:aft-spins-on-cards you find all of them with four cards.

::: remark
**Two arrows are a shorthand.** One arrow up and one arrow down look like a complete picture of a singlet. They are not. One of the three states of the triplet has one spin up and one spin down, too, and it differs from the singlet only by a sign (@fig:spi-four-spin-functions). A drawing with arrows cannot show the sign. For counting ways on a map the shorthand is good enough, and all books use it.
:::

## Why the triplet lies lower {#sec:aft-why-lower}

If only one arrow has turned over, why do the two states not have the same energy? A spin is a tiny magnet, and two such magnets feel each other. But this is far too weak. At a distance of 0.3 nm the push between them is about a hundred-thousandth of an electronvolt, and the gap between S₁ and T₁ is often half an electronvolt or more.

The reason is the rule of Pauli. You met it in Q1. *Two electrons with equal spins are never found at the same place.* Around each electron of a triplet there is a hole for the other one (@sec:spi-hold-one). Nothing like that protects the electrons of the singlet. Now you want to finish the story: "So they push each other less, and this is why the triplet is lower."

Be careful with this last step. For helium one can compute all parts, and the short story turns out to be false. The electrons of the triplet push each other *more* (@sec:spi-who-lowers). The hole does something else. Because the two electrons do not get into each other's way, they can both come closer to the nucleus, and there they gain more than the push costs.

::: figure fig:aft-why-lower {fig=p9-04-why-lower width=1}
Why equal spins lie lower. Left: opposite spins, nothing keeps the two electrons apart, and the cloud is wide. Right: equal spins, each electron has a hole around it, the cloud can draw together, and the nuclei pull more strongly. Below: the parts of the energy for helium, triplet minus singlet, from @sec:spi-who-lowers.
:::

So keep two sentences. The first is for quick work: *equal spins keep out of each other's way, and the triplet lies lower.* The second is for the day when somebody asks you why: *the hole lets the cloud draw closer to the nuclei.*

## How large is the gap? {#sec:aft-gap}

Q1 gave you the formula of the simple picture. The two states lie at $E_0 + J \pm K$, so the gap is $2K$, and $K$ is large only where the two orbitals fill *the same space* (@sec:spi-exchange). This tells you what to expect. Two electrons in one small atom: a large gap. An electron that has gone up at one end of a large molecule and has left its partner at the other end: a small gap. What do the measurements say?

| | S₁ minus T₁, eV | in kJ/mol | Source |
| --- | ---: | ---: | --- |
| Carbon monoxide, gas | 2.018 | 194.7 | bands of light [@huberherzberg2026] |
| Helium, 1s2s | 0.796 | 76.8 | lines of light [@kramida2024] |
| NPB, a film | 0.56 | 54 | glow and afterglow [@reineke2013] |
| (BzP)PB, a film | 0.29 | 28 | glow and afterglow [@reineke2013] |

The two names at the bottom are short names of large organic molecules from the laboratories where screens are made. Reineke and Baldo write that the gap of organic molecules goes from 0.05 eV to more than 1 eV.

::: figure fig:aft-gap {fig=p9-04-singlet-triplet-gap width=1}
The excited singlet and its triplet in three molecules, drawn from the triplet up. Measured gaps from the table in the text. The dotted line at the bottom shows the energy of a warm push, $k_\mathrm{B}T$ at 25 °C, on the same scale.
:::

Two things in @fig:aft-gap will be of use later. First, the triplet lies below in all of them, but the distance is as different as the molecules are. "The triplet energy is so and so" makes no sense without the name of a molecule. Second, compare the gap with a warm push, 0.026 eV at 25 °C. From T₁ a molecule cannot climb back to S₁ easily. Once it is down, it is down. When a chemist builds a molecule with a gap as small as 0.1 eV, this changes, and a problem at the end of the chapter lets you compute how much (@exr:aft-lifted-by-warmth).

::: example ex:aft-gap-in-colours (The gap in colours)
*The question.* In a film of (BzP)PB the triplet lies 2.37 eV above the ground state, and the singlet 0.29 eV higher [@reineke2013]. Which colours have the glow from S₁ and the afterglow from T₁?

*Guess first.* The triplet lies lower, so its photon is smaller and its wave is longer. The afterglow must lie on the red side of the glow.

*Work.* One electronvolt is 96.485 kJ/mol, and a mole of photons has 119,627 kJ nm/mol divided by the wavelength. Together this is 1239.8 eV nm. So
$$ \lambda_\mathrm{T} = \frac{\qty{1239.8}{}\ \mathrm{eV\,nm}}{\qty{2.37}{}\ \mathrm{eV}} = 523\ \mathrm{nm}, \qquad \lambda_\mathrm{S} = \frac{\qty{1239.8}{}\ \mathrm{eV\,nm}}{(\qty{2.37}{} + \qty{0.29}{})\ \mathrm{eV}} = 466\ \mathrm{nm} . $$

*Look back.* A blue glow and a green afterglow. *The late light is always redder than the glow of the same molecule.* Real bands are broad, so the two numbers tell where a band begins or has its top and not where all its light is.
:::

## Check yourself

::: check chk:aft-which-is-triplet
@fig:aft-check-triplet has four pictures, A to D. Each shows two orbitals with two electrons.

1. Which of them can be S₀, S₁ and T₁?
2. One picture can never be found. Which one, and what forbids it?
3. The energy of the triplet is not written anywhere. What *can* you say about it?
:::

::: figure fig:aft-check-triplet {fig=p9-04-check-which-is-triplet width=1}
For @chk:aft-which-is-triplet. The lower line is the lower orbital.
:::
