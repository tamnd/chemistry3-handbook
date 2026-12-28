---
title: Who pays for the curve?
---

A soap bubble floats through a room. Its film wants to be smaller, and nothing holds it from outside. Why does the bubble not shrink to nothing? There must be something inside that pushes back. How strong is this push, and what does it have to do with the size?

## One step larger {#sec:crv-one-step-larger}

We begin with a ball of liquid in air, because it has only one face. Do not ask yet how the pressure comes about. Ask what it can pay for.

::: figure fig:crv-look-here-first {fig=p8-02-look-here-first width=1}
A ball of liquid with the radius $r$ becomes larger by a thin shell with the thickness $\mathrm{d}r$. Look at the shell first. It is new volume, and its outer face has a little more area than the old face had.
:::

Let the ball of @fig:crv-look-here-first take in a little liquid through a thin tube, so slowly that everything is in balance all the time. Its radius grows from $r$ to $r + \mathrm{d}r$. Two things happen, and each has a price.

The volume grows by the shell. The shell has the area $4\pi r^2$ and the thickness $\mathrm{d}r$, so $\mathrm{d}V = 4\pi r^2\,\mathrm{d}r$. Inside the ball is the pressure $p_\text{in}$. It pushes the face outward. Outside is the pressure $p_\text{out}$, and it pushes back. What is left for the face is the work $(p_\text{in} - p_\text{out})\,\mathrm{d}V$.

The area grows too. It was $4\pi r^2$. The slope of this is $8\pi r$, so $\mathrm{d}A = 8\pi r\,\mathrm{d}r$. Each square metre costs $\gamma$ (Chapter 1), so the new area costs $8\pi\gamma r\,\mathrm{d}r$.

::: figure fig:crv-work-in-area-out {fig=p8-02-work-in-area-out width=1}
The bill for one small step. On the left is the work that the extra pressure does. On the right is the price of the new area. In balance the two bars have the same length.
:::

Nobody else pays. So the two sides of @fig:crv-work-in-area-out are equal:

$$ (p_\text{in} - p_\text{out})\,4\pi r^2\,\mathrm{d}r = 8\pi\gamma r\,\mathrm{d}r. $$ {#eq:crv-bill}

Divide by $4\pi r^2\,\mathrm{d}r$. What stays is short.

::: theorem thm:crv-laplace (Pressure in a ball) {lean="none: a balance of work in physics; the step from volume and area to the radius is one line of calculus"}
Inside a ball of liquid with the radius $r$ the pressure is higher than outside by
$$ \Delta p = p_\text{in} - p_\text{out} = \frac{2\gamma}{r}. $$ {#eq:crv-laplace}
It is called the **Laplace pressure**. In this volume $\Delta p$ is always the inside minus the outside, and the inside is the side to which the face is hollow.
:::

Thomas Young gave the reasons in 1804, without mathematical symbols, and Pierre-Simon Laplace gave the sum in 1806 [@maxwell1911]. Both asked why water climbs in thin tubes. We come to their tubes in Chapter 3.

*A second way.* Cut the ball in two halves in your thoughts, and ask what holds the upper half on the lower one. The extra pressure pushes the halves apart. It acts on the cut, a circle with the area $\pi r^2$, so the push is $\Delta p\,\pi r^2$. The edge holds them together. It is cut along a line with the length $2\pi r$, so its pull is $2\pi r\gamma$. In balance $\Delta p\,\pi r^2 = 2\pi r\gamma$, and again $\Delta p = 2\gamma/r$. The first way used the energy and the second way used the force. They must agree, because $\gamma$ is both.

Look at the second way once more. The push goes with $r^2$ and the pull with $r$. A small ball has much edge around little cut. So it needs a high pressure to keep its halves apart. The curve has no power of its own. It only sets the ratio of edge to cut.

## Count the faces {#sec:crv-count-the-faces}

::: figure fig:crv-two-faces-or-one {fig=p8-02-two-faces-or-one width=1}
Three balls. A drop has water inside and one face. A bubble in water has gas inside and one face. A soap bubble in air has gas inside and gas outside, and between them a film with two faces.
:::

The sum did not ask what is in the ball. A bubble of air in a glass of water has one face, as a drop has, and @eq:crv-laplace holds for it without a change. The pressure is high in the gas now.

A soap bubble has two faces, as @fig:crv-two-faces-or-one shows. Go from the air outside through the film to the air inside. At the outer face the pressure rises by $2\gamma/r$. At the inner face it rises by $2\gamma/r$ again. The film is thin, so both faces have nearly the same radius:

$$ \Delta p_\text{bubble} = \frac{4\gamma}{r}. $$ {#eq:crv-soap-bubble}

::: example ex:crv-drop-pressure (The pressure in a small drop)
How much higher is the pressure in a drop of water at 25 °C than in the air around it, if the drop has a radius of 1.0 mm, of 1.0 µm and of 10 nm?

*First drop.* $\Delta p = 2\gamma/r = 2\times\qty{0.0720}{N/m}/(\qty{1.0e-3}{m}) = \qty{144}{Pa}$. That is little. A layer of water 15 mm deep presses with as much.

*The others.* The radius is a thousand times smaller, so the pressure is a thousand times higher: $\qty{1.44e5}{Pa}$, or 1.4 bar. For 10 nm we get $2\times0.0720/(1.0\times10^{-8}) = \qty{1.44e7}{Pa}$, or 144 bar.

*Is this much?* A diver feels 1.4 bar more at a depth of 15 m, and 144 bar more at 1.5 km. The water in a drop of 10 nm feels like water in the deep sea, and nothing presses on it but its own edge.

*Second way.* Take the drop of 1.0 µm and count energy. It has the area $4\pi r^2 = \qty{1.26e-11}{m^2}$, and this costs $\gamma A = \qty{9.05e-13}{J}$. Its volume is $\qty{4.19e-18}{m^3}$. The cost for each cubic metre is $\gamma A/V = 3\gamma/r = \qty{2.16e5}{J/m^3}$, and a joule for each cubic metre is a pascal. The pressure is two thirds of this, 1.44 bar. (Two thirds, because the area grows with the volume as $A\propto V^{2/3}$.)
:::

::: figure fig:crv-pressure-against-radius {fig=p8-02-pressure-against-radius width=1 interactive=crv-pressure-against-radius}
The extra pressure in a ball against its radius. Both axes go in factors of ten. One line is for a drop of water or a bubble in water at 25 °C, the other for a soap bubble with 25.0 mN/m. The dashed line is the pressure of the air.
:::

In @fig:crv-pressure-against-radius the lines fall by one step for each step to the right. Where they cross the pressure of the air, the curve begins to matter for ordinary things. For water this is at 1.4 µm. So a raindrop knows little of its pressure, and a drop of a fog that has just been born lives with it.

## Who wins at the tap? {#sec:crv-who-wins}

Now we can answer the question of the opening. A small bubble and a large one sit on one tube, and the tap between them opens.

::: example ex:crv-bubbles (Two bubbles and a tap)
The soap solution has a tension of 25.0 mN/m [@maxwell1911]. One bubble has a radius of 1.0 cm and the other 3.0 cm. Which way does the air go?

*Small bubble.* $\Delta p = 4\gamma/r = 4\times\qty{0.0250}{N/m}/(\qty{0.010}{m}) = \qty{10}{Pa}$.

*Large bubble.* $\Delta p = 4\times0.0250/0.030 = \qty{3.3}{Pa}$.

*Direction.* Air goes from the high pressure to the low one, so it goes from the small bubble into the large one. The difference is only 6.7 Pa. It is as much as a layer of water of 0.7 mm. But nothing holds it back, and the smaller the small one gets, the harder it blows.

*Second way.* Count the area. Let the small bubble vanish into the large one. Such a small pressure hardly squeezes the air, so the volumes add: $r^3 = 1^3 + 3^3 = 28$, so $r = \qty{3.04}{cm}$. The area before goes with $1^2+3^2 = 10$, and the area after with $3.04^2 = 9.2$. The edge gets smaller, so this way is downhill.
:::

In 1890 C. V. Boys showed this to his listeners in London. "The small bubble shuts up and blows out the large one," he said [@boyscv1890]. He also measured the pressure in a bubble with a thin bent tube that held water. When the bubble had become twice as wide, the water stood only half as high.

How does it end? The small bubble does not go to nothing. When it is smaller than a half ball on the end of its tube, it gets flatter again, and its radius *grows*. The flow stops when the cap that is left has the same radius as the large bubble. Two equal radii, two equal pressures: that is the balance. The sizes are as different as they can be.

::: figure fig:crv-wall-between-two {fig=p8-02-wall-between-two width=1}
Two soap bubbles with radii of 1 cm and 2 cm that touch, cut through the middle. The wall between them bulges into the larger one.
:::

The same law draws the wall of @fig:crv-wall-between-two. The pressure in the small bubble is higher, so it pushes the wall into the large one. The wall is a film too, with two faces, and it holds the difference:

$$ \frac{4\gamma}{r_\text{wall}} = \frac{4\gamma}{r_1} - \frac{4\gamma}{r_2} \qquad\text{so}\qquad \frac1{r_\text{wall}} = \frac1{r_1} - \frac1{r_2}. $$ {#eq:crv-wall}

With 1 cm and 2 cm this gives $1/r_\text{wall} = 1 - \tfrac12 = \tfrac12$ for each centimetre, a radius of 2.0 cm. If both bubbles have the same size, the right side is zero. Then the radius has no limit, and the wall is flat. You can see all this in the foam on washing-up water, without touching it: large bubbles have walls that small ones have pushed in.

## Three views of one curve {#sec:crv-three-views}

::: figure fig:crv-three-views-curve {fig=p8-02-three-views-curve width=1}
Three views of the same fact. On the left what the eye sees, in the middle a curved row of molecules that pull at each other, on the right the law. Molecules drawn much too large.
:::

In the middle of @fig:crv-three-views-curve each molecule of the edge pulls at its two neighbours. In a flat row the two pulls lie on one line and cancel. In a curved row they do not lie on one line. A small part of both points to the inside. The more curved the row, the larger this part. All these small parts together press on the liquid, and that is $\Delta p$. This is the third way to the same law, seen from the molecules.

::: check chk:crv-three-bubbles
1. @fig:crv-check-three-bubbles shows three balls. Put their extra pressures in order, from low to high. Water has 72 mN/m and soap solution 25 mN/m.
2. A bubble rises in a glass and gets wider. What happens to its Laplace pressure?
3. Somebody says: "A big bubble has much air in it, so its pressure is high." What is right in this, and what is wrong?
4. Two bubbles of the same size sit at the two ends of a tube with a closed tap. The tap opens. Why does it *not* stay so for long?
:::

::: figure fig:crv-check-three-bubbles {fig=p8-02-check-three-bubbles width=0.85}
Three balls for question 1: a drop of water and two soap bubbles.
:::
