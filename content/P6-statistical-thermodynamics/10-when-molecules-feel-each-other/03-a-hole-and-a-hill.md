---
title: A hole and a hill
---

You have a curve, $f(r)$, and you want its sum over the whole space around an atom. The curve has a part with minus and a part with plus. It all comes down to two areas.

## Far shells have more room {#sec:vir-shells}

Cut the space around the atom into shells, like an onion. A shell between $r$ and $r + \mathrm{d}r$ has the surface $4\pi r^2$ and the thickness $\mathrm{d}r$. So its room is $4\pi r^2\,\mathrm{d}r$. @fig:vir-shells has two shells with the same thickness. The outer one is twice as far away and has four times the room.

::: figure fig:vir-shells {fig=p6-10-shells-count-more width=1}
Two shells around an atom, cut open. They are equally thick. At twice the distance there is four times the room.
:::

This is why a weak pull can win against a hard wall. The wall is strong, but it is close, and there is little room. The valley is shallow, but it lies farther out.

Each place in a shell has the same $f(r)$. So the extra room of a pair is
$$ v_\mathrm{x} = \int_0^\infty f(r)\,4\pi r^2\,\mathrm{d}r. $$ {#eq:vir-extra-room}

::: derivation der:vir-b-of-t (From the pair to the gas) {lean="none: one derivative of a logarithm and a comparison with the virial series"}
1. Take @eq:vir-ln-z and use $Q$ from @eq:vir-q-from-z. Only $Z$ depends on the volume:
$$ \ln Q = N\ln V + \frac{N^2v_\mathrm{x}}{2V} + \text{terms without } V. $$
2. The pressure is $kT$ times the slope with $V$:
$$ p = kT\left(\frac NV - \frac{N^2v_\mathrm{x}}{2V^2}\right). $$
3. For a mole divide by $RT/V_\mathrm{m}$ and compare with @eq:fug-virial:
$$ B(T) = -\tfrac12N_\mathrm{A}v_\mathrm{x}. $$ {#eq:vir-b-from-room}

*A check.* Hard balls have $v_\mathrm{x} = -\tfrac43\pi d^3$. This gives $\tfrac23\pi N_\mathrm{A}d^3$, as in @law:vir-hard-balls.
:::

Watch the signs. A positive extra room lowers the pressure. Why? Squeeze the gas, and more pairs come into the valley. So the squeeze costs less than it would for points.

::: law law:vir-b-of-t (The second virial coefficient from the pair) {lean="none: the derivation before it, for a thin gas of round molecules"}
Molecules with the pair potential $u(r)$ have
$$ B(T) = -2\pi N_\mathrm{A}\int_0^\infty\left(\mathrm{e}^{-u(r)/(kT)} - 1\right)r^2\,\mathrm{d}r. $$ {#eq:vir-b-of-t}
:::

P3 used this formula and promised that it would be derived here (@eq:fug-b-pair). Read it with @fig:vir-hole-hill. The curve in the picture is $f(r)\,r^2$, not $f(r)$, because a far shell has more room. The area of the hole is what the size of the atoms takes. The area of the hill is what the pull gives. At 300 K the hole has 46.0 cm³/mol and the hill has 61.6, both already times $2\pi N_\mathrm{A}$. So $B(T)$ is $46.0 - 61.6 = -15.6$ cm³/mol for this curve.

::: figure fig:vir-hole-hill {fig=p6-10-hole-and-hill width=1}
Argon at 300 K, with the pair curve of @fig:vir-pair-curve. The line is $f(r)\,r^2$. Below the line is the hole, above it is the hill. Each area is given times $2\pi N_\mathrm{A}$.
:::

## Warm it up {#sec:vir-warm}

What does the heat do to the two areas? The wall is so steep that the hole hardly changes. The hill shrinks, because a warm pair cares less for the valley. In @fig:vir-warm you can do it.

::: figure fig:vir-warm {fig=p6-10-warm-the-pair width=1 interactive=warm-the-pair}
The hole and the hill at 200 K, and the value of $B(T)$. In the moving figure you change the temperature and watch where the two are equal.
:::

@fig:vir-three-areas has three temperatures side by side. At 100 K the hill is far larger than the hole. At 403 K they are equal. At 700 K the hole wins. That is the change of the sign.

::: figure fig:vir-three-areas {fig=p6-10-three-temperatures-three-areas width=1}
The same pair of atoms at 100, 403 and 700 K: the hill wins, the two are equal, the hole wins. The scale is the same in all three.
:::

It also says why the way of $B(T)$ is steep in the cold and flat in the heat. The height of the hill is $\mathrm{e}^{\varepsilon/(kT)} - 1$. In the cold this grows faster and faster. In the heat it goes to zero slowly, and the hole is still there. *In the heat only the size of the atoms is left.*

## A valley with straight walls {#sec:vir-square-well}

To add up the curve of @fig:vir-hole-hill you need a program or squared paper. The lab of this chapter takes the paper. But there is a trick, and with it you need only a pencil. Replace the true valley by one with straight walls, as in @fig:vir-square-well. It has three numbers.

- $d$, the diameter: nearer than $d$ no centre comes.
- $\lambda$, the reach: the valley goes from $d$ to $\lambda d$. It is a pure number.
- $\varepsilon$, the depth of the valley, as a positive number.

::: figure fig:vir-square-well {fig=p6-10-square-well width=1}
A valley with straight walls. It is a model. No pair of atoms has corners in its energy.
:::

Now $f(r)$ has only three values: $-1$ inside, $\mathrm{e}^{\varepsilon/(kT)} - 1$ in the valley, and 0 outside. @fig:vir-two-blocks shows the two blocks.

::: figure fig:vir-two-blocks {fig=p6-10-area-as-two-blocks width=1}
The sum becomes two blocks. Left: the ball with the radius $d$, where each place loses one. Right: the shell from $d$ to $\lambda d$, where each place wins a little. At 300 K this shell has 3.9 times the room of the ball, and each place in it wins 0.36.
:::

::: derivation der:vir-square-well (Two blocks) {lean="none: the volume of a ball and of a shell, each times a constant"}
1. The ball with the radius $d$ has the volume $\tfrac43\pi d^3$. Each place counts $-1$.
2. The shell has the volume $\tfrac43\pi(\lambda d)^3 - \tfrac43\pi d^3$. This is the volume of the ball times $\lambda^3 - 1$. Each place counts $\mathrm{e}^{\varepsilon/(kT)} - 1$.
3. Add the two and multiply by $-\tfrac12N_\mathrm{A}$ (@eq:vir-b-from-room). The volume of the ball becomes $b = \tfrac23\pi N_\mathrm{A}d^3$, and it stands in front of both.
:::

::: law law:vir-square-well (The valley with straight walls) {lean="none: the derivation before it"}
With the three numbers $d$, $\lambda$ and $\varepsilon$
$$ B(T) = b\left[1 - (\lambda^3 - 1)\left(\mathrm{e}^{\varepsilon/(kT)} - 1\right)\right], \qquad b = \tfrac23\pi N_\mathrm{A}d^3. $$ {#eq:vir-square-well}
:::

::: example ex:vir-argon-300 (Argon at 300 K with a pencil)
The three numbers for argon are $d = 0.307$ nm, $\lambda = 1.70$ and $\varepsilon/k = 93$ K. (The next section finds them.)

*The room of the shell:* $1.70^3 - 1 = 3.913$ times that of the ball.

*What a place in it wins:* $\mathrm{e}^{93/300} - 1 = 0.3634$.

*The hill over the hole:* $3.913\times0.3634 = 1.422$. So the pull wins, and it wins by 42 %.

*With $b$* from @ex:vir-hard-balls:
$$ B = \qty{36.49}{cm^3/mol}\times(1 - \qty{1.422}{}) = \qty{-15.4}{cm^3/mol}. $$
The table has −15.2.

*Look back.* The answer is the small difference of two large numbers, 36.5 and 51.9. An error of one percent in the hill moves $B(T)$ by half a unit. This is the reason why gases tell so much about their atoms.
:::

::: example ex:vir-boyle (Where the sign changes)
$B(T)$ is zero when the hill is as large as the hole. Then $(\lambda^3 - 1)(\mathrm{e}^{\varepsilon/(kT)} - 1) = 1$. Solve for the factor: $\mathrm{e}^{\varepsilon/(kT)} = 1 + 1/3.913 = 1.2556$. The logarithm is 0.2276, and
$$ T = \frac{\qty{93}{K}}{\ln(1 + 1/\qty{3.913}{})} = \qty{409}{K}. $$
P3 called this the *Boyle temperature* (@sec:fug-boyle). The table has −0.8 at 400 K, so the true zero is a little above. *The size $d$ is not in this formula.* A pair tells its size and its pull on two different pages.
:::

::: check chk:vir-areas
1. @fig:vir-check-order has three pairs of areas, A, B and C. Put them in order, from the lowest $B(T)$ to the highest.
2. All three belong to the same gas. Put them in order of the temperature.
3. A valley is moved outwards, with the same depth and the same width in nm. What does this do to $B(T)$?
:::

::: figure fig:vir-check-order {fig=p6-10-check-order-the-areas width=1}
Three times a hole and a hill, for one gas at three temperatures.
:::

You know the way from the pair to the gas. The bottle asks for the way back.
