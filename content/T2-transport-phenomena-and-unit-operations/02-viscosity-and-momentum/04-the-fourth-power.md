---
title: The fourth power
---

Water comes to your tap through a pipe. Blood goes through vessels, and oil through a line across a country. How much comes through, and what does a narrow place cost?

## Rings in a pipe {#sec:vsc-rings}

In a pipe the layers are not flat. They are tubes inside tubes, like a telescope that you pull out. The outer one sticks to the wall. The one in the middle is the fastest.

::: figure fig:vsc-pipe-ring {fig=t2-02-pipe-ring width=1}
Cut out a plug of liquid around the axis, with the radius $r$. The pressure pushes on its two ends, and the liquid around it holds it back along its side. In a steady flow the two are equal.
:::

Here the slice is a plug around the axis, with the radius $r$ and the length $L$ of the pipe (@fig:vsc-pipe-ring). At the front the pressure is higher than at the back by $\Delta p$. This pushes with $\pi r^2\,\Delta p$. The drag on the side of the plug is $2\pi rL\,\tau_\mathrm{s}$. The flow is steady, so both are equal:
$$ \tau_\mathrm{s} = \frac{\Delta p}{2L}\,r . $$ {#eq:vsc-pipe-stress}

The flux of momentum is zero on the axis and grows in a straight line up to the wall. You know this from the film, where it grew with the weight. From here the way is the same.

::: theorem thm:vsc-pipe (Hagen and Poiseuille) {lean="none: a result about a model of a liquid; the derivation stands below"}
A smooth, steady flow through a round pipe of the radius $R$ and the length $L$ has the speed
$$ u(r) = \frac{\Delta p}{4\eta L}\,(R^2 - r^2) , $$ {#eq:vsc-pipe-profile}
and the volume that comes through in a second is
$$ \dot V = \frac{\pi R^4}{8\eta}\,\frac{\Delta p}{L} . $$ {#eq:vsc-pipe-flow}
The mean speed is half of the greatest speed.
:::

::: derivation der:vsc-pipe (Two integrals across the pipe) {lean="none: a shell balance and two integrals"}
1. Newton's law gives $\mathrm{d}u/\mathrm{d}r = -\Delta p\,r/(2\eta L)$.
2. Integrate, with $u = 0$ at the wall $r = R$. This gives @eq:vsc-pipe-profile.
3. A ring between $r$ and $r + \mathrm{d}r$ has the area $2\pi r\,\mathrm{d}r$. Through it runs $u(r)\,2\pi r\,\mathrm{d}r$ in a second.
4. Add up all rings: $\displaystyle\int_0^R (R^2 - r^2)\,2\pi r\,\mathrm{d}r = \frac{\pi R^4}{2}$. Times $\Delta p/(4\eta L)$ this is @eq:vsc-pipe-flow.
5. The mean speed is $\dot V/(\pi R^2) = \Delta p\,R^2/(8\eta L)$. The speed on the axis is $\Delta p\,R^2/(4\eta L)$, twice as much.
:::

::: figure fig:vsc-pipe-profile {fig=t2-02-pipe-profile width=1}
The speed across a pipe with a radius of 1 mm, with 1 mL of water in a second. The mean is half of the speed on the axis. Computed.
:::

Why the *fourth* power? Count where it comes from. A pipe of twice the width has four times the area, and this gives two powers. In a wide pipe the middle is also farther from the wall that holds it, and so the liquid there is four times as fast. This gives the two others.

## Half the width {#sec:vsc-half-the-width}

Now the prediction. Half the diameter is half the radius. $(1/2)^4$ is one sixteenth. So the right answer is *a sixteenth*.

::: figure fig:vsc-check-predict-pipe {fig=t2-02-check-predict-pipe width=1}
Halve the radius and halve the flow four times. Two halvings come from the area, and two come from the speed.
:::

::: example ex:vsc-pipe (What does a narrow pipe cost?)
1 mL/s of water goes through 10 cm of a pipe with a radius of 1.0 mm. Which pressure does it need?
$$ \Delta p = \frac{8\eta L\dot V}{\pi R^4} = \frac{8\times\qty{0.0010}{}\times\qty{0.10}{}\times\qty{1.0e-6}{}}{\pi\times(\qty{1.0e-3}{})^4}\ \text{Pa} = \qty{255}{Pa} . $$
This is the pressure below 2.6 cm of water. With a radius of 0.50 mm the same flow needs sixteen times as much, 4.1 kPa. And with 0.90 mm, only a tenth less, it needs 1.52 times as much.

*Look back.* A layer of lime of a tenth of a millimetre would be hard to see. The pump feels it as half as much pressure again.
:::

::: figure fig:vsc-fourth-power {fig=t2-02-vsc-fourth-power width=1 interactive=vsc-fourth-power}
The flow through a pipe against its radius, with the same pressure. A tenth less in the radius leaves two thirds of the water. On screen a slider changes the radius, and cups show the flow.
:::

What if only a short piece is narrow? The same flow must go through all pieces, one after the other. Each piece takes its share of the pressure, and the narrow one takes most of it (@fig:vsc-narrow-place).

::: figure fig:vsc-narrow-place {fig=t2-02-narrow-place width=1}
A pipe with one tenth of its length narrowed to half the width, and the pressure along it. The narrow tenth takes 64 % of all the pressure.
:::

::: example ex:vsc-narrow-place (One narrow tenth)
In one tenth of its length a pipe has half the width. How much of the flow is left with the same pressure? Give the resistance of a tenth of the wide pipe the number 1. The nine wide tenths have 9, and the narrow tenth has 16. Together this is 25 in place of 10. So the flow falls to $10/25 = 40$ %, and the narrow tenth takes $16/25 = 64$ % of the pressure.

*Look back.* When something flows too little, look for the narrowest place first. Here all the other places together count less than this one.
:::

::: figure fig:vsc-sixteen-thin-for-one {fig=t2-02-sixteen-thin-for-one width=1}
Sixteen pipes of half the width carry as much as one pipe of the full width. Together they have four times the area and eight times the wall.
:::

Nature has both. A tree has thousands of thin tubes side by side in place of one wide one. It loses much of the flow, and it gains something else: when an air bubble blocks one tube, the others still work.

## Two people and many glass tubes {#sec:vsc-poiseuille-story}

::: figure fig:vsc-history-poiseuille {fig=t2-02-history-poiseuille width=1}
Two people found the same law at the same time. Hagen built with water and used tubes of brass. Poiseuille studied the blood and thought of its thin vessels.
:::

Gotthilf Hagen built harbours and dikes and taught in Berlin. In 1839 he sent water through brass tubes and compared the pressure for different widths. His measurements gave the power 4.12. He wrote that the true number is probably 4, since his tubes were not measured well enough for more [@wikipediahagen2026]. Think of the courage in this sentence. An error of 1 % in the width makes 4 % in the flow.

Jean Poiseuille in Paris was a physicist and physiologist. He wanted to know how blood gets through the thinnest vessels, and he found the same law on his own, by experiments from 1838 on. He published it in 1840 and 1846 [@wikipediapoiseuille2026]. The derivation with rings came later, when others had the idea that a liquid sticks to the wall. We read this story in two general articles. We did not open the old papers.

## Smooth or rough? {#sec:vsc-reynolds}

All formulas of this section need layers that slide over each other in an orderly way.

::: definition def:vsc-laminar (Laminar flow) {lean="none: a definition"}
A **laminar flow** is a flow in smooth layers that do not mix. Only single molecules change from layer to layer.
:::

::: figure fig:vsc-ring-of-dye {fig=t2-02-ring-of-dye width=1}
What Osborne Reynolds saw in 1883. A thread of coloured water runs along a glass pipe. In slow water it stays a thread. In fast water it breaks up at some place and fills the pipe. Drawn after a description.
:::

Osborne Reynolds showed it in 1883 with a thread of dyed water in a glass pipe. In slow water the thread stayed straight through the whole pipe. When he opened the valve wider, the thread broke up at some point and coloured all the water behind it [@wikipediareynolds2026]. Then the fourth power is over, and whole lumps of liquid carry the momentum in place of single molecules.

> **One number says which.** Compare how fast the flow carries momentum along with how fast the molecules carry it across. The *Reynolds number* is $\mathrm{Re} = \rho\,\bar u\,d/\eta$, with the diameter $d$ of the pipe. Below about 2300 the flow in a long pipe is smooth [@wikipediareynoldsnumber2026]. Chapter 5 is the home of this number and of its relatives. Here it only answers the question "may I use the formula?"

Test the example above. The mean speed of 1 mL/s in a pipe of 1 mm radius is 0.32 m/s, so $\mathrm{Re} = 998\times0.32\times0.0020/0.0010 = 640$. The formula holds. For a water pipe in a house with 0.8 m/s and 25 mm it is 20,000, and the formula is wrong. For that pipe you need Chapter 6. And the film of 1 mm of water in @sec:vsc-film-profile would have 3300 with its thickness in place of the diameter. It is not smooth.

::: check chk:the-fourth-power
1. The pressure on a pipe is doubled, and the pipe is made twice as long. What happens to the flow?
2. A pipe has 20 % more radius than another one. By how much is its flow larger?
3. In @fig:vsc-ring-of-dye the flow is made slower again. What do you expect of the thread?
4. Syrup of 58.5 mPa s flows with 0.10 m/s through a pipe of 10 mm. Is the flow smooth?
:::
