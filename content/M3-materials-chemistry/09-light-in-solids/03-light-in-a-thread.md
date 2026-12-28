---
title: Light in a thread
---

A lamp sends its light to all sides, and after a hundred metres little is left on each spot. A thread of glass does better. It takes the light in at one end, keeps it for a hundred kilometres, round every bend, and gives it back at the other end. Two things must be right for this job: the light must not get *out*, and it must not get *lost*.

## A ray that cannot leave {#sec:lum-cannot-leave}

Go back to the law of refraction (@eq:lum-refraction), and send the ray the other way, from glass into air. Now it turns *away* from the upright line. At 30° in the glass it leaves at 49.6°. Tilt the ray more. The ray outside sinks towards the face, and at some angle it lies flat on it. What happens if you tilt it once more? The sine outside would have to be larger than 1, and there is no such angle. The ray does not leave. All of it goes back into the glass.

::: definition def:lum-total-reflection (Total reflection) {concept=total-reflection lean="none: a definition of a word, with nothing to prove"}
**Total reflection** happens at the face from a solid with a larger index $n_1$ to one with a smaller index $n_2$. A ray whose angle from the upright line is larger than the *critical angle* $\theta_\mathrm{c}$ does not pass at all:

$$\sin\theta_\mathrm{c} = \frac{n_2}{n_1}$$ {#eq:lum-critical}
:::

No mirror of metal does this so well. A metal takes a little of the light at each reflection. Here nothing is taken, as long as both sides are clear and the face is clean and smooth.

::: figure fig:lum-ray {fig=m3-09-ray-that-cannot-leave width=1 interactive=tilt-the-ray}
A ray in glass meets the face to the air at three angles: 25°, 41.0° and 60°. At the first angle most of it leaves. At the second it lies on the face. At the third all of it stays.
:::

::: example ex:lum-angle (Glass in air, glass in glass)
*From which angle on does light stay in window glass? And in the core of a fibre, with 1.450 inside and 1.444 outside?*

*Window glass in air.* $\sin\theta_\mathrm{c} = 1/1.523 = 0.6565$, so $\theta_\mathrm{c} = 41.0°$.

*Core against coat.* $\sin\theta_\mathrm{c} = 1.444/1.450 = 0.9959$, so $\theta_\mathrm{c} = 84.8°$.

*Back.* In air a wide range of rays stays inside. In the fibre only rays stay that run within 5.2° of the axis. That is little, and it is enough, because one may send the light in along the axis.
:::

For diamond in air the critical angle is 24.4°. Light that has come into a cut diamond meets the faces at larger angles again and again, before it finds a way out at the top. This is the second part of its shine.

## Core and coat {#sec:lum-core}

A bare thread of glass in air would do. The first ones, used by doctors to look into a stomach, were built like this. But where two threads touched, light went over from one to the other, and the threads wore out [@nobelphysics2009popular]. Total reflection needs a *clean* face, and the outside of a thread is never clean for long. Dust, fat and water have indices above 1, and each of them opens a door for the light.

The answer was to put the important face *inside*. The thread gets a core and around it a coat, both of glass, and the coat has a slightly smaller index. The light turns back at the face between the two, and there no finger can touch it (@fig:lum-core).

::: definition def:lum-fibre (Optical fibre) {concept=optical-fibre lean="none: a definition of a thing, with nothing to prove"}
An **optical fibre** is a thin thread with a core of larger index and a coat of smaller index. Light that runs nearly along the axis is held in the core by total reflection. The trade calls the coat *cladding*.
:::

::: figure fig:lum-core {fig=m3-09-core-and-coat width=1}
A fibre along its axis, with core and coat. A ray close to the axis turns back at the inner face. A ray that is too steep leaves the core and is lost in the coat. The angles are drawn far too large.
:::

The step in the index is small, half a percent. One gets it by building a few foreign atoms into the net of the core. In the first good fibre titanium did this, and later germanium [@nobelphysics2009background]. Such an atom sits where a silicon atom would sit, so the net stays clear.

The cores for long distances are only a few wavelengths wide. In them the picture of a ray that bounces is a crutch. A wave fills the whole core and moves on as one piece. The rule for the index stays right.

*A warning before you meet a real one.* Never look into the end of a fibre, a plug or a socket that may be in use. Its light is in the infrared. You would see nothing, and it can burn the eye all the same. Bare fibres of glass are not touched or cut either, because their splinters go into the skin and are hard to find.

## What is lost on the way {#sec:lum-loss}

Now the second demand. Say that one kilometre lets 96 percent pass. The next kilometre lets 96 percent *of the rest* pass, and so on. The share falls by the same factor in each kilometre, like the number of atoms in a decay. The trade counts it with a logarithm.

$$\text{share} = 10^{-\beta L/10}$$ {#eq:lum-decibel}

Here $L$ is the length, and $\beta$ is the *loss* in decibels for each kilometre, dB/km. Ten decibels leave a tenth, twenty leave a hundredth, thirty a thousandth. Three decibels leave half. Decibels of pieces in a row are *added*, and this is why engineers like them.

::: example ex:lum-fibre (One hundred kilometres)
*A fibre loses 0.17 dB in each kilometre. How much light arrives after 100 km, and where is half of it gone?*

*The loss.* $0.17 \times 100 = 17$ dB.

*The share.* $10^{-1.7} = 0.020$. So 2.0 percent arrive.

*Half.* We need $10^{-0.017 L} = 0.5$, so $0.017 L = 0.301$, and $L = 17.7$ km.

*Compare.* Glass of the years before 1966 lost about 1,000 dB in a kilometre [@nobelphysics2009background]. There half was gone after 3 m, and 1 percent was left after 20 m. After 100 km there would be a share of $10^{-10{,}000}$, and no lamp of the world would help.

*Back.* A loss of 0.17 dB leaves 96 percent after one kilometre. This fits the statement that a modern fibre keeps more than 95 percent [@nobelphysics2009background].
:::

So the answer to the prediction is *b*, about 2 percent. If you chose *a*, you thought of the glass that you know. If you chose *c*, you were near the truth for a fifth of the way.

::: figure fig:lum-far {fig=m3-09-how-far-it-goes width=1}
Light that is left against distance, computed from @eq:lum-decibel for three glasses. The scale of the distance goes in powers of ten.
:::

Two percent sounds poor. It is not. A receiver works well with 1 percent, and then an amplifier brings the light up again and sends it on. The first cable for light across the Atlantic was laid in 1988 and was 6,000 km long [@nobelphysics2009popular]. With 0.17 dB/km such a way costs 1,020 dB in one piece. Of all the photons that the sun sends out in a year, not one would arrive. With a station every hundred kilometres it is easy.

## What purity did {#sec:lum-purity}

Who took the light out of the old glass? In 1966 Charles Kao and George Hockham in London asked this. Many thought that the bends and the uneven walls of the thread were to blame. The two found that the walls were not the problem. The *stuff* was. A few foreign ions, above all of iron, took the light. A glass without them should get below 20 dB/km. This was the limit that a telephone line needed: 1 percent after one kilometre [@nobelphysics2009background].

Look at the edge of a window pane, and you see what they meant. It is green. The pane seems clear, because the way through it is 4 mm. Along the edge the light goes through half a metre, and the iron in the glass has time to take the red.

In 1970 a team at a glass works in the United States drew the first fibre of fused silica that reached the goal. A few years later 4 dB/km were left, then less than 1 [@nobelphysics2009background]. The best fibre with a solid core had 0.154 dB/km in 1985 and has 0.14 today [@petrovich2025]. @fig:lum-years shows the fall. In twenty years the number became six thousand times smaller. Kao received one half of the Nobel Prize in Physics of 2009 for it.

::: figure fig:lum-years {fig=m3-09-loss-by-year width=1}
The loss of glass fibres over the years, on a scale of powers of ten [@nobelphysics2009background; @petrovich2025]. The open ring is the goal of 1966. The last dot is a fibre with a hollow core. The source gives no exact year for the dot at 4 dB/km.
:::

And then it stopped. For forty years the loss has hardly fallen. The glass is so pure now that foreign ions no longer matter. What is left belongs to the glass itself (@fig:lum-steals).

- *On the side of short waves* the glass scatters. Its net has no pattern, and when it froze, it kept small places that are a little denser and others that are a little looser. They scatter like tiny pores. The loss goes as $1/\lambda^4$ (@law:cfl-short-waves-scatter-more). Light of 850 nm loses 11 times as much by this as light of 1,550 nm.
- *On the side of long waves* the net itself takes the light. Silicon and oxygen swing against each other, and light in the infrared can shake them.
- *In between* sits a trace of water. Groups of O and H in the net take light at certain wavelengths.

::: figure fig:lum-steals {fig=m3-09-what-steals-light width=1}
A sketch of the three thieves in fused silica. The two outer curves cross near 1.55 µm. There the loss is smallest, and there the long lines work.
:::

So the best colour for a fibre is not a colour. It is infrared light of 1.55 µm, in the valley between the two hills. The place was not chosen by an engineer. The net of silicon and oxygen chose it.

Is there a way out of the valley? Take the glass out of the way of the light. In 2025 a group showed a fibre with a *hollow* core. Thin walls of glass hold the light in, and it runs through the empty middle. The fibre loses 0.091 dB/km, less than any solid one, and the light in it is 45 percent faster [@petrovich2025]. After 100 km, 12 percent would be left.

::: check chk:lum-sea
::: figure fig:lum-check-sea {fig=m3-09-check-through-the-sea width=1}
The share of light behind an amplifier, for two fibres. The dashed line marks 1 percent.
:::

1. The receiver of the next amplifier needs 1 percent. How far apart may the amplifiers stand with fibre A, and how far with fibre B? Read the two distances from the figure.
2. Fibre A loses 0.17 dB/km. Check your first distance with @eq:lum-decibel.
3. Two pieces of fibre lose 3 dB and 7 dB. How much light passes both?
4. A ray in the core runs at 80° from the upright line of the wall. The critical angle is 84.8°. Does it stay?
:::
