---
title: Wander or react
---

Put yourself into the place of one molecule of A in a pore. In the next moment you may take a step in, or a step out, or you may meet the wall in the right way and be B. You have no plan and no memory. How deep will you get?

## Ten walkers {#sec:pel-ten-walkers}

::: figure fig:pel-wander-or-react {fig=t6-09-wander-or-react width=1}
Ten walkers in a pore of 20 cells. Each starts in the second cell. In each step the chance to react is 1 in 32, and otherwise it goes one cell in or one cell out. Simulated with a fixed start.
:::

Follow the lanes in @fig:pel-wander-or-react one by one. Seven walkers came out again, and some of them after a few steps. Three reacted. The deepest place that anyone saw is cell 14, and the last six cells are empty. Nobody forbade them to go there. It is just that a walk to the depth takes many steps, and somewhere on the way the lot falls on *react*.

These walkers react after 32 steps, as a mean. In 32 steps of a random walk you do not get 32 cells far, and not even 10. You get about the *root* of the number, between 5 and 6 cells (@law:stw-clock). So a crowd that lives for a short time stays close to the door.

Now the same for our bead. Its reaction has $k = \qty{1}{s^{-1}}$, *an invented number*. So a molecule of A in a pore lives for about one second. How far does it get in one second?

Ask the units. We have $D_\mathrm{eff}$ in $\mathrm{m^2/s}$ and $k$ in 1/s. There is one way to make a length of them:
$$ \text{reach} = \sqrt{\frac{D_\mathrm{eff}}{k}} . $$ {#eq:pel-reach}
We call it the *reach*. For our bead it is $\sqrt{1.0\times10^{-9}/1} = \qty{3.2e-5}{m}$, 32 µm. That is thinner than most hairs. The bead has a radius of 2,000 µm. So now you can guess what is going on in it, and a balance will say it exactly.

## One slice of the bead {#sec:pel-one-slice}

A sphere has the trouble that it gets narrower towards the middle. We begin with a flat slab, open on both sides, and we come back to the sphere in @sec:pel-sphere-and-rod. Let $x$ be the distance from the middle. The slab goes from $-L$ to $L$. Both sides see the level $c_\mathrm{s}$.

::: figure fig:pel-slice-in-a-slab {fig=t6-09-slice-in-a-slab width=1}
The right half of the slab with one thin slice. More comes in than goes out, and the difference is used up in the slice.
:::

Take the slice from $x$ to $x + \Delta x$, with an area of 1 m² (@fig:pel-slice-in-a-slab). Nothing changes with time. So the account of A is short: what comes in is what goes out and what is used up.

- *In*, from the right, at $x + \Delta x$: $D_\mathrm{eff}$ times the slope there. The level rises to the right, so A wanders to the left.
- *Out*, to the left, at $x$: $D_\mathrm{eff}$ times the slope there.
- *Used up*: $k\,c$ for each cubic metre of slab, so $k\,c\,\Delta x$.

$$ D_\mathrm{eff}\left.\frac{\mathrm{d}c}{\mathrm{d}x}\right|_{x+\Delta x} - D_\mathrm{eff}\left.\frac{\mathrm{d}c}{\mathrm{d}x}\right|_{x} = k\,c\,\Delta x . $$

Divide by $\Delta x$, and make the slice thin. On the left stands the change of the slope along the way:
$$ D_\mathrm{eff}\,\frac{\mathrm{d}^2c}{\mathrm{d}x^2} = k\,c . $$ {#eq:pel-slab-balance}

*Say it in words.* Where A is used up, the curve of A must bend upwards. Much A means much reaction, so the curve bends most at the outside. Where no A is left, nothing is used up, and the curve is flat.

Here $k$ counts for each cubic metre of *bead*, not of fluid. It has all the walls in it that this cubic metre holds. Twice the walls, twice the $k$.

## One number {#sec:pel-one-number}

Measure the way in parts of $L$, with $z = x/L$, and the level in parts of $c_\mathrm{s}$. Then @eq:pel-slab-balance becomes
$$ \frac{\mathrm{d}^2(c/c_\mathrm{s})}{\mathrm{d}z^2} = \frac{kL^2}{D_\mathrm{eff}}\,\frac{c}{c_\mathrm{s}} . $$
Everything about the material, the size and the speed now stands in *one* fraction. Thick or thin, slow or fast, two slabs with the same fraction have the same curve. The root of the fraction has a name.

::: definition def:pel-thiele-modulus (Thiele modulus) {lean="none: a definition"}
The **Thiele modulus** of a porous body with a reaction of first order is
$$ \varphi = L\sqrt{\frac{k}{D_\mathrm{eff}}} . $$ {#eq:pel-modulus}
$L$ is the volume of the body divided by its outer surface. For a slab that is open on both sides this is half of its thickness.
:::

There are two good ways to read it.

*As a length.* $\varphi$ is $L$ divided by the reach. It says how many reaches deep the body is. With $\varphi = 10$ the middle is ten reaches away, and nobody comes there.

*As two times.* $\varphi^2 = (L^2/D_\mathrm{eff})\,/\,(1/k)$. Above stands the time that it takes to wander through. Below stands the time until a molecule reacts. It is the number of chances from @sec:tnk-chances once more, with wandering in the place of the stream.

Ernest Thiele described the race with such a number in 1939, and it has his name.

## The curve and the share {#sec:pel-curve-and-share}

Which curve bends upwards in proportion to its own height? You know one from first order: the exponential. Here there are two of them, one that falls and one that climbs, $e^{-\varphi z}$ and $e^{\varphi z}$. The left half of the slab is a mirror of the right half, so both must stand in the answer with the same weight.

::: definition def:pel-effectiveness-factor (Effectiveness factor) {lean="none: a definition"}
The **effectiveness factor** $\eta_\mathrm{eff}$ of a porous body is the rate that it has, divided by the rate that it would have if all of its inside saw the level $c_\mathrm{s}$ of the outside.
:::

Put simply, it is the share of the body that works. A bead with $\eta_\mathrm{eff} = 0.3$ makes as much as if 30 percent of it worked at full strength and the rest slept.

::: derivation der:pel-slab
*Step 1, the curve.* Try $c = a\,(e^{\varphi z} + e^{-\varphi z})$. Differentiate twice by $z$: each time a factor $\varphi$ comes out, once with a minus in the second term. After two times both terms have $\varphi^2$. So the balance holds for any $a$.

*Step 2, the outside.* At $z = 1$ the level is $c_\mathrm{s}$. This fixes $a$. Half of $e^{u} + e^{-u}$ is called $\cosh u$, and with this short name
$$ \frac{c}{c_\mathrm{s}} = \frac{\cosh(\varphi z)}{\cosh\varphi} . $$ {#eq:pel-profile}

*Step 3, all that comes in.* Nothing piles up, so what reacts in the half slab has come in through its open side. For each square metre this is $D_\mathrm{eff}$ times the slope at $x = L$. The slope of $\cosh u$ is $\sinh u$, half of $e^{u} - e^{-u}$. So
$$ \text{rate} = D_\mathrm{eff}\,\frac{c_\mathrm{s}}{L}\,\varphi\,\frac{\sinh\varphi}{\cosh\varphi} = \frac{D_\mathrm{eff}\,c_\mathrm{s}}{L}\,\varphi\tanh\varphi . $$

*Step 4, compare.* If all of the half slab saw $c_\mathrm{s}$, the rate would be $k\,c_\mathrm{s}L$. Divide, and use $D_\mathrm{eff}/(kL^2) = 1/\varphi^2$:
$$ \eta_\mathrm{eff} = \frac{\tanh\varphi}{\varphi} . $$ {#eq:pel-slab-share}
:::

The $\tanh$ is $\sinh$ divided by $\cosh$. For small numbers it is nearly the number itself, and for large ones it is nearly 1. Your calculator has a key for it.

::: figure fig:pel-profile-slide {fig=t6-09-profile-slide width=1 interactive=pel-profile-slide}
A slab with $\varphi = 2$. The level in the middle is 0.27, and 48 percent of the slab works. On screen you can move $\varphi$.
:::

In @fig:pel-profile-slide the shaded area below the curve is the share that works. The rate at each place is proportional to the level there, so the mean of the level is the mean of the rate.

::: example ex:pel-half-asleep (Half asleep)
*The question.* A slab has $\varphi = 1$, and another one has $\varphi = 3$. How much A is in the middle, and which share works?

*With $\varphi = 1$.* In the middle $z = 0$ and $\cosh 0 = 1$, so the level is $1/\cosh 1 = 1/1.543 = 0.65$. The share is $\tanh 1 = 0.76$. Three quarters work. The slab is a little sleepy in the middle.

*With $\varphi = 3$.* The level is $1/\cosh 3 = 1/10.07 = 0.10$. The share is $\tanh 3/3 = 0.995/3 = 0.33$. Two thirds of the catalyst have been bought for nothing.

*Look back.* How thick are these slabs, if they have the stuff of our bead? One reach is 32 µm. So $\varphi = 1$ is a slab of 64 µm, a sheet of thin paper. With 0.19 mm it already has $\varphi = 3$.
:::

::: figure fig:pel-four-profiles {fig=t6-09-four-profiles width=1}
Four slabs, from the middle on the left to the open side on the right. With $\varphi = 0.5$ the middle has 0.89 of the outside, and with $\varphi = 10$ it has nothing that one could measure.
:::

## Deep or shallow {#sec:pel-two-ends}

@fig:pel-four-profiles shows two kinds of slabs. For small $\varphi$ the curve is nearly flat. All of the slab is awake, and $\eta_\mathrm{eff}$ is 1. For large $\varphi$ the curve is a steep rise at the edge. What is the share then?

::: proposition prop:pel-large-modulus (A fast reaction) {lean="none: the limit of tanh for large numbers, shown in the text"}
If $\varphi$ is larger than about 3, then
$$ \eta_\mathrm{eff} \approx \frac1\varphi , $$ {#eq:pel-large-modulus}
and the slab makes as much as if its outer layer, one reach thick, worked at full strength and the rest did nothing.
:::

*Why.* $\tanh 3$ is 0.995, so for $\varphi$ above 3 we may write 1 for it. The error is less than half a percent. And $1/\varphi$ of the depth $L$ is $L/\varphi$, which is the reach.

::: figure fig:pel-area-under-the-profile {fig=t6-09-area-under-the-profile width=1}
The slab with $\varphi = 3$. The area below the curve on the left is the same as that of the box on the right, which covers the outer third.
:::

The box in @fig:pel-area-under-the-profile is a picture to think with. In truth there is no edge at one reach. A third of the outside level is still there (0.37, which is $1/e$). But the curve and the box make the same amount.

Put all slabs on one line, and you get the figure that this chapter is about (@fig:pel-effectiveness-log-log). On the left all are awake. On the right only the outer part works, and the line falls as $1/\varphi$. In between, at $\varphi = 1$, the two straight lines meet, and the real curve passes a quarter below the corner.

::: figure fig:pel-effectiveness-log-log {fig=t6-09-effectiveness-log-log width=1}
The share that works against the modulus. Both axes go in powers of ten. Two straight ends and a bend: more is not in it.
:::

## Twice as thick {#sec:pel-twice-as-thick}

::: example ex:pel-twice-as-thick (The question of the first page)
*The question.* A slab has $\varphi = 3$, and its middle is nearly empty. Now it gets twice as thick. How much more does it make?

*The modulus.* $L$ doubles, so $\varphi = 6$.

*The share.* $\tanh 6/6 = 0.1667$. It was 0.3317.

*What it makes.* The rate is the share times the mass, and the mass has doubled: $2\times0.1667 = 0.3333$ against 0.3317. That is 0.5 percent more.

*Look back.* The last answer was right, or as good as right. The new half of the catalyst lies in the dark. With a thin slab it would be different: from $\varphi = 0.1$ to 0.2 the slab makes 1.98 times as much. So "twice the catalyst, twice the work" is true as long as the slab is thin against the reach.
:::

::: figure fig:pel-check-read-eta {fig=t6-09-check-read-eta width=1}
Three slabs on the curve, for the check questions.
:::

::: check chk:pel-wander-or-react
1. Read the shares of P, Q and R in @fig:pel-check-read-eta. Which of them would do more for each gram if you made them thinner?
2. The reaction in our bead is made nine times faster by a better wall. What happens to the reach, and what to $\varphi$?
3. A slab has $\varphi = 20$. Its $D_\mathrm{eff}$ grows by a factor of four. How does the rate change?
4. Someone says: "In the middle of my bead there is no A, so the reaction there must be fast." What do you answer?
:::
