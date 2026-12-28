---
title: A finger on the glass
---

Nothing moves when you draw on a phone. The glass does not give way, no switch closes, and no part of it asks for warmth. Yet the line follows your finger. What does the glass feel?

## You are the other plate {#sec:fie-other-plate}

::: figure fig:fie-finger-steals {fig=m3-07-finger-steals-a-field width=1}
A cut through the glass of a screen. Two stripes lie below it, and field lines go from one to the other. On the right a finger takes some of them away. Drawn, not to scale.
:::

Under the glass lies a grid of thin stripes, rows and columns, of a solid that conducts and lets light through [@wikipediatouchscreen2026]. Where a row crosses a column, the two make a small capacitor. A screen with 12 rows and 16 columns has 192 of them [@wikipediacapacitivesensing2026]. Some of the field between row and column takes the long way: up through the glass, out into the air and back.

Now a finger comes. There is much salt water in you, and salt water conducts. So a part of the field that would have come back ends on your skin. It is lost for the other stripe. The capacitance between row and column gets smaller, and a chip that asks all the crossings, one after the other, sees where.

One question stays. A capacitor needs a way back for its charge, and you do not hold the other wire. How can you be a plate?

You are large. Take a ball of half a metre radius as a rough model of a body, far from everything. Such a ball has a capacitance of $4\pi\varepsilon_0 r = 56$ pF. The spot under your fingertip has about 4 pF, as the next example shows. So your body can take the few charges that the finger asks for, and its voltage hardly changes. It is the large plate that is always at hand.

## Glass, paper, cloth {#sec:fie-stack}

::: example ex:fie-finger (A fingertip on glass)
*The question.* A fingertip lies flat on glass that is 0.70 mm thick. The spot is 50 mm² large. What is the capacitance between the finger and the stripes under the glass? The sizes are chosen, and glass gets $\varepsilon_\mathrm{r} = 7$, chosen too.

*The number.* With @eq:fie-capacitor

$$ C = \frac{8.85 \times 10^{-12} \times 7 \times 50 \times 10^{-6}}{0.70 \times 10^{-3}} = 4.4 \times 10^{-12}\ \mathrm{F} = 4.4\ \mathrm{pF} . $$

*Look back.* With air in the place of the glass it would be 0.63 pF. The glass must be there so that nobody touches the stripes. It must be thin, and it helps that glass leans. One part has three jobs here.
:::

Now lay a sheet of paper on the glass. The field has to go through paper and glass, one after the other.

::: derivation der:fie-stack (Layers add up) {lean="none: two lines with voltages, written here"}
1. The same field lines go through all layers. So the polarization and the field settle such that $\varepsilon_\mathrm{r}\mathcal{E}$ is the same in each layer. Call the charge on one square metre of plate $q$. In each layer $\mathcal{E}_i = q/(\varepsilon_0\varepsilon_i)$.

2. The voltage over a layer is $\mathcal{E}_i d_i$. The voltages add:

$$ U = \frac{q}{\varepsilon_0}\left(\frac{d_1}{\varepsilon_1} + \frac{d_2}{\varepsilon_2} + \dots\right) . $$

3. The capacitance is the charge $qA$ over the voltage:

$$ C = \frac{\varepsilon_0 A}{d_1/\varepsilon_1 + d_2/\varepsilon_2 + \dots} . $$ {#eq:fie-stack}

*Read it.* What counts is thickness *divided by* permittivity. A layer with a small $\varepsilon_\mathrm{r}$ costs more than its thickness says.
:::

Glass of 0.70 mm counts as $0.70/7 = 0.10$ mm of empty space. A sheet of office paper is only 0.1 mm thick, but its permittivity is about 1.4 [@wikipediapermittivity2026], so it counts as 0.07 mm. *One thin sheet of paper is nearly as much in the way as the whole glass.* That is easy to miss if you look at the thickness only.

| Sheets of paper | Counts as, mm | Capacitance, pF | Of the bare glass |
| --: | --: | --: | --: |
| 0 | 0.10 | 4.43 | 100 % |
| 1 | 0.17 | 2.58 | 58 % |
| 2 | 0.24 | 1.82 | 41 % |
| 3 | 0.31 | 1.41 | 32 % |
| 5 | 0.46 | 0.97 | 22 % |
| 10 | 0.81 | 0.54 | 12 % |

*Table: Finger, paper and glass, computed with @eq:fie-stack and the sizes of @ex:fie-finger. Real paper always has a little air under it, so the real numbers are smaller.*

::: figure fig:fie-sheets {fig=m3-07-sheets-of-paper width=1}
The capacitance of a finger through sheets of paper, computed. The first sheets cost most.
:::

At which sheet does a phone stop? The table cannot say. That depends on the noise in the phone and on its program, which decides when a small change is called a finger. Some phones can be set to feel more, for people who wear gloves. Then they also feel things that are not there [@wikipediatouchscreen2026]. In @lab:fie-what-does-the-glass-feel you try it. Write down your guess first.

## Who works, who does not {#sec:fie-who-works}

::: figure fig:fie-pencil {fig=m3-07-pencil-foil-finger width=1}
Five things over a screen, and why each of them works or does not. Our reading, not a test.
:::

The foil is only drawn: no metal goes on your screen, for it can scratch the glass.

What must a thing have to be felt? Two properties, and both are needed. It has to *conduct*, so that charges can come to the spot. And it has to be joined to *something large*, so that there are charges to come. A finger has both. The wooden end of a pencil has neither. The wood leans a little in the field, but no charges come through it. A pen for a screen has a tip and a shaft that conduct, and through them your hand takes part [@wikipediacapacitivesensing2026].

A cloth or a glove is a layer more, with a permittivity not far from 1, because it is full of air. A thin one takes away a half, a thick one nearly all. Some gloves have a thread that conducts in the tip of the finger [@wikipediatouchscreen2026]. Then the finger ends outside the glove.

A drop of water on the glass is a nuisance. Water conducts a little and leans much, so it changes the field too. A small amount is enough to make some screens fail [@wikipediacapacitivesensing2026]. That is one more reason why the glass of a phone should be dry in our lab.

And pressing hard? The glass is stiff and does not notice. But a fingertip is soft, and under pressure its spot gets wider. More area is more capacitance. So a phone can guess that you press, without feeling any force.

*The idea is older than you may think.* Eric Johnson in England described such a screen for the people who guide aeroplanes in 1965. Bent Stumpe and Frank Beck built clear ones at CERN, one of each kind, in 1972 and 1977 [@wikipediatouchscreen2026]. The first telephone with such a screen was sold in 2007.

::: figure fig:fie-check-glove {fig=m3-07-check-with-a-glove width=1}
For the check questions. A finger on the glass, and a finger in a glove of 1 mm with a permittivity of 1.6, both invented.
:::

::: check chk:fie-a-finger-on-the-glass
1. Use @fig:fie-check-glove. The glass counts as 0.10 mm of empty space. As how much does the glove count, and which share of the capacitance is left?
2. A maker wants a phone that works with gloves. Would you make the glass thinner, or choose a glass that leans more? Which other job of the glass speaks against you?
3. Suppose that somebody holds a cold sausage by one end and draws a line with the other end. Should it work? If it does, which idea about the screen is wrong?
:::
