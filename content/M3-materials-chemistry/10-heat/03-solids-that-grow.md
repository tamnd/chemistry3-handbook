---
title: Solids that grow
---

A copper plate is glued to silicon at 20 °C. Nobody pulls at it and nobody pushes. At 100 °C the two are under stress, and the plate is bent. Where does the force come from?

## Why bonds get longer {#sec:xpn-why-longer}

"The atoms shake more, so they need more room." Many people say this, and it is not enough. Look at two atoms and the energy of their bond, as in P5 (@sec:shk-morse). When the atoms shake, their distance swings between two ends. With more heat the swing is wider. If the valley of the energy had the same slope on both sides, the *middle* of the swing would stay where it is. The atoms would shake more, and the solid would not grow at all.

But the valley leans. Pushing two atoms together costs much. Pulling them apart costs less, and less again the farther they are. So each swing goes farther out than in, and its middle moves outwards.

::: figure fig:xpn-valley {fig=m3-10-valley-that-leans width=1 interactive=valley-that-leans}
A bond as a valley of energy, and the middle between the two ends of the swing. This is a model with the Morse curve of P5 and not one certain solid. On the web page you move the energy.
:::

For the Morse curve the shift comes out in one line.

::: derivation der:xpn-middle (How far the middle moves) {lean="none: algebra with one logarithm"}
*We need:* the Morse curve $V = D\,(1 - \mathrm{e}^{-ax})^2$ from @eq:shk-morse, where $x$ is the distance beyond the bottom of the valley.

1. The swing with the energy $V$ ends where $1 - \mathrm{e}^{-ax} = \pm\sqrt{V/D}$.
2. So the two ends are $x = -\dfrac{1}{a}\ln\!\big(1 \mp \sqrt{V/D}\big)$. The outer end has the minus sign.
3. The middle is half of their sum. The two logarithms join, since $(1-\sqrt{V/D})(1+\sqrt{V/D}) = 1 - V/D$:
$$ x_\mathrm{mid} = -\frac{1}{2a}\ln\!\Big(1 - \frac{V}{D}\Big) \approx \frac{1}{2a}\,\frac{V}{D} . $$ {#eq:xpn-middle}

*What it says.* The shift grows evenly with the energy, and the energy grows evenly with the temperature. So a solid gets longer by the same part for each kelvin. A deep valley, with a large $D$, moves less.
:::

## The number for growth {#sec:xpn-growth}

::: definition def:xpn-expansion (Thermal expansion) {concept=thermal-expansion lean="none: a definition of a measured number"}
**Thermal expansion** is the growth of a solid when it gets warmer. The *coefficient of linear expansion* $\alpha_\mathrm{L}$ is the part of its length by which a solid grows for one kelvin:
$$ \Delta L = \alpha_\mathrm{L}\, L\, \Delta T . $$ {#eq:xpn-expansion}
It is given in $10^{-6}\,\mathrm{K^{-1}}$, so in µm for each metre and each kelvin.
:::

Steel has 11.7. A rod of one metre grows by 11.7 µm for each kelvin, about a tenth of the width of a hair. F1 has the number for the *volume* (@sec:var-alpha-kappa). A solid that grows alike in all directions has a volume number three times as large.

Which solids grow least? The derivation gives a hint. A deep valley means a strong bond, and strong bonds also mean a high melting point.

::: figure fig:xpn-strong-bonds {fig=m3-10-strong-bonds-grow-less width=1}
Fourteen metals. The line is a rule of thumb, 2 percent of growth up to the melting point. Expansions at 20 °C are from [@corruccini1961].
:::

Multiply the expansion of a metal by its melting temperature in kelvins. For the fourteen metals of the figure you get between 1.0 and 2.4 percent. Tungsten grows five times less than aluminium for each kelvin, and it goes on growing for four times as many kelvins. In rough words, a metal melts when heat has made it about two percent longer.

Glass and ceramics follow the direction of the rule and not its number. Fused silica has only 0.5. Its open net of rings has room, so its atoms can swing sideways into the holes. And between iron and nickel there is an alloy with about 36 percent of nickel that grows ten times less than steel [@wikipediathermalexpansion2026]. There the magnet order of the iron changes with the heat and works against the growth. Such an alloy is chosen when a length must stay the same.

## Give it room, or pay with stress {#sec:xpn-room}

A steel rod lies between two walls that do not move. It gets 40 K warmer. It wants to grow by the part $\alpha_\mathrm{L}\Delta T$, and it may not. So it is as if somebody had let it grow and then pushed it back by the same strain. The stress is the modulus times this strain:
$$ \sigma = E\,\alpha_\mathrm{L}\,\Delta T . $$ {#eq:xpn-walls}

With 200 GPa this is $200\,000 \times 11.7 \times 10^{-6} \times 40 = \qty{94}{MPa}$. Look at what is missing in the formula. The *length* is not there. A short rod between walls has the same stress as a long one.

The cure is cheap. Give the thing room.

::: figure fig:xpn-gaps {fig=m3-10-gaps-in-a-bridge width=1}
Three ways to give room: a gap with teeth, a roller under one end, and a loop in a long pipe. The sizes of the movement are drawn too large.
:::

## Two solids that are tied together {#sec:xpn-tied}

Now back to the copper on the silicon. No wall holds them. Each one holds the other.

::: example ex:xpn-tied (Copper on silicon)
*Question.* A copper plate of 10 mm sits on silicon. Both get 80 K warmer. How much longer would the copper be if it were free?

*Compute.* The numbers are 16.7 and 2.3 in $10^{-6}$/K. The difference is 14.4. So $14.4 \times 10^{-6} \times 80 \times \qty{10}{mm} = \qty{0.0115}{mm}$, or 11.5 µm.

*Look back.* That is a tenth of a hair, and it sounds like nothing. As a strain it is 1.2 thousandths. The layer between the two has to take this up, each time the chip gets warm and cold again. Many small times can add up to a crack (Chapter 13).
:::

That is why the plate under a chip is asked two questions. It has to lead heat, and it has to grow like silicon. Copper wins the first and loses the second. Aluminium nitride and alumina are nearer to silicon in the second.

If the two strips are thin, they find another way out. They bow.

::: figure fig:xpn-double-strip {fig=m3-10-double-strip width=1 interactive=double-strip}
Two strips of one thickness, tied along their whole length. The one that grows more lies on the outside of the bow. The bow is computed, and its height is drawn as large as it is. On the web page you move the temperature.
:::

::: derivation der:xpn-strip (The bow of a double strip) {lean="none: algebra with a balance of forces and of turning"}
*We need:* two strips of the same thickness $t$, width $b$ and modulus $E$. One wants to grow by $\Delta\alpha\,\Delta T$ more than the other. The pair bends into an arc with the curvature $c$, which is 1 over the radius.

1. The strip that grows more is pushed together by a force $F$. The other one is pulled by the same $F$. Each force makes the strain $F/(Ebt)$.
2. The two forces lie $t$ apart, so they turn with $Ft$. The two bent strips turn back, each with $Ebt^3c/12$. So $Ft = Ebt^3c/6$, and the strain is $F/(Ebt) = tc/6$.
3. Where the strips touch they have one length. The free difference is taken up by the two strains of step 1 and by the bending of the two strips, $tc/2$ each:
$$ \Delta\alpha\,\Delta T = 2\cdot\frac{tc}{6} + 2\cdot\frac{tc}{2} = \frac{4}{3}\,tc . $$
4. So
$$ c = \frac{3\,\Delta\alpha\,\Delta T}{4\,t} . $$ {#eq:xpn-strip}

*What it says.* The modulus has gone. A thin pair bows more than a thick one. The end of a strip of the length $L$ that is held at one side moves by about $L^2c/2$.
:::

Such a strip turns a temperature into a movement, without a battery. It can close a contact or turn a pointer. In the lab at the end of this chapter you compute one and draw it in its true size (@lab:xpn-two-strips-that-grow).

::: figure fig:xpn-check-bow {fig=m3-10-check-which-side-bows width=1}
Two strips, A with 17 and B with 12 millionths for each kelvin. They were tied together at 20 °C and are flat there.
:::

::: check chk:xpn-bow
1. The pair in @fig:xpn-check-bow is warmed to 120 °C. Which of the two pictures is right?
2. The same pair is cooled to −30 °C. What do you see now?
3. A steel plate has a round hole. The plate gets warm. Does the hole get larger or smaller?
4. A rail of steel lies between two others with no gap. It is made half as long. What happens to its stress on a hot day?
:::
