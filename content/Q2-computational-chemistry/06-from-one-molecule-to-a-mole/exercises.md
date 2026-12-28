---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. The temperature is 298.15 K and the pressure is 1 bar, unless a problem says otherwise. Take $R = \qty{8.3145}{J/(mol K)}$, $RT = \qty{2.479}{kJ/mol}$, 207.22 cm⁻¹ for $kT/hc$, and 0.0119627 kJ/mol for 1 cm⁻¹. All problems are work with numbers, and nobody needs a substance for them.

## First steps

::: exercise exr:ens-zero-water {level=1 kind=computation}
The measured harmonic waves of water are 3832, 1649 and 3943 cm⁻¹. The measured bands are 3657, 1595 and 3756 cm⁻¹ [@cccbdb2022; @cccbdbfundamentals2022].

- *(a)* Compute the zero-point energy from the harmonic waves, in kJ/mol.
- *(b)* Compute it from the bands.
- *(c)* A program that takes $\tfrac12hc\sum\tilde\nu$ from its harmonic waves gives a number near (a), even if its method is perfect. The true zero-point energy lies between (a) and (b). At most how wrong is the program?
:::

::: exercise exr:ens-larger-entropy {level=1 kind=context}
Do not compute. For each pair say which gas has the larger entropy, and which of the three parts decides.

- *(a)* Nitrogen or carbon monoxide.
- *(b)* Neon or argon.
- *(c)* Methane or ethane.
- *(d)* Water at 298 K or water vapour at 1000 K, both as a gas at 1 bar.
:::

::: exercise exr:ens-neon-argon {level=1 kind=estimation}
An atom only flies. Neon has the mass 20.18 u and argon 39.95 u.

- *(a)* Guess first: is the entropy of argon 1 %, 5 % or 50 % larger than that of neon?
- *(b)* Compute both with @eq:ens-fly-handy.
- *(c)* The tables have 146.33 and 154.85 J/(mol K) [@cox1989]. What has quantum chemistry to do with these numbers?
:::

::: exercise exr:ens-one-litre {level=1 kind=derivation}
Many programs give $G$ at 1 bar, and you want it at 1 mol/L.

- *(a)* Show that the step is $RT\ln(RTc/p)$ with $c = \qty{1}{mol/L}$ and $p = \qty{1}{bar}$.
- *(b)* Compute it at 298.15 K and at 400 K.
- *(c)* A student says: "The step grows with $T$ because the factor $RT$ grows." Is this all?
:::

## Two ideas at once

::: figure fig:ens-problem-ammonia-flat {fig=q2-06-problem-ammonia-flat width=1}
@@caption problem-ammonia-flat@@
:::

::: exercise exr:ens-ammonia-flat {level=2 kind=derivation}
Ammonia can turn inside out like an umbrella. On the way it is flat. @fig:ens-problem-ammonia-flat has the waves of the molecule and of the flat form.

- *(a)* How many turns bring back the same picture for the bent form, and how many for the flat one? Count the turns that show the other face, too.
- *(b)* By how much does this change the entropy of turning, and $G$?
- *(c)* Which wave of the flat form is left out of the sums, and what is it?
- *(d)* Compute the zero-point energies of both forms. Is the hill between the two valleys higher or lower with them than without?
:::

::: exercise exr:ens-three-temperatures {level=2 kind=computation}
@@exercise three-temperatures@@
:::

::: exercise exr:ens-sign-of-state {level=2 kind=derivation views=true}
In a gas $\ce{A + B -> C}$.

- *Pictures:* draw ten A and ten B in a box of 24.79 litres, and again in a box of one litre. In which box do an A and a B meet more often?
- *Symbols:* write $\Delta G$ at 1 mol/L with $\Delta G$ at 1 bar. Use @eq:ens-litre for each of the three gases.
- *Curve:* sketch $G$ of the free pair and of C against $\ln(1/V)$ from 24.79 litres to one litre. Which line is steeper, and why?
- *(d)* All three ways must give one sign. If they do not, find the error.
:::

::: exercise exr:ens-odd-wave {level=2 kind=data}
Someone copies the nine waves of methane from a table by hand and writes, in cm⁻¹:

2917, 1534, 1534, 3019, 3019, 3019, 1306, 1306, 130.6

- *(a)* Find the error. Which two things in the list made you see it?
- *(b)* What does the wrong wave do to the zero-point energy?
- *(c)* What does it do to $TS$? Use @eq:ens-shake.
- *(d)* Together with the heat of the wave, which is 1.8 kJ/mol, how wrong is $G$? Would a constant for a reaction of methane still be of use?

The right waves are those of @cccbdbfundamentals2022.
:::

::: figure fig:ens-problem-heavy {fig=q2-06-problem-heavy-hydrogen width=1}
The measured harmonic curve of $\ce{H2}$ with the lowest level of light hydrogen, 26.3 kJ/mol above the bottom [@huberherzberg2026]. The level of heavy hydrogen $\ce{D2}$ belongs into the same curve.
:::

::: exercise exr:ens-heavy-hydrogen {level=2 kind=computation}
The harmonic wave of $\ce{H2}$ is 4401.2 cm⁻¹. The atoms have the masses 1.00783 u for H and 2.01410 u for D.

- *(a)* Compute the wave of $\ce{D2}$ from the same curvature, and its zero-point energy.
- *(b)* Which bond needs more energy to break at 0 K, and by how much? Use @fig:ens-problem-heavy.
- *(c)* Do the same for HD. For $\ce{H2 + D2 -> 2 HD}$, what is $\Delta E$, and what is $\Delta E_0$?
- *(d)* A program has the Hessian of $\ce{H2}$ in a file. What does it need for $\ce{D2}$, and what does it not need?
:::

::: exercise exr:ens-with-its-error {level=2 kind=data}
@@exercise with-its-error@@
:::

## A long evening

::: exercise exr:ens-spring-limit {level=3 kind=derivation}
Let $x = hc\tilde\nu/(kT)$.

- *(a)* Show that $S_\mathrm{shake}/R$ goes to $1 - \ln x$ when $x$ becomes small.
- *(b)* How good is this at 100 cm⁻¹ and 298.15 K? Compare with @ex:ens-soft.
- *(c)* What does a wave of zero mean for a real molecule? Name two things that a part of a molecule can do when nothing pulls it back.
- *(d)* A mole of springs with $\tilde\nu = 0$ would have an endless entropy. Why does no gas have one?
:::

::: exercise exr:ens-methyl-group {level=3 kind=data}
We solved the turn of one $\ce{CH3}$ group of ethane in its measured curve [@cccbdbrotation2022]. The levels, counted from the lowest one, are these. Levels that lie within a few cm⁻¹ of each other stand together.

| level in cm⁻¹ | 0 | 288 | 545 | 750 | 781 | 884 | 959 | 1101 | 1270 | 1466 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| number of states | 3 | 3 | 3 | 2 | 1 | 1 | 2 | 2 | 2 | 2 |

- *(a)* Compute the sum over states at 298.15 K. Divide it by 3, because a third of a turn brings back the same picture.
- *(b)* Compute the entropy, $S = R(\ln q + \langle E\rangle/kT)$.
- *(c)* Compare with a spring of 289 cm⁻¹, 6.19 J/(mol K), and with the free turn, 12.09 J/(mol K). What does the choice cost in $TS$?
- *(d)* The hill is 1024 cm⁻¹ high. Where in the table do you see it?
:::

::: exercise exr:ens-hidden-error {level=3 kind=derivation views=true}
A computed constant of $\ce{A <=> B}$ agrees with the measured one at 500 K, to the last digit. Yet $\Delta E$ is 6.0 kJ/mol too high.

- *Symbols:* which error must $\Delta S$ have? Take it as the same at all temperatures.
- *Curve:* draw $\delta(T)$ of @eq:ens-misfit from 300 to 1000 K. Where does it cross zero?
- *Pictures:* draw the two staircases, the computed and the true one, at 500 K. Which step hides the error of the first?
- *(d)* By which factor is the constant wrong at 300 K and at 1000 K?
- *(e)* A paper tests its method against one constant at one temperature. What do you say as a reader of the draft?
:::

::: exercise exr:ens-methods-paragraph {level=3 kind=context}
This paragraph is invented. No paper has it.

"Structures were optimized with B3LYP/6-31G\*. Harmonic frequencies were computed with HF/6-31G\* on these structures, and all structures were found to be minima. Gibbs energies were obtained from PBE0/def2-TZVP energies with thermal corrections at room temperature. Low frequencies were treated with a quasi harmonic correction. The binding of the two molecules is favourable by 3.1 kcal/mol."

- *(a)* One sentence breaks a rule of this chapter. Which one, and what goes wrong?
- *(b)* Find four numbers or words that are missing and that you need to repeat the work.
- *(c)* For two molecules that become one, by how much can the last number change with the standard state?
- *(d)* Write the paragraph again so that a stranger can repeat it. You may invent the missing facts.
:::

::: exercise exr:ens-water-pair {level=3 kind=estimation}
@@exercise water-pair@@
:::
