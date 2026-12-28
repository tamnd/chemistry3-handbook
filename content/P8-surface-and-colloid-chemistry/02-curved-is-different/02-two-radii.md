---
title: Two radii at one point
---

A ball is the same in all directions. A pear is not, and a saddle still less. What is the pressure behind a face that bends in one way to the left and right and in another way to the front and back? And can a film be curved and have no pressure at all?

## The pear {#sec:crv-the-pear}

::: figure fig:crv-two-radii-on-a-pear {fig=p8-02-two-radii-on-a-pear width=1}
One point on a pear and the two circles that fit it best. One circle goes around the pear, the other one goes along it from the stalk to the foot. They stand at a right angle to each other.
:::

Put your finger on a point of a pear. Along one direction the skin bends quickly, along the other one slowly. For each direction there is a circle that fits the skin best at your finger. Two of them are special: the one with the smallest radius and the one with the largest. They always stand at a right angle, and we call their radii $r_1$ and $r_2$. They say all that we need about the point.

Now do the sum of @sec:crv-one-step-larger again, but for a patch. Cut a small patch out of the face, with the length $a$ along the first circle and the length $b$ along the second. Push it outward by a tiny way $s$. How much does its area grow?

The side $a$ is a piece of a circle with the radius $r_1$. After the push the radius is $r_1 + s$, and the angle is the same. So the side is longer by the factor $1 + s/r_1$. The side $b$ is longer by the factor $1 + s/r_2$. The new area is

$$ ab\left(1+\frac{s}{r_1}\right)\left(1+\frac{s}{r_2}\right) \approx ab + ab\,s\left(\frac1{r_1}+\frac1{r_2}\right). $$ {#eq:crv-patch}

We have left out the part with $s^2$, because $s$ is tiny. The patch has swept over the volume $ab\,s$, so the pressure did the work $\Delta p\,ab\,s$. The new area costs $\gamma$ for each square metre. The factor $ab\,s$ stands on both sides, and it drops out:

$$ \Delta p = \gamma\left(\frac1{r_1}+\frac1{r_2}\right). $$ {#eq:crv-young-laplace}

This is the law for *any* face. For a ball both radii are $r$, and we are back at $2\gamma/r$. For a long round thread of water, one radius is $r$ and the other has no limit, because a thread is straight along its length. Then $\Delta p = \gamma/r$, only half as much as in a ball. Boys showed this too. A bubble that is drawn out to a tube is in balance with a round bubble that is twice as wide [@boyscv1890].

::: definition def:crv-mean-curvature (Mean curvature) {lean="none: a definition; the pressure that follows from it is a balance of work"}
The mean curvature of a face at a point is
$$ H = \frac12\left(\frac1{r_1}+\frac1{r_2}\right). $$
A radius counts as positive when the middle of its circle lies on the inside, and as negative when it lies on the outside. The pressure inside is higher by $\Delta p = 2\gamma H$.
:::

For a drop we choose the liquid as the inside. The sign is the important new thing. A face can bend one way in one direction and the other way in the other direction. Then the two parts work against each other.

## A saddle without pressure {#sec:crv-saddle}

::: figure fig:crv-saddle-with-no-pressure {fig=p8-02-saddle-with-no-pressure width=1}
A soap film on a ring of wire that is bent like the edge of a saddle. At the middle one line bends up and the other one bends down, both with the same radius. The film is curved at nearly each point, and the pressure is the same on both sides.
:::

Think of a wire ring with a film in it, open to the room on both sides. There is air above and air below, and it is the same air. So $\Delta p$ must be zero, whatever the wire looks like. If the ring is flat, the film is flat. If you bend the ring, the film cannot be flat any more. It still has to obey @eq:crv-young-laplace, and with $\Delta p = 0$ only one way is left:

$$ \frac1{r_1} = -\frac1{r_2}. $$ {#eq:crv-minimal}

At each point the film bends up as much as it bends down. Such a face is called a **minimal surface**. The name comes from the price: among all faces that are near to it and hang on the same wire, it has the smallest area. The film of soap finds it in a moment, with no computer.

::: figure fig:crv-films-on-frames {fig=p8-02-films-on-frames width=1}
Four frames of wire and their films: a flat ring, a saddle, two rings, and a cube. Films always meet three at a time, and the angle between them is 120°.
:::

The third frame of @fig:crv-films-on-frames is the most famous one. A film between two equal rings does not go straight from ring to ring. It has a waist. At the waist one circle goes around the axis, and its middle is inside. The other circle lies along the film, and its middle is outside. Boys called it a surface of no curvature, because at each point it is "equally curved opposite ways" [@boyscv1890].

::: example ex:crv-waist (Does the waist add up?)
A film hangs between two rings. Its radius at the height $z$ above the waist is $R(z) = a\cosh(z/a)$, where $a$ is the radius of the waist. Is this a face without pressure at the waist?

*Around the axis.* The circle has the radius $a$, and its middle is inside. It gives $+1/a$.

*Along the film.* Near the waist $\cosh(z/a) \approx 1 + z^2/(2a^2)$, so $R \approx a + z^2/(2a)$. A circle with the radius $q$ leaves its lowest point as $z^2/(2q)$. So $q = a$. Its middle is outside, so it gives $-1/a$.

*Sum.* $1/a - 1/a = 0$. There is no pressure, as it must be for a film that is open on both sides.

*Second way, with areas.* Take $a = \qty{3.00}{cm}$ and rings at $z = \pm\qty{2.00}{cm}$. The rings have the radius $3\cosh(0.667) = \qty{3.69}{cm}$. The area of this film is $\pi a^2\left(\frac{2z}{a}+\sinh\frac{2z}{a}\right) = \qty{87.6}{cm^2}$. A straight tube between the rings has $2\pi\times3.69\times4.00 = \qty{92.8}{cm^2}$. The waist saves 6 %.
:::

Pull the two rings apart, and the waist gets thinner. There is an end to this. When the distance is more than two thirds of the width of the rings, there is no such face at all. The film closes at the waist, and each ring keeps a flat film of its own.

## A neck of water {#sec:crv-neck-of-water}

Why can you build a castle with damp sand, but not with dry sand and not under water?

::: figure fig:crv-neck-of-water {fig=p8-02-neck-of-water width=1}
A neck of water between two grains of sand, cut through the middle. One radius of its edge is small and has its middle in the air. The other one goes around the neck. The water pulls the grains together.
:::

::: example ex:crv-neck (Two grains of damp sand)
Two round grains with a radius of 0.20 mm touch. A neck of water holds them. The hollow edge of the neck has $r_1 = \qty{10}{µm}$, and around the axis the neck has $r_2 = \qty{54}{µm}$. How strongly do the grains hold each other?

*Signs.* The water is the inside. The middle of the small circle lies in the air, so $r_1$ is negative.

*Pressure.* $\Delta p = 0.0720\times\left(\dfrac{1}{54\times10^{-6}} - \dfrac{1}{10\times10^{-6}}\right) = \qty{-5.9e3}{Pa}$. The water in the neck has a *lower* pressure than the air.

*Force.* The air presses the grains together over the area $\pi r_2^2 = \qty{9.2e-9}{m^2}$. This gives $\qty{5.4e-5}{N}$. The edge around the neck pulls too, with $2\pi r_2\gamma = \qty{2.4e-5}{N}$. Together they are $\qty{7.8e-5}{N}$.

*Is this much?* One grain of quartz (2650 kg/m³) has a mass of $\qty{8.9e-8}{kg}$ and a weight of $\qty{8.7e-7}{N}$. The neck can carry about ninety grains.
:::

In dry sand there are no necks. Under water there is no air, so there is no edge. Only damp sand has both. The larger the grain, the worse it goes: the pull grows with the radius and the weight with its third power. That is why you can build with damp sand and not with damp gravel.

::: check chk:crv-two-radii
1. A thread of water and a drop of water have the same radius. Which one has the higher pressure, and by which factor?
2. An egg lies on its side. Where is the mean curvature larger, at the pointed end or on the flank?
3. A film hangs in a bent ring in a room. Somebody puts the ring into a closed box and raises the pressure of the air in the box. Does the film change its form?
4. Two flat plates of glass lie on each other, with a thin layer of water between them. The edge of the water is hollow. Why is it so hard to pull the plates apart, and easy to slide them?
:::
