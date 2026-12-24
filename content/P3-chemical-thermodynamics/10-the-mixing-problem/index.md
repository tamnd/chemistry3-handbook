---
title: The Mixing Problem
---

::: figure fig:mix-opening {fig=p3-10-opening-cap width=1}
The same bottle before and after the cap comes off. A drawing, not a photograph. The liquid on the right is the liquid on the left, one second later.
:::

A bottle of sparkling water stands on the table, and its cap is closed. Hold it in front of a lamp or a bright wall, never towards the sun. The water is clear, with no bubble in it, and it can stand like this for months. Now the cap turns. There is a hiss, and in the next second bubbles rise from everywhere (@fig:mix-opening).

Nobody touched the water. Nobody warmed it, and nothing was added. The liquid after the hiss is the same liquid as before, with the same carbon dioxide in it. Yet before, the gas was content to stay in the water for months, and now it leaves in a hurry. So the reason is not in the liquid. What changed?

The hiss is the answer in short: some gas left the space under the cap. But why should molecules in the water care about gas that is somewhere else? And how much of the gas must leave before the water is calm again? For that you need a number for the push of a substance *inside* a mixture, and this number is what the chapter is about.

Chapter 7 gave you this push for a gas: the chemical potential $\mu$, with a logarithm of the pressure in it. For a liquid mixture there is no pressure of one substance to look up. A trick helps. Let the liquid stand in balance with its own vapour, and then the push of each substance is the same in both. The vapour is a gas, and there you can read it. So a pressure gauge measures what a molecule feels in a crowd of others.

With this trick you will meet two simple laws, and you will see each of them fail. Then you will measure how far a mixture is from each law, with numbers that a chemist in Leipzig wrote down in 1900. At the end the same numbers tell you which liquids refuse to mix, and which mixture boils like a single substance.

## Goals

After this chapter you can:

- compute the pressure and the composition of the vapour over an ideal mixture, and say how a stranger in a liquid lowers its vapour pressure;
- compute how much of a gas goes into water at a given pressure, at 5 °C and at 25 °C;
- write $\mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln a_\mathrm{B}$ for a solvent, a solute, a gas and a solid, and say from which line you measure;
- get activities and activity coefficients from measured vapour, and test them without a second experiment;
- say from the curve of $G$ whether two liquids mix, and find the mixture that boils away unchanged.

## Are you ready?

1. A mixture has 1 mol of chloroform and 3 mol of acetone. What is the mole fraction of chloroform?
2. A gas is pressed from 1 bar to 2 bar at 298 K. By how much does its chemical potential rise? Chapter 7 has the formula.
3. In a mixture of two substances A and B at constant temperature and pressure, the composition changes a little and $\mu_\mathrm{A}$ falls. What can you say about $\mu_\mathrm{B}$?
4. Water at 25 °C stands in a closed glass with nothing above it except its own vapour. The pressure is 3.17 kPa. You make the space above the water twice as large and wait. What is the pressure now?

The answers are: 0.25; $RT\ln 2 = 1.72$ kJ/mol; it rises; still 3.17 kPa, because more water evaporates.

If the second or the third one gave you trouble, here is what you need from Chapter 7.

- The chemical potential $\mu_\mathrm{B}$ is the price of one more mole of B: the slope of the Gibbs energy when a little B is added and all else is kept. Matter goes to where its $\mu$ is lower. When $\mu_\mathrm{B}$ is equal in two places, there is no net change.
- For an ideal gas $\mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln(p_\mathrm{B}/p^\circ)$, where $p_\mathrm{B}$ is the pressure of B in the gas and $p^\circ$ is \const{p_std}.
- At constant temperature and pressure the prices of two substances are coupled by the law of Gibbs and Duhem: $x_\mathrm{A}\,\mathrm{d}\mu_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\mu_\mathrm{B} = 0$. When one price falls, the other rises.

The fourth one is the vapour pressure of a liquid (Chapter 9). It depends on the temperature and not on the size of the glass.

## Predict

At 35 °C chloroform has a vapour pressure of 293 mmHg, and acetone has 344. The old unit is the height of a column of mercury: 1 mmHg is 133.3 Pa. You mix the two so that half of the molecules are chloroform and half are acetone. What will the pressure over the mixture be: about 319 mmHg, in the middle? More? Less?

Do this on paper only. Chloroform is a poison, and the vapour of acetone, which is in many nail polish removers, catches fire easily. Nobody mixes them at home.

Write down your answer and a reason. @sec:mix-first-test has the measured value.
