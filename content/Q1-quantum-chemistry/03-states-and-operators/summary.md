---
title: Summary
---

@fig:ope-summary-states goes round a state with four questions. Can you put one box of this chapter to each of them?

::: figure fig:ope-summary-states {fig=q1-03-summary-states width=1}
A state in the middle, and what you can do with it: send it through an operator, take an average, split it into shares, let the time run.
:::

- *One dot, many dots.* A function gives the chance of each result and says nothing about the next one (@sec:ope-one-dot).
- *Average and spread.* Each value times its chance, and add. The average may lie where nobody is ever found (@ex:ope-average-of-two). The spread belongs to the state and not to the instrument (@def:ope-spread).
- *Operator.* A machine that makes a function from a function. Its own functions are only stretched, and the stretch is a possible result (@def:ope-eigenfunction). An operator is a matrix with endlessly many rows (@sec:ope-many-rows).
- *Right angles.* Two states of different energy have a product with the area zero (@der:ope-orthogonal).
- *Waves that travel.* A flat square needs two numbers at each place, so one complex number. The turn along the line is the momentum (@law:ope-momentum), and the turn in time is the energy (@law:ope-time).
- *Standing still.* In a state of one energy all hands turn together, and no cloud moves (@sec:ope-stands-still).
- *Sums.* With two energies the cloud swings, once in $h/(E_2 - E_1)$ (@der:ope-swing). One measurement gives one of the levels, with the chance $\lvert c_j\rvert^2$ (@law:ope-shares).
- *Not sharp together.* The order of $\hat x$ and $\hat p$ matters, so no state has both sharp (@def:ope-commutator). The product of the spreads is never below $\hbar/2$ (@law:ope-uncertainty).
- *The page.* Six rules, and the sixth comes in Chapter 6 (@sec:ope-page).

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------------- | ------------ | ------------------------------ |
| $\langle A\rangle = \int\psi^*\hat A\psi\,\mathrm{d}x$ | @eq:ope-average | $\psi$ is normalized |
| $\Delta x = L\sqrt{\frac{1}{12} - \frac{1}{2\pi^2j^2}}$ | @eq:ope-spread-of-box | level $j$ of a flat box |
| $\hat A\psi = a\psi$ | @eq:ope-eigen | only for the own functions of $\hat A$ |
| $\hat p = -\mathrm{i}\hbar\,\frac{\mathrm{d}}{\mathrm{d}x}$ | @eq:ope-momentum | one direction |
| $\mathrm{i}\hbar\,\frac{\partial\Psi}{\partial t} = \hat H\Psi$ | @eq:ope-time | between measurements, slow against light |
| $t_\mathrm{s} = \frac{h}{E_2 - E_1}$ | @eq:ope-swing-time | a sum of two levels |
| $c_j = \int\psi_j\psi\,\mathrm{d}x$ | @eq:ope-share | real functions; else with a star on $\psi_j$ |
| $P_j = \lvert c_j\rvert^2$ | @eq:ope-chance-of-result | one state for each result |
| $\Delta x\,\Delta p \ge \frac{\hbar}{2}$ | @eq:ope-uncertainty | each state, same direction |

Three numbers are worth knowing by heart: $\hbar^2/2m_\mathrm{e} = 0.0381$ eV nm², a hand of 1 eV turns once in 4.14 fs, and level 1 of any box has the product 0.568 $\hbar$.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\psi$, $\Psi$ | a function of the place; a function of place and time | @eq:ope-running-in-time |
| $\langle A\rangle$ | average of a quantity in a state | @def:ope-average |
| $\Delta x$, $\Delta p$ | spread of the place, nm; of the momentum, kg m/s | @def:ope-spread |
| $\hat H$, $\hat T$, $\hat V$, $\hat x$, $\hat p$ | operators of energy, energy of motion, potential energy, place and momentum | @fig:ope-table-of-operators |
| $k$ | wave number, $2\pi/\lambda$, 1/nm | @eq:ope-running |
| $\omega$ | speed of a hand, $E/\hbar$, 1/s | @eq:ope-running-in-time |
| $\psi^*$ | the function with −i in place of i | @eq:ope-square-with-star |
| $c_j$ | share of state $j$ in a sum | @eq:ope-share |
| $t_\mathrm{s}$ | time of one swing, fs | @eq:ope-swing-time |
| $[\hat A, \hat B]$ | difference of the two orders | @def:ope-commutator |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. In which level of a box is the average place a place where the electron is never found? (@sec:ope-average-of-nowhere)
2. How do you test whether a function belongs to an operator? (@sec:ope-four-functions)
3. Why can a wave with plain numbers not travel? (@sec:ope-sine-will-not-do)
4. What must be in a state so that its cloud moves? (@sec:ope-two-hands)
5. A state is level 1 to 99 %. What does one measurement of its energy give? (@sec:ope-one-energy)
6. Why does a better instrument not help against the uncertainty relation? (@sec:ope-not-the-instrument)
