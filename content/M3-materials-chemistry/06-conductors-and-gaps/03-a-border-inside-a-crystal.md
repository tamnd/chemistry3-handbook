---
title: A border inside a crystal
---

One piece of silicon with donors is a resistor. One with acceptors is a resistor too. Now take *one* crystal whose left part is n-type and whose right part is p-type. Something new appears at the border, and it is the heart of every diode, of every solar cell and of every chip.

::: definition def:jnc-junction (p-n junction) {concept=p-n-junction lean="none: a definition of a thing, with nothing to prove"}
A **p-n junction** is the border inside one crystal between a part with donors and a part with acceptors. The bonds go on across it without a break. Only the foreign atoms change.
:::

Two pieces that you press together are no junction. Between two faces there is always air, dirt and a layer of atoms without a neighbour. The crystal has to be one.

## What happens when the two sides meet {#sec:jnc-meet}

On the left the crystal has $10^{17}$ electrons in each cubic centimetre and nearly no electron holes. On the right it is the other way round. What will carriers do that shake in all directions? They spread, as ink spreads in water. Electrons wander to the right, and electron holes wander to the left. When the two meet, the electron falls into the empty seat, and both are gone (@fig:jnc-two-sides).

::: figure fig:jnc-two-sides {fig=m3-06-two-sides-meet width=1 interactive=two-sides-meet}
The border of a junction in five steps, a model with few particles. The filled dots are electrons and the rings are electron holes. The signs in squares belong to the foreign atoms, which cannot move.
:::

Do they go on until all are gone? No, and the reason is what they leave behind. On the left there are donors that have lost their electron for good. Each one is a *positive* ion, held in its seat. On the right there are acceptors with one electron too many, and each is a *negative* ion. So a field grows across the border. It pushes electrons back to the left and electron holes back to the right. With each carrier that crosses, the field gets stronger. Soon the push back is as strong as the wish to spread, and the crossing stops.

What remains is a thin layer without carriers. We call it the *empty zone*. In other books you find *depletion region* or *space charge*. "Empty" means empty of carriers only. All atoms are still there, and the ions in it carry charge. The two charges are equal in size, so the crystal as a whole stays neutral.

## How high is the step? {#sec:jnc-step}

A field across a zone makes a voltage across it. We can find this voltage with a tool that you have, the exponential of Boltzmann (@eq:cha-boltzmann).

::: derivation der:jnc-built-in (The step of voltage) {lean="none: an application of the law of Boltzmann, which is a model for few carriers"}
*What we want.* The voltage $U_\mathrm{b}$ between the two sides when nothing is connected.

*The idea.* Electrons on the right have an energy that is higher by $e U_\mathrm{b}$. In balance the two sides share the electrons as Boltzmann says:
$$ \frac{n_\text{right}}{n_\text{left}} = \mathrm{e}^{-eU_\mathrm{b}/k_\mathrm{B}T} . $$

*Put in the numbers of the two sides.* On the left each donor has given an electron, so $n_\text{left} = N_\mathrm{D}$. On the right there are $N_\mathrm{A}$ electron holes, and by @eq:jnc-product the electrons are $n_\text{right} = n_\mathrm{i}^2/N_\mathrm{A}$.

*Solve.* Take the logarithm:
$$ U_\mathrm{b} = \frac{k_\mathrm{B}T}{e}\,\ln\frac{N_\mathrm{D}N_\mathrm{A}}{n_\mathrm{i}^{2}} . $$ {#eq:jnc-built-in}

*Back.* More foreign atoms make a higher step, but only as a logarithm. Ten times more on one side add 0.06 V. A larger gap makes $n_\mathrm{i}$ much smaller, so it makes the step higher. Keep this for the blue lamp.
:::

And how wide is the zone? Two things decide. A high step needs much charge on both sides. When the foreign atoms are many, a thin layer already holds this charge. For equal numbers $N$ on both sides the width is

$$
w = \sqrt{\frac{4\,\varepsilon_\mathrm{r}\varepsilon_0\,U_\mathrm{b}}{e N}} ,
$$ {#eq:jnc-width}

and you can derive it yourself in @exr:jnc-thinner. Here $\varepsilon_\mathrm{r}$ is the relative permittivity, which is 11.7 for silicon [@wikipediarelativepermittivity2026].

::: example ex:jnc-empty-zone (How thin is the empty zone?)
*A silicon crystal has $10^{17}$ donors in a cubic centimetre on the left and as many acceptors on the right. How high is the step at 300 K, and how wide is the zone?*

*The step.* $N_\mathrm{D}N_\mathrm{A}/n_\mathrm{i}^2 = 10^{34}/10^{20} = 10^{14}$, and $\ln 10^{14} = 32.2$. With $k_\mathrm{B}T/e = 0.02585$ V we get $U_\mathrm{b} = 0.83$ V.

*The width.* In metres, $N = 10^{23}\ \mathrm{m}^{-3}$. The top of the fraction is $4 \times 11.7 \times 8.854 \times 10^{-12} \times 0.833 = 3.45 \times 10^{-10}$, and the bottom is $1.602 \times 10^{-19} \times 10^{23} = 1.602 \times 10^{4}$. The root of the ratio is $1.47 \times 10^{-7}$ m, so 147 nm.

*In cells.* The cell of silicon is 0.543 nm wide, and $147/0.543 = 270$. So the zone is 270 cells wide.

*Back.* The step is smaller than the gap of 1.12 eV. It has to be, as long as the levels of the foreign atoms are not all filled up. And look at the field: 0.83 V across 147 nm is 5.7 million volts for each metre on average. No spark jumps, because the way is so short.
:::

::: figure fig:jnc-empty-zone {fig=m3-06-empty-zone width=1}
Width of the empty zone in silicon at 300 K against the number of foreign atoms, equal on both sides. A model, with powers of ten on both scales.
:::

Could you put a voltmeter on the two ends and read 0.83 V? You could not. It would show zero. The step is there, but nothing flows, because the wish to spread holds it in balance. If it could drive a meter, the crystal would be a battery that never runs down.

## With a voltage {#sec:jnc-with-voltage}

Now a source is connected. There are two ways to do it, and they are not alike at all (@fig:jnc-bands).

*Plus on the p-type side.* The source works against the step and makes it lower. The zone gets thinner. More electrons have enough energy to come over the step, and more electron holes come the other way. Current flows. This is the *forward* direction.

*Plus on the n-type side.* Now the source makes the step higher. It draws the carriers away from the border, and the zone gets wider. With 5 V the zone of our example grows from 147 to 388 nm. An electron on the left has no chance to climb. This is the *backward* direction.

::: figure fig:jnc-bands {fig=m3-06-bands-before-and-after width=1 interactive=bands-before-and-after}
The two bands across a junction: backward voltage, no voltage, forward voltage. In the moving picture you turn the voltage and see the step, the zone and the current.
:::

Read the picture like hills and valleys. Electrons are balls that roll down. Electron holes are like bubbles under a ceiling, and they rise. Without a voltage there is a step for both. A forward voltage takes the step away piece by piece.

## A street with one direction {#sec:jnc-one-way}

How does the current grow? Two streams cross the border all the time. The small one goes *down* the step. It needs no push, so the voltage does not change it. It is small because it is made of the few carriers that sit on the wrong side. Call it $I_0$. The large stream goes *up* the step, and Boltzmann rules it. Without a voltage the two are equal. A forward voltage $U$ lowers the step by $eU$ and multiplies the second stream by $\mathrm{e}^{eU/k_\mathrm{B}T}$. The current is the difference,

$$
I = I_0\left(\mathrm{e}^{eU/k_\mathrm{B}T} - 1\right) .
$$ {#eq:jnc-ideal}

This is the *ideal* junction, a model. A real one often needs a number between 1 and 2 below the voltage, because some pairs meet inside the zone [@wikipediashockleydiode2026]. At large currents the rest of the crystal and the wires take their share of the voltage too.

::: figure fig:jnc-one-way {fig=m3-06-one-way-street width=1}
Current against voltage by @eq:jnc-ideal, in units of $I_0$. To the right it shoots up. To the left it stays at $-1$, however hard you pull.
:::

What does an exponential mean on the bench? Ask which voltage makes the current ten times larger. It is $(k_\mathrm{B}T/e)\ln 10$, and that is 59.5 mV at 300 K. You remember a number close to it. In an electrochemical cell 59 mV stand for one power of ten in a concentration. It is no accident. In both cases a particle with one charge climbs a step, and warmth decides how many make it.

::: figure fig:jnc-sixty {fig=m3-06-sixty-millivolts width=1}
The forward side of @fig:jnc-one-way with powers of ten on the upright scale. The curve becomes a straight line, and each factor of ten costs 59.5 mV.
:::

So 0.1 V more gives 48 times the current. This is why nobody puts a diode straight on a source. A little too much voltage, and the current is fifty times too large. In every lamp something else sets the current: a resistor or a small circuit.

::: check chk:jnc-border
::: figure fig:jnc-check-side {fig=m3-06-check-which-side width=1}
Two junctions between two wires. The letters say which type each part is, and the signs say how the source is connected.
:::

1. In which of the two circuits of @fig:jnc-check-side does a current flow? What happens to the empty zone in the other one?
2. Why is the left side of the empty zone positive? Two streams crossed the border. Say for each one what it did to the charge on the left.
3. The forward voltage of an ideal junction at 300 K goes from 0.40 to 0.52 V. How many times larger is the current?
4. What happens to the step when you make both sides with ten times more foreign atoms?
:::
