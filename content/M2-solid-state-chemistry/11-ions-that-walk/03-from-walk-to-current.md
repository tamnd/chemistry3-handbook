---
title: From a walk to a current
---

An empty place that walks without a plan carries no current. It hops to the right as often as to the left. Now somebody puts a voltage across the crystal. What changes? Less than you may think.

## A field tilts the hills {#sec:hop-tilt}

A field pulls a positive ion to one side. On the way with the field the ion gains energy, and on the way against it the ion loses some. So the row of hills is tilted (@fig:hop-tilt). The top of a hill lies half a step away from the ion. With the charge $q$ and the field $E$ the hill in front is lower by $qEs/2$, and the hill behind is higher by the same amount.

::: figure fig:hop-tilt {fig=m2-11-tilted-hills width=1 interactive=tilted-hills}
The same hills without a field and with one. In the moving figure you choose the field, and it counts the hops along it and against it.
:::

How large is this tilt? Take 100 V over a crystal of one metre, or 1 V over one centimetre. One step then gains $4 \times 10^{-8}$ eV. The hill has 0.80 eV. So the field lowers it by one part in forty million. Nobody would see this in the picture. At 1000 K, for ten million hops against the field there are about ten million and five along it. These five are the whole current.

::: derivation der:hop-tilted (From the tilt to a speed) {lean="none: a derivation with small tilts; the step from sinh to a straight line is the usual one"}
*We need:* a hop follows @eq:hop-rate, and the tilt is much smaller than $k_\mathrm{B}T$.

1. Look at one line first. Without a field the ion makes $\Gamma/2$ hops to each side in one second.
2. With the field these become $\tfrac12\Gamma\,\mathrm{e}^{+u}$ along it and $\tfrac12\Gamma\,\mathrm{e}^{-u}$ against it, with $u = qEs/2k_\mathrm{B}T$.
3. For small $u$ the difference is $\tfrac12\Gamma\,(\mathrm{e}^{u} - \mathrm{e}^{-u}) \approx \Gamma u$.
4. Each hop that wins brings the step $s$. So the mean speed is $v = \Gamma u s = \Gamma s^2\,qE/2k_\mathrm{B}T$.
5. On one line $\langle x^2\rangle = \Gamma s^2 t = 2Dt$, and so $\Gamma s^2/2 = D$. This gives
$$ v = \frac{qD}{k_\mathrm{B}T}\,E . $$ {#eq:hop-speed}

In space the hops go in many directions, and each one counts only with its part along the field. This changes $v$ and $D$ by the same factor, and @eq:hop-speed stays as it is.

*What it says.* The hill has gone out of the result. Everything that makes hops rare or frequent is in $D$.
:::

You have met @eq:hop-speed before. The speed for a field of 1 V/m is the mobility (@def:mob-mobility), and the relation of Einstein ties it to $D$ in water as well (@der:mob-einstein). There a drag held the ion back, and here a hill does it. The law does not care which of the two it is.

Now count the charge. In each cubic metre there are $n$ carriers with the charge $q$. Each second $nqv$ goes through one square metre. Divide by the field, and you have the conductivity.

::: law law:hop-nernst-einstein (Nernst and Einstein) {lean="none: it follows from the speed in a field and the count of the carriers"}
When $n$ carriers in a unit of volume, each with the charge $q$, hop independently of each other with the diffusion coefficient $D$, the conductivity of the solid is
$$ \kappa = \frac{nq^2D}{k_\mathrm{B}T} . $$ {#eq:hop-nernst-einstein}
:::

::: figure fig:hop-chain {fig=m2-11-from-d-to-current width=1}
The way from one hill to a current. You can also go it backwards, from a measured conductivity to $D$.
:::

The word *independently* is the weak point. In salt the empty places are so far apart that it holds well. In the solids of Section 11.4 ions push each other, and there the law is only a first look.

## Does the law agree with salt? {#sec:hop-test}

In 1950 two physicists published how fast empty sodium places move in a field, between 250 and 400 °C [@etzel1950]. At 400 °C the mobility was $1.3 \times 10^{-5}$ cm²/(V s). What do we get from hops?

With $10^{13}$ tries and 0.80 eV our formulas give a value that is 270 times too small. This is not a small slip. Where does it come from?

It is the round number of tries. In 1962 the hops in salt were measured with care [@dreyfus1962]. All together they are as many as with $1.5 \times 10^{15}$ tries in a second, 150 times more than our $10^{13}$. A part of this is a simple count. An empty place in salt has twelve neighbours, and each of them tries. The rest comes from the crystal around the window. An ion at the top of the hill loosens its neighbours, so there are more ways to be there. In the language of P3 this is an entropy.

With the measured hops the law gives $0.7 \times 10^{-5}$, and the ratio is 1.8. At 250 °C it is 1.4. Two laboratories twelve years apart agree within a factor of two, while the mobility itself changes by a factor of 52 between the two temperatures.

Keep two things from this. The exponent decides nearly everything, so $10^{13}$ is good enough to compare hills. For a real distance one needs the measured number. With it our empty place in @ex:hop-hour comes 9 mm far in an hour, not 0.73 mm.

## Two slopes, read again {#sec:hop-kappa-t}

Put the pieces together. The hops go into $D$, and $D$ goes into $\kappa$. Then
$$ \kappa T = \frac{nq^2s^2\nu_0}{6k_\mathrm{B}}\,\mathrm{e}^{-E_\mathrm{m}/k_\mathrm{B}T} . $$ {#eq:hop-kappa-t}
So it is the *product* $\kappa T$ that follows a clean exponential, and this is why we drew it in Chapter 9 (@sec:vac-two-slopes). The $T$ in front comes from the tilt, for a hot ion feels the small pull less.

In @fig:hop-slopes you can now name both parts of the line. On the cold side $n$ is fixed by the foreign ions, and the slope is the hill, 0.80 eV. On the hot side the crystal makes its own empty places. Then $n$ has an exponential too, with 1.06 eV, and the slope is $1.06 + 0.80 = \qty{1.86}{eV}$.

::: figure fig:hop-slopes {fig=m2-11-two-slopes-read-again width=1}
Salt with 20 foreign ions in a million, computed. The dashed line is a pure crystal.
:::

To find an energy, take two points of a straight part, and divide:
$$ E = \frac{k_\mathrm{B}\ln\bigl(\kappa_2T_2/\kappa_1T_1\bigr)}{1/T_1 - 1/T_2} . $$ {#eq:hop-energy}
Many papers draw $\ln\kappa$ without the $T$. Near 700 K this makes the energy smaller by $k_\mathrm{B}T$, about 0.06 eV. It is not wrong, but one has to say which one it is.

## Fourteen powers of ten {#sec:hop-ruler}

How well do solids conduct with ions? @fig:hop-ruler has eight solids and three liquids on one line.

::: figure fig:hop-ruler {fig=m2-11-ruler-of-conductors width=1}
Conductivity on a line of powers of ten. Rings are computed: salt with $10^{17}$ empty places in a cubic centimetre and the measured mobility [@etzel1950], and two hot solids from their hills. The other sources: beta-alumina [@fielder1974], the iodide phosphate [@takahashi1972], silver iodide [@zhang2015agi], silver [@wikipediaresistivityphysics2026], water [@wikipediaelectrolytic2026].
:::

Salt at 250 °C conducts less than the purest water. At 1000 K it has gained four powers of ten, and still a weak solution of potassium chloride is better. But two solids stand to the right of sea water, and a third one is close to it. Two of the three do it at 25 °C. These are the solids of the next section.

And far to the right is a metal. Ions never get there. A silver ion is two hundred thousand times heavier than an electron, and it has to climb at each step. So hot silver iodide is 600,000 times worse than the metal silver. Nobody makes wires from it. It is useful for the opposite reason: it lets ions through, and keeps electrons out.

::: figure fig:hop-check-line {fig=m2-11-check-take-the-hill width=0.8}
An invented solid. The two rings are the points to read.
:::

::: check chk:hop-take-the-hill
1. How high is the hill of the solid in @fig:hop-check-line, when the number of its carriers is fixed?
2. How large is its conductivity at 500 K, and at 1000 K?
3. Somebody finds 0.80 eV for one crystal of salt and 1.86 eV for another one, both at 850 K. How can both be right?
4. A crystal has twice as many foreign ions as a second one. Both are cold. What is different in their lines, the height or the slope?
:::
