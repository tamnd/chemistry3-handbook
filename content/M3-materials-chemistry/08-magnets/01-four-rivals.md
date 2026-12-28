---
title: Four rivals for one job
---

Before we compare the rivals, we ask what the job is. A part has a job, and the job decides which number of a material counts.

## What a speaker asks {#sec:dom-what-a-speaker-asks}

Look at a small speaker from the side. A light coil of wire sits on a membrane of paper or plastic. The coil hangs in a narrow gap between two pieces of iron, and a magnet fills this gap with a field. When a current runs through the coil, the field pushes on the wire. The coil moves, the membrane moves with it, and the air carries the movement to your ear.

::: figure fig:dom-how-a-speaker-moves {fig=m3-08-how-a-speaker-moves width=1}
A small speaker, cut in the middle. The magnet pushes its field through iron and across a gap. The coil in the gap feels a force each time a current runs.
:::

The force on a wire is flux density times current times the length of the wire in the field. Take a gap with 0.8 T, a wire of 5 m wound into the coil, and a current of 1 A, all chosen by us. The force is $0.8 \times 1 \times 5 = 4$ N, the weight of 400 g. For a membrane of a few grams this is a lot.

The current comes and goes. The field must stay, for years and without a battery. So the job of the magnet reads: *fill this gap with this field, and never stop.* An electric magnet can fill a gap too, but it needs a current all the time. A permanent magnet needs nothing. In a phone, where each gram and each milliwatt counts, this settles the matter.

## Small magnets, counted {#sec:dom-small-magnets-counted}

Where does the field of a magnet come from? From its electrons. Each single electron of an atom is a small magnet with a moment of about one Bohr magneton. In a pair the two moments cancel. So a solid can be a strong magnet only if its atoms have single electrons, as iron, cobalt, nickel and the rare earths have.

Now let all these small magnets in a solid point the same way. Add their moments in one cubic metre. The sum is called the *saturation magnetization*, $M_\mathrm{s}$, and its unit is A/m. It is the most that the atoms can give together. Books often print it as $\mu_0M_\mathrm{s}$, in tesla, since this is the flux density that the atoms add. We do the same: it lets us compare atoms and fields in one unit.

Iron was measured with care, since other instruments are set with it. A small sphere of pure iron at 23 °C goes up to 2.1465 T and then no further [@case1966]. This one number tells us the moment of an atom.

::: example ex:dom-iron-atom (One atom of iron)
*Question.* How many Bohr magnetons belong to one atom in a piece of iron?

*Count the atoms.* The cell of iron is a cube with an edge of 286.64 pm [@swanson1955], and two atoms belong to it:
$$ n = \frac{2}{(\qty{286.64e-12}{m})^3} = \qty{8.49e28}{m^{-3}}. $$

*Share the magnetization.* With $\mu_0M_\mathrm{s} = 2.1465$ T,
$$ M_\mathrm{s} = \frac{\qty{2.1465}{}}{\qty{1.2566e-6}{}} = \qty{1.708e6}{A/m}, \qquad \frac{M_\mathrm{s}}{n} = \qty{2.01e-23}{J/T} = \qty{2.17}{}\,\mu_\mathrm{B}. $$

*Look back.* Another laboratory weighs instead of measuring a cell. It finds 218.0 units (A m²) for a kilogram at 21 °C, and this gives 2.18 [@jones2022]. The two ways agree within half a percent. And the answer is no whole number.
:::

Stop at the last sentence. An electron cannot be cut, so an atom in a gas has a whole number of single electrons. In a metal the outer electrons belong to the whole piece. They fill bands, and more of them have one spin than the other. The surplus is an average over many atoms, and an average may be 2.17. Near absolute zero, where heat disturbs nothing, it is 2.22 for iron, 1.72 for cobalt and 0.62 for nickel [@danan1968; @jones2022].

::: figure fig:dom-moment-of-an-atom {fig=m3-08-moment-of-an-atom width=1}
Moments for one atom of three metals near absolute zero, in Bohr magnetons. The dashed lines mark whole numbers.
:::

## The rivals step up {#sec:dom-rivals-step-up}

So the first column of our table can be filled. It has the saturation of the four rivals, all near room temperature [@skomski2001].

| Rival | $\mu_0M_\mathrm{s}$ in T | What carries the moment |
| --- | ---: | --- |
| Iron, Fe | 2.15 | iron atoms, all one way |
| Nd₂Fe₁₄B | 1.61 | iron atoms, with some help of neodymium |
| SmCo₅ | 1.07 | cobalt atoms, with some help of samarium |
| Ferrite, BaFe₁₂O₁₉ | 0.47 | Fe³⁺ ions, most of them cancelled |

The ferrite is weak for two reasons. More than half of its ions are oxygen, which has no moment and takes much room. And its iron ions do not all agree. One unit BaFe₁₂O₁₉ has twelve Fe³⁺ with five single electrons each, so it could have 60 magnetons. Measured are 19.9 [@skomski2001]. That is what remains when eight ions point up and four point down: $(8-4)\times5 = 20$. It is a ferrimagnet, a cousin of magnetite.

Iron leads the table with ease. If the job were given for this column, the chapter would end here. But we have only asked what the atoms could do if they all agreed. Nothing has made them agree yet, and nothing has made them stay.

::: figure fig:dom-check-who-has-a-moment {fig=m3-08-check-who-has-a-moment width=1}
For the first question below. Four ions and their electrons, one arrow for each electron.
:::

::: check chk:four-rivals
1. In @fig:dom-check-who-has-a-moment, which of the four ions have a moment, and which has the largest one?
2. The crystal of iron oxide in rust has Fe³⁺ too, with five single electrons. A heap of this rust hardly pulls at a magnet. How can this be?
3. Somebody finds 0.62 magnetons for an atom of nickel and says: "So four atoms in ten have no single electron, and six have one." What is wrong with this picture?
:::
