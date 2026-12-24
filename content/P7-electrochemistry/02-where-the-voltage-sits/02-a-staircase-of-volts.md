---
title: A staircase of volts
---

Shrink until you are as small as an electron and walk through a cell. You start in the left wire, cross a strip of zinc, swim through the water and climb out through the copper. In your hand you hold a small device that shows the electric potential at the place where you are. What do you read on the way?

Try to draw it before you go on. Most first drawings have a slope: high at one end, low at the other, and a smooth line between them.

## Flat, step, flat {#sec:sit-flat-step}

::: definition def:sit-inner-potential (Inner potential) {lean="none: a definition"}
The *inner potential* $\varphi$ of a phase is the electric potential in its interior, far from the borders in the scale of atoms. It is the electric work that brings a small test charge from far away into the phase, divided by the charge. The forces between the test charge and its chemical neighbours are not counted.
:::

Two facts are enough for the whole drawing.

*In a metal at rest $\varphi$ is the same everywhere.* If it were not, there would be a field, and the free electrons would run. They would go on until the field is gone.

*In a liquid with ions at rest $\varphi$ is the same everywhere, too.* Here the ions would run. They are slower, but the end is the same.

So there is no slope in the zinc, none in the water and none in the copper. All that is left for the voltage is the borders, and there it can only jump. @fig:sit-staircase-of-a-cell is the drawing.

::: figure fig:sit-staircase-of-a-cell {fig=p7-02-staircase-of-a-cell width=1}
The inner potential on the way through a cell at rest. Both wires are copper. It is flat in each phase and jumps at each border. Only the distance between the two ends, 1.10 V, can be measured. The heights of the single steps are invented.
:::

This is the answer to the question of the last section. The voltage of a cell is in *no* metal and in *no* liquid. It sits at the borders, and each of them has its share. Volta's place is among them. Where the copper wire touches the zinc there is a step as well, because electrons are held differently in the two metals. A few of them move over, and that is enough for a step. But at rest nothing goes on there that could pay for a current. Volta had one of the steps and took it for the source.

::: figure fig:sit-three-views-border {fig=p7-02-three-views-border width=1}
The border of zinc and water in three views. You see a grey strip in clear water. The particles: a few extra electrons in the skin of the metal, and as many positive charges in the first layers of the water. The symbols: a step $\Delta\varphi$. The direction and the height are drawn for zinc in a thin solution of its ions and are not to scale.
:::

## How many electrons does a step need? {#sec:sit-few-electrons}

A step of potential needs charge, plus on one side and minus on the other, so it is a thin capacitor. How much charge? If it were a good part of a mole, you could weigh it.

::: example ex:sit-how-many-electrons (The charge behind half a volt)
The border of a metal and salty water holds about 20 µC on each square centimetre for each volt. So it has a capacitance of 20 µF/cm², or 0.2 F/m². A plain model of the layer gives 18 [@wikipediadoublelayer2026]. Chapter 4 measures it. Take a step of 0.5 V on 1 cm² of a smooth copper surface.

*Charge.* $20\ \text{µF} \times \qty{0.5}{V} = 10\ \text{µC}$.

*Electrons.* $1.0\times10^{-5}/1.602\times10^{-19} = 6.2\times10^{13}$ on each square centimetre.

*Compare with the atoms.* In the densest face of copper the atoms touch, and there are $1.77\times10^{15}$ of them on a square centimetre. So there is one extra electron for $1.77\times10^{15}/(6.2\times10^{13}) \approx 28$ atoms.

*If zinc ions made it.* Two electrons stay behind for each ion that leaves. This is $1.0\times10^{-5}/(2 \times 96{,}485) = 5.2\times10^{-11}$ mol of zinc, or 3.4 ng.

*Second way.* $6.2\times10^{13}/2 = 3.1\times10^{13}$ zinc atoms. Divided by the $9.2\times10^{21}$ zinc atoms in a gram, this is 3.4 ng again.
:::

::: figure fig:sit-few-electrons {fig=p7-02-few-electrons width=0.8}
Twenty-eight atoms of a metal surface, and the one extra electron that belongs to them at a step of half a volt. The electron is not at one atom. It is drawn there so that you can count it.
:::

You could not find 3.4 billionths of a gram on a kitchen scale, nor on most scales of a laboratory. A voltmeter finds them at once. This is why electrochemistry can see so little so well. It is also a warning: a trace of something else at the surface can move a potential as well.

And the step is steep. If 0.5 V falls over 0.3 nm, about the size of a water molecule, the field is $0.5/(3\times10^{-10}) = \qty{1.7e9}{V/m}$. A molecule in the layer lives in a field that no two metal plates in the air can hold.

## Pull at one step {#sec:sit-pull}

You cannot see the steps, but you can change one. Make the copper solution ten times thinner. Nothing is new at the zinc and nothing in the wires. Only the step between water and copper gets a different height, by 30 mV, and the whole right end sinks by 30 mV. So does the reading.

::: figure fig:sit-move-the-steps {fig=p7-02-move-the-steps width=1}
Left: two staircases with different steps and the same ends. No meter can tell them apart. Right: one step is lower by 30 mV, drawn five times too large, and the end follows. The meter sees this. Heights of single steps invented.
:::

@fig:sit-move-the-steps has the point of the whole chapter in two panels. The left one says what we cannot know: how the 1.10 V are shared among the borders. The right one says what we can know: how much *one* border changes when we change *one* thing. Nearly all of electrochemistry is made from the second panel.

What if a current runs? Then the flat parts tilt a little. The liquid has a resistance, so it needs a field, and @eq:mob-field gives its size. The tilt is worth remembering for later, because in Chapter 13 it takes volts away from a battery.

::: figure fig:sit-check-where-flat {fig=p7-02-check-where-flat width=1}
For question 1. Four drawings of the potential on the way through a cell. The grey parts are metal and the light part is the liquid.
:::

::: check chk:a-staircase-of-volts
1. Which drawing in @fig:sit-check-where-flat shows a cell at rest? Give one reason against each of the others.
2. The potential of the right wire is 1.10 V above the left one. Somebody adds: "So the copper has 0.34 V and the zinc −0.76 V." Which part of this can a meter confirm?
3. How many extra electrons sit on 1 cm² for a step of 0.05 V, with the same 20 µF/cm²?
4. A cell gives 10 mA. In which parts of the staircase do you expect a slope now, and in which part is it largest?
:::

One thing is missing. We said that a few ions leave the zinc and then it stops. Why does it stop after nanograms, and not after milligrams? And why does it start?
