---
title: Water climbs
---

Put one end of a dry towel in a bowl of water and let the other end hang over the side. After an hour the towel drips, and the bowl gets empty. The water has climbed over the wall. Nobody has pumped it. What lifts it, and how high can it go?

## A curve that pulls {#sec:wtn-a-curve-that-pulls}

::: figure fig:wtn-tubes-in-water {fig=p8-03-tubes-in-water width=1}
Three glass tubes of different width in water. The narrower the tube, the higher the water climbs. On the right a tube in mercury, as a picture only: this liquid goes down.
:::

Take the simplest towel there is, a narrow glass tube that stands in water. The water wets the glass. So its surface in the tube cannot be flat. At the wall it must have the angle $\theta_\mathrm{c}$, and that bends it into a hollow bowl. Behind a hollow surface the pressure is lower than in the air. (That was the last fact in "Are you ready?".) At the same height outside the tube the water is flat, and its pressure is that of the air. So water is pushed into the tube, until the column inside is heavy enough.

::: theorem thm:wtn-rise (Jurin: the height in a tube) {lean="none: it rests on the pressure behind a curved surface and on the balance at the rim"}
In a narrow round tube with the radius $r$ the **capillary rise** of a liquid is
$$ h = \frac{2\gamma\cos\theta_\mathrm{c}}{\rho g r}. $$ {#eq:wtn-rise}
If $\theta_\mathrm{c}$ is larger than 90°, $h$ is negative, and the liquid stands lower inside than outside.
:::

::: proof
In a narrow tube the surface is a piece of a ball. It meets the wall at $\theta_\mathrm{c}$, so the ball has the radius $R = r/\cos\theta_\mathrm{c}$. The pressure below the surface is lower than in the air (@thm:crv-laplace), by $2\gamma/R = 2\gamma\cos\theta_\mathrm{c}/r$. The column has the weight pressure $\rho g h$. At rest both are the same.
:::

::: figure fig:wtn-why-it-stops {fig=p8-03-why-it-stops width=1}
Why the column stops. At the height of the water outside, the pressure inside the tube must be that of the air. The curve takes away as much as the column adds.
:::

"Narrow" means narrower than the capillary length of Chapter 1, which is 2.7 mm for water. In a wider tube only the rim of the surface is bent, and the middle is flat.

::: example ex:wtn-tubes (Four tubes)
How high does water climb at 20 °C in clean glass tubes with a radius of 0.5 mm, 50 µm, 10 µm and 0.1 µm? Take $\theta_\mathrm{c}=0$.

*A rule first.* $h\,r = 2\times0.07274/(998.2\times9.807) = \qty{1.49e-5}{m^2}$. That is 14.9 mm times 1 mm.

*Heights.* 30 mm, 30 cm, 1.5 m and 149 m.

*Look back.* Ten times narrower is ten times higher. The formula knows no upper limit. The narrowest of these tubes would lift water over a tower.
:::

The same can be told as a price, and then you see where the energy comes from. The water does not climb because it likes to be high. Each millimetre that it climbs turns dry glass into wet glass. That is a gain of $\gamma\cos\theta_\mathrm{c}$ for each square metre. The column pays for its height with this gain. In a narrow tube there is much wall for little water, so the gain lifts it far.

::: figure fig:wtn-rise-against-radius {fig=p8-03-rise-against-radius width=0.95}
The height of water in tubes that are wetted completely, against the radius. Both axes go in steps of ten. The marks show where some holes of nature lie. Computed from @eq:wtn-rise at 20 °C.
:::

::: pitfall pit:wtn-short-tube (A short tube is no fountain)
A tube could lift water 30 cm, but it is cut off at 10 cm. Does water run out at the top? It does not. At the end of the tube the surface gets flatter, until it carries just the 10 cm. A machine that runs for ever would be nice, but the edge of the tube holds the rim, as the scratch in @sec:wtn-what-holds-the-rim did. The towel drips only because its outer end hangs *lower* than the water in the bowl.
:::

## A tree is no straw {#sec:wtn-a-tree-is-no-straw}

The tallest Douglas fir that was found alive is 100 m high, and older reports go up to 127 m [@domec2008]. Can water climb there by itself?

Look at the pipes first. In 139 trees of one kind, the horseradish tree, the water pipes at the foot of the trunk were 108 µm wide on average, and those at the tips 64 µm [@echeverria2019]. Put their radii into @eq:wtn-rise. The wide ones lift water 28 cm, the narrow ones 46 cm. A tree that worked like a straw would be as high as your knee.

::: figure fig:wtn-tree-is-no-straw {fig=p8-03-tree-is-no-straw width=1}
Where the narrow place is. The pipes in the trunk are wide and full of water. The surface of the water is bent only in the walls of the cells of the leaf, where the gaps are a thousand times narrower.
:::

The mistake is to look at the trunk. @eq:wtn-rise asks for the radius *where the surface of the water is*. In a living tree the pipes are full, and no surface lies in them. The water ends in the leaves, in the walls of the cells. These walls are a felt of cellulose with gaps so fine that they are measured in nanometres. To hold a column of 100 m the gaps must be narrower than 0.15 µm. That is easy for a cell wall.

So the narrow place carries the load, and the wide pipes carry the flow. A pipe must be wide for this, for the flow in a pipe grows with the fourth power of its radius (@eq:vsc-pipe-flow). Nature has parted the two tasks.

There is a price, and it is a strange one. A column of 100 m weighs 0.98 MPa, nearly ten times the pressure of the air. The air can push water up only 10 m. So the water higher up is not pushed. It hangs. It is under a *pull*, as a rope is. Water can stand a pull, because its molecules hold on to each other. But a small bubble of air in the pipe tears the column. For Douglas firs it was estimated that no water would reach the tip any more at a height between 99 and 145 m [@domec2008].

::: remark
**How do we know?** Most plant scientists hold that the water in trees hangs on the pull from the leaves. The idea is from the 1890s. It has been doubted, and in part still is. Some measurements in living trees found a smaller pull than the height asks for, and some authors look for helpers along the way [@bentrup2017]. Both sides agree on what this section needs: *the pipes of the trunk are much too wide to lift the water by themselves.*
:::

::: check chk:water-climbs
1. A tube lifts water 6 cm. How high does it lift a liquid with a third of the tension and four fifths of the density, if both wet the glass completely?
2. Water stands in a plastic tube with a contact angle of exactly 90°. How high does it climb?
3. In the towel some gaps are wide and some are narrow. Which of them are still full of water 20 cm above the bowl?
4. Why does a tree not bleed from every hole in its bark, if its pipes are full of water? Use the word "pull".
:::

We know now how high water gets. A tube of 0.1 µm would lift it 149 m. But if you had such a tube, you would wait a long time to see it.
