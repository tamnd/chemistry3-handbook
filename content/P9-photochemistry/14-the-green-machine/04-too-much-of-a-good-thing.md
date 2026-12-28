---
title: Too Much of a Good Thing
---

At noon a leaf in full sun gets twenty times as many photons as in the example of the square metre. You may think that it feasts. It is closer to a person who stands under a waterfall with a cup.

## The curve that gets flat {#sec:gma-curve-gets-flat}

::: figure fig:gma-light-sugar {fig=p9-14-light-against-sugar width=1}
Carbon taken up by a house plant, the green form "Jade" of *Epipremnum aureum*. Filled dots: measured means of ten plants, in the dark, at the light where it neither gains nor loses, and in strong light. The bar is the error of the mean. The dashed line goes on with the slope that was measured in weak light. The smooth curve is a model through the measured values [@falcioni2026].
:::

The plant in @fig:gma-light-sugar hangs in many living rooms. (Leave it on its shelf. Its juice hurts the mouths of children and pets [@wikipediaepipremnum2026].) In 2026 Renan Falcioni and colleagues published what it does with light [@falcioni2026].

*In the dark* it breathes and gives off a little carbon dioxide.

*In weak light* the line is straight. Each photon more brings the same amount of carbon more, 0.053 molecules for each photon that falls on the leaf. This is 19 photons for one.

*In strong light* the line bends and gets flat. At 1200 µmol of photons on a square metre in a second the leaf takes 9.0 µmol of carbon dioxide. It would take more than sixty if the straight line went on.

::: example ex:gma-price-at-noon (The price at noon)
*The question.* What does one carbon cost the green house plant in strong light?

*Compute.* The leaf takes 9.0 µmol and breathes away 0.45 µmol at the same time, so its machine has made 9.45. Then $1200/9.45 = 127$ photons fall on the leaf for each carbon.

*Look back.* In weak light the price was 19. It has gone up by a factor of nearly seven. No photon has become weaker. There are too many of them, and the machine behind the traps cannot run any faster.
:::

What is slow? Not the catching and not the moving of electrons near the centre. The slow part is the chemistry behind: the enzymes that fix the carbon, and the tiny pores that let carbon dioxide in. When these are at their limit, electrons stand in a queue, and the traps stay busy. A busy trap takes no energy.

## Energy without an address {#sec:gma-energy-without-address}

What happens to an excited chlorophyll that finds no open trap? You know it from the wheat with its blocked centres. It lives longer. A longer life is good for a glow. It is also good for something else.

A molecule that stays excited for longer has more time to change its spin. Out comes a triplet, and it lives a million times longer than the singlet, about a millisecond in a leaf [@croce2024]. In all this time it meets oxygen. Oxygen is itself a triplet in its ground state, and the two can trade: chlorophyll falls to the ground, and the oxygen becomes *singlet oxygen*. This form attacks fats, proteins and pigments. And there is oxygen in plenty, because the leaf makes it a few nanometres away.

::: figure fig:gma-carotene {fig=p9-14-carotene-puts-it-out width=1}
Three molecules in a row. A triplet chlorophyll can hand its energy to oxygen, and this does harm. When a carotenoid stands beside it, the energy goes there and ends as heat. The heights are drawn, not measured.
:::

Against this the leaf has two lines of defence.

*The carotenoids.* They stand next to the chlorophylls. Their lowest triplet is so low that they can take the energy from triplet chlorophyll and also from singlet oxygen [@croce2024]. They give it off as heat, and then they are as before. You have seen carotenoids in autumn, when the green is gone and the yellow is left. They were there the whole summer as firemen.

*The valve.* It is better if the triplet is never made. For this the singlet must leave quickly, by a way that does no harm. In strong light the leaf opens such a way.

## The valve {#sec:gma-the-valve}

::: definition def:gma-valve (Quenching without chemistry) {lean="none: a definition"}
**Non-photochemical quenching** is the part of the loss of excited chlorophyll that a leaf switches on in strong light and that ends as heat. It is measured by how much it puts out the glow when all traps are busy: $\mathrm{NPQ} = F_\mathrm{m}/F_\mathrm{m}' - 1$. Here $F_\mathrm{m}$ is the glow of the rested leaf and $F_\mathrm{m}'$ the glow with the valve open.
:::

What turns it on? The light reactions pump $\ce{H+}$ into the bags (@sec:psn-ring-road). When the enzymes behind are too slow to use this store, it gets more and more sour inside. A protein of the antenna feels this. Also an enzyme starts that turns one yellow pigment into another one, zeaxanthin. Together they change the antenna in such a way that excited chlorophyll loses its energy as heat [@croce2024]. How this last step works, in which molecule and by which path, is still a matter of debate [@zaks2013].

See how clever the signal is. The leaf does not measure the light. It measures the *queue*.

::: figure fig:gma-valve {fig=p9-14-valve-for-heat interactive=valve-for-heat width=1}
**Move the two sliders.** One closes the traps, the other opens the valve. The streams are the shares of a hundred excited states in photosystem II. A model with rate constants, in units of the ordinary losses. The start position is close to the house plant in strong light.
:::

The valve is one more way out, so its share follows from the old rule of @eq:jab-shares. Set the rate constant of the ordinary losses to 1. Then a rested leaf with 83 of 100 at the traps has traps of the strength 4.95, since $4.95/5.95 = 0.83$. In strong light the house plant had $\mathrm{NPQ} = 2.85$. That is the strength of its valve in the same unit.

::: example ex:gma-noon-shares (A hundred photons at noon)
*The question.* In strong light 12.5 of 100 excited states of photosystem II moved an electron in the house plant, and NPQ was 2.85 [@falcioni2026]. Where did the others go?

*What is left.* 87.5 did no work. They split between the valve and the ordinary losses as 2.85 to 1.

*The valve.* $87.5 \times 2.85/3.85 = 65$.

*Ordinary heat and glow.* $87.5 \times 1/3.85 = 23$.

*Look back.* $12.5 + 65 + 23 = 100.5$, and the half comes from rounding. Two thirds of the light goes through a door that did not exist at dawn. And what would happen without the door? The traps have the strength $0.125/0.875 \times 3.85 = 0.55$. All ways together are 4.40 with the valve and 1.55 without it. The excited state would live 2.8 times as long, and so would the danger.
:::

Is the valve worth its price? One can ask plants that lack it. Mutants without the protein that feels the acid have more damage in strong light [@li2002leaf]. So throwing energy away saves the machine.

It has a cost as well, and the cost comes *after* the strong light. A cloud passes, or a leaf above moves in the wind. Now each photon would be welcome. But the valve closes slowly, over minutes and longer. In this time the leaf throws away light that it needs. A model says that this can cost a crop up to 30 percent of its carbon. People have made plants with a quicker valve. In small trials some tobacco and soybean plants grew more, by about 15 and 20 percent. In two other plants it did not help [@croce2024]. Nobody knows yet what a farmer will get from it.

::: figure fig:gma-check-noon {fig=p9-14-check-noon width=0.95}
For @chk:gma-noon. The shares of photosystem II in one leaf at three times of a day. Invented numbers.
:::

::: check chk:gma-noon
1. Which column of @fig:gma-check-noon is the early morning, which one is noon, and which one is the minute after a cloud has come?
2. In which of the three does the leaf lose light that it could have used?
3. A leaf has $\mathrm{NPQ} = 1$. By which factor has its glow with busy traps become smaller?
:::
