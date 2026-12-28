---
title: A Comb of Lines
---

A molecule in a gas flies, and on its way it turns. Q1 found which turns are allowed (@law:vib-rotor). This section makes a spectrum out of them, and then it goes back: from the spectrum to the length.

## A ladder that opens and a comb that does not {#sec:rgd-ladder-and-comb}

In this volume energies are written as term values, which means divided by $hc$. So they have the unit cm⁻¹, and they carry a tilde. The levels of the stick are then
$$ \tilde F(J) = \tilde B\,J(J+1), \qquad J = 0, 1, 2, \ldots $$ {#eq:rgd-levels}
They are 0, 2, 6, 12 and 20 times one number. All that the molecule is, its atoms and its length, sits in this number.

::: definition def:rgd-rotational-constant (Rotational constant) {lean="none: a definition"}
The **rotational constant** of a molecule with the moment of inertia $I$ is
$$ \tilde B = \frac{h}{8\pi^2 c\,I}. $$ {#eq:rgd-constant}
With the tilde it is a wavenumber in cm⁻¹. Without the tilde, $B = c\tilde B$ is the same thing as a frequency in hertz.
:::

A large moment of inertia makes a small $\tilde B$, so a heavy or a long molecule has levels that lie close to each other. For carbon monoxide $\tilde B$ is 1.92 cm⁻¹, and $B$ is 57.6 GHz.

Now a photon comes. By the rule of Chapter 2 the molecule may go one step up, from $J$ to $J + 1$, and no farther. What the photon must bring is the difference of two levels:
$$ \tilde F(J+1) - \tilde F(J) = \tilde B\,\bigl[(J+1)(J+2) - J(J+1)\bigr] = 2\tilde B\,(J+1). $$
The steps are 2, 4, 6, 8 times $\tilde B$. They grow, and they grow *evenly*. So the lines have equal distances, although the levels have not (@fig:rgd-levels-and-lines).

::: law law:rgd-lines (The comb of a turning molecule) {evidence=lab:vib-co-and-its-lines lean="none: the derivation is in the text"}
A stiff straight molecule with a dipole absorbs at
$$ \tilde\nu = 2\tilde B\,(J+1), \qquad J = 0, 1, 2, \ldots $$ {#eq:rgd-lines}
Here $J$ is the state from which it starts. The first line stands at $2\tilde B$, and so far is each line from the next one.
:::

::: figure fig:rgd-levels-and-lines {fig=p5-03-levels-apart-lines-even width=1}
Left, the molecule in the first four turns. In the middle, its levels: the distances grow. Right, the lines: each arrow has become one tooth, and the teeth have equal distances. The four kinds of lines and letters show which arrow makes which tooth. Calculated for carbon monoxide.
:::

This is the first hard point of the chapter, so say it once in your own words. A level is a place on the ladder. A line is a *difference* of two places. A molecule is never "at a line".

## From a tooth to a length {#sec:rgd-tooth-to-length}

For two atoms the moment of inertia is $m_\mathrm{r}R^2$, with the reduced mass $m_\mathrm{r} = m_1m_2/(m_1+m_2)$ (@eq:vib-inertia). Put this into @eq:rgd-constant and take atomic mass units, picometres and cm⁻¹. All the constants together make one number:
$$ R^2 = \frac{\qty{168576}{}}{m_\mathrm{r}\,\tilde B}. $$ {#eq:rgd-length}

::: example ex:rgd-co-length (The bond of carbon monoxide)
The first line of $\ce{^{12}C^{16}O}$ stands at 115,271.202 MHz [@jplco2026]. How long is the bond?

A guess first. The sum of the radii of two small atoms is between 100 and 150 pm.

The sum. Divide the frequency by $c$ = 29,979.2458 MHz cm. The line is at 3.845033 cm⁻¹, so $\tilde B$ = 1.922517 cm⁻¹. The masses are 12 and 15.994915 u, and $m_\mathrm{r}$ = 6.856209 u. Then
$$ R^2 = \frac{\qty{168576}{}}{\qty{6.856209}{} \times \qty{1.922517}{}} = \qty{12789}{}, \qquad R = \qty{113.09}{}\ \mathrm{pm}. $$

*What this means:* one line and two masses give the length with five digits. A line that is wrong by one part in a million would change $R$ by half a part in a million. The masses are as good as the line. What limits us is the model, and not the machine.
:::

::: figure fig:rgd-from-gap-to-length {fig=p5-03-from-gap-to-length width=1}
The way from a comb to a length. Each box is one step of the sum, and the numbers are those of carbon monoxide. You can also walk it from right to left: from a length to a comb.
:::

@fig:rgd-longer-bond lets you walk both ways with your hand. Change the length, and then change the masses. A longer bond makes the comb closer, and so does a heavier atom.

::: figure fig:rgd-longer-bond {fig=p5-03-longer-bond-closer-comb width=1 interactive=longer-bond-closer-comb}
A longer bond, a closer comb. Above is the molecule, and below are its lines up to 50 cm⁻¹. All combs are calculated for a stiff stick with @eq:rgd-lines and @eq:rgd-length.
:::

## Which length is it? {#sec:rgd-which-length}

A table gives 112.83 pm for the same bond [@huberherzberg2026]. Is one of the two wrong?

No. The atoms are never at rest, not even in the lowest state (@def:vib-zero-point-energy). While the molecule turns once, the bond shakes many times, about 75 times at $J$ = 7, so the turning feels a mean. And the valley is steeper on the short side than on the long side, so the mean lies a little outside the lowest point. We write $R_0$ for the length that comes from the constant of the lowest state, and $R_\mathrm{e}$ for the lowest point of the valley. For carbon monoxide $R_0$ = 113.09 pm and $R_\mathrm{e}$ = 112.83 pm.

You cannot get $R_\mathrm{e}$ from one comb. You need the comb of a molecule that shakes more strongly as well, and Chapter 5 finds it. Until then: when somebody tells you the length of a bond with five digits, ask *which* length.

## Around which point does it turn? {#sec:rgd-middle}

A thrown stick turns around its middle of mass. That point lies nearer to the heavy end (@fig:rgd-middle-of-mass). In carbon monoxide the carbon is 64.6 pm away from it and the oxygen 48.5 pm. In hydrogen chloride the chlorine is only 3.6 pm away. There it is nearly all hydrogen that runs, and the reduced mass of 0.98 u says the same: it is almost the mass of the hydrogen.

::: figure fig:rgd-middle-of-mass {fig=p5-03-middle-of-mass width=1}
The point that stays at rest while the molecule turns, in hydrogen chloride and in carbon monoxide. The distances are calculated from $R_0$ and the masses, and the two molecules are drawn with one scale. The size of the discs has no meaning.
:::

This has a use. If you exchange an atom that runs on a wide circle, the comb changes strongly. If you exchange an atom that sits near the point of rest, the comb hardly feels it. Section 3 needs both cases.

## One neutron more {#sec:rgd-one-neutron}

Now back to your prediction. In $\ce{^{13}C^{16}O}$ the electrons are the same, so the bond is the same. The reduced mass is larger, 7.1724 instead of 6.8562 u. So $\tilde B$ is smaller in the ratio $6.8562/7.1724 = 0.9559$, and the first line should fall from 115.27 to 110.19 GHz. The lines move *closer to each other*.

The real line stands at 110.201 GHz [@jplcatalog2026]. The guess is right within one part in ten thousand, and the small rest is honest: the heavier molecule shakes a little less, so its mean length is a little shorter, by 0.006 pm. Radio telescopes hear both lines from the same cloud. So they can count how much ¹³C there is beside ¹²C, far away between the stars.

::: check chk:rgd-read-the-length
@fig:rgd-check-length shows the combs of two invented molecules, P and Q. Each has two atoms.

1. How large is $\tilde B$ for P?
2. P has the reduced mass 6.0 u. How long is its bond?
3. The bond of Q has the same length. How large is its reduced mass?
4. At which place would you look for the sixth tooth of P?
:::

::: figure fig:rgd-check-length {fig=p5-03-check-read-the-length width=1}
For @chk:rgd-read-the-length. Two combs with the same scale. The two molecules are invented.
:::
