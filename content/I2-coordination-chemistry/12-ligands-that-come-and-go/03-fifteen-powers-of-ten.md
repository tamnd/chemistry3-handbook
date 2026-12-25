---
title: Fifteen Powers of Ten
---

To compare metals fairly, give them all the same ligand and the same task. Nature has set up this experiment: every one of these ions sits in water and changes one water for another. Nothing else happens. All constants of strength drop out, because the complex before and after is the same.

## From a constant to a time {#sec:exg-time}

A paper gives a rate constant, 32,000 s⁻¹ for nickel(II). How long does a water stay there?

::: derivation der:exg-time-from-constant (A mean stay from a rate constant) {lean="none: two lines with an integral, checked by the script of the chapter"}
Mark one water molecule on each of $N_0$ ions. In the short time $\mathrm{d}t$ the part $k\,\mathrm{d}t$ of the marked ones goes. What is left is

$$N(t) = N_0\,\mathrm{e}^{-kt}$$

*Half-life.* Half is left when $kt = \ln 2$, so

$$t_{1/2} = \frac{\ln 2}{k} = \frac{0.693}{k}$$

*Mean stay.* Add up the stays of all marked molecules. In each moment $N(t)$ of them are still there, and each of these adds $\mathrm{d}t$ to the sum. The sum is the area under the curve,

$$\int_0^\infty N_0\,\mathrm{e}^{-kt}\,\mathrm{d}t = \frac{N_0}{k}$$

and divided by the number of molecules it is

$$\tau = \frac{1}{k}$$

The mean stay is longer than the half-life, by a factor of 1.44. After the half-life half have gone, but the other half has some that stay for many half-lives, and they pull the mean up. After one mean stay 37 percent are left.
:::

For nickel $\tau = 1/32{,}000$ s $= 31$ µs, and the half-life is 22 µs. The constants of this section count for *one* chosen water molecule. The ion has six, so *some* water of it changes six times as often.

## A clock with fifteen marks {#sec:exg-clock}

::: figure fig:exg-clock {fig=i2-12-clock-of-fifteen-powers width=1 interactive=fast-as-you-like}
The mean stay of one water molecule on thirteen metal ions at 25 °C. Each step of the scale is ten times the last. Below are times that you know.
:::

Here are the numbers. The constants of nine ions stand in one table [@mejiarodriguez2023]. The other four come from a review by Helm and Merbach, who give them as mean stays [@helmmerbach2019]. We computed the last column with the formula of Eyring.

| Ion | d electrons | $k$ in s⁻¹ | Mean stay $\tau$ | Barrier in kJ/mol |
| --- | --- | --- | --- | --- |
| $\ce{Cu^2+}$ | 9 | 5.7 × 10⁹ | 0.18 ns | 17 |
| $\ce{Cr^2+}$ | 4 | more than 1.2 × 10⁸ | less than 8 ns | less than 27 |
| $\ce{Mn^2+}$ | 5 | 2.1 × 10⁷ | 48 ns | 31 |
| $\ce{Fe^2+}$ | 6 | 4.4 × 10⁶ | 0.23 µs | 35 |
| $\ce{Co^2+}$ | 7 | 3.2 × 10⁶ | 0.31 µs | 36 |
| $\ce{Ni^2+}$ | 8 | 3.2 × 10⁴ | 31 µs | 47 |
| $\ce{V^3+}$ | 2 | 500 | 2.0 ms | 58 |
| $\ce{Fe^3+}$ | 5 | 160 | 6.3 ms | 60 |
| $\ce{V^2+}$ | 3 | 91 | 11 ms | 62 |
| $\ce{Al^3+}$ | 0 | about 1 | about 1 s | 73 |
| $\ce{Cr^3+}$ | 3 | 2.4 × 10⁻⁶ | 4.8 days | 105 |
| $\ce{Rh^3+}$ | 6 | 2.1 × 10⁻⁹ | 15 years | 122 |
| $\ce{Ir^3+}$ | 6 | 1.1 × 10⁻¹⁰ | 300 years | 130 |

<!-- chb:allow N007 the stays, constants and barriers that the two papers do not print are computed here from those they do -->

::: example ex:exg-chromium-waits (Chromium(III) waits)
*The question.* $k = 2.4 \times 10^{-6}$ s⁻¹. What are the mean stay, the half-life and the barrier?

*The mean stay.* $1/(2.4 \times 10^{-6}) = 4.2 \times 10^5$ s. A day has 86,400 s, so 4.8 days.

*The half-life.* $0.693 \times 4.8 = 3.3$ days.

*The barrier.* 1 s⁻¹ is 73.0 kJ/mol. The constant is 5.62 powers of ten smaller, and each is worth 5.71 kJ/mol: $73.0 + 5.62 \times 5.71 = 105$ kJ/mol.

*Another laboratory.* Hunt and Taube found a half-life of about 40 hours in 1950, with marked oxygen [@hunttaube1950; @begun1959]. That is 1.7 days, half of ours. Between the two lie different solutions and many years. On a scale of fifteen powers of ten a factor of two is one third of a step.
:::

::: example ex:exg-copper-does-not (Copper(II) does not)
*The question.* The same for $k = 5.7 \times 10^9$ s⁻¹.

*The mean stay.* $1.8 \times 10^{-10}$ s, that is 0.18 ns, and the half-life is 0.12 ns.

*The barrier.* $73.0 - 9.76 \times 5.71 = 17.3$ kJ/mol. The noise of heat at 25 °C is $RT = 2.5$ kJ/mol. A barrier of seven times $RT$ is climbed all the time.
:::

::: example ex:exg-ratio (How much is that?)
*The question.* Copper changes a water while chromium changes one: how many times?

*The number.* $5.7 \times 10^9 / 2.4 \times 10^{-6} = 2.4 \times 10^{15}$.

*In words.* Let copper take one second for a change. Then chromium takes $2.4 \times 10^{15}$ seconds, and that is 75 million years. Seventy-five million years ago there were dinosaurs.

*Your prediction.* If you wrote "more than a million", you were right, and by nine powers of ten too careful. Hardly anybody guesses this.
:::

::: figure fig:exg-barriers {fig=i2-12-barrier-of-nine-ions width=1}
The same nine ions as heights, all from the table above. Fifteen powers of ten in time are 88 kJ/mol in height. That is a quarter of a strong bond between two atoms.
:::

The barrier explains why the scale is so wide. Chromium's pass is six times as high as copper's, no more. But the height stands in the exponent, and an exponent makes mountains out of steps.

## Charge and size {#sec:exg-charge-size}

A first thought: water is held by the charge of the ion. So a larger charge and a shorter distance should make the change slower.

::: figure fig:exg-charge-size {fig=i2-12-charge-and-size width=1}
The mean stay against the distance from the metal to the oxygen. The distances are measured in crystals: the ions with two charges in one family of salts [@cod2310445; @cod2310448; @cod2204139; @cod2009678], those with three in two others [@cod2102039; @cod4343663]. A bar goes from the shortest to the longest of the distances in the crystal.
:::

The thought is good. Manganese(II) and iron(III) have the *same* five electrons in five orbitals. The one has two charges and its oxygen atoms at 215 to 220 pm, the other has three charges and them at 197 to 201 pm. Water stays on iron(III) 130,000 times longer. Al³⁺, small and with three charges, holds its water for a second.

And then the thought fails, twice. Chromium(III) has the same charge as iron(III), and its water is only a little nearer, at 196 pm. It is slower by almost eight powers of ten. And look at vanadium. In V²⁺ the water stays *longer* than in V³⁺, 11 ms against 2 ms, although the charge is smaller. The review says that the normal order is turned round here, and that the electrons in the field of the ligands do it [@helmmerbach2019].

What do V²⁺ and Cr³⁺ have in common? Look at the second column of the table.

## How one measures a nanosecond {#sec:exg-measure}

Nobody can take a complex out of a glass in a nanosecond. For chromium one can: marked water, a sample now and then, a balance for isotopes. Below a minute that ends.

The magnet helps. In a spectrometer the oxygen-17 of a water molecule hums a tone, and a bound water hums a slightly different one than a free water. When the molecule leaves, the tone breaks off. A tone that lasts only a short time has no sharp pitch: its line has the width

$$\Delta\nu = \frac{k}{\pi}$$

as long as the change is slow against the distance of the two tones (@sec:exh-slow-middle-fast).

::: figure fig:exg-nanosecond {fig=i2-12-how-a-nanosecond-is-measured width=1}
The same line for three exchange constants, computed. At 10 s⁻¹ the exchange makes it 3 Hz wide, at 100 s⁻¹ 32 Hz, at 1000 s⁻¹ 318 Hz. The area is the same each time.
:::

So a wide line is a clock. For the fast ions it is too wide to be seen, and one has to look at how the *free* water changes its line by its short visits to the metal. This is the work with which Merbach and his group filled most of the clock [@helmmerbach2019]. The method belongs to A2.

::: check chk:exg-time-from-k
@fig:exg-check-time gives constants for four ligands on made-up ions.

1. Fill in the mean stay and the half-life for each.
2. Which of them could you follow with samples and a stopwatch?
3. Put the four barriers in order without computing them.
4. One of the four is ten times faster than another. How many kJ/mol lie between their barriers at 25 °C?
:::

::: figure fig:exg-check-time {fig=i2-12-check-time-from-k width=1}
For @chk:exg-time-from-k.
:::

**Look back.** One ligand, one task, and a spread of fifteen powers of ten for the ions of one row of the periodic table. With rhodium and iridium it is almost twenty. Charge and size explain a part. The rest is a matter of electrons.
