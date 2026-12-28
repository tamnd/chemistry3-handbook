---
title: One energy in five units
---

Ask four people for the same line. The astronomer says 4.61 micrometres. The engineer with the radio dish says 65.0 terahertz. The physicist says 0.269 electronvolts. The chemist with the infrared machine says 2169, and leaves out the unit. They all mean the same gap in the same strip.

It looks like a bad joke. But each number answers a question that is useful in its own trade, and in this volume you need all of them. So get them out of the way now, once and well.

## Counting waves in a centimetre {#sec:wlt-counting-waves}

You know two of the ways from Volume P1. The energy of a photon is $h\nu$, with the frequency $\nu$, and the frequency is $c/\lambda$, with the wavelength $\lambda$ (@eq:lin-photon). A short wave is a rich photon. That is a little awkward: one number goes up when the other goes down.

Take a ruler of one centimetre instead, and lay it along the wave. How many waves lie on it? With 10 waves on the ruler, each wave is a tenth of a centimetre long. With 20 waves, each is half as long, so the photon has twice the energy (@fig:wlt-waves-in-a-centimetre). The number on the ruler and the energy grow together.

::: figure fig:wlt-waves-in-a-centimetre {fig=p5-01-waves-in-a-centimetre width=1}
One centimetre of light, much enlarged. Above lie ten waves on it, below twenty. Twice as many waves, twice the energy of each photon.
:::

This number is the *wavenumber*, and Volume A2 uses it for infrared spectra (@def:ifr-wavenumber). Its sign is $\tilde\nu$, and its unit is one over a centimetre, cm⁻¹. You say "2169 wavenumbers" or "2169 reciprocal centimetres". The three signs hang together like this:

$$ E = h\nu = \frac{hc}{\lambda} = hc\,\tilde\nu . $$ {#eq:wlt-one-energy}

So a wavenumber is an energy that has been divided by $hc$, and $hc$ is the same for all light. That is the whole trick. When this volume gives a number in cm⁻¹, you may read it as an energy, and you may add and subtract it like one. You could not do that with wavelengths.

There is a rule that you can do in your head. A centimetre has 10,000 micrometres, so

$$ \lambda\ \text{in micrometres} \times \tilde\nu\ \text{in cm}^{-1} = \qty{10000}{} . $$ {#eq:wlt-ten-thousand}

At 2000 cm⁻¹ the wave is 5 µm long. At 1000 cm⁻¹ it is 10 µm.

And if a wavenumber is an energy in other clothes, then the energy of a *state* can wear them too.

::: definition def:wlt-term-value (Term value) {lean="none: a definition"}
The **term value** of a state is its energy divided by $hc$, counted from a zero that is named. Its unit is cm⁻¹. It has the letter $\tilde G(v)$ for a shaking molecule and $\tilde F(J)$ for a turning one. The wavenumber of a line is the difference of two term values:
$$ \tilde\nu = \tilde T_\mathrm{upper} - \tilde T_\mathrm{lower}. $$ {#eq:wlt-term-difference}
Here $\tilde T$ stands for a term value of any kind.
:::

The small wave on top of a letter, the *tilde*, is a promise: this quantity has been divided by $hc$ already. The book never leaves it out.

## Five numbers for one photon {#sec:wlt-five-numbers}

::: figure fig:wlt-one-photon-five-numbers {fig=p5-01-one-photon-five-numbers width=1}
One line of light with its five numbers, and for each number the people who like it. The photon of 2886 cm⁻¹ comes from the middle of a band of hydrogen chloride.
:::

::: example ex:wlt-five-units (Five numbers for one line)
Hydrogen chloride, a gas that burns the lungs, has a band around 2886 cm⁻¹. Which other four numbers belong to a photon of 2886 cm⁻¹?

*The wavelength.* From @eq:wlt-ten-thousand it is $10{,}000/2886 = 3.465$ µm.

*The frequency.* It is $\nu = c\,\tilde\nu$. Take $c$ in centimetres for each second: $2.998\times 10^{10} \times 2886 = 8.652\times 10^{13}$ Hz, or 86.52 THz.

*The energy of one photon.* It is $h\nu = 6.626\times 10^{-34} \times 8.652\times 10^{13} = 5.733\times 10^{-20}$ J. Divide by the charge of the electron, $1.602\times 10^{-19}$, and you have 0.358 eV.

*The energy of a mole of photons.* Multiply by the constant of Avogadro: $5.733\times 10^{-20} \times 6.022\times 10^{23} = 34{,}520$ J, or 34.5 kJ/mol.

Now the test that catches most slips. One electronvolt for each particle is 96.5 kJ for each mole (@eq:lin-factor), and $0.358 \times 96.5 = 34.5$. The two last numbers agree, and they came from the same joules, so you have tested the last two steps only. For the first ones ask: is it infrared? A few micrometres, yes.
:::

You will not do these four steps each time. Keep one row of numbers in your head, or on the inside of your folder. They come from four constants of nature that are known to nine digits or more [@codata2022]:

| one wave in a centimetre, 1 cm⁻¹, is | |
|---|---|
| as a wavelength | 10,000 µm, one centimetre |
| as a frequency | 29.98 GHz, nearly 30 |
| as an energy of one photon | 0.1240 meV, so 1 eV is 8066 cm⁻¹ |
| as an energy of a mole | 11.96 J/mol, so 1 kJ/mol is 83.59 cm⁻¹ |

Twelve joules a mole for each wavenumber: with this one number you can check an infrared spectrum against a table of bonds while somebody else is still looking for a calculator.

::: example ex:wlt-green-photon (A green photon against a bond)
Green light has a wavelength of about 550 nm. How much energy does it bring to a mole of molecules, and is that much?

The wavenumber is $10^7/550 = 18{,}182$ cm⁻¹, because a centimetre has $10^7$ nanometres. At 11.96 J each this is 217.5 kJ/mol, and $217.5/96.49 = 2.25$ eV for one photon.

It is a lot. To pull a mole of iodine molecules apart into atoms (@sec:hea-breaking-pays) you need 151 kJ, a number from the tables of heats of formation [@wagman1968]. A photon of 550 nm brings more than that, to *one* molecule, in one packet. The energy would also be enough for some weak bonds in other molecules. Whether the bond breaks is another question, and Volume P9 asks it. Enough energy is only the entrance ticket.
:::

::: example ex:wlt-photons-of-a-milliwatt (Is light made of many photons?)
A small green lamp gives 1 mW of light at 550 nm. How many photons leave it each second?

One photon has $217{,}500/6.022\times 10^{23} = 3.612\times 10^{-19}$ J. One milliwatt is $10^{-3}$ J each second. So $10^{-3}/3.612\times 10^{-19} = 2.77\times 10^{15}$ photons leave each second.

That is a large number, but it is no longer beyond reach. A mole of molecules has $6\times 10^{23}$. If each photon of this lamp lifted one molecule, the lamp would need seven years for a mole. Light is rich for each packet and poor for each second.
:::

## The heat of a room as a measuring stick {#sec:wlt-heat-as-a-stick}

Is 2169 cm⁻¹ much or little for a molecule? A bare number never says. You need something to hold beside it, and nature gives you a good stick: the heat of the place where the molecule lives.

At the temperature $T$ molecules trade energies of about $kT$ when they meet. Divide by $hc$ and you have it in wavenumbers. At 298 K

$$ \frac{kT}{hc} = 207\ \text{cm}^{-1}. $$ {#eq:wlt-heat-of-a-room}

Learn this number. It is 2.48 kJ/mol, or a fortieth of an electronvolt. For another temperature it grows in step with $T$, at 0.695 cm⁻¹ for each kelvin.

::: figure fig:wlt-ruler-of-energy {fig=p5-01-ruler-of-energy width=1}
A ruler of energy. Each step to the right is ten times as much. The mark at 207 cm⁻¹ is the heat of a room. Below it, almost any knock from a neighbour lifts a molecule. Far above it, only light or a flame lifts them.
:::

How many molecules are upstairs before the light comes? For two single states the answer is the factor of Boltzmann (@law:bol-ratio), and in wavenumbers it needs only one division:

$$ \frac{N_\mathrm{upper}}{N_\mathrm{lower}} = \mathrm{e}^{-hc\tilde\nu/kT}. $$ {#eq:wlt-factor}

::: figure fig:wlt-heat-of-a-room-as-a-stick {fig=p5-01-heat-of-a-room-as-a-stick width=1}
How many molecules are in the upper one of two states, for each one in the lower, against the distance of the states. Computed from @eq:wlt-factor for 100, 298 and 1000 K. The three dots are the distances of the next example.
:::

::: example ex:wlt-is-it-warm-enough (Is it warm enough?)
A room has 298 K. Is it warm enough to put molecules into the upper state, (a) for the first step of turning in CO, 3.845 cm⁻¹, (b) for the bend of CO₂, 667 cm⁻¹, (c) for the stretch of CO₂ in which carbon moves against the two oxygens, 2349 cm⁻¹? The two numbers of CO₂ are from a table [@nistco2vib2026].

*(a)* $3.845/207.1 = 0.0186$, and $\mathrm{e}^{-0.0186} = 0.98$. One state is nearly as full as the other. Yes, more than warm enough.

*(b)* $667/207.1 = 3.22$, and $\mathrm{e}^{-3.22} = 0.040$. Four molecules upstairs for each hundred downstairs. A little.

*(c)* $2349/207.1 = 11.3$, and $\mathrm{e}^{-11.3} = 1.2\times 10^{-5}$. One in eighty thousand. No.

The factor compares *one* state with *one* state. The upper level of the bend is two states with the same energy, because the molecule can bend in two directions, so twice as many molecules are in it. The first turning level of CO has three states. Count the states when somebody asks for the share of a whole level.
:::

In this example you have a rule for the whole volume. Divide by 207. If the result is well below one, the room has filled both states nearly alike. If it is above ten, the upper state is empty, and all lines start from the lowest one.

::: figure fig:wlt-check-unit-slip {fig=p5-01-check-unit-slip width=1}
For question 1. Four conversions. One of them is wrong.
:::

::: check chk:one-energy-in-five-units
1. Which conversion in @fig:wlt-check-unit-slip is wrong, and by how much? Which one could you test without a calculator?
2. One line lies at 5 µm and another one at 10 µm. A pupil writes: "The second photon has twice the energy." And another one: "The distance between them is 5 µm, so this is the energy between them." Correct both.
3. A line lies at 414 cm⁻¹. Estimate in your head how many molecules are in the upper state at room temperature, for each one in the lower.
4. A table gives the term values 0, 3.845 and 11.534 cm⁻¹ for the three lowest turning levels of CO. Which lines would you expect if the molecule goes up by one level at a time? Which would you expect if any jump were allowed?
:::
