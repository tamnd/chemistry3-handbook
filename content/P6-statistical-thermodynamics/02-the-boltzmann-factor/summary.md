---
title: Summary
---

@fig:bol-summary has the chapter in one drawing. Tell it to somebody in three sentences: what the molecule takes, what the store loses, and why it is the same share each time.

::: figure fig:bol-summary {fig=p6-02-summary-one-step-one-share width=1}
One step, one share, one temperature. The molecule climbs, and with each unit of energy the store keeps the same share of its ways.
:::

- *Fair to the ways.* A blind rule makes all ways equally frequent. In most ways the energy is shared unevenly (@sec:bol-doors).
- *The store decides.* A molecule is low so often because the store then has more ways (@law:bol-store).
- *One share for one unit.* A large store keeps the same share of its ways for each unit of energy, whatever the steps of the molecule are (@sec:bol-one-unit).
- *Temperature.* It says how large this share is. Hot stores lose little, and cold ones lose much (@def:bol-temperature).
- *Two roads.* The distribution with the most ways has the same factor (@der:bol-two-moves, @der:bol-one-lift).
- *A thermometer.* Two numbers and one gap give a temperature, and a third number tests it (@eq:bol-read-t).
- *Limits.* A large store, a sample at rest, an energy that belongs to the thing you ask about, and few molecules for many states (@fig:bol-when-may-i).

## The formulas and their limits

| Formula | Number | It holds when |
| -------------------------------- | ------------ | ------------------------------ |
| $p_i \propto W_\text{store}(E-\varepsilon_i)$ | @law:bol-store | always, for one state of a thing in a closed whole |
| $\frac{1}{kT} = \frac{\partial\ln W}{\partial U}$ | @eq:bol-temperature | fixed volume, a large body |
| $p_i \propto \mathrm{e}^{-\varepsilon_i/(kT)}$ | @eq:bol-factor | large store at rest, single states |
| $\frac{n_j}{n_i} = \mathrm{e}^{-(\varepsilon_j-\varepsilon_i)/(kT)}$ | @eq:bol-ratio | the same; count each state of a level |
| $n_1^2 = n_0n_2$ | @eq:bol-two-moves | the top for three equal steps, many molecules |
| $T = \frac{\varepsilon_j-\varepsilon_i}{k\ln(n_i/n_j)}$ | @eq:bol-read-t | a sample that has a temperature |

Numbers worth knowing by heart. At a gap of $kT$ there are 37 % left, at 0.7 $kT$ a half, and at 4.6 $kT$ one in a hundred. At 25 °C $RT$ is 2.48 kJ/mol.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $\varepsilon$, $\varepsilon_i$ | energy of a state of one molecule, J | @law:bol-store |
| $p_i$ | share of state $i$, the chance to find a molecule there | @law:bol-store |
| $n_i$ | number of molecules in state $i$ | @eq:bol-ratio |
| $W$, $W_\text{store}$ | number of ways of a crowd, of the store | @law:bol-store |
| $E$, $U$ | energy of the whole; internal energy, J | @eq:bol-temperature |
| $x$ | share that is left after one unit of energy | @sec:bol-one-unit |
| $k$, $R$ | constant of Boltzmann, J/K; gas constant, J/(K mol) | @eq:bol-factor |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. The game is fair. Why do some players have nothing? (@sec:bol-three-players)
2. A molecule has the levels 0, 1 and 3. What is the same for the two steps? (@sec:bol-one-unit)
3. Who loses ways when a molecule goes up, and how large is the loss? (@sec:bol-store-of-five)
4. Two bodies have the same temperature and different energies. What is equal? (@sec:bol-temperature)
5. How do you test if a distribution is the one with the most ways? (@sec:bol-two-moves)
6. Two levels give 344 K. What do you need before you believe it? (@sec:bol-not-at-rest)
