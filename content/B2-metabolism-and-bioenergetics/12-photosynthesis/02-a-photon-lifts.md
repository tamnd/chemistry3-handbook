---
title: A Photon Lifts
---

Many people say "a plant makes sugar from light". Try to write this as an equation, and you get stuck. Light has no atoms. It cannot become a part of sugar. So what does the light do?

## Two workshops {#sec:psn-two-workshops}

A leaf has two workshops. Each has its own work and its own books (@fig:psn-two-workshops).

The *light workshop* takes light and water. It gives off O₂. It makes two things that you know from the other chapters: NADPH, which carries electrons, and ATP.

The *carbon workshop* takes CO₂, and it takes the NADPH and the ATP. It makes sugar. No photon goes in there.

::: figure fig:psn-two-workshops {fig=b2-12-two-workshops width=1}
Two workshops with two carriers between them. The carriers come back empty and are filled again. No light goes into the right one, and no CO₂ goes into the left one.
:::

If you take only one thing from this chapter, take this picture. *Light makes ATP and NADPH. ATP and NADPH make sugar.* The two workshops lie close together in the same small body, the chloroplast. A cell in a leaf has about a hundred of them, each two or three thousandths of a millimetre long [@johnson2016photosynthesis]. Inside are flat sacs with a thin wall, and the light workshop is in this wall. Around the sacs is a thick solution, the *stroma*. There the sugar is made.

In this section and the next two we are in the wall. The question is always the same: what can one packet of light pay?

## The price of a photon {#sec:psn-price}

One photon has $E = hc/\lambda$ (@eq:lin-photon). For a mole of photons we multiply by the number of Avogadro:

$$ E = \frac{\const{N_A}hc}{\lambda} = \frac{119\,630}{\lambda\ \text{in nm}}\ \unit{kJ/mol} . $$ {#eq:psn-photon}

::: example ex:psn-photon (Two reds)
*The question.* The two centres in a leaf are named after the place where they take up light best, 680 nm and 700 nm. How much energy is that?

*The sum.* $119\,630/680 = \qty{176}{kJ/mol}$, and $119\,630/700 = \qty{171}{kJ/mol}$.

*In volts.* We want to compare this with the ladder of Chapter 4. One mole of electrons that falls by 1 V gives 96.5 kJ. So one photon of 680 nm can lift one electron by $176/96.5 = \qty{1.82}{V}$ at most, and one of 700 nm by 1.77 V.

*Look back.* This is more than the whole way from O₂ to NADH, which was 1.14 V. A single red photon is a strong thing. It is also a few times the price of one ATP.
:::

::: figure fig:psn-photon-price {fig=b2-12-photon-and-its-price interactive=photon-and-its-price width=1}
**Step from violet to beyond red.** Each step makes the wave 50 nm longer. What does a mole of photons bring, and how far could one of them lift an electron?
:::

There is a surprise in this curve. A blue photon of 450 nm brings 266 kJ, half as much again as a red one. Yet it gives the leaf no more than a red one does. The lifted electron falls from the high state to the lowest lifted state within a millionth of a millionth of a second, and this part of the energy is heat [@johnson2016photosynthesis]. After that nobody can say which colour it was. *One photon, one lift.* This is why people who study leaves count photons and not joules.

## Many catch, one works {#sec:psn-antenna}

The machine behind a centre can work fast. The centre by itself would catch about a hundred times fewer photons than this machine could use [@johnson2016photosynthesis]. It would stand idle nearly all of the time. A leaf does it differently.

::: definition def:psn-photosystem (Photosystem) {lean="none: a definition"}
A **photosystem** is a set of proteins in the wall of the sac that holds many pigments. Most pigments are the *antenna*: they catch light and hand the energy on. A few chlorophylls are the *centre*: there an electron leaves. Plants have two kinds, photosystem II with the centre P680 and photosystem I with the centre P700.
:::

The numbers II and I say who was found first, and not who works first. Photosystem II comes first. It is a pity, but the names are fixed.

What does an antenna hand on? Look at @fig:psn-antenna. It is *not* the electron. A lifted chlorophyll falls back, and its neighbour is lifted instead. Two bells that stand close to each other can do this with sound. It works only over a few nanometres, and so the pigments must stand close, less than seven nanometres apart [@johnson2016photosynthesis].

::: figure fig:psn-antenna {fig=b2-12-antenna-to-centre width=1}
One photon in an antenna. The lift goes from ring to ring until it is at the centre. Only there does an electron leave its place. Drawn.
:::

## Parted before it is lost {#sec:psn-parted}

A lifted electron does not stay up. A chlorophyll in a solvent, all by itself, falls back within some billionths of a second. It gives the energy off as heat or as red light. You can see this red glow, called fluorescence (@def:lau-fluorescence), and it is good for nothing. So the leaf has to be faster.

At the centre the lifted electron finds a neighbour that takes it. This neighbour is a chlorophyll without magnesium. It takes the electron after about 3 ps. Now there is a plus on one side and a minus on the other. But plus and minus attract each other, and the electron could go back. So there is a third station, a bit further on. The electron is there after about 250 ps [@shevela2023], and then it goes to a fourth one. With each step it is further from the plus, and the way back gets less likely (@fig:psn-parted).

::: figure fig:psn-parted {fig=b2-12-parted-before-lost width=1}
Who is first? Each mark is a power of ten in time. The two steps that part the charges are over before the glow has begun. The times are measured, and rounded.
:::

This is the trick of the whole chapter. Heat and glow are not forbidden. They come too late. You know this from other chapters: when several ways are open, the fastest one wins, and it does not matter which one would give more energy.

It is not for free. Each step apart is a step down, and a part of the energy is lost at every step. The leaf pays some of its energy for time.

What is left behind at the centre? A chlorophyll that has lost an electron. This one is hungry for a new electron. How hungry, you will see in the next section.

::: check chk:psn-photon (Two lamps and one leaf)
A leaf gets 100 photons in a second from a red lamp of 660 nm. Then it gets 100 photons in a second from a blue lamp of 450 nm. All of them are taken up. @fig:psn-check-photon has three guesses about the energy that comes in and the number of electrons that are lifted. Which one is right?

::: figure fig:psn-check-photon {fig=b2-12-check-photon width=1}
Three guesses. In each one the left pair is the energy that comes in, and the right pair is the number of electrons that are lifted.
:::
:::
