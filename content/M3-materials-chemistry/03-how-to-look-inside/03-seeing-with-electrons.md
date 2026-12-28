---
title: Seeing with Electrons
---

## Where light stops {#sec:lok-light-stops}

The second letter was a grey picture. Before you read it, ask why it is grey, and why nobody took the good old microscope with its lamp and its lenses.

Light is a wave, and a wave runs together behind a lens to a small spot and never to a point. Two bright points that are too near to each other give two spots that melt into one. For a lens the smallest distance that can be told apart is about

$$d_\mathrm{min} = \frac{\qty{0.61}{}\,\lambda}{n\,\sin\alpha}$$ {#eq:lok-smallest-distance}

Here $\alpha$ is half the angle of the cone of light that the lens takes in, and $n$ is the refractive index of what lies between the lens and the thing. The number 0.61 belongs to two points beside each other. Other books put 0.5 there, for the finest row of stripes [@wikipediatem2026]. Do not argue about it: the rule tells a size and not a third digit.

::: figure fig:lok-two-stripes {fig=m3-03-two-stripes-too-close width=1}
Two bright points through one lens. Above, they stand twice as far apart as @eq:lok-smallest-distance asks. In the middle they stand at the limit, and below at half of it. On the right the brightness along the line through both points, on the left the same as shades of grey. A model with the spot of a round lens.
:::

Take green light, 550 nm. Take the best lens with oil in front of it, and say that $n\sin\alpha$ is 1.4. Then $d_\mathrm{min} = 0.61 \times 550/1.4 = \qty{240}{nm}$, about a quarter of a micrometre.

You can enlarge the picture as much as you like. You get a larger blur.

There are two ways out. Make the lens better: but $\sin\alpha$ never gets beyond 1, and $n$ for a liquid is about 1.5. So this way is closed. Or make the wave shorter.

## A wave that you can choose {#sec:lok-electron-wave}

A moving electron has a wavelength, $\lambda = h/p$. A voltage makes it fast, and the voltage is a knob on the machine. Turn it, and you choose your wave.

::: derivation (The wavelength behind a voltage) {lean="none: a step with a law of physics, and nothing to prove in chemistry"}
An electron that has run through the voltage $U$ has gained the energy $eU$. For a slow electron this energy is $p^2/2m_\mathrm{e}$, so $p = \sqrt{2m_\mathrm{e}eU}$.

Electrons in a microscope are not slow. At 200,000 volts they run at 70 percent of the speed of light, and there the simple rule for the energy fails. The theory of relativity has the right one: the momentum obeys $p^2c^2 = (eU)^2 + 2eU\,m_\mathrm{e}c^2$. Divide by $c^2$ and take out the old term:

$$p^2 = 2m_\mathrm{e}eU\left(1 + \frac{eU}{2m_\mathrm{e}c^2}\right).$$

Now put it into $\lambda = h/p$:

$$\lambda = \frac{h}{\sqrt{2m_\mathrm{e}eU\left(1 + \dfrac{eU}{2m_\mathrm{e}c^2}\right)}}$$ {#eq:lok-electron-wave}

*Control.* For a small voltage the bracket is 1, and the old rule comes back. For a huge one the first term in $p^2c^2$ wins, and $\lambda = hc/eU$, which is the rule for light.
:::

With the constants put in, and the voltage in volts, the formula is short enough for a pocket:

$$\lambda = \frac{\qty{1226.4}{pm}}{\sqrt{U\,(1 + U/1{,}022{,}000)}}$$ {#eq:lok-pocket}

::: figure fig:lok-wave {fig=m3-03-wave-of-an-electron width=1}
The wavelength of an electron against the voltage, computed. The broken line leaves out the bracket. Up to some ten thousand volts nobody sees a difference. Both axes go in factors of ten.
:::

::: example ex:lok-electron-wave (Two machines)
*What is the wavelength of the electrons at 15 kV, as in many pictures by scan, and at 200 kV, as in pictures through a thin piece?*

*Work it out.* For 15,000 V: $1226.4/\sqrt{15{,}000} = \qty{10.01}{pm}$. The bracket is $1 + 15/1022 = 1.0147$, and its root is 1.0073. So $\lambda = \qty{9.94}{pm}$.

For 200,000 V: $1226.4/\sqrt{200{,}000} = \qty{2.742}{pm}$. The bracket is 1.1957, its root 1.0935, and $\lambda = \qty{2.51}{pm}$.

*Look back.* An aluminium ion and its oxygen neighbour are about 190 pm apart. The wave of the second machine is 75 times shorter. If the rule for the smallest distance were all, we could look *into* an atom with it.
:::

We cannot, and the reason is the lens. Lenses for electrons are magnets with a hole, and they bend the outer rays too much. So one uses only a thin cone round the middle, with an angle of about a hundredth in place of 1.4. Put this into the rule: $0.61 \times 2.51/0.01 = \qty{153}{pm}$. That is about the size of an atom. So an electron microscope is a poor lens with an extremely short wave, and together they still beat light by a factor of a thousand. Machines that correct the error of the lens have reached less than 50 pm [@jiang2018].

## To scan or to shine through {#sec:lok-two-ways}

::: definition def:lok-electron-microscope (Electron microscope) {concept=electron-microscope lean="none: a name for an instrument, with nothing to prove"}
An **electron microscope** makes a picture with a beam of fast electrons in place of light. A *scanning* electron microscope moves a fine beam over a surface, row by row, and counts what comes back from each point. A *transmission* electron microscope sends a beam through a thin piece, less than a tenth of a micrometre, and lenses make a picture from what comes out on the other side.
:::

::: figure fig:lok-two-ways {fig=m3-03-scan-or-shine-through width=1 interactive=scan-or-shine-through}
Two ways to a picture. On the left a beam goes over the surface and the picture grows point by point. On the right all of it comes at once, as a shadow. Step through both.
:::

The scan is like a finger that reads a page in the dark. For each point it asks: how much comes back? The answer becomes a shade of grey, and the picture is a table of numbers. Therefore it is grey: it has no colours to give, and when you see a colourful one, somebody has painted it.

The other way is like a leaf in front of a window. The piece must be so thin that fast electrons get through it, most often under 100 nm [@wikipediatem2026]. To make a plate of alumina that thin is hard work, and what falls off on the way is lost.

A question decides between them. *What does the surface look like, how large are the grains?* Scan. *What lies between two grains, how do the rows of ions run?* Through a thin piece.

## Reading the grey {#sec:lok-reading-grey}

Bright does not mean "white" and dark does not mean "black". It means: many electrons came back from here, or few.

*Edges are bright.* The beam knocks slow electrons out of the solid. They have so little energy that they get out only from the top few nanometres [@wikipediasem2026]. On a flat place they have one way out. At a rim they have two.

::: figure fig:lok-edges {fig=m3-03-edges-look-bright width=1}
The beam enters a flat place and a rim. The dots are slow electrons; those that lie within reach of a surface get out. Below, the shade in the picture. A drawing, not to scale.
:::

*Heavy is bright.* Some electrons of the beam turn round near a nucleus and come back fast. A nucleus with more charge turns more of them round. So in a picture from *these* electrons a grain with heavy atoms is brighter than its light neighbours [@wikipediasem2026].

::: figure fig:lok-heavy {fig=m3-03-heavy-looks-bright width=1}
One field, two counters. On the left the slow electrons show borders and holes. On the right the fast ones show a second solid with heavier atoms. The field is invented.
:::

One more thing happens with the plate. It is an insulator, and the electrons of the beam stay on it. After a moment it is charged, and it pushes the beam away. So the people in the laboratory cover such a sample with a film of metal or carbon before they look. It works, and it has a price that you will pay in the next section but one: whatever is in the film will turn up in the X-ray lines.

Now read the second letter. It shows grains of a few micrometres with straight borders, packed closely, and small dark holes here and there. No fibres, no layers. It is a solid that was a powder once and has grown together. How people measure such grains, with a line that cuts the borders, you can read in @sec:spo-line. What the grains are made of, the picture does not say. The same picture could be of magnesium oxide, or of a good porcelain.

::: figure fig:lok-check-picture {fig=m3-03-check-which-picture width=1}
For @chk:lok-picture. Two pictures of one plate, drawn by us.
:::

::: check chk:lok-picture
1. Which picture in @fig:lok-check-picture was made by scan, and which through a thin piece? What tells you?
2. The bar in the left picture is 5 µm long. About how large are the grains?
3. In the left picture one grain is much brighter than its neighbours, in the middle as well as at its rim. Which counter was used, and what do you suspect?
4. The voltage goes from 50 kV to 200 kV. By which factor does the wavelength fall without the bracket? Does the bracket make the fall larger or smaller?
:::
