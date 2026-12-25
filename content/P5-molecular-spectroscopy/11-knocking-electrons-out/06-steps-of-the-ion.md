---
title: The steps of the ion
---

*A data lab.* You need this page, a pencil, squared paper and a calculator, and about 50 minutes. No person has done the lab yet.

**The question.** The bands of nitrogen in this chapter are calculated from a table with constants of the ion. Can you do this yourself? And can you test the result with light that nobody made for this purpose?

::: lab lab:pes-steps-of-the-ion (The steps of the ion) {kind=data data=nitrogen-ion}

The table has the ion $\ce{N2+}$ in three states [@huberherzberg2026]. The first number is the distance of the lowest vibration from the lowest vibration of the first state. We computed it from the constants of the source. The first three numbers in a row are wavenumbers in cm⁻¹.

| State of the ion | first line lies higher by | $\tilde\omega_\mathrm{e}$ | $\tilde\omega_\mathrm{e}x_\mathrm{e}$ | length, pm |
| ------ | -------- | -------- | ------ | ------ |
| X | 0 | 2207.0 | 16.10 | 111.64 |
| A | 9015.6 | 1903.7 | 15.02 | 117.49 |
| B | 25566.1 | 2419.8 | 23.19 | 107.42 |

The molecule has 2358.6 and 14.32 cm⁻¹ and the length 109.77 pm. Its first electron costs 15.581 eV, which leads to the first line of X. And 8065.5 cm⁻¹ are 1 eV.

1. *Guess first.* Look only at the lengths. Which band will be a long row? In which band will the steps be larger than in the molecule?
2. *The steps.* The state with $v$ steps lies above the first line by
$$ \tilde\omega_\mathrm{e}\,v - \tilde\omega_\mathrm{e}x_\mathrm{e}\,v(v+1). $$ {#eq:pes-steps}
Compute this for $v$ = 1, 2 and 3 in the state X. Then do the same for A and B.
3. *The places.* Add the number of the first column, divide by 8065.5 and add 15.581. You get twelve places in eV. Write them to three decimals.
4. *Draw.* Take an axis from 15 to 20 eV, 3 cm for 1 eV, and draw a line at each place. For the heights use @eq:pes-simple-sum with $\bar v$ = 0.08, 1.32 and 0.14, or give all lines the same height.
5. *The jobs.* Compare the first step of each band with the first step of the molecule. Write beside each band what its electron did.
6. *A test from the sky.* An ion in the state B can fall to the state X and give the difference away as light. Take the first line of B and the *second* line of X. Which wavelength has this light? Use 1239.84 eV nm.

:::

::: figure fig:pes-data-lines {fig=p5-11-data-lines-of-n2-plus width=1}
The twelve lines of the lab with their steps. All places are calculated from the constants of the source [@huberherzberg2026].
:::

## Compare {#sec:pes-steps-compare}

*The places,* in eV:

| $v$ | X | A | B |
| ------ | -------- | -------- | -------- |
| 0 | 15.581 | 16.699 | 18.751 |
| 1 | 15.851 | 16.931 | 19.045 |
| 2 | 16.116 | 17.160 | 19.334 |
| 3 | 16.378 | 17.385 | 19.616 |

Your last digit can differ by one.

*The steps* are 270, 232 and 294 meV at the beginning, and 262, 225 and 282 meV between the third and the fourth line. So they get smaller, as in every real bond. The molecule has 289 meV.

*The jobs.* The state X has a slightly softer spring: a weakly bonding electron left. The state A has a much softer spring: a bonding electron left. The state B has a slightly stiffer spring than the molecule: the electron worked against the bond.

*The test from the sky.* The difference is $18.751 - 15.851 = 2.900$ eV, and this is light of 427.5 nm. Nitrogen and its ion shine in the aurora, the light of the far north and south, and the strongest blue line there lies at 428 nm [@wikipediaaurora2026]. No laboratory made this light. Particles from space hit the air, and the ion gives the same difference.

## How good is the simple sum? {#sec:pes-how-good}

Here are the shares of the second band in three ways. The second row takes two unequal springs whose steps get smaller, and we solved it with a computer.

| Line | 1 | 2 | 3 | 4 | 5 | 6 |
| ------------------------ | ---- | ---- | ---- | ---- | ---- | ---- |
| simple sum, % | 27 | 35 | 23 | 10 | 3 | 1 |
| two unequal valleys, % | 26 | 32 | 22 | 12 | 5 | 2 |

The simple sum gets the shape of the row and misses some lines by a few percent. It puts too little into the far end, because the valley of the ion is softer on its long side.

**What this lab does not show.** You computed places from constants, and other people had found the constants from light. So the agreement with the drawn spectrum of this chapter is no surprise: it was drawn from the same table. The only independent test here is the light of 428 nm. The heights were not compared with a measurement. In a measured spectrum they also depend a little on the colour of the lamp.

## Change one thing {#sec:pes-steps-change}

- *A heavier twin.* Nitrogen with two atoms of mass 15 has a reduced mass that is 1.071 times as large. What happens to the steps, and what to the lengths?
- *One line only.* Somebody gives you the first line of each band and no second one. Which of your answers in step 5 can you still give?
