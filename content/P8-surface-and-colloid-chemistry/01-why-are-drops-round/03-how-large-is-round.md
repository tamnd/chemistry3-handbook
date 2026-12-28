---
title: How large is round?
---

A small drop on a waxed table is a ball. A puddle on the same table is flat. Nobody has changed the water or the table. What has changed is the size. Somewhere between the two there must be a length at which round turns into flat. We can compute it.

## The least edge for a given volume {#sec:dro-least-edge}

Take one volume of water and give it six shapes in your mind. All six hold the same amount. How much edge has each one?

::: figure fig:dro-same-volume-six-shapes {fig=p8-01-same-volume-six-shapes width=1}
The surface of six bodies with the same volume. The ball has the value 1. Computed.
:::

In @fig:dro-same-volume-six-shapes the ball wins. The half ball needs 19 % more, the cube 24 %, the long rod 73 %. A disc that is ten times as wide as it is thick needs more than twice as much. The proof that *no* shape can beat the ball is hard, although everybody believes the sentence at once. We take it from the mathematicians.

::: figure fig:dro-cube-costs-24-percent {fig=p8-01-cube-costs-24-percent width=1}
A cube and a ball with the same volume. The corners of the cube stand out from the ball, and the middles of its faces lie inside it.
:::

@fig:dro-cube-costs-24-percent shows where the cube loses. Its corners reach far out for little volume. Push the corners in and the faces out, and you save edge with each step. Water does this by itself, and it is quick, because it flows.

Two drops that touch do the same. Two equal drops of the radius $r$ have the surface $2\times4\pi r^2$. The one drop that they become has twice the volume, so its radius is only $2^{1/3}=1.26$ times as large. Its surface is $1.59\times4\pi r^2$. A fifth of the edge is gone. This is why drops that touch join, and why the opposite needs work.

## A litre in drops {#sec:dro-a-litre-in-drops}

How much work? Here is the answer to the question at the start of the chapter.

A ball with the diameter $d$ has the surface $\pi d^2$ and the volume $\tfrac16\pi d^3$. The surface for each unit of volume is

$$ \frac{A}{V} = \frac{\pi d^2}{\tfrac16\pi d^3} = \frac6d. $$ {#eq:dro-area-per-volume}

Small $d$ means much surface. The number of the drops is not needed.

::: example ex:dro-litre (A litre of water becomes a fog)
How large is the surface of 1.00 L of water in drops of 1 mm, of 10 µm and of 1 µm, and what does it cost at 25 °C?

*Drops of 1 µm.* $A = 6V/d = 6\times\qty{1.00e-3}{m^3}/(\qty{1e-6}{m}) = \qty{6.0e3}{m^2}$. That is a square field with sides of 77 m. The cost is $\gamma A = \qty{0.0720}{J/m^2}\times\qty{6.0e3}{m^2} = \qty{4.3e2}{J}$.

*The others.* The surface goes with $1/d$. Drops of 10 µm have 600 m² and cost 43 J. Drops of 1 mm have 6 m² and cost 0.43 J.

*Second way, for 1 µm.* One drop has the volume $\qty{5.24e-19}{m^3}$, so there are $1.91\times10^{15}$ of them. Each has a surface of $\qty{3.14e-12}{m^2}$. The product is again $\qty{6.0e3}{m^2}$.

*Compare.* The litre as one ball has only $\qty{0.048}{m^2}$. That costs 3.5 mJ, and we may forget it.
:::

One litre of water weighs 9.8 N. With 430 J you could lift it by 44 m. The right letter is D. If you took a smaller one, you are in good company, because one square metre costs so little. The point is the 6000 square metres.

Keep a second comparison beside it. The same 430 J would warm the litre by only 0.10 °C. Against the heat of a kettle even this fog is cheap. A surface is a large matter in mechanics and a small one in heat. Both sentences are true, and we need both of them in this volume.

## Weight wants it flat {#sec:dro-weight-wants-it-flat}

Now put the drop on a table. The table is of a kind that water does not wet at all. The drop has two wishes. Its edge wants a ball. Its weight wants to lie as low as it can, and that is a wide, thin sheet.

Which one is stronger? Let the radius of the ball be $r$. The weight is about $\rho g r^3$, and the drop can sink by about $r$. So the weight can win an energy of about $\rho g r^4$. The edge pays about $\gamma r^2$ for a new shape. Divide the two:

$$ \frac{\text{weight}}{\text{edge}} \approx \frac{\rho g r^4}{\gamma r^2} = \frac{\rho g r^2}{\gamma} = \left(\frac{r}{l_\mathrm{c}}\right)^2 \qquad\text{with}\qquad l_\mathrm{c} = \sqrt{\frac{\gamma}{\rho g}}. $$ {#eq:dro-weight-against-edge}

The length $l_\mathrm{c}$ is the **capillary length**. Everything about the liquid sits in it. A drop that is much smaller than $l_\mathrm{c}$ is round. A drop that is much larger is flat. For water at 25 °C we get

$$ l_\mathrm{c} = \sqrt{\frac{\qty{0.0720}{N/m}}{\qty{997}{kg/m^3}\times\qty{9.81}{m/s^2}}} = \qty{2.71e-3}{m} = \qty{2.71}{mm}. $$

That is the length that we were looking for. It sits between the drop and the puddle, and nobody had to try it out.

::: example ex:dro-bond (Four drops on the table)
Compute $(r/l_\mathrm{c})^2$ for drops of water with the diameters 1, 2, 5 and 10 mm at 25 °C. The radius is half the diameter.

*For 1 mm:* $(0.50/2.71)^2 = 0.034$. The weight does nothing that you could see.

*For 2 mm:* $(1.00/2.71)^2 = 0.14$. The drop is a ball with a small flat foot.

*For 5 mm:* $(2.50/2.71)^2 = 0.85$. Weight and edge are equally strong. The drop looks like a bun.

*For 10 mm:* $(5.00/2.71)^2 = 3.4$. The weight has won.
:::

::: figure fig:dro-round-to-flat {fig=p8-01-round-to-flat width=1 interactive=dro-round-to-flat}
Drops of water on a table that water does not wet at all, seen from the side. The number is the diameter that the drop would have as a ball. Computed for 25 °C.
:::

In @fig:dro-round-to-flat you can see the change happen. (On a screen, move the size yourself.) From 1 to 5 mm the drops get taller and wider together. After that they grow more and more to the sides. The drop of 5 mm is 3.7 mm high, the drop of 10 mm is 5.3 mm high, and the drop of 20 mm has only 5.7. A larger puddle is wider and not higher. Why this height?

## The height of a puddle {#sec:dro-height-of-a-puddle}

A wide puddle is a flat slab of the height $h$. We ask what it costs, and then we let it choose. The volume $V$ is fixed, so the slab covers the area $V/h$ of the table. On a table that water does not wet at all, the lower side costs as much as the upper side. So the edge costs $2\gamma V/h$. The rim is small for a wide puddle, and we leave it out. The middle of the slab lies at the height $h/2$, so its weight has the energy $\rho g V\,h/2$. For each unit of volume this makes

$$ \frac{G}{V} = \frac{2\gamma}{h} + \frac{\rho g h}{2}. $$ {#eq:dro-puddle-cost}

The first part wants a high slab with little area. The second part wants a low one. The sum is smallest where the slope is zero:

$$ -\frac{2\gamma}{h^2} + \frac{\rho g}{2} = 0 \qquad\text{so}\qquad h = 2\sqrt{\frac{\gamma}{\rho g}} = 2\,l_\mathrm{c}. $$

::: theorem thm:dro-capillary-length (Round or flat) {lean="none: a comparison of two sizes, with a slab in place of the true shape"}
For a drop of the radius $r$ the weight compares with the edge as $(r/l_\mathrm{c})^2$, with the capillary length
$$ l_\mathrm{c} = \sqrt{\frac{\gamma}{\rho g}}. $$ {#eq:dro-capillary-length}
A drop with $r\ll l_\mathrm{c}$ is a ball. A wide puddle on a table that the liquid does not wet at all has the height $2l_\mathrm{c}$, whatever its volume.
:::

For water $2l_\mathrm{c}$ is 5.4 mm. The drops in @fig:dro-round-to-flat stop at 5.7. That figure comes from the full equation of the shape and knows nothing of our slab, so it is a second way to the number. The slab is 5 % too low, because we left out the rim. The rim holds the puddle together a little more, and a wider puddle feels it less. On a real table the puddle is lower, because water wets a real table in part. Chapter 3 puts the angle in.

::: figure fig:dro-capillary-length-ladder {fig=p8-01-capillary-length-ladder width=1}
The capillary length of six liquids on Earth and of water on the Moon. Computed from tension and density. Data from [@webbook2026], [@jasper1972] and [@maxwell1911], and for the Moon from [@nssdcmoon2026].
:::

Is this a special length of water? @fig:dro-capillary-length-ladder says that it is not. Nitrogen has 1.1 mm, the liquids that burn have about 1.7, mercury has 1.9. The tension of mercury is seven times that of water, but its density is more than thirteen times as large. The two nearly cancel, and a root makes the rest smaller still. *Liquids are round below a millimetre and flat above a centimetre, all of them.* On the Moon the weight is six times smaller, and water has 6.7 mm. A drop as large as a hazelnut would still be nearly round there.

Now Plateau's ball makes sense. In the liquid around it the oil has no weight that counts. In @eq:dro-capillary-length the density $\rho$ stands for the *difference* between inside and outside. For a drop in air you may forget the air. For the oil in its bath the difference goes to zero, and $l_\mathrm{c}$ becomes as long as you like. Then even a ball that fills your hand is a small one.

## What a falling drop looks like {#sec:dro-falling-drop}

A drop in a comic has a point at the top. What does a camera see?

::: figure fig:dro-drop-in-free-fall {fig=p8-01-drop-in-free-fall width=1}
Falling raindrops of 1, 3 and 6 mm, with the same scale. The dashed line is a ball of the same volume. The height against the width is computed from measurements of rain in Korea [@kim2016]. The flat bottom is drawn after the description.
:::

A small raindrop is a ball. A large one gets flatter at the bottom, like a bun, and at no size does it have a tail [@wikipediarain2026]. In rain over Korea a camera found the height against the width to be 0.97 for drops of 1 mm, 0.86 for 3 mm and 0.65 for 6 mm [@kim2016].

Why is a falling drop flat at all? It does not lie on a table. But it has long stopped getting faster, so something carries its weight. It is the air that streams against its lower side. For the drop this is nearly the same as a table, and so the same length decides. A drop of 1 mm is far below $l_\mathrm{c}$, and one of 6 mm is above it.

You can now also say what happens to the tail that a drop has when it tears off from a tap. A tail is a thin piece with much edge for little water. It costs too much, and the edge pulls it in. How fast? Density, size and tension make only one time, $\sqrt{\rho r^3/\gamma}$, and for $r=2$ mm this is a hundredth of a second.

::: figure fig:dro-check-rain-tear {fig=p8-01-check-rain-tear width=0.85}
The raindrop of a weather map. For the question below.
:::

::: check chk:round-or-flat
1. What is wrong with the drop in @fig:dro-check-rain-tear? Answer with the word "edge".
2. A litre of water stands in drops of 1 mm. You cut each drop into smaller ones of 0.1 mm. By which factor does the surface grow?
3. Drop P has a diameter of 0.5 mm, and drop Q has 30 mm. Both lie on a table that they do not wet. Which one is higher than 5 mm? Which one is round?
4. A liquid has the tension of hexane and the density of mercury. (No such liquid is known to us.) Is its capillary length longer or shorter than that of hexane?
:::
