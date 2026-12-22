---
title: Real gases
---

You buy carbon dioxide in a steel bottle of 10 L. The gauge shows 60 bar, and the shop has 27 °C, which is 300 K. How much gas do you get? The law says $n = pV/(RT)$, and that is 24.1 mol or 1.06 kg. Now put the bottle on a balance, empty and full. The gas in it has 1.82 kg.

No one has cheated. The gas takes less room than the law gives it, a good deal less. The law was so good up to now that you may have begun to trust it blindly. So let us measure how far it goes.

A handy measure is the room that a mole of the gas takes, divided by the room that the law gives it, $pV_\mathrm{m}/(RT)$. When this number is 1, the law is right. @fig:gas-compression-factor shows it for two gases.

::: figure fig:gas-compression-factor {fig=p1-13-compression-factor width=1}
The room of a gas, measured, divided by the room by the law, at 300 K. (a) Up to 100 bar. (b) Up to 1000 bar. The points are measured values, smoothed [@webbook2026, isotherms at 300 K]. The dotted lines only lead the eye.
:::

Near 1 bar both gases keep the law. Then they part. Carbon dioxide drops below the line: at 40 bar it takes 77 percent of the room that it should. It is *easier* to press than the law says. Nitrogen holds the line up to 100 bar and then climbs. At 1000 bar it takes nearly twice the room. It is *harder* to press. A gas as it is, with these misses, is called a **real gas**. The gas of the law is the ideal one.

## Two things that the forty balls did not have

Go back to the box of @sec:hits-on-a-wall. Its balls had two properties that no molecule has. They were points, without size. And they took no notice of each other. @fig:gas-size-and-pull puts both things right.

::: figure fig:gas-size-and-pull {fig=p1-13-size-and-pull width=1 interactive=sticky-balls}
Not to scale: these balls are far too close for a gas. (a) A ball with a size keeps the centres of the others out of a ring around it. The dashed ball touches the ring's owner and cannot come nearer. (b) A ball that flies to the wall has neighbours behind it and none in front. Their pull slows it down.
:::

*Size.* A molecule needs room, and the others cannot use it. So the free room is smaller than the box. The balls are back at the wall sooner, and they press harder than the law says. This makes a gas hard to press.

*Pull.* Molecules that are near each other pull each other a little. In the middle of the box a molecule has neighbours on all sides, and the pulls cancel. Close to the wall they do not. All the neighbours are behind, so the molecule is held back, and its hit is softer. This makes a gas easy to press.

Now you can read the two curves. In carbon dioxide at 300 K the pull wins. In nitrogen the two nearly cancel up to 100 bar. Under a higher pressure the molecules come so close that the size counts more and more, and in the end it wins in each gas.

::: simulation sim:gas-box-of-balls (Size without pull) {sim=gas-box}
The program lets balls fly in a box and counts their hits on the walls. They have a size, but they do not pull each other. It tries seven boxes, from 6 nm to 48 nm, and writes the pressure next to the pressure of the law.

- Make the balls large with `-radius 0.5 -ps 2000`. Guess first: in which box is the law worst, and is the pressure too high or too low?
- Make the balls lighter with `-mass 4`. Which of the three stays the same: the hits in a nanosecond, the push of one hit, or the pressure?
- Look for a radius that brings the pressure well below the law. You will not find one. What do these balls lack that carbon dioxide has?
:::

## One equation with two repairs

In 1873 a school teacher in The Hague, Johannes Diderik van der Waals, put both repairs into the law, and he became a doctor with it [@nobel1910].

::: model mod:gas-van-der-waals (A gas of balls with size and pull) {lean="none: a model of a real gas, compared with measured values"}
- One mole of the molecules takes away the room $b$. The room that is left to fly in is $V_\mathrm{m} - b$.
- The pull lowers the pressure by $a/V_\mathrm{m}^2$. In half the room there are twice as many molecules near the wall. And each of them has twice as many neighbours that pull it back. That makes four times the effect, so it goes with one over the *square* of the volume.

The pressure of the gas is then
$$ p = \frac{RT}{V_\mathrm{m} - b} - \frac{a}{V_\mathrm{m}^2}. $$ {#eq:gas-van-der-waals}
:::

With $a = 0$ and $b = 0$ this is the simple law again. Each gas has its own $a$ and $b$, and that is new. The simple law did not ask which gas you have. This one does, because size and pull belong to the molecule.

::: example ex:gas-real (Forty bar of carbon dioxide)
At 300 K and 40 bar one mole of carbon dioxide takes $V_\mathrm{m} = \qty{0.47855}{L/mol}$ [@webbook2026, carbon dioxide, isotherm at 300 K]. What do the two equations say to this volume, at $T = \qty{300}{K}$? The simple law gives
$$ \frac{\const[4]{R} \times T}{V_\mathrm{m}} = \qty{52.1}{bar}. $$
That is 30 percent too much. For carbon dioxide $a = \qty{3.66}{L^2 bar/mol^2}$ and $b = \qty{0.0428}{L/mol}$. The equation of van der Waals gives
$$ \frac{\const[4]{R} \times T}{V_\mathrm{m} - b} - \frac{a}{V_\mathrm{m}^2} = \qty{41.3}{bar}. $$
Look at the two parts. The size lifts the pressure from 52.1 to 57.2 bar, and the pull takes 16.0 bar away. @fig:gas-two-repairs shows them one after the other.
:::

::: figure fig:gas-two-repairs {fig=p1-13-two-repairs width=0.8}
One mole of carbon dioxide in 0.47855 L at 300 K: the pressure in bar by the simple law, the two repairs, and the measured value [@webbook2026, carbon dioxide, isotherm at 300 K].
:::

Where do $a$ and $b$ come from? Not from the point in the example. Above 304 K carbon dioxide cannot be made liquid by any pressure, and at that temperature the first drops need 73.8 bar [@webbook2026, carbon dioxide, critical point]. The two constants are chosen so that the equation has this point right. All the rest it must do by itself. @fig:gas-ideal-against-real tests it on five measured points.

::: figure fig:gas-ideal-against-real {fig=p1-13-ideal-against-real width=1 interactive=ideal-against-real}
Carbon dioxide at 300 K. The points are measured values, smoothed [@webbook2026, isotherm at 300 K]. The dashed curve is the simple law. The full curve is @eq:gas-van-der-waals with the constants of the example.
:::

At the smallest volume the simple law is wrong by 43 bar, and the new equation by 3 bar. That is a great step for two small repairs. But do not take it for the truth. Nitrogen at 1000 bar has 0.0491 L/mol. Put this in with the constants of nitrogen, and the equation says 1800 bar. When the molecules nearly touch, two constants are not enough.

## When can you trust the simple law?

The simple law is still the one to use on most days. It needs no table, and for air in a room it is right within a tenth of a percent. @fig:gas-when-to-trust shows for carbon dioxide where that ends.

::: figure fig:gas-when-to-trust {fig=p1-13-when-to-trust width=1}
How far the measured room of carbon dioxide is from the room by the law. Blue, with a minus sign: less room, because the pull wins. Orange, with a plus sign: more room, because the size wins. The darker a tile, the larger the miss. From single values of [@webbook2026].
:::

Read the tiles from left to right: more pressure brings the molecules closer, and the misses grow. Read them from bottom to top: in a hot gas the molecules are fast, and a pull of the same strength bends a fast molecule less. So the blue fades, and orange takes its place. The rule for daily use has three lines.

- Low pressure and high temperature: trust the law. The gas is far from being a liquid.
- Near the point where the gas becomes a liquid: expect a pressure lower than the law says.
- Squeezed hard: expect a pressure higher than the law says.

One debt is left from @sec:one-law-for-all-gases. Regnault found that carbon dioxide grows a little more than air from ice to boiling water. Now you can say why. In the cold the pull has more effect. At 1 atm carbon dioxide in melting ice takes 0.67 percent less room than the law gives it, and in boiling water only 0.23 percent less. It starts smaller than it should, so it grows by more. The tiny difference in his table was the pull between molecules.

And that is the large news of this section. Molecules pull each other. Cool a gas, press it, and the pull wins for good: the crowd falls together and becomes a liquid. But a molecule of carbon dioxide has no charge, and an atom of helium has nothing at all to hold with. What pulls?

::: check chk:real-gases
1. At 300 K and 200 bar the number $pV_\mathrm{m}/(RT)$ of nitrogen is 1.06. Is the gas easier or harder to press than the law says? Which of the two repairs wins?
2. Which gas has the larger $a$ at a guess: one that becomes liquid at 4 K or one that becomes liquid at 240 K?
3. A gas has the molar volume 25 L/mol, and its $b$ is 0.04 L/mol. Which part of the room do the molecules take away?
4. You keep the pressure at 10 bar and heat carbon dioxide from 300 K to 600 K. Does the simple law get better or worse? Why?
:::
