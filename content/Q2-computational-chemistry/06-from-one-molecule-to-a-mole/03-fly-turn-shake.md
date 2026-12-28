---
title: Fly, turn, shake
---

What did you guess for nitrogen in the Predict box? Now we add it up. You need three inputs, and a program prints all of them: the mass, the constants of turning, and the list of waves. A pocket calculator does the rest.

## Three sums {#sec:ens-three-sums}

P6 found the entropy of a gas by counting the ways to share energy (@eq:mon-sackur-tetrode, @eq:stp-rot-entropy, @eq:stp-vib-entropy). Here we take its results and write them for the numbers of an output.

::: law law:ens-parts (The entropy in three parts) {lean="none: it adds three results of P6, and the sizes of the gas constant and of the Planck constant are measured or fixed by people"}
A thin gas of molecules that all have one stiff shape has the entropy $S = S_\mathrm{fly} + S_\mathrm{turn} + S_\mathrm{shake}$ with
$$ S_\mathrm{fly} = R\left[\ln\left(\frac{(2\pi m kT)^{3/2}}{h^3}\,\frac{kT}{p}\right) + \frac52\right], $$ {#eq:ens-fly}
$$ S_\mathrm{turn} = R\left[\ln\frac{kT}{s\,hcB} + 1\right] \quad\text{or}\quad R\left[\ln\left(\frac{\sqrt\pi}{s}\sqrt{\frac{(kT/hc)^3}{B_1B_2B_3}}\right) + \frac32\right], $$ {#eq:ens-turn}
$$ S_\mathrm{shake} = R\sum_i\left[\frac{x_i}{\mathrm e^{x_i}-1} - \ln\left(1-\mathrm e^{-x_i}\right)\right], \qquad x_i = \frac{hc\tilde\nu_i}{kT}. $$ {#eq:ens-shake}
Here $m$ is the mass of one molecule, $p$ the pressure, and $s$ the number of turns that bring back the same picture. The first form of the turning is for a line of atoms with one constant $B$. The second is for all other molecules, with three constants.
:::

These formulas look long. At 298.15 K and 1 bar they shrink. The energy $kT$ is as large as $hc\tilde\nu$ for a wave of 207.22 cm⁻¹, so *207.22 cm⁻¹ is the measure of a warm day*. Everything in the output is large or small compared with it. For the flight, all constants join in one number:
$$ S_\mathrm{fly} = \left(\qty{12.472}{}\,\ln\frac{M}{\qty{1}{u}} + \qty{108.86}{}\right)\,\unit{J/(mol K)} \quad\text{at 298.15 K and 1 bar.} $$ {#eq:ens-fly-handy}

::: figure fig:ens-flight-from-a-mass {fig=q2-06-flight-from-a-mass width=1}
The entropy of flight at 298.15 K and 1 bar against the mass. The mass axis is logarithmic, and the law is a straight line on it. Each doubling of the mass adds 8.64 J/(mol K), whatever the molecule looks like.
:::

A molecule of argon and a molecule of propene have nearly the same mass, and so they have nearly the same entropy of flight. The flight does not ask for a shape.

::: example ex:ens-nitrogen (Nitrogen with a calculator)
Nitrogen has $M = \qty{28.006}{u}$, $B = \qty{1.9896}{cm^{-1}}$, $s = 2$ and one wave [@huberherzberg2026]. All values are at 298.15 K and 1 bar.

*Flying.* $\ln 28.006 = 3.3324$, so $S_\mathrm{fly} = 12.472\times3.3324 + 108.86 = \qty{150.42}{J/(mol K)}$.

*Turning.* $207.22/(2\times1.9896) = 52.076$, and its logarithm is 3.9527. So $S_\mathrm{turn} = \qty{8.3145}{J/(mol K)}\times(3.9527 + 1) = \qty{41.18}{J/(mol K)}$.

*Shaking.* The band lies at $\qty{2330}{cm^{-1}}$, so $x = 2330/207.22 = 11.24$. Then $S_\mathrm{shake} = 8.3145\times(12.24\,\mathrm e^{-11.24}) = \qty{0.001}{J/(mol K)}$, because $\mathrm e^{-x}$ is so small that both terms of @eq:ens-shake shrink to it.

*Sum.* $150.42 + 41.18 + 0.00 = \qty{191.60}{J/(mol K)}$. The table has 191.61 [@cox1989].

*Look back.* The flight is almost four fifths of the whole. The shaking gives nothing: on a warm day $\ce{N2}$ stands on its lowest level. So if your guess was "it shakes", you are in good company, but the wave is far too stiff.
:::

The same sum in Go is as short as the example. This function has the flight:

```go file=examples/Q2/states/states.go region=flight
// Flight gives the entropy in J/(mol K) of a gas that only flies: mass in u, T in K, pressure in Pa.
func Flight(mass, T, pressure float64) float64 {
    wave := math.Pow(2*math.Pi*mass*dalton*boltzmann*T, 0.5) / planck
    room := boltzmann * T / pressure
    return R * (math.Log(wave*wave*wave*room) + 2.5)
}
```

A file with six lines goes in, and the whole way from $E$ to $G$ comes out. We run it in the folder `examples`:

```text
$ go run ./Q2/cmd/06-staircase Q2/data/06-nitrogen.txt
nitrogen
  E at the minimum             0.0 kJ/mol
  zero point                  13.9
  heat with pV                 8.7
  H                           22.6
  -T S                       -57.1
  G                          -34.5
  S = 150.42 flight + 41.18 turn + 0.00 shaking = 191.60 J/(mol K)
  with the mixing rule S = 191.60 J/(mol K) and G = -34.5 kJ/mol
```

The energy is zero because we count from the bottom of the valley. The last line is for @sec:ens-soft, and a stiff molecule does not notice it.

## The shape of the body {#sec:ens-shape}

::: figure fig:ens-turn-from-a-shape {fig=q2-06-turn-from-a-shape width=1}
Three molecules at one scale with their constants of turning [@cccbdb2022; @huberherzberg2026] and the entropy that they give. A line of atoms has one constant, and water has three. An axis with heavy atoms far away from it has a small constant. Small constants mean narrow steps, many states and more entropy.
:::

A program gets the constants of turning from the places of the atoms and their masses. So an error of a bond length goes into them. How much does it matter? $B$ goes with $1/r^2$. If a bond is 1 % too long, $B$ of $\ce{N2}$ is 2 % too small, and the entropy grows by $R\times0.02 = 0.17$ J/(mol K). That is 0.05 kJ/mol in $TS$. *A usual error of a structure does not hurt an entropy.*

The number $s$ hurts more. Water shows the same picture without a turn and after half a turn, so $s = 2$. Ammonia has three ways to show the same picture, and methane has twelve. Each costs $R\ln s$.

::: figure fig:ens-count-equal-turns {fig=q2-06-count-equal-turns width=1}
How many turns bring back the same picture? Water has 2, ammonia 3, methane 12. The entropy is lower by $R\ln s$, which is 5.8, 9.1 and 20.7 J/(mol K).
:::

A program finds $s$ from the symmetry of the structure in its file, and says so in its output. The page of `xtb`, for one, prints a line "symmetry" and a line "rotational number" [@xtbhessian2026]. If your methane is a little bent, so that the program finds no symmetry, then $s$ is 1 and the entropy is 20.7 J/(mol K) too high. At room temperature this is 6.2 kJ/mol in $G$. So read the line. It takes two seconds.

::: pitfall pit:ens-same-in-one-only (Two programs, two numbers for s)
Take a reaction in which one structure was found with its symmetry and the other without. Then the difference of the two $G$ has a wrong $R\ln s$ in it, and no error message comes. Write $s$ beside each structure in your notebook, and set it by hand when the program is wrong.
:::

## The springs {#sec:ens-springs}

::: figure fig:ens-shake-from-a-wave {fig=q2-06-shake-from-a-wave width=1}
The entropy of one spring at 298.15 K against its wavenumber. Above 1000 cm⁻¹ a spring gives less than 0.4 J/(mol K). Under 200 cm⁻¹ the curve climbs fast.
:::

The curve has a message for your work. Most waves of a small molecule are stiff, and their entropy is nearly zero. You could move a wave from 3000 to 3100 cm⁻¹ and the entropy would not change in any digit that we print. The few waves at the left end carry the whole entropy of shaking. We come back to them in @sec:ens-soft.

::: figure fig:ens-heat-the-spring {fig=q2-06-heat-the-spring width=1 interactive=heat-the-spring}
One spring with a wavenumber of 200 cm⁻¹ at 298.15 K. Left: its levels, with the share of the molecules on each. Right: what the spring adds to $E$: its zero-point energy, its heat, and $-TS$. In the moving figure you change the wavenumber and the temperature.
:::

@fig:ens-heat-the-spring has a surprise. Such a spring adds 1.20 kJ/mol of zero-point energy and 1.47 kJ/mol of heat, and it takes 2.66 kJ/mol away by its entropy. Together they make 0.01 kJ/mol. Near 200 cm⁻¹ a spring adds nothing to $G$ at room temperature. A stiffer one lifts $G$, a softer one lowers it.

::: figure fig:ens-sum-for-water {fig=q2-06-sum-for-water width=1}
The sum for water vapour at 298.15 K and 1 bar, line by line, from measured constants and measured bands [@cccbdb2022].
:::

::: example ex:ens-water-gas (Water vapour)
Water has $M = \qty{18.015}{u}$, three constants $27.877$, $14.512$ and $\qty{9.285}{cm^{-1}}$, $s = 2$, and bands at 3657, 1595 and 3756 cm⁻¹ [@cccbdb2022].

*Flying.* $12.472\times\ln 18.015 + 108.86 = \qty{144.91}{J/(mol K)}$.

*Turning.* The number of states is
$$ \frac{\sqrt\pi}{2}\sqrt{\frac{\qty{207.22}{}^3}{\qty{27.877}{}\times\qty{14.512}{}\times\qty{9.285}{}}} = \qty{43.13}{}, $$
and so $S_\mathrm{turn} = \qty{8.3145}{J/(mol K)}\times(\ln 43.13 + 1.5) = \qty{43.77}{J/(mol K)}$.

*Shaking.* Only the bend counts. $x = 1595/207.22 = 7.697$ gives $\qty{0.03}{J/(mol K)}$.

*Sum.* $144.91 + 43.77 + 0.03 = \qty{188.71}{J/(mol K)}$, or 188.72 with more digits. The table has 188.84 [@cox1989].

*Look back.* We are 0.12 J/(mol K) low, which is 0.04 kJ/mol in $TS$. For a chemist who asks about a reaction, this is nothing.
:::

::: figure fig:ens-shares-of-entropy {fig=q2-06-shares-of-entropy width=1}
The three parts for six gases, from measured constants and bands [@cccbdb2022; @huberherzberg2026]. The flight is the largest part in each, and it hardly changes from gas to gas. The shape makes most of the difference.
:::

## A spin and other small print {#sec:ens-small-print}

The three sums count motions of nuclei. Electrons can add ways, too. An oxygen molecule has two electrons with the same spin, and this gives three states at nearly the same energy, so $R\ln3 = 9.13$ J/(mol K) more (@sec:stp-oxygen-spin). A program adds this part when you gave it the right spin in the input.

Three more things stand in the small print. The gas is thin, so the molecules do not feel each other. The molecule turns as a stiff body, and it does not stretch when it turns fast. And it has *one* shape. The third point is a promise that many molecules break. @sec:ens-the-row names one, and Chapter 7 is about it.

::: figure fig:ens-check-which-gas {fig=q2-06-check-which-gas width=1}
Four bars and four gases, for the first question.
:::

::: check chk:fly-turn-shake
1. @fig:ens-check-which-gas has the entropy of four gases in parts. Which bar belongs to which gas, and by what did you know it?
2. A program finds a structure of ammonia with $s = 1$. By how much is its entropy wrong, and in which direction?
3. A wave moves from 1595 to 1649 cm⁻¹. Does the entropy of water change by more or by less than 0.05 J/(mol K)? Say it without a calculator.
:::
