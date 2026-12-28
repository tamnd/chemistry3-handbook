---
title: Tables
---

These are the numbers with which the volume calculates. Each table says where they come from. "Computed" means that a program of ours made them from a formula in the book.

## One light, five numbers {#sec:p5-table-light}

Computed from @eq:wlt-one-energy. The last column but one is the factor of Boltzmann at 298 K, @eq:wlt-factor. It says how many molecules stand on a level of this height for one molecule on the ground, if each level has one state.

| cm⁻¹ | Wavelength | Frequency | eV | kJ/mol | Factor | What has it |
| ---: | :------- | :------- | ----: | ----: | :------ | :-------------- |
| 1 | 1 cm | 30.0 GHz | 0.000124 | 0.0120 | 0.995 | the unit |
| 3.845 | 2.60 mm | 115 GHz | 0.000477 | 0.0460 | 0.982 | first turning line of $\ce{CO}$ |
| 668.0 | 14.97 µm | 20.0 THz | 0.0828 | 7.99 | 0.040 | needle of the bend of $\ce{CO2}$ |
| 2143 | 4.666 µm | 64.3 THz | 0.266 | 25.6 | 3.2 × 10⁻⁵ | shaking of $\ce{CO}$ |
| 2886 | 3.465 µm | 86.5 THz | 0.358 | 34.5 | 8.9 × 10⁻⁷ | shaking of $\ce{HCl}$ |
| 18,182 | 550 nm | 545 THz | 2.254 | 217.5 | 10⁻³⁸ | green light |
| 50,000 | 200 nm | 1499 THz | 6.199 | 598 | 10⁻¹⁰⁵ | far ultraviolet |

The heat of a place is $kT/hc$ in the same unit: 6.95 cm⁻¹ at 10 K, 69.5 at 100 K, 207.1 at 298 K and 695 at 1000 K. A wavelength in micrometres is 10,000 divided by the number of waves in a centimetre.

## The band of hydrogen chloride {#sec:p5-table-hcl}

Measured places in cm⁻¹, good to about 0.02 cm⁻¹ [@plyler1960]. $J$ is the number of the lower state.

| $J$ | R($J$), H³⁵Cl | R($J$), H³⁷Cl | P($J$), H³⁵Cl | P($J$), H³⁷Cl |
| --: | ---: | ---: | ---: | ---: |
| 0 | 2906.25 | 2904.12 | there is none | there is none |
| 1 | 2925.91 | 2923.74 | 2865.10 | 2863.02 |
| 2 | 2944.92 | 2942.74 | 2843.63 | 2841.59 |
| 3 | 2963.30 | 2961.08 | 2821.58 | 2819.57 |
| 4 | 2981.02 | 2978.77 | 2798.95 | 2796.98 |
| 5 | 2998.07 | 2995.79 | 2775.77 | 2773.84 |
| 6 | 3014.44 | 3012.15 | 2752.05 | 2750.14 |
| 7 | 3030.10 | 3027.80 | 2727.79 | 2725.93 |
| 8 | 3045.07 | 3042.74 | 2703.02 | 2701.20 |
| 9 | not listed | not listed | 2677.74 | 2675.96 |
| 10 | not listed | not listed | 2651.98 | 2650.23 |

Computed from these lines, with one fit for each twin:

| | H³⁵Cl | H³⁷Cl |
| --- | ---: | ---: |
| middle of the band $\tilde\nu_0$, cm⁻¹ | 2885.98 | 2883.87 |
| $\tilde B_0$, cm⁻¹ | 10.4405 | 10.4246 |
| $\tilde B_1$, cm⁻¹ | 10.1371 | 10.1218 |

For the light twin this gives $\tilde\alpha_\mathrm{e}$ = 0.3034 cm⁻¹, $\tilde B_\mathrm{e}$ = 10.592 cm⁻¹, $\tilde D$ = 5.3 × 10⁻⁴ cm⁻¹, $R_\mathrm{e}$ = 127.5 pm, and 481 N/m for the stiffness that belongs to the first step.

## Molecules of two atoms {#sec:p5-table-two}

The first three columns of numbers are from the collection of Huber and Herzberg [@huberherzberg2026]. The rest is computed from them. Wavenumbers are in cm⁻¹, $R_\mathrm{e}$ is in pm, $m_\mathrm{r}$ in u and the stiffness in N/m.

| | $\tilde\omega_\mathrm{e}$ | $\tilde\omega_\mathrm{e}x_\mathrm{e}$ | $R_\mathrm{e}$ | $m_\mathrm{r}$ | $\tilde B_\mathrm{e}$ | First step |
| :-- | --: | --: | --: | --: | --: | --: |
| ¹H³⁵Cl | 2990.95 | 52.82 | 127.46 | 0.9796 | 10.593 | 2885.3 |
| ¹²C¹⁶O | 2169.81 | 13.29 | 112.83 | 6.8562 | 1.931 | 2143.2 |
| ¹⁴N₂ | 2358.57 | 14.32 | 109.77 | 7.0015 | 1.998 | 2329.9 |
| ¹⁶O₂ | 1580.19 | 11.98 | 120.75 | 7.9975 | 1.446 | 1556.2 |
| ¹²⁷I₂ | 214.50 | 0.615 | 266.63 | 63.452 | 0.0374 | 213.3 |

Which stiffness do you mean? At the floor of the valley the bond is a little stiffer than the first step says, because the first step is already shorter than a perfect one (@sec:shk-shorter-steps).

| Stiffness, N/m | $\ce{HCl}$ | $\ce{CO}$ | $\ce{N2}$ | $\ce{O2}$ | $\ce{I2}$ |
| --- | --: | --: | --: | --: | --: |
| at the floor, from $\tilde\omega_\mathrm{e}$ | 516 | 1902 | 2295 | 1177 | 172 |
| from the first step | 480 | 1856 | 2239 | 1141 | 170 |

The fit of the measured band above gives 481 for $\ce{HCl}$ and not 480. The two sources differ by less than 1 cm⁻¹, and this is what remains of it. At 298 K the fullest level is $J$ = 3 in $\ce{HCl}$, 7 in $\ce{CO}$ and 52 in $\ce{I2}$.

## Dances of small molecules {#sec:p5-table-dances}

Places of the first steps in the gas, in cm⁻¹ [@nistwatervib2026; @nistco2vib2026; @shimanouchi1972; @nistvibtables2026; @nistmethanevib2026]. The columns have the names that are usual for stretching in step, bending, and stretching against each other.

| | In step | Bend | Against each other |
| :-- | :------------- | :------------- | :------------- |
| $\ce{H2O}$ | 3657 | 1595 | 3756 |
| $\ce{D2O}$ | 2671 | 1178 | 2788 |
| $\ce{CO2}$ | the pair 1285 and 1388, in Raman light only | 667.4, two dances | 2349 |
| $\ce{NH3}$ | 3337 | the umbrella, 932.5 and 968.3 above the lowest level | 3444, two dances |
| $\ce{CH4}$ | not in infrared light | 1306, three dances | 3019, three dances |

This is no full list. Ammonia and methane have one more bend each, and that of methane does not show in infrared light. What the bands of the five gases of Chapter 14 look like stands in @sec:unk-one-table.

## How long and how wide {#sec:p5-table-widths}

A life and the width that it gives, computed from @eq:wid-life:

| Life | 10 fs | 1 ps | 100 ps | 10 ns | 25 ms |
| --- | --: | --: | --: | --: | --: |
| Width, cm⁻¹ | 531 | 5.31 | 0.0531 | 0.00053 | 2 × 10⁻¹⁰ |

The width that comes from motion at 298 K, computed from @eq:wid-doppler:

| Line | Width |
| --- | --: |
| $\ce{CO}$, turning, 115.27 GHz | 0.27 MHz |
| $\ce{CO2}$, bend, 667 cm⁻¹ | 0.0012 cm⁻¹ |
| $\ce{CO}$, shaking, 2143 cm⁻¹ | 0.0050 cm⁻¹ |
| $\ce{HCl}$, shaking, 2886 cm⁻¹ | 0.0060 cm⁻¹ |

And the width that comes from meetings: 0.130 cm⁻¹ for one line of $\ce{CO}$ at normal pressure, the line R(7) of the band from $v$ = 0 to 3, measured [@swann2002]. In the air of a room meetings win for each infrared line of a small molecule in these tables, and by far. A shaking $\ce{HCl}$ that nobody meets lives about 26 ms, computed from a transition dipole of 0.072 D with @eq:jmp-life. So its own width can be forgotten.

## Which spectrum for which question? {#sec:p5-table-which}

| You want to know | Look at | Read |
| :---------------------- | :---------------------------- | :---------------- |
| how long a bond is | the turning lines, or the teeth of a shaking band | @sec:rgd-tooth-to-length |
| how long, when there is no dipole | the turning lines in Raman light | @sec:ram-teeth-nitrogen |
| how stiff a bond is | the first step of the shaking | @sec:shk-stiffness |
| how much a bond can bear | the row of steps up to its end | @sec:fcp-shrinking-steps |
| which atom has which isotope | the twins beside the lines | @sec:hcl-use-of-twins |
| whether a molecule is straight | the hole or the needle in its bands | @sec:hcl-needle-rule |
| whether it has a centre | infrared and Raman light, side by side | @sec:ram-partners |
| how warm a gas is | the hill of the lines, by areas | @sec:hcl-area |
| how long an excited state lives | the width, when nothing else widens the line | @sec:wid-read-a-life |
| how strongly an orbital holds its electron | the energy of the electron that leaves | @sec:pes-two-drawings |
| what an electron did for the bond | the length of the row of bands | @sec:pes-job |
| how much gas there is | the area of a thin band, never the depth of a black one | @sec:unk-area |
| what a gas is | all of this, in a fixed order, with two witnesses | @sec:unk-order |

## All the laws {#sec:p5-table-laws}

Here are the laws of the volume, in the order of the chapters. Each line says in short words what the law is for and where it ends. The exact words stand at the law itself.

| Law | In short | It ends where |
| :---------------- | :---------------------------------- | :---------------------------- |
| @law:wlt-energy-must-fit | a photon is taken when its energy is the difference of two states | light so strong that two photons come together |
| @law:jmp-rate-goes-with-the-square | the rate goes with the square of the transition dipole | strong light |
| @prop:jmp-parity | light joins an even state with an odd one | a molecule without a centre |
| @prop:jmp-spring | one step at a time | real bonds, which allow weak larger steps |
| @prop:jmp-stick | $J$ changes by one, and only with a dipole | a weak strip from other sources, as in oxygen |
| @prop:jmp-spin | the spin stays | heavy atoms |
| @law:rgd-lines | teeth at equal distances $2\tilde B$ | a bond that stretches |
| @law:rgd-stretching | the teeth come closer at high $J$ | still higher $J$, where one more constant is needed |
| @law:shk-fundamental | one strong line, from stiffness and mass | a real bond, whose first step is a little too short |
| @law:shk-two-constants | all lines from the lowest state, from two constants | high steps, near the end of the ladder |
| @law:hcl-branches | two branches, one on each side of the middle | high $J$, where the bond stretches |
| @law:hcl-same-upper | the lower state by itself | high $J$, where the bond stretches |
| @law:hcl-same-lower | the upper state by itself | high $J$, where the bond stretches |
| @law:hcl-needle | a needle when the dipole swings across the axis | bent molecules, which have one in nearly all bands |
| @law:nmd-count | $3N - 6$ dances, or $3N - 5$ | none, it is a count |
| @law:nmd-secular | dances from springs and masses | large swings |
| @law:nmd-two-that-meet | two levels push each other apart | a third level near them |
| @law:ram-cloud-must-change | Raman light needs a cloud that changes | light that the molecule absorbs |
| @prop:ram-two-sides | the two sides give the temperature | a sample that absorbs, or has two temperatures |
| @law:ram-steps-of-two | $J$ changes by two | a molecule that cannot turn freely |
| @law:ram-turning-lines | teeth at distances $4\tilde B$ | a bond that stretches |
| @law:ram-partners | with a centre, no dance shows in both | a liquid, where neighbours disturb the centre |
| @mod:fcp-straight-up | the nuclei stay while the electron jumps | a jump whose strength changes with the length |
| @law:fcp-overlap | the strength goes with the square of the overlap | a jump whose strength changes with the length |
| @law:fcp-sum-is-one | the weights of a row add up to one | none, if states above the end count too |
| @law:fcp-poisson | the weights of two equal springs | springs of different stiffness |
| @law:fcp-end-of-the-ladder | the last step and the depth from a straight line | steps that leave the line near the end |
| @law:cfl-missing-light | the colour is the light that is left | things that send out light themselves |
| @prop:cfl-gap-stays | a long chain of unequal bonds keeps a gap | equal bonds |
| @law:cfl-short-waves-scatter-more | blue is thrown about more than red | grains as large as a wave |
| @law:wid-swing-lives-twice | the swing lives twice as long as the energy | meetings, which disturb the swing |
| @law:wid-life-and-width | a short life gives a wide line | a second reason for the width |
| @law:wid-doppler | the width from motion | a gas that streams, or has two temperatures |
| @law:wid-pressure | the width grows in step with the pressure | another temperature needs other numbers |
| @law:pes-balance | where the energy of the photon goes | a molecule that was not at rest before |
| @law:pes-length-of-the-row | a long row means a bond that changed | |
| @law:pes-minus-the-level | the price is about minus the level | levels closer than about 1 eV, and molecules with single electrons |
| @law:ftr-one-colour | one colour gives one slow wave | |
| @law:ftr-sum-of-waves | the raw signal is a sum of waves | |
| @law:ftr-back | the same sum leads back to the colours | |
| @law:ftr-points-per-wave | at least two readings for each wave | light above the limit, if no filter stops it |
| @law:ftr-way-and-lines | a long way separates close lines | |
| @law:ftr-root-of-the-scans | four times the scans, half the noise | noise that repeats from scan to scan |
| @law:sky-planck | the light of a warm black body | a body that lets light through or sends it back |
| @law:sky-light-leaves-from-depth-one | light leaves from optical depth one | colours in which the ground is seen |
| @law:sky-wings-and-logarithm | each doubling adds the same piece | a band whose wings do not fall evenly |
| @law:sky-doppler | the shift tells the speed along the line of sight | speeds near that of light |
| @law:unk-order-of-questions | six questions in a fixed order | |
| @law:unk-two-witnesses | a name needs two witnesses | |
| @law:unk-name-the-library | the best match is the best one *in this library* | |

An empty place on the right means that we know of no case in this book where you must be careful. It does not mean that there is none.

## How we draw a spectrum {#sec:p5-table-drawing}

The programs that draw the pictures follow five rules, and you can hold any other book against them.

1. The place of a line is computed with more figures than the picture can show.
2. The strength of a line is a product: the crowd in the lower state, the share of the directions, the square of the transition dipole and the wavenumber. A picture that leaves one out says so.
3. A sharp line gets the width of the machine. The caption names the machine or the width.
4. A measured record is never made smoother. The caption says what was cut or divided.
5. Heights are drawn against the tallest line, unless the axis has a unit.
