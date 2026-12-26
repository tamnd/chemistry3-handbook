---
title: Smooth or wild
---

Open a tap a little. A clear rod of water comes down, as if it were glass. Open it further, and the rod gets rough and loud. It is the same water. What has changed?

## A thread of colour {#sec:cnv-thread}

In 1880 Osborne Reynolds put a glass tube into a long tank with glass sides. The mouth of the tube was wide like a trumpet. Through a thin pipe he let a thread of coloured water run into the mouth, and he opened the valve at the far end step by step [@reynolds1883].

::: figure fig:cnv-history-reynolds {fig=t2-05-history-reynolds width=1}
The tank of Reynolds in his paper of 1883, drawn by us after his words. The tank is 6 ft long, and the tube is 4 ft 6 in long and about an inch wide in the largest case. The tank stands about 7 ft above the floor, and the observers look from a platform.
:::

When the water was slow, the thread went through the whole tube as a straight line. Then, at a certain speed and always some way behind the mouth, the thread broke up all at once. The colour filled the tube. In the light of an electric spark he saw that the cloud was a mass of curls. We call these curls *eddies*.

He tried tubes of three widths and water of several temperatures. In a tube of half the width the thread broke at twice the speed. In warm water it broke at a lower speed than in cold water. One combination of speed, width and viscosity sorted all his cases (@fig:cnv-dye-thread).

::: figure fig:cnv-dye-thread {fig=t2-05-dye-thread width=1 interactive=cnv-dye-thread}
A thread of colour in a pipe for four Reynolds numbers. The first two are smooth. In the third the thread breaks now and then, and in the fourth it is gone after a short way. The curls are drawn by a rule with chance and a fixed seed, and they are no solution of the equations of flow. On screen a slider moves the speed.
:::

## The number that sorts them {#sec:cnv-reynolds}

Two things work against each other in the pipe. The stream carries its push along. The viscosity hands the push over to the slow layers at the wall and so evens out each small curl. Compare them as a race of two times, in the way of Chapter 1.

A curl crosses the pipe with the stream in a time of about $L/u$. Viscosity evens it out in a time of about $L^2/(\eta/\rho)$. Here $\eta/\rho$ is the viscosity divided by the density. It has the unit m²/s, and it does for the push what $D$ does for molecules. The ratio of the two times is a pure number.

::: definition def:cnv-reynolds (Reynolds number) {lean="none: a definition"}
The **Reynolds number** of a flow with the speed $u$ and the length $L$ is
$$ \mathrm{Re} = \frac{\rho u L}{\eta} . $$ {#eq:cnv-reynolds}
For a pipe $u$ is the mean speed $\bar u$ and $L$ is the inner diameter $d$.
:::

In one sentence: $\mathrm{Re}$ says how many times slower viscosity is than the stream. When it is small, each curl dies before it has moved on. When it is large, curls live long, get stretched and break into new ones. Then the flow is a **turbulent flow**. The other kind, in which each layer glides over the next one, is the smooth or *laminar* flow of Chapter 2.

For a round pipe these are the borders:

| $\mathrm{Re}$ in a pipe | Flow |
| --- | --- |
| below about 2100 | smooth, and each disturbance dies out |
| 2100 to 4000 | now the one, now the other |
| above about 4000 | turbulent, in all common pipes |

The borders are found by measuring. The lower one is quite safe. The upper one depends on care. In 1914 Stanton and Pannell sent air and water through a tube of 3.6 mm. With a common mouth the flow could stay smooth up to about 3000. With a mouth like a bell it stayed smooth up to 16,000 [@stantonpannell1914]. So above 2100 the smooth flow is like a pencil on its tip. It can stand, and a small push ends it.

::: example ex:cnv-tap (Water in a tap)
Cold water runs with 0.50 m/s through a pipe of 15 mm. Is it smooth?
$$ \mathrm{Re} = \frac{\qty{998}{kg/m^3}\times\qty{0.50}{m/s}\times\qty{0.015}{m}}{\qty{1.00e-3}{Pa.s}} = \qty{7500}{} . $$
It is turbulent. The flow turns smooth when the speed falls below 0.14 m/s. That is a tap which gives 1.5 L in a minute.

*Look back.* For water of 20 °C the number is close to "speed in m/s times diameter in mm times 1000". With this rule you can do it in your head: 0.5 times 15 is 7.5.
:::

::: figure fig:cnv-re-from-body-to-ship {fig=t2-05-re-from-body-to-ship width=1}
Reynolds numbers from a bacterium to a ship, on an axis that goes in powers of ten. The tap is our example, and the others are typical values from one list [@wikipediareynoldsnumber2026]. For a body in a fluid $L$ is the length of the body, so the borders of the pipe do not hold there.
:::

## Two profiles {#sec:cnv-profiles}

In smooth flow the speed across the pipe is a parabola, and the middle runs twice as fast as the mean (Chapter 2). In turbulent flow the eddies carry fast water to the wall and slow water to the middle. So the profile gets flat, and nearly all the change is left to a thin layer at the wall (@fig:cnv-two-profiles).

::: figure fig:cnv-two-profiles {fig=t2-05-two-profiles width=1}
The speed across a pipe with the same mean speed in both cases, computed. The smooth flow is a parabola. The turbulent one is for a Reynolds number of 20,000, by the same model as in @fig:cnv-film-as-if.
:::

The measurements of 1914 show it with one number, the mean speed divided by the speed in the middle. At $\mathrm{Re}$ = 2500 it is 0.5, as the parabola says. At 70,000 it is 0.81 [@stantonpannell1914]. The mean came nearer to the middle, because the profile got flatter.

## The quiet layer {#sec:cnv-quiet-layer}

An eddy cannot go through the wall. It cannot even get close to it with its full size, for it needs room to turn. So there is always a layer at the wall in which viscosity wins, also in the wildest flow (@fig:cnv-quiet-layer).

::: figure fig:cnv-quiet-layer {fig=t2-05-quiet-layer width=1}
Eddies near a wall. The nearer to the wall, the smaller they are, and in the lowest tenth of a millimetre there are nearly none. The heat must cross this layer from molecule to molecule. Drawn by hand, with the scale of the pipe of this chapter.
:::

For our pipe with 25 mm and $\mathrm{Re}$ = 20,000 this layer is 0.1 mm to 0.15 mm thick. That is the thickness of a sheet of paper, or of two. For heat it is the narrow door that everything must pass. In the middle of the pipe an eddy carries heat over a millimetre in some hundredths of a second. Through still water the clock of Chapter 1, with the heat in place of the sugar, needs 3.5 s for the same way.

Now you can say what a faster stream does. It does not make the water conduct better. Its eddies get closer to the wall, and the quiet layer gets thinner.

::: figure fig:cnv-thinner-with-speed {fig=t2-05-thinner-with-speed width=1}
The film for heat in a pipe of 25 mm with water of 20 °C, computed with @eq:cnv-pipe of the next section. Twice the speed makes the film 1.7 times thinner.
:::

Twice the speed gives only 1.7 times the heat, and it costs much more push from the pump (Chapter 6). That is why nobody makes the stream as fast as possible.

::: check chk:smooth-or-wild
1. Oil with $\rho$ = 900 kg/m³ and $\eta$ = 0.090 Pa s runs with 1.0 m/s in a pipe of 50 mm. Which flow is it?
2. The water in a pipe gets warmer, and its viscosity falls to half. The speed stays. What happens to $\mathrm{Re}$?
3. In a pipe the speed in the middle is 1.9 times the mean. Smooth or turbulent?
4. Why does the water at the wall not move, although the stream is turbulent?
:::
