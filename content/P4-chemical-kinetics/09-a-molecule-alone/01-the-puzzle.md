---
title: The puzzle
---

A single step of one molecule: this is the simplest thing that a molecule can do. It opens, or it falls apart, or it turns into something else. Why should this be a puzzle?

::: definition def:alo-unimolecular (Unimolecular reaction) {lean="none: a definition"}
In a **unimolecular reaction** one molecule changes by itself, over its own pass. It falls apart, or its atoms take a new order. No other molecule is part of what goes over the pass.
:::

The word speaks about an *event*, and "order one" speaks about a *measurement* (@def:fas-order in P2). The two often come together, and this chapter asks when they do not.

## What order one says {#sec:alo-order-one}

Order one means that the constant does not depend on how much gas there is. In 1921 Daniels and Johnston let $\ce{N2O5}$ fall apart in a flask, with little of it and with much of it [@daniels1921]. Here are six of their runs.

| temperature | start pressure, kPa | $k$, 1/s |
| --- | --- | --- |
| 65 °C | 4.3 | $5.75 \times 10^{-3}$ |
| 65 °C | 42.6 | $4.83 \times 10^{-3}$ |
| 65 °C | 92.8 | $4.88 \times 10^{-3}$ |
| 45 °C | 12.6 | $4.88 \times 10^{-4}$ |
| 45 °C | 45.4 | $5.15 \times 10^{-4}$ |
| 45 °C | 46.4 | $4.90 \times 10^{-4}$ |

At 65 °C the pressure goes up by a factor of more than 20. A step of two partners would make this constant more than 20 times as large. It gets a little *smaller*, by 15 percent, and the thinnest gas is the hardest to measure. So the gas is of order one, as far as these runs can tell (@fig:alo-order-one-over-a-range).

::: figure fig:alo-order-one-over-a-range {fig=p4-09-order-one-over-a-range width=0.97}
The constants of 1921 against the start pressure, each divided by the mean of its temperature. Dots: measured [@daniels1921]. The grey line shows what a step of two partners would do.
:::

(You know from Chapter 6 that this decay has three steps behind it. In 1921 nobody knew it, and everybody took it for a single step. Let us think with them for a while. The puzzle is the same for the first step, the opening, and @sec:alo-why-so-late comes back to the difference.)

Order one tells you how each molecule spends its time. In every second each one has the same small chance to go, and it does not matter how long it has waited. The mean wait is $1/k$ (@eq:req-mean-time in F1). At 25 °C this is 8 hours.

## A nucleus and a molecule {#sec:alo-nucleus-molecule}

A nucleus behaves in the same way: the same chance in each second, and no memory. So why not say that a molecule "decays"? Because of @fig:alo-nucleus-and-molecule.

::: figure fig:alo-nucleus-and-molecule {fig=p4-09-nucleus-and-molecule width=0.95}
How many times faster than at 25 °C? The constant of a nucleus stays, and the constant of $\ce{N2O5}$ grows by a factor of 144 up to 65 °C. Dots: averages of 1921 [@daniels1921]. Lines: computed.
:::

From 25 to 65 °C the constant of $\ce{N2O5}$ grows 144 times. The activation energy is 103.6 kJ/mol, and this is a price that a molecule must *pay*. A molecule with the usual energy of the room cannot pay it. Only one in about $10^{18}$ can.

Now the puzzle is sharp. Write down three sentences:

1. *A molecule must have much energy before it can fall apart.* The temperature says so.
2. *It gets this energy from somebody else.* It cannot make energy.
3. *Nobody else takes part.* The order says so.

If the "somebody else" is a second molecule, then twice as much gas means twice as many hits. Twice as many molecules should get the energy, and the constant should double. It does not. So where does the energy come from?

## Light from the walls? {#sec:alo-light}

In 1919 the physicist Jean Perrin wrote a long paper with the title "Matière et lumière", matter and light [@perrin1919]. The idea that is connected with his name goes like this. A warm wall glows. We cannot see this light in a room, because it is infrared, but it is there. It fills every flask, and it does not care how much gas is inside. If a molecule takes its energy from this *light*, the three sentences agree. The temperature matters, since a warmer wall glows more. Energy comes from outside. And the order is one, because the light is the same for each molecule, in a thin gas and in a dense one.

It is a good idea, because it explains all that was known, and because you can test it. Let us do so.

::: example ex:alo-light-test (Is there enough light?)
*What is needed.* One portion of light must carry the whole price. For 103.6 kJ/mol this is a wavelength of 1155 nm or less.

*What there is.* The law of a glowing body at 25 °C gives the number of such portions. Each square metre is hit by $2.2 \times 10^{7}$ of them in a second. In the same time $3 \times 10^{27}$ molecules of air hit it.

*What a molecule catches.* Say that a molecule catches every portion that comes near it, on an area of 0.35 nm², from all sides. That is generous. It catches $4 \times 2.2\times10^{7} \times 0.35\times10^{-18} = 3 \times 10^{-11}$ portions in a second. So it waits for 1000 years.

*The gas of 1921* waits for 8 hours. The light is too weak by a factor of a million.
:::

There is a second test, and you do not need a laboratory for it. Put the flask in the sun. The sun sends $3.5 \times 10^{21}$ portions of this kind in a second to each square metre. That is $1.6 \times 10^{14}$ times what the walls send to the same square metre. The walls shine from all sides and the sun from one, so for a molecule it is still $4 \times 10^{13}$ times as much. If light from the walls takes 8 hours, sunlight must do it in less than a nanosecond (@fig:alo-light-from-the-walls). Nothing of the sort is seen.

::: figure fig:alo-light-from-the-walls {fig=p4-09-light-from-the-walls width=1}
The idea of 1919 and two tests. The numbers are portions of light below 1155 nm, on one square metre in one second. Computed for a glowing body at 25 °C and for the sun above the air.
:::

So the idea is dead. It has the right order and the right change with the temperature, and still it is wrong by a factor of a million. Remember this case when somebody says that a mechanism "explains the data". This one explains the *shape*. The *size* is a question of its own, and you should always ask it.

It was not a foolish idea. It was discussed in serious journals for nearly ten years [@zambelli2012]. It put its finger on the right place: the energy must come from somewhere. The answer that has lasted came from somebody who kept the hits.

## One word was too fast {#sec:alo-one-word}

Go back to the three sentences and to the sentence after them. "Twice as many hits, so the constant should double." There is a hidden word in it. Can you find it?

It is the word *so*. More hits give energy to more molecules, that is right. But what else do hits do? Think about it before you read on.

::: check chk:the-puzzle
1. A gas falls apart with order one. Its constant is 0.002 per second. What is the mean wait? What is it when half of the gas has been pumped out?
2. Which of the three observations in @fig:alo-check-puzzle is the reason for the whole puzzle, together with order one? What do the two others say?
3. A step needs 200 kJ/mol. Which light would have to do the work? Is there more or less of it from a wall at 25 °C than for 103.6 kJ/mol?
4. Why is the sun such a hard test for the idea of the walls?
:::

::: figure fig:alo-check-puzzle {fig=p4-09-check-puzzle width=1}
For the check question 2. Three observations on a gas that falls apart.
:::
