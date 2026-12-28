---
title: When They Must Touch
---

Not every molecule can swing. A triplet that sits above a singlet has the wrong spin for a photon, and its transition dipole is close to zero. So it has no antenna. Does it have to keep its energy?

It does not. It knows another way, and for this one the two molecules must come so close that their clouds reach into each other.

## Electrons change places {#sec:rul-exchange}

::: figure fig:rul-electrons {fig=p9-07-electrons-change-places width=1}
An exchange. The giver hands its upper electron to the taker and gets one from below in return. Both molecules have the same charge as before, but the energy has moved to the other side. A sketch of the highest full and the lowest empty orbital of each.
:::

Follow the two arrows. The upper electron of the giver goes to the upper place of the taker. The lower electron of the taker fills the hole in the giver. Two electrons have moved, and no charge is left over. Afterwards the taker is excited.

D. L. Dexter described this way in 1953 [@dexter1953]. An electron can cross only where the two clouds overlap. A cloud thins out by the same *factor* with each step outward. So the rate falls by the same factor with each step too.

::: definition def:rul-exchange (Dexter exchange)
In a **Dexter exchange** two molecules whose electron clouds overlap swap two electrons, and with them the energy of the excited one. Its rate constant falls with the distance $r$ as
$$ k_\mathrm{X} = A\,\mathrm{e}^{-\beta r} , $$ {#eq:rul-exchange-rate}
with a number $\beta$ of about one for each tenth of a nanometre.
:::

How fast is that? In 2025 S. Häcker and colleagues measured it on DNA [@hacker2025]. They tied a giver to the string that turns into a triplet quickly, and they put a taker beside it. (The giver was thioxanthone, and the taker was naphthalene.) Then they moved the taker away, base pair by base pair.

| Distance in nm | Between the two | $k_\mathrm{X}$ in 1/s | Mean time until the jump |
| ---: | --- | ---: | ---: |
| 0.34 | nothing | $(58.8 \pm 11.7) \times 10^{6}$ | 17 ns |
| 1.02 | two base pairs | $(22.7 \pm 4.0) \times 10^{3}$ | 44 µs |
| 1.70 | four base pairs | $100 \pm 400$ | not seen |

Table: A triplet that is handed on along a string of DNA [@hacker2025].

::: example ex:rul-beta (How steep is it?)
*The question.* How large is $\beta$? By which factor does the rate fall for each base pair?

*Work.* From 0.34 to 1.02 nm the rate falls by the factor $58.8 \times 10^6/(22.7 \times 10^3) = 2590$. The logarithm is $\ln 2590 = 7.86$, and the distance is 0.68 nm. So $\beta = 7.86/0.68 = 11.6\ \mathrm{nm^{-1}}$, or 1.16 for each tenth of a nanometre. The authors find 1.15 in the same unit.

For one base pair, 0.34 nm, the factor is $\mathrm{e}^{11.6 \times 0.34} = 51$.

*Test.* The next two base pairs should bring another factor of 2590, and the rate should be about 9 in a second. Measured was $100 \pm 400$. This does not contradict it. It only says that the rate was too small to be seen.

*Look back.* Fifty times slower for each step of a third of a nanometre. A dipole would lose far less. From 1.02 to 1.70 nm the sixth power falls by a factor of 21, and the exchange by 2590.
:::

## Two reaches {#sec:rul-two-reaches}

::: figure fig:rul-two-reaches {fig=p9-07-two-reaches width=1}
Two rates against the distance, on a power scale. The falling curves are the jump of Förster for a pair with $R_0$ = 5.85 nm and the exchange on DNA. The level lines are the clocks of the two givers. Where a curve crosses its own clock, one half goes over. Dots: measured [@hacker2025]. The curves are models.
:::

This figure needs a slow look. A rate by itself decides nothing. It has to beat the clock of the giver, the sum of all its other ways out. For the glowing protein the clock is $1/(4.0\ \mathrm{ns})$, and the jump of Förster beats it up to 5.85 nm.

The triplet of thioxanthone lives 63 µs on this string. Its clock is sixteen thousand times slower. The exchange has all this time, and still it wins only up to about 1.05 nm. So a triplet can wait a long time for a partner, but the partner must come *to* it. In a liquid it does come. Molecules bump into each other, and a triplet that lives for microseconds has time for many meetings.

| | Jump of Förster | Exchange of Dexter |
| --- | --- | --- |
| what couples the two | the field between two dipoles | clouds that overlap |
| how it falls | $1/r^6$ | the same factor for each step |
| how far | 2 to 10 nm | about 1 nm |
| what the taker needs | a strong band where the giver glows | a state that is not higher than that of the giver |
| a triplet can be handed on | hardly | yes |

Table: Two ways for energy to change its place.

## Why the spin decides {#sec:rul-spins}

::: figure fig:rul-triplets {fig=p9-07-triplets-need-a-touch width=1}
Why a triplet needs a touch. In the exchange each electron keeps its own spin on its way. Count the spins before and after: the triplet has moved to the other molecule. The field of a dipole cannot turn a spin, so by the way of Förster both molecules would have to do something forbidden.
:::

Look at a triplet giver and a singlet taker. Afterwards the giver is a singlet and the taker a triplet. For each molecule this is a change of spin. A dipole cannot bring it about, for a field that shakes charges does not turn spins. So the sixth power has almost nothing to work with.

In the exchange nobody turns a spin. The electrons carry their spins across. All spins together are the same before and after, and only the places are different. This is why a taker can become a triplet that no lamp could have made directly. The lamp would have to turn a spin, and that is forbidden. The neighbour hands the triplet over ready-made.

There is one more condition, and it is about energy. The taker's triplet must not lie higher than the giver's. Otherwise the step goes uphill and only a few manage it. In the experiment above the authors put the giver on its string at 2.63 eV and the taker at 2.61 eV [@hacker2025]. This is almost level. So when nothing stood between the two, the energy also came back, and in the end both had a part of it.

## A molecule that lends its light {#sec:rul-photosensitizer}

Now put this to work. Many molecules take no visible light at all, or they take it and never become triplets. Give them a helper. The helper takes the photon, turns into a triplet and hands it on.

::: definition def:rul-photosensitizer (Photosensitizer)
A **photosensitizer** is a substance that takes light and brings about a change in *another* molecule, and that comes out of it unchanged. Often it does this by way of its triplet [@wikipediaphotosensitizer2026].
:::

It is a catalyst that eats light. After the exchange it is back in its lowest state and can take the next photon. In a yield it stands with its photons under the line, and the event above the line belongs to the partner.

The best known partner is oxygen. The oxygen of the air is a triplet at rest, which is rare. It takes the energy of a triplet neighbour, and the pair of spins closes. What comes out is *singlet oxygen*. It lies only 94.3 kJ/mol above normal oxygen [@wikipediasingletoxygen2026]. This is the energy of light with a wavelength of about 1270 nm. So nearly each dye with a triplet has enough to give. Singlet oxygen reacts far more readily than normal oxygen. Chapter 13 tells what this means for living things. A dye can also begin by taking an electron or a hydrogen atom from its partner. That is another road, and Chapter 8 tells it.

Chemists use a photosensitizer when they want a triplet and not a singlet. The two can react in different ways, and so the helper has a say in what comes out.

And is a leaf a place for exchange or for jumps? The pigments in its antenna stand close. In the photosystem I of a plant, chlorophylls at the seams between two proteins are 1.25 to 1.76 nm apart, from middle to middle [@mazor2015]. That is far inside the 8 nm that Förster gave for chlorophyll. The energy of an excited singlet runs through them by jumps and has no trouble at any seam. At such short distances the simple formula is no longer exact, because the two molecules are no small points for each other. Chapter 14 comes back to this.

::: check chk:rul-which-way
For each pair say which way is possible: the jump of Förster, the exchange, both or none.

1. An excited singlet that glows at 480 nm. The taker has a strong band at 500 nm and sits 4 nm away on a stiff frame.
2. A triplet on the same stiff frame, 4 nm from a taker.
3. A triplet in a thin liquid. The taker swims around and has a lower triplet.
4. A triplet in the same liquid. The taker's triplet lies 80 kJ/mol higher.
:::
