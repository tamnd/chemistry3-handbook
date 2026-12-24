---
title: How long you look
---

You have two photographs of the same fan. On one of them it has three blades. On the other one it is a grey disc, and you can see the wall behind it. Which one shows the fan as it is?

## A shutter and a fan {#sec:flx-fan}

Both do. Somebody took them on the same evening, with the same camera, from the same chair. Only one thing was different: how long the shutter was open.

Let the fan turn 20 times in a second. That is 7200 degrees in a second. A shutter that is open for a thousandth of a second sees the blades move by 7 degrees. That is a small blur at the edges, and you count three blades. A shutter that is open for a sixtieth of a second sees them move by 120 degrees. Now each blade has come to where the next one was. Each place on the ring was covered for the same time as each other place, and the picture is an even disc.

::: figure fig:flx-fan {fig=f7-14-shutter-and-fan width=1 interactive=shutter-and-fan}
The same fan with three times of the shutter. These are still pictures, and nothing in them flashes.
:::

So the question "has the fan three blades or is it a disc?" is not finished. It lacks a time. Say "in a thousandth of a second it shows three blades, and in a sixtieth it shows a disc", and nobody will quarrel with you. In the words of this volume: the picture with the short time has a turn by 120° and nothing less. The picture with the long time is a disc, and every turn is a move of it. *The moves belong to the picture, and the picture depends on the time.*

A photograph of a molecule works in the same way, only that the shutter is not a thing you can see.

## The shutter of a method {#sec:flx-shutter}

How long does an instrument look? For most methods no part opens and closes. The time comes from the *question* that you ask.

Think of two whistles. One gives 1000 waves in a second and the other one 1001. You hear one of them, and you must say which it is. After a tenth of a second the two differ by a tenth of a wave, and nobody can tell. After a second they differ by a whole wave. So you must listen for about a second, and no better ear can help you out of it. **To tell two frequencies apart that differ by one wave in a second takes about a second.** If they differ by a thousand waves in a second, a thousandth of a second is enough.

Now let the whistle change. It gives the one note, jumps to the other note, and jumps back, and it does this many times while you listen. You no longer hear two notes. You hear one, in the middle.

This is the case of the fluorine atoms. A fluorine atom in the triangle answers at one frequency, and one on the axis answers at another one. If each atom stays at its place long enough, the instrument tells the two frequencies apart. If the atoms change places before the difference has shown, the instrument finds one frequency, the mean.

::: proposition prop:flx-shutter (The shutter rule) {lean="none: stated, its home is Volume A2 and the calculation belongs to Volume P15"}
Two lines of equal strength lie $\Delta\nu$ apart, counted in waves per second. The atoms jump between the two places, and each jumps $k$ times in a second on the average. When $k$ grows, the two lines become wide and move together. They are one line when $k$ is larger than
$$ \frac{\pi\,\Delta\nu}{\sqrt 2} \approx 2.22\,\Delta\nu . $$ {#eq:flx-shutter}
**This is stated here and not shown.** Chapter 9 of Volume A2 measures with it. We use it as a rule of thumb for other methods and for lines of unequal strength too.
:::

::: figure fig:flx-two-lines {fig=f7-14-two-lines-meet width=1 interactive=two-lines-meet}
Two lines 3000 waves per second apart. From the bottom to the top the atoms change their places faster and faster.
:::

::: example ex:flx-two-lines-become-one (Two lines become one)
*The question.* Two lines of fluorine lie 3000 Hz apart. (1 Hz is one wave in a second.) How often must an atom change its place, so that you see one line?

*Compute.* $2.22 \times 3000 = 6700$ times in a second.

*Say it as a time.* An atom stays at one place for $1/6700$ of a second, which is 0.15 thousandths of a second. If it stays longer than this, there are two lines. If it stays much shorter, there is one.

*The same for infrared light.* Two bands lie 100 cm⁻¹ apart. In waves per second this is $100 \times 3.00\times10^{10} = 3.0\times10^{12}$. The atoms would have to change places $6.7\times10^{12}$ times in a second to make one band of the two. A stay of $1.5\times10^{-13}$ seconds is enough to keep them apart. The slowest vibration of $\ce{PF5}$, at 174 cm⁻¹, needs $1.9\times10^{-13}$ seconds for one swing.
:::

You see how far apart these two are. The one method asks "where were you during the last ten-thousandth of a second?". The other one asks the same for a time that is a thousand million times shorter. For a molecule that changes its shape some millions of times in a second, they must give different answers. Both answers are true.

::: figure fig:flx-clock {fig=f7-14-clock-of-the-methods width=1}
One ruler for all. Above it stands how long five methods need. Below it stands how long five molecules stay in one shape. A method sees the shape at rest if its mark stands to the left of the molecule.
:::

The times below the ruler are estimates. For $\ce{PF5}$ and cyclohexane they come from the height of the way between two shapes, with a simple rule that you will use in @exr:flx-how-many-steps. For ammonia it is the measured swing of the next section.

::: definition def:flx-fluxional (Fluxional molecule) {lean="none: a definition"}
A **fluxional molecule** is a molecule whose atoms go between equal shapes so fast that the method with which you look sees a mean of these shapes. The word needs the method. The same molecule can be fluxional for the magnet and at rest for infrared light.
:::

The Latin word behind it means *flowing*. Do not think of a soft molecule without a shape. $\ce{PF5}$ stays near one shape nearly all of the time, and the jump to the next one is quick. But there are many equal shapes, and it visits them all.

## A ring that turns itself inside out {#sec:flx-chair}

Cyclohexane, $\ce{C6H12}$, is a ring of six carbon atoms in the shape of a chair. Its twelve hydrogen atoms stand at two kinds of places. Six point up or down, along the axis of the ring. The other six point outward. At room temperature the magnet finds one kind of hydrogen. When the substance is cold, it finds two [@wikipediacyclohexaneconformation2026].

The ring can flip. The end that points up goes down, the end that points down goes up, and the chair has become another chair. Look at one hydrogen atom in @fig:flx-chair and follow it. Before the flip it points along the axis. After the flip it points outward. *Each* of the twelve atoms has changed its kind.

::: figure fig:flx-chair {fig=f7-14-chair-that-flips width=1 interactive=chair-that-flips}
Cyclohexane before the flip and after it. The dark balls are the same six hydrogen atoms in both pictures.
:::

The flip needs about 43 kJ/mol [@wikipediacyclohexaneconformation2026]. When it is cold, few molecules have so much, and the atoms stay where they are for a long time. So you can choose with the thermometer which picture you get. Nothing jumps from the one picture to the other. In between the lines get wide, as in @fig:flx-two-lines.

Compare this with benzene. It has one kind of hydrogen too, but for another reason: its ring stands still, and the turns by 60° carry each hydrogen atom to each other one. No move of the chair carries an upright hydrogen atom to an outward one. So one line can come from a *move* or from a *motion*. The spectrum at one temperature does not tell you which.

::: misconception mis:flx-one-is-wrong (One of the two measurements must be wrong)
"Infrared light finds two kinds of fluorine, the magnet finds one. They cannot both be right." This sounds like good sense, because a thing cannot be two and one at the same time. But the two sentences are not about the same time. The first one says "within $10^{-13}$ seconds". The second one says "within $10^{-4}$ seconds". Before you call a measurement wrong, write the time beside each of the two (@sec:flx-shutter). (We know of no study that counted how often people think this. We wrote it down as an easy slip.)
:::

::: figure fig:flx-error-right {fig=f7-14-error-which-is-right width=1}
Two friends and one fan. Each of them has a picture, and each thinks that the other one is wrong.
:::

::: figure fig:flx-check-see {fig=f7-14-check-what-does-it-see width=1}
For the check: three molecules, and how long each of them stays in one shape.
:::

::: check chk:flx-shutter
1. Look at @fig:flx-check-see. Which of the three molecules are at rest for infrared bands 100 cm⁻¹ apart? Which are at rest for two magnetic lines 500 Hz apart?
2. A fan has four blades and turns 20 times in a second. Which time of the shutter makes an even disc?
3. The magnet gets twice as strong, and the distance of two lines in Hz becomes twice as large. Must the atoms jump faster or slower than before, so that you see one line?
4. A friend finds one line for the six hydrogen atoms of benzene and says: "So benzene is fluxional." What is wrong?
:::
