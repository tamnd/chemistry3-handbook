---
title: How thick is the cloud?
---

The cloud has a charge of −1, and we know where it is thinnest: far away. But is it a nanometre wide or a metre? Make a guess first, with nothing but the yardstick $r_\mathrm{c}$.

## A guess on an envelope {#sec:com-envelope}

Draw a ball of the size $L$ around the ion. With $n$ ions in a cubic metre, about $nL^3$ of them are in it. The pull in it is about $r_\mathrm{c}/L$ of $k_\mathrm{B}T$, so this is the part by which the dice are bent. The surplus in the ball is the number of ions times the bend:
$$ nL^3 \cdot \frac{r_\mathrm{c}}{L} = n r_\mathrm{c} L^2. $$ {#eq:com-envelope}
The cloud is complete when this surplus is about 1. That gives $L \approx 1/\sqrt{n r_\mathrm{c}}$. For 0.010 mol/L with $n = 1.2\times10^{25}$ m⁻³ it is 11 nm.

You will see that this is too large by a factor of 3.5. That does not matter much. Look at the form. The thickness goes with one over the *root* of the concentration, and we have used no more than two facts: the number of ions grows with $L^3$, and the pull falls with $1/L$. Four times as much salt makes the cloud half as thick.

## Four steps to the length {#sec:com-four-steps}

Now with care. The mean potential at the distance $r$ from the ion is $\varphi(r)$. We look for this curve. @fig:com-path-of-the-derivation has the plan. Each step needs one assumption, and it is worth more to remember the four assumptions than the algebra between them.

::: figure fig:com-path-of-the-derivation {fig=p7-03-path-of-the-derivation width=1}
The way from the pull to the length. Under each step stands what we assume there.
:::

::: derivation der:com-boltzmann-poisson (From chance and field to the cloud) {lean="none: a chain of physical assumptions"}
We take a salt with single charges, and $n$ ions of each kind in a cubic metre. The ion in the middle is a point with the charge $z_\mathrm{B}e$.

**Step 1, chance.** A plus ion at the distance $r$ has the energy $e\varphi$, and a minus ion has $-e\varphi$. By the rule of chances
$$ n_+(r) = n\,\mathrm{e}^{-e\varphi/k_\mathrm{B}T}, \qquad n_-(r) = n\,\mathrm{e}^{+e\varphi/k_\mathrm{B}T}. $$ {#eq:com-chance}
We assume that the *mean* potential is all that an ion feels.

**Step 2, charge.** In each cubic metre the charge is $q = e(n_+ - n_-)$. We assume that this charge is smeared out evenly on each ball around the ion.

**Step 3, a straight line for a curve.** Where $e\varphi$ is small compared with $k_\mathrm{B}T$, $\mathrm{e}^{-x} \approx 1 - x$. Then the two ones cancel, and
$$ q = -\frac{2ne^2}{k_\mathrm{B}T}\,\varphi. $$ {#eq:com-charge-line}
The more potential, the more charge of the other sign.

**Step 4, the field.** Take a thin shell between $r$ and $r + \mathrm{d}r$ (@fig:com-law-of-the-field). The field is the fall of the potential, $-\varphi'$. The field times the area of the ball grows by the charge in the shell: $\mathrm{d}(-4\pi r^2 \varphi') = 4\pi r^2 q\,\mathrm{d}r/(\varepsilon_\mathrm{r}\varepsilon_0)$. We assume that the water is a smooth stuff with one number $\varepsilon_\mathrm{r}$.

**The trick.** Write $u = r\varphi$. Then $-r^2\varphi' = u - r\,u'$. If you differentiate this once more, two terms cancel and $-r\,u''$ remains. Put it into step 4, with $q$ from step 3:
$$ u'' = \frac{u}{\lambda_\mathrm{D}^2}, \qquad \lambda_\mathrm{D}^2 = \frac{\varepsilon_\mathrm{r}\varepsilon_0k_\mathrm{B}T}{2ne^2}. $$ {#eq:com-u}
Which function comes back when you differentiate it twice? The exponential does. One solution grows with $r$, and it cannot be right far away. So $u = C\,\mathrm{e}^{-r/\lambda_\mathrm{D}}$. Close to the ion there is no cloud yet, and $\varphi$ must be the potential of the bare ion, which gives $C = z_\mathrm{B}e/(4\pi\varepsilon_\mathrm{r}\varepsilon_0)$.
:::

::: figure fig:com-law-of-the-field {fig=p7-03-law-of-the-field width=1}
A thin shell around the ion. Field lines go in through the inner skin and out through the outer one. Fewer go out than came in, because some of them end on the minus charge between the skins.
:::

Not all salts have single charges. If you do the four steps with several kinds of ions, each kind comes in with $n_\mathrm{B}z_\mathrm{B}^2$: once for the charge that it carries, and once for the pull that it feels. The sum of these is twice the ionic strength. *This is why the charges count squared.* We write $I_m$ for the ionic strength, $I_m = \frac12\sum_\mathrm{B} m_\mathrm{B}z_\mathrm{B}^2$, for two reasons. The letter $I$ is the current in this volume. And the tables give the salt for each kilogram of water. In thin solutions at 25 °C a value in mol/kg and a value in mol/L differ by 0.3 percent.

::: definition def:com-debye-length (The length of the cloud) {lean="none: a definition"}
The **Debye length** of a salt solution is
$$ \lambda_\mathrm{D} = \sqrt{\frac{\varepsilon_\mathrm{r}\varepsilon_0RT}{2F^2\rho I_m}}, $$ {#eq:com-length}
with the density $\rho$ of the water. It belongs to the solution and not to one ion.
:::

::: law law:com-cloud (An ion in its cloud)
In a thin solution the mean potential around an ion with the charge number $z_\mathrm{B}$ is
$$ \varphi(r) = \frac{z_\mathrm{B}e}{4\pi\varepsilon_\mathrm{r}\varepsilon_0\,r}\;\mathrm{e}^{-r/\lambda_\mathrm{D}}. $$ {#eq:com-cloud}
:::

::: lean law:com-cloud
**A computer checked this.** Lean checked the mathematics after the four steps. Take step 4 for thin shells, with a charge that is proportional to the potential. The curve of @eq:com-cloud obeys it. If the potential also dies away far from the ion, and close to the ion it is the potential of the bare point charge, then no other curve does. The four steps themselves went in as they are. They are assumptions on nature, and they are good for thin solutions only.
:::

The first factor is the bare ion. The second is the cloud, and it says how much of the ion you still see. At one Debye length 37 percent are left, at three lengths 5 percent (@fig:com-screened-potential).

::: figure fig:com-screened-potential {fig=p7-03-screened-potential width=1}
The potential around a plus ion in water of 25 °C: bare, and in the cloud of 0.010 mol/kg. The scale at the right counts it in units of $k_\mathrm{B}T/e$. Computed.
:::

::: example ex:com-thickness (Three clouds)
How thick is the cloud in table salt with 0.10, 0.010 and 0.00010 mol/kg at 25 °C?

*Solution.* Take $\varepsilon_\mathrm{r} = 78.4$ and $\rho = \qty{997}{kg/m^3}$. For 0.10 mol/kg the upper part under the root is $78.4 \times 8.854\times10^{-12} \times 8.314 \times 298.15 = 1.721\times10^{-6}$. The lower part is $2 \times 96485^2 \times 997 \times 0.10 = 1.856\times10^{12}$. The root of the ratio is $9.63\times10^{-10}$ m, or 0.963 nm. Ten times thinner gives $\sqrt{10} = 3.16$ times as much: 3.04 nm. A thousand times thinner than the first gives 30.4 nm.

*Second way.* A1 has the short form $\qty{0.304}{nm}/\sqrt{I}$ @eq:act-thickness. For 0.010 it gives 3.04 nm.
:::

A water molecule is about 0.3 nm wide. So the cloud in 0.10 mol/kg is three molecules thick, and with a thousandth of the salt it is a hundred. @fig:com-cloud-to-scale shows four of them. Watch the ion in the middle: it does not change. The cloud is no property of the ion. It is what the *water with its salt* does around any charge.

::: figure fig:com-cloud-to-scale {fig=p7-03-cloud-to-scale width=1}
Four clouds on one scale. The ring has the radius $\lambda_\mathrm{D}$, and the ion is drawn with 0.1 nm. The shade is darker where the mean charge is denser, for each cloud by itself.
:::

::: figure fig:com-cloud-dial {fig=p7-03-cloud-dial width=1}
The mean number of minus and plus ions at each distance from one plus ion, compared with the number far away. The gap between the two curves is the cloud. Computed with the straight line of step 3.
:::

## Where most of the charge is {#sec:com-shells}

Where is the cloud densest? Close to the ion, because there the potential is highest. Where is most of its charge? That is another question. Close to the ion there is hardly any room. A shell at the distance $r$ has the area $4\pi r^2$, and so the charge in it goes with $r\,\mathrm{e}^{-r/\lambda_\mathrm{D}}$. This is small near the ion and small far away. It has its top at $r = \lambda_\mathrm{D}$, exactly.

::: figure fig:com-shells-and-sum {fig=p7-03-shells-and-sum width=1}
Left: the charge of each shell. Its top is at one Debye length. Right: the sum of all shells from the ion out to $r$. It goes to −1. Computed.
:::

The right side of @fig:com-shells-and-sum is a test of the whole derivation. In @sec:com-sum-is-one you knew without any algebra that the cloud must have the charge −1. The formula was never told. If you add up its shells,
$$ -\int_0^\infty \frac{r}{\lambda_\mathrm{D}^2}\,\mathrm{e}^{-r/\lambda_\mathrm{D}}\,\mathrm{d}r = -1. $$ {#eq:com-sum}
It comes out for every concentration. Up to the distance $r$ the sum is $-1 + (1 + r/\lambda_\mathrm{D})\,\mathrm{e}^{-r/\lambda_\mathrm{D}}$, and that is where the numbers of the last section came from.

## What the straight line costs {#sec:com-straight-line}

Step 3 changed a curve into a straight line. We may do this where $x = e\varphi/k_\mathrm{B}T$ is small. Is it? With the yardstick, $x = (r_\mathrm{c}/r)\,\mathrm{e}^{-r/\lambda_\mathrm{D}}$. Take 0.10 mol/kg.

| $r$, nm | $x$ | $\mathrm{e}^{-x}$ | $1 - x$ | charge, curve against line |
| --- | --- | --- | --- | --- |
| 3.0 | 0.011 | 0.989 | 0.989 | 1.00 |
| 1.0 | 0.253 | 0.777 | 0.747 | 1.01 |
| 0.5 | 0.850 | 0.427 | 0.150 | 1.13 |

At half a nanometre the line is a bad copy of $\mathrm{e}^{-x}$. It says 0.150 where the curve has 0.427 (@fig:com-exponential-made-straight). But the last column is a surprise: the *charge* is wrong by only 13 percent. The charge needs the difference of the two kinds of ions, $\mathrm{e}^{x} - \mathrm{e}^{-x}$. The line gives too little for the minus ions and too little for the plus ions. In the difference most of the two errors cancels. As a series it begins with $2x + x^3/3$. There is no square in it, so the first error comes with the third power of $x$.

::: figure fig:com-exponential-made-straight {fig=p7-03-exponential-made-straight width=1}
Left: the curve and the straight line, with the places of an ion at 0.5 and 1.0 nm in 0.10 mol/kg. Right: the difference of two curves against the difference of two lines. The gap is much smaller. Computed.
:::

This luck has an end. Around an ion with three charges, $x$ is three times as large, 2.55 at half a nanometre. There the curve has 2.5 times the charge of the line. And a salt whose own ions have the charges 2 and 1 does not cancel the square. So the theory is good for thin solutions and small charges, and we know which step to blame.

## A root and not a cube root {#sec:com-root-or-cube}

There is a tempting other way. In salt water, the ions are 4.4 nm apart at 0.010 mol/L. Why not say that the nearest neighbour is a minus ion at this distance, as in a crystal? Then the energy goes with one over the mean distance, and so with the *cube* root of the concentration. Debye and Hückel said in their paper of 1923 why this fails: the heat blurs the order that a crystal would have [@wikipediadebyehuckel2026].

::: figure fig:com-root-or-cube {fig=p7-03-root-or-cube width=1}
Left: the picture of a crystal, with a fixed neighbour. Right: the energy of an ion against the concentration in both pictures, set equal at 0.010 mol/kg. Ten times as much salt gives a factor of 2.15 in one picture and 3.16 in the other. Computed.
:::

In the crystal each neighbour stands still at its place. In the water the *number* of neighbours in a ball and the *bend* of the dice both count. Together they gave $nL^2$ on the envelope. For ten times as much salt the crystal says 2.15 times the energy, and the cloud says 3.16 (@fig:com-root-or-cube). Chapter 1 had such a case. Between 0.0001 and 0.0010 mol/L the lost part of the conductivity of hydrochloric acid grows by a factor of 3.2. That fits the root, and @sec:com-brakes comes back to it. But be careful with such tests: the people who made the table used a root to smooth their points, so the table is not a neutral judge.

::: check chk:how-thick-is-the-cloud
1. How thick is the cloud in 0.0010 mol/kg of $\ce{KCl}$? And in 0.0010 mol/kg of $\ce{MgSO4}$?
2. The density of the cloud is largest at the ion, and most of its charge is at $\lambda_\mathrm{D}$. How can both be true? Find an example from daily life.
3. You heat the water. Name the two things in @eq:com-length that change with the temperature, and say in which direction each one pushes $\lambda_\mathrm{D}$.
4. Which of the four assumptions would you doubt first around $\ce{Al^3+}$, and which one close to any ion?
:::
