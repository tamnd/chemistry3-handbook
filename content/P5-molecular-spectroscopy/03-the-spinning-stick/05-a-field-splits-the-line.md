---
title: A Field Splits the Line
---

A comb has more to tell than the places of its teeth. Look at one single tooth in an electric field, and it gives you the dipole. Follow the comb to high $J$, and its teeth move a little closer: the bond gives way.

## Slower here, faster there {#sec:rgd-field}

A turning molecule comes between two plates, one positive and one negative. The field pulls at the plus end and at the minus end in opposite directions. While the dipole turns towards the field it gets faster, and while it turns away it gets slower (@fig:rgd-field-and-dipole). A molecule that tumbles quickly passes both halves many times, and nearly all of the pull cancels. Something small is left, and it is not in proportion to the field. It is in proportion to the *square* of the field.

::: figure fig:rgd-field-and-dipole {fig=p5-03-field-and-dipole width=1}
A dipole that turns between two plates, at eight moments with equal time between them. It is fast where it points along the field and slow where it points against it. So it spends more time with the wrong end at the plate. The effect is drawn much too large.
:::

That is odd, for the slow part is the part *against* the field. So the turning molecule of the picture does not gain energy from the field, as a resting one would. It pays, and its level goes up. A molecule that turns in the plane of the plates gains a little, and the state $J$ = 0, which does not turn, gains most. So the two states of a line move in different ways, and the line moves. And because $J$ = 1 can turn in two ways against the field, one line becomes two.

::: derivation der:rgd-field (How far does the first line move?)
In a field $\mathcal E$ the molecule has the energy $-\mu\mathcal E\cos\vartheta$, with $\vartheta$ between the dipole and the field. The mean of $\cos\vartheta$ in each state is zero, for no end is preferred. So there is no shift in first order. The second order of Q1 (@law:nud-second-order) needs the coupling of neighbours. For states with the same $M$ it is
$$ \langle\cos\vartheta\rangle_{J,J+1}^2 = \frac{(J+1)^2 - M^2}{(2J+1)(2J+3)} . $$
Write $x = \mu\mathcal E/h$, a frequency. Two states that couple push each other apart by the square of the coupling divided by their distance.

*The state $J$ = 0* has only one neighbour, above it at the distance $2B$. The square of the coupling is $x^2/3$. So the state goes down by $x^2/6B$.

*The state $J$ = 1, $M$ = 0* is pushed up by $J$ = 0, again by $x^2/6B$. It is pushed down by $J$ = 2, at the distance $4B$ with the square $\tfrac4{15}x^2$, by $x^2/15B$. In the sum it goes up by $x^2/10B$.

*The states $J$ = 1, $M = \pm1$* have no partner below. The one above has the square $\tfrac15x^2$. So they go down by $x^2/20B$.

The line from $J$ = 0 to 1 becomes two lines:
$$ \Delta\nu_{M=0} = \frac{4}{15}\,\frac{x^2}{B}, \qquad \Delta\nu_{M=\pm1} = \frac{7}{60}\,\frac{x^2}{B}, \qquad x = \frac{\mu\mathcal E}{h}. $$ {#eq:rgd-field}
:::

One line becomes two, and their distance grows with the square of the field. Now measure the distance, know the field, and the dipole falls out. The constant $B$ is needed too, and the line itself gives it. How much gas there is does not matter.

::: example ex:rgd-field-on-ocs (The first line of OCS in a field)
The dipole of carbonyl sulfide is 0.7152 D [@nisttriatomic]. How far does a field of 1000 V/cm move its first line, at 12.163 GHz?

A guess first. The field between the plates is large. Does the line jump away by gigahertz?

The sum. For 1 D and 1000 V/cm, $\mu\mathcal E/h$ is 503.4 MHz. So $x = 0.7152 \times 503.4 = 360.0$ MHz. With $B$ = 6081.5 MHz we have $x^2/B$ = 21.3 MHz, and
$$ \Delta\nu_{M=0} = \tfrac4{15}\times \qty{21.3}{} = \qty{5.7}{}\ \mathrm{MHz}, \qquad \Delta\nu_{M=\pm1} = \tfrac7{60}\times \qty{21.3}{} = \qty{2.5}{}\ \mathrm{MHz}. $$

*What this means:* the line moves by half a part in a thousand. A radio receiver sees that with ease, for the line itself is less than 1 MHz wide at low pressure. Twice the field moves it four times as far (@fig:rgd-one-becomes-two). Carbon monoxide has a dipole of only 0.110 D and a ten times larger $B$. In the same field its first line moves by 0.014 MHz.
:::

::: figure fig:rgd-one-becomes-two {fig=p5-03-one-line-becomes-two width=1}
The first line of OCS in a field. Against the square of the field both parts are straight lines, and the slope gives the dipole. Calculated with @eq:rgd-field from the measured dipole [@nisttriatomic].
:::

## The machine for one line {#sec:rgd-machine}

How does one hear a comb? This is what happens in a laboratory, and it is told here so that you know where the numbers come from. It is no plan for a machine. A source sends a radio wave with one sharp frequency through a long closed tube with a little gas. A receiver at the other end listens. The frequency is moved slowly, and at a tooth the signal gets a little weaker (@fig:rgd-machine).

The dip is small, and the noise is large. In 1947 Bright Wilson and Richard Hughes had an idea [@wikipediawilson2026]. An electric field is switched on and off many thousand times in a second. The line jumps to and fro in this beat, and all that is not a line stays quiet. The receiver listens only for what goes with the beat. So the same field that measures the dipole also finds the line.

::: figure fig:rgd-machine {fig=p5-03-machine-for-one-line width=1}
What is in such a machine: a source, a long tube with a plate inside, a receiver, and a field that is switched on and off. A drawing of the idea, not to scale.
:::

## A fast turn stretches the bond {#sec:rgd-stretching}

Q1 found a small fault in the comb of carbon monoxide (@sec:vib-stretch). Its teeth lie a little too close, by less than one part in a thousand. In a light molecule the fault is large, so take hydrogen chloride. (It is a gas that burns the skin, the eyes and the lungs. We use its lines.) Its first and its twelfth line stand at
$$ \qty{20.878}{}\ \mathrm{cm^{-1}} \quad\text{and}\quad \qty{246.939}{}\ \mathrm{cm^{-1}} \quad \text{[@jplcatalog2026]}. $$
A stiff stick would have the twelfth line at $12 \times 20.878 = 250.5$ cm⁻¹. More than 3 cm⁻¹ are missing.

The reason is a pull that you know from a merry-go-round. Whatever turns would go straight on by itself, and the bond must hold it back. The bond is a spring, and it gives way. A longer molecule has a larger moment, and its levels lie lower than those of a stiff one. This is **centrifugal distortion** (@fig:rgd-turns-and-stretches).

::: law law:rgd-stretching (The comb of a stick that gives way) {evidence=lab:vib-co-and-its-lines lean="none: the formula was derived in Q1, Chapter 4"}
A straight molecule that stretches a little absorbs at
$$ \tilde\nu = 2\tilde B\,(J+1) - 4\tilde D\,(J+1)^3 . $$ {#eq:rgd-stretching}
The stretching constant $\tilde D$ is much smaller than $\tilde B$. It is not the depth of a valley.
:::

::: figure fig:rgd-turns-and-stretches {fig=p5-03-turns-and-stretches width=1}
A slow and a fast turn of hydrogen chloride. The spring is longer in the fast turn. The stretching is drawn much too large: at $J$ = 11 the real bond is longer by 0.8 pm, which is less than one part in a hundred.
:::

::: example ex:rgd-stretch-of-hcl (How stiff is hydrogen chloride?)
Get $\tilde B$ and $\tilde D$ from the first and the twelfth line. Then use what Q1 found, $\tilde D = 4\tilde B^3/\tilde\nu_\text{shake}^2$, and foretell where the molecule shakes.

The sum. By @eq:rgd-stretching the two lines are $2\tilde B - 4\tilde D = 20.878$ and $24\tilde B - 6912\tilde D = 246.939$. Take twelve times the first and subtract the second:
$$ 6864\,\tilde D = \qty{3.597}{}, \qquad \tilde D = \qty{5.24e-4}{}\ \mathrm{cm^{-1}}, \qquad \tilde B = \qty{10.440}{}\ \mathrm{cm^{-1}}. $$
Then $\tilde\nu_\text{shake} = \sqrt{4 \times 10.440^3/5.24\times 10^{-4}}$ = 2950 cm⁻¹.

*What this means:* the molecule shows in its turning how it will shake. The infrared band of hydrogen chloride lies at 2886 cm⁻¹, two percent below our forecast. The rest is because the bond is no perfect spring. Chapter 4 looks at this band.
:::

Between the lines you can see it directly. The distance from one tooth to the next falls from 20.87 to 20.05 cm⁻¹ (@fig:rgd-closes-slowly).

::: figure fig:rgd-closes-slowly {fig=p5-03-comb-closes-slowly width=1}
The distance of each line of hydrogen chloride from the next one. A stiff stick would have the dashed line. The points are from the catalog, and its higher lines are computed from the lower ones that were measured [@jplcatalog2026].
:::

## Even finer {#sec:rgd-finer}

With a sharp instrument the first line of hydrogen chloride is no single line. It is a group of three, at 625,901.6, 625,918.8 and 625,932.0 MHz [@jplcatalog2026]. The nucleus of chlorine is not a round ball. It lies in the uneven field of the electrons, and it has a few directions with slightly different energies. So the turning molecule even knows the shape of a nucleus.

In each step of this chapter the rule was the same. A model gives the large pattern. What the model misses is no dirt. It is the next message. The rest of the comb gave the stiffness, the splitting gave the dipole and the shape of a nucleus, and the lengths gave the temperature.
