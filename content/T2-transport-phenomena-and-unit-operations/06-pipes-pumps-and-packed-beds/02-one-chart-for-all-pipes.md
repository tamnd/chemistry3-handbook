---
title: One chart for all pipes
---

How much friction does a pipe have? One could measure each pipe with each liquid at each speed and never come to an end. People did measure, for a hundred years. Then somebody drew all of it into one picture.

## One number for the friction {#sec:pum-friction-factor}

Think of what the friction of a rough flow should depend on. A longer pipe has more wall, so it goes with $L$. In a wide pipe there is more water for each metre of wall, so it goes with $1/d$. And lumps of water hit the wall and have to be made fast again. Each cubic metre has the energy of motion $\rho\bar u^2/2$, and some part of it is lost again and again. So divide by all of this and look at what is left.

::: definition def:pum-friction-factor (Friction factor) {lean="none: a definition"}
The **friction factor** $f$ of a pipe with the length $L$ and the inner width $d$ is the number in
$$ \Delta p = f\,\frac{L}{d}\,\frac{\rho\bar u^2}{2},\qquad H_\mathrm{f} = f\,\frac{L}{d}\,\frac{\bar u^2}{2g} . $$ {#eq:pum-friction}
$\Delta p$ is the pressure that friction takes. The number $f$ has no unit.
:::

You can read $f$ as a share. Over a piece of pipe as long as it is wide, the flow loses the share $f$ of its energy of motion. A usual value is 0.02. So after fifty widths all of it has been paid once.

Take care when you open another book. Many books use a friction factor that is *four times smaller*, with the same letter. Ours is the one that is $64/\mathrm{Re}$ in a smooth flow.

Where does this 64 come from? It is no new law. Put $\Delta p = 32\,\eta L\bar u/d^2$, which is the law of Hagen and Poiseuille with the mean speed, into the definition:
$$ f = \frac{32\,\eta L\bar u}{d^2}\times\frac{2d}{L\rho\bar u^2} = \frac{64\,\eta}{\rho\bar ud} = \frac{64}{\mathrm{Re}} . $$ {#eq:pum-laminar}

And for a rough flow? The friction factor can only depend on pure numbers. For a pipe with a polished wall there is only one, the Reynolds number. So all smooth pipes, narrow and wide, with water, air or oil, must lie on *one curve*. Do they?

## The chart {#sec:pum-chart}

::: figure fig:pum-friction-chart {fig=t2-06-friction-chart width=1}
The friction factor of polished pipes, measured [@josephyang2008]. Open rings are from a tube in Oregon, filled dots from a large machine in Princeton. The straight line is $64/\mathrm{Re}$, and the curve is @eq:pum-smooth. Both axes go in powers of ten.
:::

They do (@fig:pum-friction-chart). The picture has 85 measured points of two groups. The machines could hardly be less alike. In Princeton pressed air went through a machine of about 25 tons. In Oregon gases and liquid helium went through a tube of about 30 grams [@josephyang2008]. Where the two sets of points overlap, they agree within a few percent.

Walk along the picture from left to right.

- *Up to about 2300* the points follow $64/\mathrm{Re}$. We counted 29 points below 2000, and they lie between 3 % below the line and 16 % above it. This is a law, and nothing was fitted.
- *Between 2300 and about 4000* the points jump. The flow is smooth at one moment and rough at the next. No number from here should be trusted, neither from a chart nor from a formula.
- *Above 4000* the points fall slowly, along a curve that gets flatter and flatter.

For this last part there is a formula that was fitted to measurements:
$$ \frac{1}{\sqrt f} = 2\log_{10}\!\left(\frac{\mathrm{Re}\,\sqrt f}{\qty{2.51}{}}\right) . $$ {#eq:pum-smooth}
It is a *correlation*. It holds for polished pipes with a rough flow, from 4000 up to the end of the picture at 35 million, and all 44 points there lie within 5 % of it. The unknown $f$ stands on both sides. This looks worse than it is. Put in 0.02 on the right, get a better $f$, put it in again. After three rounds it stands still.

::: figure fig:pum-walk-through-the-chart {fig=t2-06-walk-through-the-chart width=1 interactive=pum-walk-through-the-chart}
Four steps to the price of a pipe: the speed, the Reynolds number, the friction factor from the chart, the pressure. The pipe is the one in the house. On screen you go step by step.
:::

::: example ex:pum-four-steps (The pipe in the house in four steps)
Water at 0.30 L/s goes through a polished pipe of 15 mm that is 30 m long (@fig:pum-walk-through-the-chart).

1. *Speed.* $\bar u = \dot V/(\pi d^2/4) = 3.0\times10^{-4}/1.77\times10^{-4} = 1.70$ m/s.
2. *Reynolds number.* $\mathrm{Re} = 998\times1.70\times0.015/0.0010 = 25{,}000$.
3. *Friction factor.* Go up from 25,000 to the curve and then to the left: $f = 0.024$.
4. *Pressure.* $\Delta p = 0.024\times\dfrac{30}{0.015}\times\dfrac{998\times1.70^2}{2} = 7.0\times10^4$ Pa, or 0.70 bar.

*Look back.* The mistake that costs most is in step 1. The speed comes back as a square in step 4.
:::

## The wall is not polished {#sec:pum-rough-wall}

::: figure fig:pum-roughness-under-a-lens {fig=t2-06-roughness-under-a-lens width=1}
Three new walls under a lens, all with the same scale. The height of the bumps is the number that a handbook gives for plastic, steel and concrete [@epanet2020]. The shape of the bumps is our own drawing.
:::

A pipe of steel has small bumps, and a pipe of concrete has large ones (@fig:pum-roughness-under-a-lens). Does it matter? Johann Nikuradse tried it in Göttingen, and he published it in 1933. He sifted building sand until all grains had one size. Then he filled a pipe with thin lacquer, let it run out, waited until the wall was sticky, filled the pipe with the sand and let the sand run out. The drying took weeks. So he had walls whose roughness he knew, and he measured six of them, from fine to coarse [@nikuradse1950].

::: figure fig:pum-rough-pipes {fig=t2-06-rough-pipes width=1}
Pipes with sand on the wall, measured by Nikuradse [@nikuradse1950]. The number at each row says how many grains go across the pipe. The lines are his law for the flat part. Shown are 273 points that we could read and test.
:::

Look at one row of points in @fig:pum-rough-pipes. At first it runs down with the polished pipe, as if there were no sand. Then it leaves the curve, rises a little, and goes on *level*. On the flat part $f$ no longer depends on the Reynolds number. The viscosity has no say any more. Lumps of water hit the grains, and each blow costs the energy of motion.

Why does the sand not count at first? Close to the wall there is a thin layer where the water moves slowly and in order. While the grains lie inside this layer, the eddies do not feel them. A faster flow makes the layer thinner. Then the grains look out.

Write $k_\mathrm{s}$ for the height of the grains. Colebrook and White found one formula that joins the polished wall and the flat part [@wikipediafrictionformulae2026]:
$$ \frac{1}{\sqrt f} = -2\log_{10}\!\left(\frac{k_\mathrm{s}}{\qty{3.7}{}\,d} + \frac{\qty{2.51}{}}{\mathrm{Re}\,\sqrt f}\right) . $$ {#eq:pum-rough}
This is a correlation, too. It holds above 4000. Without the first part in the bracket it is @eq:pum-smooth. Without the second it is the law of the flat part,
$$ f = \frac{1}{\left(2\log_{10}(\qty{3.7}{}\,d/k_\mathrm{s})\right)^2} . $$ {#eq:pum-flat}
In the bracket stands $k_\mathrm{s}/d$, and this is what counts: the height of the bumps *measured with the width of the pipe*.

| New pipe of | $k_\mathrm{s}$ in mm | $f$ at least in a pipe of 100 mm |
| --- | ---: | ---: |
| plastic, drawn tube | 0.0015 | 0.009 |
| steel | 0.046 | 0.016 |
| zinc on iron | 0.15 | 0.022 |
| cast iron | 0.26 | 0.025 |
| concrete | 0.3 to 3 | 0.026 to 0.057 |

The heights come from a handbook for water nets [@epanet2020], and the last column is @eq:pum-flat. Rust, lime and age make them larger.

In 1944 Lewis Moody, a professor of hydraulics in Princeton, drew the curves for many values of $k_\mathrm{s}/d$ into one chart [@wikipediamoodychart2026]. It is called the *Moody chart* to this day. He also said how good it is: about 5 % for smooth pipes and 10 % for rough ones [@wikipediafrictionformulae2026]. So a friction factor with four digits is a joke. Two digits are what we have.

::: check chk:one-chart-one
1. Oil and water flow through two pipes and have the same Reynolds number. Both pipes are polished. What do you know about their friction factors?
2. The flow through a pipe with a rough wall is doubled, far to the right in the chart, and $f$ stays the same. By how much does the pressure rise?
3. Two pipes of the same steel have 20 mm and 200 mm. Which one has the larger friction factor on its flat part?
:::

## Twice the width {#sec:pum-twice-the-width}

Now the question from the beginning. The flow $\dot V$ is given, and the pipe gets twice as wide. The speed goes with $1/d^2$, so it falls to a quarter. Put $\bar u = 4\dot V/(\pi d^2)$ into @eq:pum-friction:
$$ \Delta p = \frac{8}{\pi^2}\,f\,\frac{\rho L\dot V^2}{d^5} . $$ {#eq:pum-fifth}
There is a *fifth* power. Four of them come from the speed, which counts twice, and one comes from $1/d$. With the same $f$ the friction falls to $1/32$. The friction factor changes a little, so in real pipes it is about a thirtieth.

::: figure fig:pum-width-and-loss {fig=t2-06-width-and-loss width=1}
Friction of 10 m³/h of water along 1 km of steel pipe against the width, computed with @eq:pum-rough. The four dots are the pipes of the example. From 50 to 100 mm the loss falls to a thirtieth.
:::

Compare this with Chapter 2. In a smooth flow at the same $\dot V$ it was the fourth power. In a rough flow the width counts even more.

::: example ex:pum-four-pipes (Four pipes for one flow)
A farm needs 10 m³ of water in an hour, day and night, through 1 km of new steel pipe with $k_\mathrm{s} = 0.046$ mm. The land is flat. The pump with its motor turns 65 % of the electric energy into pressure. The power is $P = \dot V\,\Delta p/0.65$.

| $d$ in mm | $\bar u$ in m/s | Re | $f$ | $\Delta p$ in bar | $P$ in W | kWh in a year |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 50 | 1.41 | 70,000 | 0.0228 | 4.5 | 1940 | 17,000 |
| 63 | 0.89 | 56,000 | 0.0229 | 1.4 | 610 | 5400 |
| 80 | 0.55 | 44,000 | 0.0233 | 0.44 | 190 | 1700 |
| 100 | 0.35 | 35,000 | 0.0239 | 0.15 | 64 | 560 |

*Look back.* The friction factor is nearly the same in all four rows. The fifth power does all the work. And where do the 17,000 kWh go? A third of them is lost in the pump and its motor. Friction in the pipe turns the other 11,000 kWh into heat, and this warms the water by a tenth of a degree.
:::

::: figure fig:pum-price-of-a-pipe {fig=t2-06-price-of-a-pipe width=1}
What the four pipes cost in a year. The pipe itself is paid over many years, and the wide one costs more. The friction is paid each hour, and the narrow one costs more. The sum is lowest between them. The prices are invented.
:::

So why not take the widest pipe there is? Because the pipe itself costs money, steel and digging. A wide pipe is paid once, and a narrow one is paid each hour (@fig:pum-price-of-a-pipe). Near the lowest point the sum is flat, so 80 or 90 mm makes little difference here. But look how steep it is on the left. *If you are not sure, take the wider pipe.*

## Bends and valves {#sec:pum-bends}

::: figure fig:pum-bends-and-valves {fig=t2-06-bends-and-valves width=1}
Each part takes as much pressure as a piece of straight pipe. The lengths are in widths of the pipe, computed from the numbers of a handbook with $f = 0.02$.
:::

A bend, a valve and the end of a pipe cost something, too. The flow leaves the wall, turns round in an eddy, and has to be put in order again. For each part a handbook gives a number $K$, and the loss is $K\bar u^2/2g$. A sharp bend has 0.9, an open gate valve 0.2, an open globe valve 10, and the outlet into a tank 1 [@epanet2020]. It is easier to think in metres of pipe. With $f = 0.02$ a loss $K$ is as much as $K/0.02$ widths of pipe. A sharp bend is 45 widths, and a globe valve is 500 (@fig:pum-bends-and-valves). In a pipe of 25 mm such a valve is as long as 12 m of pipe.

In a long pipe over land you can forget the bends. In a small machine full of bends they are nearly everything.

::: check chk:one-chart-two
1. A pipe of 100 mm is replaced by one of 80 mm for the same flow, with the same $f$. By which factor does the friction rise?
2. A level pipe gets a smooth flow of oil, and later a rough flow of water. In which of the two does twice the flow cost four times the pressure?
3. In a pipe of 20 mm there are 6 m of straight pipe, four sharp bends and one open globe valve. Which of the three takes most? Take $f = 0.02$.
:::
