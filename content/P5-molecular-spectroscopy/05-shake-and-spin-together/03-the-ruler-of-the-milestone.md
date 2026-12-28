---
title: From Nineteen Lines to One Length
---

Now the harvest. You have two constants for one bond, one for each state of the shaking. Which one is "the" length? Neither of them, and both together give something better.

## Two constants, one trend {#sec:hcl-coupling}

In $v$ = 0 the molecule already shakes, half a step above the floor of its valley. In $v$ = 1 it shakes one and a half steps above it. Each step makes the constant smaller by the same amount, or nearly so. We give this amount a name.

::: definition def:hcl-coupling-constant (Rotation-vibration coupling) {lean="none: a definition"}
**Rotation-vibration coupling** means that the turning constant depends on the state of the shaking:
$$ \tilde B_v = \tilde B_\mathrm{e} - \tilde\alpha_\mathrm{e}\,(v + \tfrac12). $$ {#eq:hcl-coupling}
$\tilde B_\mathrm{e}$ belongs to the lowest point of the valley, and $\tilde\alpha_\mathrm{e}$ is the loss for one step of the shaking.
:::

With $v$ = 0 and $v$ = 1 this is
$$ \tilde\alpha_\mathrm{e} = \tilde B_0 - \tilde B_1, \qquad \tilde B_\mathrm{e} = \tilde B_0 + \tfrac12\tilde\alpha_\mathrm{e}. $$ {#eq:hcl-back-to-floor}

So you go back half a step from $v$ = 0, and you stand on the floor, where no molecule ever stands. You reach it by thinking, with two states that do exist.

Why does the constant get smaller at all? The valley is steep on the side of short distances and flat on the side of long ones (Chapter 4). A molecule that shakes more goes a little farther in and *much* farther out. In the mean its bond is longer. In a perfect spring the valley would be the same on both sides. Then the bond would not get longer, and what is left would even have the other sign. The loss $\tilde\alpha_\mathrm{e}$ is a trace of the crooked valley.

::: figure fig:hcl-band-to-bond {fig=p5-05-from-band-to-bond width=1}
The way from nineteen lines to one length. Each box needs only the box before it. The masses come in at the end.
:::

::: example ex:hcl-length (The length of the bond)
The fit gives $\tilde B_0$ = 10.4405 and $\tilde B_1$ = 10.1371 cm⁻¹. The masses are 1.007825 u for hydrogen and 34.968853 u for ³⁵Cl [@nistisotopes2015]. How long is the bond at the lowest point of the valley?

A guess first. Chlorine is much larger than carbon, and hydrogen is the smallest atom of all. A length between 110 and 150 pm would surprise nobody.

The sum. $\tilde\alpha_\mathrm{e} = 0.3034$, so $\tilde B_\mathrm{e} = 10.4405 + 0.1517 = 10.5922$ cm⁻¹. The reduced mass is $m_\mathrm{r} = 1.007825 \times 34.968853/35.976678 = 0.979593$ u. With the formula of Chapter 3
$$ R_\mathrm{e}^2 = \frac{\qty{168576}{}}{\qty{0.979593}{} \times \qty{10.5922}{}} = \qty{16247}{}, \qquad R_\mathrm{e} = \qty{127.46}{}\ \mathrm{pm}. $$

*What this means:* you have a length with five digits, from the places of nineteen lines and two masses. The table of Huber and Herzberg has 127.46 pm too [@huberherzberg2026].
:::

If you had taken only $\tilde B_0$, you would have found 128.39 pm. From $\tilde B_1$ you get 130.29 pm. Three lengths of one bond, and none of them is wrong. Each one answers another question (@fig:hcl-lengths).

::: figure fig:hcl-lengths {fig=p5-05-three-lengths-of-one-bond width=1}
The valley of hydrogen chloride near its floor with the three lengths. The two upper ones come from the constants of the states $v$ = 0 and $v$ = 1, and they are longer because the valley is flatter on the right side. The valley is calculated as a Morse curve with the constants of the table [@huberherzberg2026].
:::

## The stiffness {#sec:hcl-stiffness}

The middle of the band tells how fast the molecule shakes. From this you get the stiffness of its spring, with the formula of Q1: $k = m_\mathrm{r}(2\pi c\tilde\nu)^2$.

::: example ex:hcl-stiffness (How stiff is the bond?)
The middle of the band lies at 2885.98 cm⁻¹. Compute the stiffness.

A guess first. The spring of a kitchen scale has some hundred or some thousand newtons per metre. The bond should be of the same kind, strange as it sounds.

The sum. The mass is $0.979593 \times 1.660539\times 10^{-27} = 1.626652\times 10^{-27}$ kg. The frequency is $c\tilde\nu = 2.997925\times 10^{10}\ \mathrm{cm/s} \times 2885.98\ \mathrm{cm^{-1}} = 8.65195\times 10^{13}$ Hz. Then
$$ k = \qty{1.626652e-27}{} \times (2\pi \times \qty{8.65195e13}{})^2 = \qty{480.7}{}\ \mathrm{N/m}. $$

*What this means:* this is the stiffness that a *perfect* spring would need to have a first step of this size. The real first step is smaller than the shaking at the floor, because the steps shrink. With the overtones of Chapter 4 the floor has 2990.95 cm⁻¹ [@huberherzberg2026], and its stiffness is 516 N/m. The two numbers differ by 7 percent. So always say which one you give.
:::

One more test costs nothing. A soft bond is stretched more when the molecule turns. The rule of Chapter 3 says $\tilde D = 4\tilde B^3/\tilde\nu^2$. With 10.592 and 2990.95 it gives $5.31\times 10^{-4}$ cm⁻¹. The fit of the nineteen lines gave $5.3\times 10^{-4}$. The turning lines know how stiff the bond is, although they have never been asked.

## How sure is it? {#sec:hcl-doubt}

A number without its uncertainty is half a number. So walk along the chain once more and carry the doubt with you.

The report of 1960 says for its lines that they are good to about 0.02 cm⁻¹. What does this do to the constants? For the first pair, two errors of 0.02 make a difference that is wrong by 0.03, and this is divided by 6: $\tilde B_0$ is wrong by 0.005. The last pair, R(8) and P(10), is divided by 38. The same error there is only 0.0007. *Far lines are long levers.* All pairs together give 0.001.

::: figure fig:hcl-doubt {fig=p5-05-each-step-and-its-doubt width=1}
Each step of the sum, with its number, its doubt, and the reason for the doubt. The doubts are calculated for lines that are good to 0.02 cm⁻¹.
:::

The last step is kind. The length goes with $1/\sqrt{\tilde B_\mathrm{e}}$, so the doubt in percent is halved. One part in ten thousand in $\tilde B_\mathrm{e}$ is half a part in the length. In the end the places of the lines leave a doubt of 0.01 pm.

And there is a kind of error that does nothing at all. Suppose the scale of the machine were wrong by 0.1 cm⁻¹, the same for all lines. Then the middle is wrong by 0.1. But all differences stay as they are, and so does the length. That is a good reason to like differences.

What remains is the doubt that no better machine takes away. We wrote $\tilde B_v$ as a straight line in $v$, and we have only two points of it. Two points always lie on a line. The next term is small: our length and the one of the table, which knows more states, differ by less than 0.01 pm.

## What nobody did {#sec:hcl-nobody}

Think for a moment about what you have here. The wave that we used has a length of about 3.5 millionths of a metre. That is 27,000 times as long as the bond. A microscope with this light would show nothing of the molecule, not even a blur. We did not look at the bond at all. We counted steps of energy, and quantum mechanics told us which length belongs to them.
