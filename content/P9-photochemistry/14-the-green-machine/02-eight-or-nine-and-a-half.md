---
title: Eight or Nine and a Half
---

How many photons does one molecule of oxygen cost? There are two ways to find out. One can look at the machine and count its steps. Or one can shut a leaf into a chamber, count what goes in and what comes out, and never look at the machine at all. When the two numbers agree, you begin to believe in both.

## Two pushes in a row {#sec:gma-two-pushes}

::: figure fig:gma-zigzag {fig=p9-14-two-photons-one-electron interactive=two-photons-one-electron width=1}
**Step through it.** One electron on its way from water to the carrier NADPH. Each photon lifts it once. The potentials are those of @sec:psn-two-lifts, and a high place on the page is a low number.
:::

The energy of one photon of 680 nm is 1.82 eV. An electron that goes from water to NADPH has to climb 1.14 V. Is one photon not enough?

By the numbers it would be. But look at where the energy goes in @fig:gma-zigzag. The first photon lifts the electron by 1.82 V. Then the electron runs downhill, step by step, and the way back to the hole gets longer with each step. This is no waste. An electron that stays next to its hole falls back in, and all is lost. So the leaf pays energy for *distance*, and it pays for time. After this payment the electron stands too low for NADPH, and it needs a second push.

::: figure fig:gma-eight {fig=p9-14-eight-for-one width=1}
Two molecules of water, four electrons, two pushes for each. Each star is one absorbed photon. Eight photons, one molecule of oxygen.
:::

One molecule of oxygen comes from two molecules of water, and four electrons go off. Each needs two photons. So the machine asks for eight, if it never loses one.

::: definition def:gma-quantum-requirement (Quantum requirement) {lean="none: a definition"}
The **quantum requirement** of an event is the number of photons that are absorbed for one event. It is the reciprocal of the quantum yield: $n = 1/\Phi$. The event must be named, for example "one molecule of $\ce{O2}$".
:::

The yield is the handier number when it is near one. When an event needs many photons, the reciprocal is easier to think with. "0.106 molecules of oxygen for each photon" sounds like nothing you could see. "Nine and a half photons for one oxygen" sounds like a price.

## What the leaves say {#sec:gma-what-leaves-say}

Now the other way. In 1987 Olle Björkman and Barbara Demmig put leaves into chambers with much carbon dioxide and weak light. They measured the oxygen and the light that the leaves had taken. Their plants were sun plants and shade plants, herbs and trees. For the 37 kinds that fix carbon in the usual way (C₃) the mean was

$$ \Phi = 0.106 \pm 0.001 $$

molecules of oxygen for each absorbed photon [@bjorkman1987].

::: figure fig:gma-one-value {fig=p9-14-one-value-many-leaves width=0.95}
Photons for one molecule of oxygen. The limit of the machine is eight. Healthy leaves with C₃ stand at 9.4, and plants with C₄, which pay extra for pumping carbon dioxide, at 14.5. The bars are the errors that the paper gives [@bjorkman1987].
:::

The reciprocal is $1/0.106 = 9.43$. Look at the error too: one percent. A fern of the forest floor and a sunflower have different leaves, different colours and different lives, and they pay nearly the same price. This tells you that the price does not come from the leaf. It comes from the machine, and all of them have the same one.

Eight is a floor, and no mean of these plants reaches it. The leaf pays about one and a half photons more. Some of its energy goes out as glow or heat on the way, and some electrons run in a circle and do other work than making sugar.

::: example ex:gma-share-that-works (The photons that work)
*The question.* If eight photons are needed and 9.43 are paid, which share of the photons does its work?

*Compute.* $8/9.43 = 0.85$. So 85 of 100 absorbed photons end where they should.

*Look back.* There is a second way to see this, and it uses no oxygen at all. In a rested leaf the glow tells what the centres of photosystem II do. In the same work the mean of 44 kinds of plants was 0.832 ± 0.004 [@bjorkman1987]: 83 of 100 photons that arrive there move an electron. Two methods, one with a chamber of gas and one with a lamp and a detector, give nearly the same share.
:::

## Two bills for one leaf {#sec:gma-two-bills}

Eighty-five percent! Is a leaf then a machine with an efficiency of 85 percent?

No. We counted *photons*, and a photon that works can still lose most of its energy. The other bill counts energy. For one mole of oxygen the leaf stores about 480 kJ in sugar (@sec:psn-uphill). It pays with $n$ moles of photons, and each mole of them has the energy $N_\mathrm{A}E_\mathrm{ph}$.

::: derivation der:gma-energy-share (The share of the energy) {lean="none: a quotient of two amounts of energy"}
**What we want.** The energy that is stored, divided by the energy of the light that was absorbed.

**Step 1.** For one mole of events the stored energy is $\Delta G$.

**Step 2.** One event takes $n = 1/\Phi$ photons. One mole of events takes $n$ moles of photons, with the energy $n N_\mathrm{A}E_\mathrm{ph}$.

**Step 3.** Divide:

$$ \text{stored share} = \frac{\Delta G}{n\,N_\mathrm{A}E_\mathrm{ph}} = \Phi\,\frac{\Delta G}{N_\mathrm{A}E_\mathrm{ph}} . $$ {#eq:gma-energy-share}

**Check.** The share is a number without a unit. If the photons have a larger energy and nothing else changes, the share gets smaller. The leaf cannot do more with a blue photon than with a red one.
:::

::: example ex:gma-two-bills (The same leaf, twice)
*The question.* What share of the energy is stored in red light of 680 nm, once for eight photons and once for 9.43? And what happens in white light?

*Red, the floor.* A mole of these photons has 175.9 kJ. Eight have 1407 kJ. So $480/1407 = 34$ percent.

*Red, the leaf.* $9.43 \times 175.9 = 1660$ kJ, and $480/1660 = 29$ percent.

*White.* A square metre in full sun gets 430 J of visible light in a second, and this is 1.98 mmol of photons [@pvlibspectrum2026]. So the mean is $430/0.00198 = 217$ kJ for a mole. Then 9.43 photons bring 2050 kJ, and 23 percent is stored.

*Look back.* The first bill said 85 percent and the second one says 23 to 29, for the same leaf at the same moment. Neither is wrong. They have different things above and below the line.
:::

::: figure fig:gma-two-bills {fig=p9-14-two-bills width=1}
One leaf in weak red light of 680 nm. Above: of 100 photons, 85 do their work. Below: of 100 parts of energy, 29 are stored. The widths of the streams are to scale.
:::

Where does the energy of the working photons go? Into the falls of the zigzag. The leaf buys certainty with them: no electron comes back. Your answer to the first question of "Predict" was 30 percent if you thought in energy. If you wrote 90, you thought in photons. This is the most common mix-up with leaves, and now you know the word that stops it: *share of what?*

| Light | Energy of a mole of photons in kJ | Stored with 8 photons | Stored with 9.43 photons |
| --- | ---: | ---: | ---: |
| red, 680 nm | 175.9 | 34.1 % | 28.9 % |
| red, 660 nm | 181.3 | 33.1 % | 28.1 % |
| sunlight, 400 to 700 nm, mean | 217.3 | 27.6 % | 23.4 % |
| blue, 450 nm | 265.8 | 22.6 % | 19.1 % |

Table: The share of the absorbed energy that a leaf stores, computed with 480 kJ for each mole of O₂.

## A square metre for an hour {#sec:gma-square-metre}

::: example ex:gma-one-square-metre (How much sugar in an hour?)
*The question.* One square metre of leaves absorbs 100 µmol of photons in each second. This is weak light. How much oxygen and how much sugar does it make in an hour?

*Oxygen.* $100 \times 0.106 = 10.6$ µmol in a second. An hour has 3600 seconds, so $0.0382$ mol.

*Sugar.* With each $\ce{O2}$ one unit $\ce{CH2O}$ of sugar is made, with 30.03 g/mol. This is $0.0382 \times 30.03 = 1.1$ g.

*Look back.* A gram in an hour from a square metre is one cube of sugar in three hours. It feels small. But the light was weak: full sun has twenty times as many photons. Will the leaf make twenty times as much? Section 4 has the answer, and it is not pleasant for the farmer.
:::

::: figure fig:gma-check-red-blue {fig=p9-14-check-red-or-blue width=0.9}
For @chk:gma-red-or-blue. Two lamps with the same number of photons in each second.
:::

::: check chk:gma-red-or-blue
1. Two equal leaves stand under the lamps of @fig:gma-check-red-blue. They absorb the same number of photons and pay 9.43 for each $\ce{O2}$. Which leaf makes more oxygen, and which one gets warmer?
2. Someone writes: "This plant has a quantum yield of 0.09, so it wastes 91 percent of the light." Repair the sentence.
3. A plant pays 12 photons for one $\ce{O2}$. What is its yield?
:::
