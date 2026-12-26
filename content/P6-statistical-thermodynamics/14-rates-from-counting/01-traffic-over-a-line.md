---
title: Traffic over a line
---

Before any molecule, count people. It takes only one idea: who is near enough to the line, and fast enough, to cross it in the next second.

## Near enough and fast enough {#sec:top-near-enough}

A path is 100 m long, and its end is a line on the ground. On the path are thirty people. Ten walk at 1 m/s, ten at 2 m/s and ten at 3 m/s, all to the right and well mixed. How many cross the line in one second?

Take one kind at a time. In one second a walker with 1 m/s crosses only if he is within the last metre. On 100 m there are ten of his kind, so within one metre there are 0.1. The walkers with 2 m/s cross from the last *two* metres, and there are 0.2 of them. The fast ones give 0.3. Together 0.6 people cross in a second, or 36 in a minute (@fig:top-near-enough).

::: figure fig:top-near-enough {fig=p6-14-traffic-over-a-line width=1}
Who crosses the line in the next second? Each kind has its own strip in front of the line, as long as its speed. The strip of the fast ones is the longest, so more of them cross.
:::

So for each kind the traffic is the *crowd* times the *speed*. The crowd is the number of people on one metre. The rule has a small surprise in it. The fast walkers are one third of the people on the path. But among those who cross they are one half. At a line you do not meet the usual mixture. You meet the fast ones too often.

::: figure fig:top-count-crossings {fig=p6-14-count-the-crossings width=1 interactive=count-the-crossings}
Points that move at random speeds to both sides, and a line. In the moving figure you choose the crowd and the warmth, and you count the crossings to the right. The random speeds have a fixed starting number.
:::

## A gas at a wall {#sec:top-at-a-wall}

In a gas half of the molecules fly to the left, and the speeds are spread over a bell. In one direction the share of the speeds between $v$ and $v + \mathrm{d}v$ is (@law:bol-ratio, with the energy $\tfrac12mv^2$)

$$ \sqrt{\frac{m}{2\pi kT}}\;\mathrm{e}^{-mv^2/(2kT)}\,\mathrm{d}v. $$

Each speed to the right gives crowd times speed. Add them all.

::: law law:top-flux (The traffic of a gas) {lean="none: an integral over the bell of the speeds, done in the derivation"}
A gas has $\rho$ molecules in one unit of volume, with the mass $m$ and at the temperature $T$. Through one unit of area there pass, to one side and in one unit of time,

$$ \Phi = \rho\,\sqrt{\frac{kT}{2\pi m}} $$ {#eq:top-flux}

molecules.
:::

::: derivation der:top-flux (Crowd times speed, added over the bell) {lean="none: one integral with a known formula"}
1. Molecules with the speed $v$ to the right cross from a layer of the depth $v$ times one second. So their part is $\rho\,v$ times their share.
2. Only speeds to the right count, from 0 on:
$$ \Phi = \rho\,\sqrt{\frac{m}{2\pi kT}}\int_0^\infty v\,\mathrm{e}^{-mv^2/(2kT)}\,\mathrm{d}v. $$
3. The slope of $-\tfrac{kT}{m}\,\mathrm{e}^{-mv^2/(2kT)}$ is $v\,\mathrm{e}^{-mv^2/(2kT)}$. So the integral is $kT/m$.
4. The root and $kT/m$ together give $\sqrt{kT/(2\pi m)}$.
:::

::: example ex:top-nitrogen-wall (Nitrogen on one square centimetre)
How often do molecules of nitrogen hit 1 cm² of a wall at 25 °C and 1 bar?

The crowd is $\rho = p/(kT) = \qty{2.43e25}{1/m^3}$. One molecule has the mass $m = \qty{4.65e-26}{kg}$. Then

$$ \sqrt{\frac{kT}{2\pi m}} = \sqrt{\frac{\qty{4.116e-21}{J}}{2\pi\times\qty{4.65e-26}{kg}}} = \qty{119}{m/s}. $$

The traffic is $2.43\times10^{25}\times119 = 2.9\times10^{27}$ for one square metre and one second. For 1 cm² it is $2.9\times10^{23}$.

*Look back.* This is about half a mole each second, on the area of a fingernail. The 119 m/s are one quarter of the mean speed, 475 m/s. One half is lost because half of the molecules fly away from the wall. The other half is lost because most of them come in at a slant.
:::

The speeds of those who arrive are not those of the gas. @fig:top-speed-at-line shows both. Nobody with the speed zero ever arrives.

::: figure fig:top-speed-at-line {fig=p6-14-speed-at-the-line width=1}
Speeds towards the wall for nitrogen at 25 °C. Dashed: the molecules in the gas that fly to the right. Solid: those that cross the line in one second. Each curve has the area one. Computed.
:::

## One state for each h {#sec:top-one-state}

@eq:top-flux still has a mass in it. Now count states in place of molecules, and the mass will go.

Chapter 4 found $q = L/\Lambda$ for an atom that flies along a length $L$ (@law:mon-q). There is a drawing behind this number. Make a sheet with the place $x$ to the right and the momentum $p = mv$ upwards (@fig:top-one-state). How large is the piece of this sheet that belongs to one state?

A state of a box with the number $j$ is a wave that runs to and fro, with the momentum $+jh/(2L)$ and $-jh/(2L)$. So the states up to the number $j$ fill the sheet from the lowest of these two momenta to the highest. That is a rectangle with the width $L$ and the height $jh/L$. Its area is $jh$, and it holds $j$ states. *Each state owns a piece of the area $h$.* Mass and length are not in this sentence.

::: figure fig:top-one-state {fig=p6-14-one-state-of-size-h width=1}
Place to the right, momentum upwards. Each tile has the area $h$ and is one state. Left, a heavy atom: slow, and with many momenta below $kT$. Right, a light atom: fast, and with few. The strip in front of the line is what crosses in a given time. In both strips there are equally many tiles.
:::

Now let the sheet move. Atoms with the momentum $p$ move to the right with the speed $v = p/m$. In the time $t$ a strip of the length $vt$ crosses the line. Look at a thin layer of this strip, between $p$ and $p + \mathrm{d}p$. Its area is $v\,t\,\mathrm{d}p$. And here comes the gift. The energy is $\varepsilon = p^2/(2m)$, so a small step in momentum changes it by $\mathrm{d}\varepsilon = (p/m)\,\mathrm{d}p = v\,\mathrm{d}p$. The area of the strip is $t\,\mathrm{d}\varepsilon$.

So in the time $t$ there pass $t\,\mathrm{d}\varepsilon/h$ states. A heavy atom is slow, but its states lie closer. A light atom is fast, and its states lie far apart. The two cancel, to the last digit.

::: example ex:top-two-atoms (Hydrogen and iodine at one line)
An atom of hydrogen and an atom of iodine fly along a line at 25 °C, each with the energy $1\,kT$. How many states pass in one picosecond, in a layer of energy that is $0.1\,kT$ thick?

| | Hydrogen | Iodine |
| --- | ---: | ---: |
| speed $v$ at $1\,kT$, m/s | 2218 | 198 |
| way in 1 ps, nm | 2.218 | 0.198 |
| $\mathrm{d}p = 0.1\,kT/v$, kg m/s | $1.86\times10^{-25}$ | $2.08\times10^{-24}$ |
| area of the strip, J s | $4.12\times10^{-34}$ | $4.12\times10^{-34}$ |
| states, area divided by $h$ | 0.62 | 0.62 |

*Look back.* Iodine has 11 times less speed and 11 times more momenta. The product does not know which atom it is.
:::

## The number that belongs to nobody {#sec:top-kt-over-h}

One question is left: how many of the passing states carry an atom? In a balance this is the Boltzmann factor. Let $p_0$ be the mean number of atoms in one state at the line, when the energy along the path is zero. A state with the energy $\varepsilon$ then has $p_0\,\mathrm{e}^{-\varepsilon/(kT)}$.

::: derivation der:top-kt-over-h (Where kT/h comes from) {lean="none: a count of states of the size h and one integral over the Boltzmann factor"}
1. In the time $t$ a layer of the thickness $\mathrm{d}\varepsilon$ brings $t\,\mathrm{d}\varepsilon/h$ states over the line.
2. Each of them carries $p_0\,\mathrm{e}^{-\varepsilon/(kT)}$ atoms.
3. Add all layers from $\varepsilon = 0$ on. The area under $\mathrm{e}^{-\varepsilon/(kT)}$ is $kT$. For one unit of time
$$ \text{traffic} = p_0\,\frac{kT}{h}. $$ {#eq:top-kt-over-h}
:::

At 25 °C the number is $kT/h = 6.2\times10^{12}$ in one second. It holds for hydrogen, for iodine and for a protein. It has no substance in it, because the mass was in two places and went out.

::: figure fig:top-where-from {fig=p6-14-where-kt-over-h-comes-from width=1}
The derivation in four lines. In each line you see what is counted, and where the mass and the length go out.
:::

You met $kT/h$ in P4, as the piece that is left when a short strip at the top cancels (@der:pas-count-at-the-top). The two roads must agree, and you can check it. A line with $\rho$ atoms on one unit of length has $p_0 = \rho\Lambda$ atoms in one state. Put this into @eq:top-kt-over-h:

$$ \rho\,\Lambda\,\frac{kT}{h} = \rho\,\frac{h}{\sqrt{2\pi mkT}}\,\frac{kT}{h} = \rho\,\sqrt{\frac{kT}{2\pi m}}. $$

This is @eq:top-flux again, for a line in place of an area.

::: example ex:top-kt-over-h (How long is a turn?)
What is $kT/h$ at 298.15 K, and what does it mean as a time?

$$ \frac{kT}{h} = \frac{\qty{1.380649e-23}{J/K}\times\qty{298.15}{K}}{\qty{6.62607e-34}{J.s}} = \qty{6.21e12}{1/s}. $$

Turned round it is 0.16 ps. If one state at the line always had one atom in it, an atom would cross each 0.16 ps.

*Look back.* It grows only in step with $T$. From 25 to 35 °C it grows by 3 %. So it cannot be the reason why reactions run twice as fast on a warm day.
:::

::: check chk:top-heavier-walker
@fig:top-heavier-walker shows two lines of atoms with the same crowd: as many atoms on each nanometre. The atoms of the right line have four times the mass. *(a)* How do the two traffics compare? *(b)* Now the *states* at the line are filled equally in both. How do they compare now? *(c)* Which of the two questions belongs to a reaction, in which the top is in balance with the valley?
:::

::: figure fig:top-heavier-walker {fig=p6-14-check-heavier-walker width=1}
For the check question. The same crowd, and four times the mass on the right.
:::

So a line is a turnstile that never changes its speed. What differs from one reaction to the next is how full the states at the line are. To find this, we only need what this volume has done all the time.
