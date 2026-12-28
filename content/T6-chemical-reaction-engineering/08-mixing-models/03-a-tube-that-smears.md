---
title: A tube that smears
---

At nine o'clock two thousand people start a run through a city. At the start they stand in one dense block. After one kilometre the block is a hundred metres long, and after ten kilometres it is a long ribbon. The middle of the ribbon moves with the mean speed. Each runner falls a little behind or gets a little ahead, now here and now there. A tube does the same with a slice of colour.

## A walk on a moving belt {#sec:mdl-walk-on-a-belt}

In an ideal tube a slice stays a slice. In a real one there are eddies, bends and grains, and they push some molecules forward and hold others back. Sit on the mean stream and watch: the molecules round you make a walk without an aim, a step to the front, a step to the back. You know this walk from Volume T2 (@def:stw-random-walk).

::: figure fig:mdl-walk-along-the-tube {fig=t6-08-walk-along-the-tube width=1}
Eighty molecules start as one slice. The stream carries them to the right, and random steps along the stream pull the slice apart. Four times as far, it is only twice as wide.
:::

A walk without an aim has one number, how fast the square of its width grows. In still water it is the diffusion coefficient, $\langle x^2\rangle = 2Dt$ (@eq:stw-two-d-t). Here we write the same law for the walk along the stream, and we give its number another name, because eddies are far stronger than the heat motion of the molecules.

::: definition def:mdl-axial-dispersion (Axial dispersion) {lean="none: a definition"}
**Axial dispersion** is the spreading of a slice along the direction of the flow, treated as a random walk on top of the mean speed $u$. Its strength is the dispersion coefficient $D_\mathrm{ax}$, in m²/s, and $\sigma_x^2 = 2D_\mathrm{ax}t$. The number
$$ \mathrm{Pe} = \frac{uL}{D_\mathrm{ax}} $$ {#eq:mdl-peclet}
compares the flow through a tube of the length $L$ with this spreading.
:::

Be careful with two things. $D_\mathrm{ax}$ is no property of the liquid, as $D$ is. It belongs to the liquid *in this tube at this speed*. And the Péclet number of Volume T2 (@def:stw-peclet) has the diffusion coefficient $D$ below and often another length. Books use this name for at least three different things. When you read one, look up what stands below the line [@davis2003].

How wide is the crowd in time? A slice needs the time $\bar t = L/u$. Its width in space is then $\sigma_x = \sqrt{2D_\mathrm{ax}L/u}$, and at the outlet it takes $\sigma_x/u$ to pass. So for a tube that smears only a little
$$ \frac{\sigma^2}{\bar t^{\,2}} = \frac{2D_\mathrm{ax}}{uL} = \frac{2}{\mathrm{Pe}} . $$ {#eq:mdl-spread-small}
Compare it with the row of tanks, $1/N$. A long thin tube with the Péclet number $\mathrm{Pe}$ is as wide as $\mathrm{Pe}/2$ tanks.

## From the needle to the tank {#sec:mdl-needle-to-tank}

::: figure fig:mdl-peclet-family {fig=t6-08-peclet-family width=1}
One tube with five strengths of spreading. At 200 it is nearly the needle of the ideal tube. At 1 it looks nearly like a tank.
:::

@fig:mdl-peclet-family has something of a miracle. One number leads from the tube to the tank. With $\mathrm{Pe}\to\infty$ nobody leaves the slice. With $\mathrm{Pe}\to0$ the random steps are so strong that a molecule is everywhere in the tube at once, and that is a stirred tank.

For strong spreading the ends matter. Can a molecule walk back out through the inlet? If a thin pipe leads into the vessel and a thin pipe leads out of it, the stream in the pipes is fast, and nobody comes back. Such a vessel is called *closed* (@fig:mdl-open-or-closed). For it the spread is
$$ \frac{\sigma^2}{\bar t^{\,2}} = \frac{2}{\mathrm{Pe}} - \frac{2}{\mathrm{Pe}^2}\left(1-\mathrm{e}^{-\mathrm{Pe}}\right) . $$ {#eq:mdl-spread-closed}

::: figure fig:mdl-open-or-closed {fig=t6-08-open-or-closed width=1}
Two vessels with the same mixing inside. In the closed one nobody comes back through the inlet. In the open one a molecule can pass the mark twice.
:::

Where does this formula come from? From the *ages* of the molecules that are inside.

::: derivation der:mdl-spread-closed (The spread of a closed tube) {lean="none: a linear equation of second order, solved in the text, and each step can be checked by hand"}
1. Let $z$ run from 0 at the inlet to 1 at the outlet, and let $a(z)$ be the mean age of the molecules at $z$, counted in units of $\bar t$. While one $\bar t$ goes by, all of them get older by 1. The stream carries young ones in and old ones out, and the walk mixes neighbours. In the steady state these balance:
$$ \frac{\mathrm{d}a}{\mathrm{d}z} - \frac{1}{\mathrm{Pe}}\,\frac{\mathrm{d}^2a}{\mathrm{d}z^2} = 1 . $$
2. All that crosses the inlet comes in with the age 0, so there $a - \frac{1}{\mathrm{Pe}}\frac{\mathrm{d}a}{\mathrm{d}z} = 0$. What crosses the outlet has the age of the last slice, so the walk carries nothing there, and $\frac{\mathrm{d}a}{\mathrm{d}z} = 0$.
3. The solution is
$$ a(z) = z + \frac{1-\mathrm{e}^{-\mathrm{Pe}(1-z)}}{\mathrm{Pe}} . $$
Put it into the three conditions and see. At the outlet it gives $a = 1$, the mean stay, as it must.
4. The mean over the whole tube is $\int_0^1 a\,\mathrm{d}z = \frac12+\frac{1}{\mathrm{Pe}}-\frac{1}{\mathrm{Pe}^2}\left(1-\mathrm{e}^{-\mathrm{Pe}}\right)$.
5. The mean age inside a vessel is also $(\bar t^{\,2}+\sigma^2)/(2\bar t\,)$ (@exr:rtd-the-age-inside). In units of $\bar t$ this is $\frac12\left(1+\sigma^2/\bar t^{\,2}\right)$. Set the two equal, and @eq:mdl-spread-closed stands there.
:::

You measure the spread, you find $\mathrm{Pe}$ by trying numbers, and then you ask for the conversion. With $q = \sqrt{1+4k\bar t/\mathrm{Pe}}$, a first-order reaction in a closed tube leaves
$$ 1-X = \frac{4q\,\mathrm{e}^{\mathrm{Pe}/2}}{(1+q)^2\,\mathrm{e}^{q\mathrm{Pe}/2}-(1-q)^2\,\mathrm{e}^{-q\mathrm{Pe}/2}} . $$ {#eq:mdl-dispersion}
This is the solution of the balance of a thin slice with flow, spreading and reaction, and with the two closed ends. You need not remember it. Test it at its ends: with a large $\mathrm{Pe}$ it goes to $\mathrm{e}^{-k\bar t}$, with a small one to $1/(1+k\bar t\,)$.

## Two rulers side by side {#sec:mdl-two-rulers}

Now there are two models, the row of tanks and the tube that smears. They tell two different stories. Do they also tell two different numbers?

::: example ex:mdl-two-models-one-spread (Does it matter which model you take?)
*What we know.* Two vessels. In the first one $\sigma^2/\bar t^{\,2} = 0.25$, in the second one 0.05. For both $k\bar t = 2$.

*The first vessel.* As a row: $N = 4$ and $X = 1-1.5^{-4} = 0.802$. As a tube: @eq:mdl-spread-closed is 0.25 at $\mathrm{Pe} = 6.8$, and @eq:mdl-dispersion gives 0.809.

*The second vessel.* $N = 20$ and $X = 0.851$. As a tube: $\mathrm{Pe} = 39$ and $X = 0.852$.

*Look back.* The two differ by 0.007 in the first vessel and by 0.001 in the second. A tracer test has larger errors than that. So take the model that is easier for you. In most cases this is the row.
:::

::: figure fig:mdl-two-models-compare {fig=t6-08-two-models-compare width=1}
What the two models say for the same spread. They meet at both ends, at the tube and at the tank. In between they lie at most 0.015 apart.
:::

| $\sigma^2/\bar t^{\,2}$ | $N$ | $\mathrm{Pe}$ | $X$ of the row | $X$ of the tube |
| --: | --: | --: | --: | --: |
| 0.50 | 2 | 2.6 | 0.750 | 0.763 |
| 0.25 | 4 | 6.8 | 0.802 | 0.809 |
| 0.10 | 10 | 19 | 0.838 | 0.840 |
| 0.05 | 20 | 39 | 0.851 | 0.852 |
| 0.02 | 50 | 99 | 0.859 | 0.859 |

The table holds for $k\bar t = 2$. Look at its last rows. The ideal tube gives 0.865. From $\mathrm{Pe} = 40$ on, the tube loses less than 0.015. For most purposes such a tube *is* ideal. But if you want 99.9 percent, the same tube loses more, and you compute it again.

## What makes a good tube? {#sec:mdl-good-tube}

Long and thin, with a wild stream or a bed of small grains: such a tube smears little. A textbook gives two rules of thumb. A pipe with turbulent flow is as good as ideal when it is more than 20 times as long as it is wide, and a bed of grains when it is more than 50 grains long [@davis2003]. Do not use them for slow water in smooth layers. There the middle runs ahead, and nothing holds it back but the walk across the pipe (@sec:rtd-layered).

Bends do harm. Four people in England built a tube of 5.7 metres for slow streams, folded into five columns with U-shaped bends between them. Its liquid was pushed to and fro, so that rings in the wall made eddies. They put in a pulse of a tracer and measured $N$. At the best setting one column made 13.4 tanks, and the whole tube 43.7 [@cox2022]. Five times 13.4 is 67. So about a third of what one would hope for is lost, and the bends have a part in it. Without the pushing the whole tube had only 15. Here you see what $N$ is good for: with one number each they could compare all their settings.

::: figure fig:mdl-check-long-thin {fig=t6-08-check-long-thin width=1}
For the first question below. Four tubes, all with the same volume of liquid and the same flow.
:::

::: check chk:a-tube-that-smears
1. Order the tubes in @fig:mdl-check-long-thin from the best to the worst. The flow is turbulent in all of them.
2. A tube has $\mathrm{Pe} = 100$. Somebody makes it twice as long and leaves the speed and $D_\mathrm{ax}$ as they are. By what factor does $\sigma^2/\bar t^{\,2}$ change? And $\sigma$?
3. A tracer test in a tube gives $\sigma^2/\bar t^{\,2} = 0.04$. How large are $N$ and $\mathrm{Pe}$, roughly, without a program?
:::
