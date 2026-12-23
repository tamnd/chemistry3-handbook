---
title: The atom that should not be
---

P1 told this story in five sentences (@sec:lin-a-picture-with-a-hole). A charge that runs in a circle sends out light, the light takes energy away, and the electron falls into the nucleus. Here we want more than the story. We want the time.

## A planet that shines {#sec:col-planet-that-shines}

Take the simplest picture, one electron on a circle around one proton. The Moon runs round the Earth in the same way, and it does not fall down. Why should the electron?

The Moon has no charge. Shake a charge, and it sends out waves. In the aerial of a radio station many electrons swing to and fro, and the wave goes out to your kitchen. A charge on a circle swings to and fro too, seen from the side. So it is a small aerial, and a wave costs energy. Where does the energy come from? There is only one source. The electron must go nearer to the nucleus (@fig:col-planet-that-sends-light).

::: figure fig:col-planet-that-sends-light {fig=q1-01-planet-that-sends-light width=1}
The planet picture of an atom. Seen from the side, the charge swings up and down like the current in an aerial. The wave takes energy away, and the circle shrinks. The steps between the turns are drawn far too large.
:::

You may object that a faster electron has *more* energy of motion. It has. But nearer to the nucleus the energy of the pull goes down by twice as much. On a circle the pull keeps the electron on its way, and this fixes its speed:
$$ \frac{m_\mathrm{e}v^2}{r} = \frac{e^2}{4\pi\varepsilon_0 r^2}, \qquad \text{so} \qquad \tfrac12 m_\mathrm{e}v^2 = \frac{1}{2}\cdot\frac{e^2}{4\pi\varepsilon_0 r}. $$
The energy of motion is half as large as the energy of the pull, with the other sign. The sum of the two is what is left:
$$ E = -\frac{1}{2}\cdot\frac{e^2}{4\pi\varepsilon_0 r}. $$ {#eq:col-circle-energy}

In this volume we meet the group $e^2/(4\pi\varepsilon_0)$ on nearly every page. It is 1440 eV pm, a number to remember. At $r$ = 52.9 pm the sum is $-1440/(2 \times 52.9) = -13.6$ eV. At half the distance it is $-27.2$ eV. The electron has lost 13.6 eV, although it runs faster.

## How long does the fall take? {#sec:col-how-long}

The law for the light of a shaken charge is from the time before the electron was found. It says how much energy goes out in each second:
$$ P = \frac{2}{3}\cdot\frac{e^2}{4\pi\varepsilon_0}\cdot\frac{a^2}{c^3}. $$ {#eq:col-shaken-charge}
Here $a$ is the acceleration. We take this law as it stands. It works for aerials and for the rings in which electrons run to make X-rays. For our fall we need only this much of it: the power goes with the *square* of the acceleration.

::: derivation der:col-fall-time (The time of the fall) {lean="none: the derivative of a power, and one physical law that is taken from outside"}
Write $K$ for $e^2/(4\pi\varepsilon_0)$. The acceleration on the circle is $a = K/(m_\mathrm{e}r^2)$.

The energy @eq:col-circle-energy is $E = -K/(2r)$. When $r$ changes with time, the chain rule of F1 gives
$$ \frac{\mathrm{d}E}{\mathrm{d}t} = \frac{K}{2r^2}\,\frac{\mathrm{d}r}{\mathrm{d}t}. $$
This must be $-P$, because what the electron loses goes out as light:
$$ \frac{K}{2r^2}\,\frac{\mathrm{d}r}{\mathrm{d}t} = -\frac{2}{3}\cdot\frac{K}{c^3}\cdot\frac{K^2}{m_\mathrm{e}^2r^4}. $$
Divide by $K$, and bring the powers of $r$ to one side:
$$ r^2\,\frac{\mathrm{d}r}{\mathrm{d}t} = -\frac{4}{3}\,\frac{K^2}{m_\mathrm{e}^2c^3} = -\frac43\,r_\mathrm{e}^2\,c, \qquad r_\mathrm{e} = \frac{K}{m_\mathrm{e}c^2}. $$
The right side is constant. On the left stands one third of the slope of $r^3$. So the *cube* of the distance falls evenly, like water from a pipe that never changes its flow:
$$ r^3 = r_0^3 - 4\,r_\mathrm{e}^2\,c\,t. $$ {#eq:col-cube-falls}
The fall is over when $r = 0$:
$$ T = \frac{r_0^3}{4\,r_\mathrm{e}^2\,c}. $$ {#eq:col-fall-time}
:::

The length $r_\mathrm{e}$ is a handy group with the value 2.82 fm. Nothing in the hydrogen atom has this size, and you can take it as a number.

::: example ex:col-fall-time (Sixteen millionths of a millionth of a second)
An electron starts at 52.9 pm. How long does it live, and how many turns does it make?

*The time.* $r_0^3 = \qty{1.48e-31}{m^3}$, and $4r_\mathrm{e}^2c = 4 \times (\qty{2.82e-15}{m})^2 \times \qty{3.00e8}{m/s} = \qty{9.52e-21}{m^3/s}$. So $T = \qty{1.56e-11}{s}$.

*The first turn.* The speed on this circle is $v = \sqrt{K/(m_\mathrm{e}r)} = \qty{2.19e6}{m/s}$. The way round is $2\pi \times \qty{52.9}{pm} = \qty{332}{pm}$. So one turn takes $\qty{1.52e-16}{s}$.

*The number of turns.* If all turns were like the first, there would be $1.56 \times 10^{-11}/(1.52 \times 10^{-16})$, or 100 000 of them. But they get faster on the way down. If you add them up with an integral, you find exactly twice as many, 200 000.
:::

Two hundred thousand turns sound like a long life. For an electron it is a slow and steady loss: at the start each turn takes only about 0.17 fm off the distance. For us it is nothing. In the time of the whole fall light itself gets no farther than 5 mm.

::: figure fig:col-spiral {fig=q1-01-spiral-in-200000-turns width=0.85}
The distance of the falling electron against the time, from @eq:col-cube-falls. In the first half of its life it loses only a fifth of its distance. The end is steep.
:::

::: figure fig:col-fall-frames {fig=q1-01-fall-frame-by-frame width=1 interactive=fall-frame-by-frame}
The fall in frames. Move the clock, and read the distance, the time for one turn and the wavelength of its light at this moment. The whole fall is over in 15.6 ps.
:::

The formula has $r^3$ in it, so a smaller start is much worse. An innermost electron near a nucleus with the charge $Z$ starts $Z$ times as near, and the pull is $Z$ times as strong. Together this gives $Z^4$ (@exr:col-inner-electron). In iron, with $Z$ = 26, the time is $\qty{3.4e-17}{s}$. These are the times under the things of @fig:col-opening.

## Colours that nobody sees {#sec:col-colours-that-nobody-sees}

The time by itself could fool us. Perhaps the law has a small error, and the fall takes a year? Then look at the light. The colour of an aerial is the number of swings in a second. The electron on its circle swings once for each turn. On the way down the turns get faster. So the light runs through all colours without a gap, from red to violet and on. An electron that starts far out passes red at 313 pm and violet at 225 pm.

A lamp with hydrogen does nothing like this. It gives a few sharp lines, and between them it is dark (@fig:col-colours). And hydrogen that stands on the shelf gives no light at all.

::: figure fig:col-colours {fig=q1-01-colours-that-should-smear width=1}
What a falling electron would send out on its way from 330 to 220 pm, and what a lamp with hydrogen sends out. The four lines are measured.
:::

So the picture is not a little wrong. It fails at three places at once: the atom lasts, its light has lines, and all its atoms are alike. The last point is easy to miss. A planet can run at any distance. Nothing in the laws of gravity says how far the Earth must be from the Sun. If atoms were small suns with planets, no two atoms of hydrogen would have the same size.

::: figure fig:col-what-works {fig=q1-01-what-the-old-laws-get-right width=1}
What the planet picture gets right, and what it does not.
:::

## Something is missing {#sec:col-something-is-missing}

Which law is wrong? The pull between charges has been tested in countless ways, and so has the light of an aerial. The weak point is a sentence that nobody wrote down, because it seemed so natural: *the electron is at one place at each moment, and it runs along a path.*

There is a second hint, and it comes from units. Say that you know the charge of the electron and its mass, and you want to build a length from them. With the group $K$ and the mass you cannot do it. An energy times a length and a mass do not give a length, whatever you try. Take the speed of light to help, and you get $r_\mathrm{e}$, which is twenty thousand times too small. So a constant is missing. It must bring in a new unit, and a length must come out that fits an atom.

You know this constant from P1. It is the constant of Planck, and it makes waves out of electrons.

::: check chk:the-atom-that-should-not-be
1. The electron falls from 52.9 pm to 26.5 pm. Does its energy of motion go up or down? And the sum @eq:col-circle-energy?
2. After what part of its life has the electron lost half of its distance? Use @eq:col-cube-falls.
3. @fig:col-check-which-law has three arguments why an atom lasts. One of them is wrong. Which one, and why?
4. A friend says that the electron runs so fast that it cannot fall. What do you say?
:::

::: figure fig:col-check-which-law {fig=q1-01-check-which-law-fails width=1}
For the check question 3. Three people explain why an atom lasts.
:::

An electron on a path cannot last. So what does an electron do instead, and what does it cost?
