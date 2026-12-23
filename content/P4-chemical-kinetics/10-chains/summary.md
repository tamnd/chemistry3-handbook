---
title: Summary
---

A table that nobody could explain, five steps that explain it, and one letter that decides between rest and runaway. @fig:whl-summary has all of it on one page.

::: figure fig:whl-summary {fig=p4-10-summary-chain-kinetics width=1}
A chain on one page. The start brings carriers, the turn makes the product, the brake turns back, the end takes carriers away, and a branch makes more of them.
:::

- *The law.* Hydrogen and bromine follow $r = k[\mathrm{H_2}][\mathrm{Br_2}]^{1/2}$ at the start, and then the product divides the rate (@law:whl-1907). More bromine loosens this brake.
- *The wheel.* A bromine atom makes a hydrogen atom, and this makes a bromine atom again. One turn gives two molecules of product, and the carrier is still there. Count the carriers to name a step.
- *The derivation.* Two hidden atoms, two balances. The root comes from a start and an end in pairs. The sum under the line comes from the choice of the hydrogen atom (@der:whl-1907).
- *The constants.* The 10 is a ratio of two rate constants. The 175 kJ/mol are half a bond plus one barrier.
- *The length.* The chain length is turns for each start, about two hundred in 1907. With ends in pairs the rate goes with the root of the light, and a brighter lamp makes shorter chains (@law:whl-square-root-of-light).
- *Brakes.* A trace of an inhibitor is enough, because each carrier that it takes costs a whole chain. It is used up, so the reaction waits and then runs. The wait counts the starts.
- *Branches.* If branches win over ends, no level is left and the number of carriers runs away (@law:whl-growth). At $\varphi$ = 0 is the border.
- *The lab.* The tables of 1907 give the orders, the brake and the 175. They do not give the steps (@lab:whl-the-tables-of-1907).

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $r = \frac{k[\mathrm{H_2}][\mathrm{Br_2}]^{1/2}}{1 + [\mathrm{HBr}]/(10[\mathrm{Br_2}])}$ | @eq:whl-1907 | gas, in the dark, about 225 to 301 °C |
| $k = k_2(k_1/k_{-1})^{1/2}$ | @eq:whl-constants | five steps, both atoms in a steady state |
| $N_\mathrm{c} = r/r_\mathrm{i}$ | @eq:whl-chain-length | a steady state |
| $r \propto \sqrt{I}$ | @eq:whl-root-light | light starts it, and two carriers make an end |
| $t_\mathrm{wait} = [\mathrm{In}]_0/(2r_\mathrm{i})$ | @eq:whl-wait | two carriers for a start, one inhibitor for each carrier |
| $n = \frac{\sigma}{\varphi}(e^{\varphi t} - 1)$ | @eq:whl-growth | $\varphi$ and $\sigma$ stay constant, so not for long |

The first line was found from measurements. The second to the fifth follow from a list of steps, and they are as good as the list. The last one is a model, and in a real gas its two numbers change while the reaction runs.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $a$, $b$, $x$ | hydrogen and bromine at the start, and what has reacted, in mol for 22.42 L | @sec:the-strange-law |
| $k_1$, $k_{-1}$ | constants of the start and the end, with a third partner M | @sec:the-wheel |
| $k_2$, $k_3$, $k_{-2}$ | constants of the turn and of the brake, L/(mol s) | @sec:the-wheel |
| $K$ | equilibrium constant of $\ce{Br2 <=> 2Br}$, mol/L | @sec:the-steady-state-solves-it |
| $N_\mathrm{c}$ | chain length, no unit | @sec:turns-for-each-start |
| $r_\mathrm{i}$ | rate of the starts, mol/(L s) | @sec:turns-for-each-start |
| $I$, $k_\mathrm{e}$ | light that is swallowed, mol/(L s), and the constant of the end | @sec:turns-for-each-start |
| $t_\mathrm{wait}$ | waiting time, s | @sec:brakes |
| $\sigma$ | carriers that the starts give in one unit of time | @sec:a-chain-that-branches |
| $\varphi$ | branches minus ends for one carrier in one unit of time | @sec:a-chain-that-branches |
| $\beta$, $\omega$, $\tau$ | branches, ends at the wall and ends with a partner in the model | @sec:a-chain-that-branches |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. How can a product slow a reaction that does not run back? (@sec:the-wheel)
2. Where does the root of the bromine come from, and where the sum under the line? (@sec:the-steady-state-solves-it)
3. Four times the light: how much faster is the reaction, and how long are the chains? (@sec:turns-for-each-start)
4. Why is a trace enough to hold a chain, and why does it stop working all at once? (@sec:brakes)
5. Two chains have $\varphi$ = −0.1 and +0.1. When can you first tell them apart? (@sec:a-chain-that-branches)
6. What do the numbers of 1907 prove, and what do they leave open? (@sec:the-tables-of-1907)
