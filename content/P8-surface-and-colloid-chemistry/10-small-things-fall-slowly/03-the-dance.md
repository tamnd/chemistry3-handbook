---
title: The Dance
---

Put a drop of thin milk under a strong microscope, and nothing in it rests. Each small ball trembles, turns, jumps to the side and comes back. You could watch it for a year. The botanist Robert Brown saw this in 1827 with small grains out of pollen, then with powder of glass, and even with a bit of the Sphinx [@pearle2010]. The trembling has his name.

::: figure fig:stl-look-here {fig=p8-10-look-here-first width=1}
One grain among the molecules of water. All of them hit it. The thick arrow is what is left when all hits of one moment are added.
:::

## Hits that do not cancel {#sec:stl-hits}

**Brownian motion** is the ceaseless motion of a small piece in a liquid or a gas that comes from the hits of the molecules around it. P1 tells how Perrin proved it (@sec:perrin-counts). Here we only need the reason and the size.

The molecules of the water hit the grain from all sides, without end. The hits from the left and from the right are nearly equal in number. But only nearly. In one moment a few more come from the left, and in the next one a few more from above.

::: figure fig:stl-hits {fig=p8-10-hits-that-do-not-cancel width=1}
The same grain in three moments. The arrows are the sum of the hits on each side, and below is what is left. Nobody aims, and no direction is better than another. Simulated.
:::

So the grain gets a small push, and then another one in a new direction. It does not matter that each push is tiny. It matters that there is no end of them.

## The root of time {#sec:stl-root-of-time}

How far does a grain get by such pushes? You know the answer from the walk without an aim: the *square* of the way grows with the time, $\langle x^2\rangle = 2Dt$. In four times the time the grain gets only twice as far.

::: figure fig:stl-path {fig=p8-10-path-of-a-grain width=1 interactive=stl-path-of-a-grain}
A walk of a grain, seen as a whole, and a tenth of its time under a lens. The small part looks as wild as the whole. Simulated. On the web page you can choose the number of steps.
:::

::: figure fig:stl-root-of-time {fig=p8-10-root-of-time width=1}
The typical way to one side against the time, for three grains in water at 25 °C. Both scales go in steps of ten. All lines have the slope one half. Computed.
:::

What is $D$ for a grain? The warmth pushes, and the liquid holds back.

::: law law:stl-stokes-einstein (The diffusion of a ball) {lean="none: a law of Einstein, derived for the grain in a problem of this chapter from two flows that cancel"}
A ball of the diameter $d$ in a liquid of the viscosity $\eta$ has the diffusion coefficient
$$ D = \frac{k_\mathrm{B}T}{3\pi\eta\,d} . $$ {#eq:stl-stokes-einstein}
The typical way to one side in the time $t$ is $\sqrt{2Dt}$. The law holds for a ball that is large beside the molecules of the liquid, and far from walls and other balls.
:::

You met it in P4 for a molecule, with the radius in place of the diameter (@eq:cro-stokes-einstein). Look at what does *not* stand in it: the density. A ball of gold dances like a ball of wax of the same size. In @exr:stl-law-of-the-dance you will find the law yourself.

::: example ex:stl-dance (One second and one hour)
How far do the four grains of quartz get to one side in one second, and in one hour? Compare with the fall.

*For 1 µm.* $D = 4.116\times10^{-21}/(3\pi \times 8.90\times10^{-4} \times 1.0\times10^{-6}) = 4.9\times10^{-13}$ m²/s. In one second $\sqrt{2 \times 4.9\times10^{-13}} = 9.9\times10^{-7}$ m. In one hour the way is $\sqrt{3600} = 60$ times as long.

| Diameter | Dance in 1 s | Fall in 1 s | Dance in 1 h | Fall in 1 h |
| --- | --- | --- | --- | --- |
| 10 µm | 0.31 µm | 101 µm | 19 µm | 36 cm |
| 1 µm | 0.99 µm | 1.01 µm | 59 µm | 3.6 mm |
| 100 nm | 3.1 µm | 0.010 µm | 0.19 mm | 36 µm |
| 10 nm | 9.9 µm | 0.0001 µm | 0.59 mm | 0.36 µm |

*Look back.* In one second a grain of 1 µm falls and dances equally far. In an hour the fall has won, sixty to one. The smallest grain dances in one second a hundred thousand times as far as it falls. Its "31 years" for ten centimetres are a number without a meaning.
:::

## Who wins? {#sec:stl-who-wins}

::: figure fig:stl-fall-against-dance {fig=p8-10-fall-against-dance width=1}
The fall and the dance of a grain of quartz in one second against its size. The two lines cross at 1 µm. For an hour both lines go up, the fall by more, and the crossing moves to 0.19 µm. Computed.
:::

The fall goes with the time, and the dance only with its root. So if you wait long enough, the fall beats the dance for every grain. In one second the border is at 1 µm, in one hour at 0.19 µm, in one day at 0.10 µm. Does this mean that in the end every grain lies on the floor?

No, and here most people go wrong. A grain on the floor is not at rest. The next push may lift it. The question is not whether a grain ever comes down. All of them do. The question is how high they are thrown up again, and this is a question about energy.

## No arrow points up {#sec:stl-no-arrow}

Before we count the energy, look at the grain that hovers in the middle of the glass. What holds it up?

::: figure fig:stl-no-push {fig=p8-10-no-hidden-push width=1}
What acts on a hovering grain, and what people draw beside it. The lift is there, and it is smaller than the weight. The other two arrows do not exist.
:::

There is the lift of the water, and it is too small. There is no other force that points up, no push of the crowd below and no wish of the grain to spread. The hits come from below as often as from above. And yet some grains go up. A few of them happened to get more hits from below in the last second, and in the next second it will be others.

Compare it with a slow lift in a house in which people press the buttons without looking. Nobody wants to go to the tenth floor. You will still find somebody there.

::: check chk:stl-dance (Check yourself)
1. A grain gets 2 µm away in one second. How long does it need for 20 µm, typically?
2. Two balls have the same size. One is of gold and the other of wax. Which one dances farther in a second? Which one falls faster?
3. The water gets warmer, from 25 to 50 °C, and its viscosity falls to 0.55 mPa s. By which factor does $D$ grow, and what does most of it?
4. "In a month the fall beats the dance even for a grain of 100 nm, so in a month all of them lie on the floor." What is right in this sentence, and what is wrong?
:::
