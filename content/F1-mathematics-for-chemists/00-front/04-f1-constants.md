---
title: Constants and notation
---

Mathematics has one more difficulty that has nothing to do with thinking: you must know how the writer writes. This page says how we do it. Look here when a symbol puzzles you, and in @sec:f1-symbols for the whole list of letters.

## The constants

This volume needs only a few constants of nature. Since 2019 most of them have exact values, because the units are defined with them. The values are those of CODATA 2022 [@codata2022].

| Constant | Symbol and value |
| --- | --- |
| Avogadro constant | $N_\mathrm{A} = \const[6]{N_A}$ |
| gas constant | $R = \const[6]{R}$ |
| Boltzmann constant | $k_\mathrm{B} = \const[6]{k_B}$ |
| Faraday constant | $F = \const[6]{F}$ |
| speed of light | $c = \const[6]{c}$ |

Three numbers have no unit and turn up again and again:

| Number | Value | Where it comes from |
| --- | --- | --- |
| $\mathrm{e}$ | 2.718282 | growth in ever smaller steps (@sec:the-number-e) |
| $\ln 2$ | 0.693147 | each half-life @eq:lgs-half-life |
| $\ln 10$ | 2.302585 | from one logarithm to the other @eq:lgs-change |

A calculation in the text takes all digits and rounds once, at the end. If your last digit differs from ours by one, you have probably rounded on the way. Nothing is wrong with your mathematics.

## How we write things

| You see | You say | You meet it in |
| ----------------- | ---------------------------------------- | -------- |
| $[\mathrm{A}]$ | the concentration of A, in mol/L | Chapter 2 |
| $[\mathrm{A}]_0$ | the concentration of A at the start | Chapter 7 |
| $t/\mathrm{s}$ | the time, divided by one second: a pure number | Chapter 1 |
| $x \approx y$ | $x$ is about $y$ | Chapter 1 |
| $x \propto y$ | $x$ goes with $y$: twice the one, twice the other | Chapter 11 |
| $\Delta c$ | the change of $c$, end minus start | Chapter 1 |
| $\mathrm{d}c/\mathrm{d}t$ | the slope of $c$ against $t$ at one moment | Chapter 4 |
| $\displaystyle\int_a^b f\,\mathrm{d}x$ | the area under $f$ from $a$ to $b$ | Chapter 5 |
| $(\partial p/\partial T)_V$ | the slope of $p$ against $T$ while $V$ is held | Chapter 6 |
| $\sum_i x_i$ | the sum of all the $x$ | Chapter 2 |
| $\bar{x}$ | the mean of the $x$ | Chapter 2 |
| $\mathbf{a}$ | an arrow with a length and a direction, a vector | Chapter 8 |
| $\mathbf{a}\cdot\mathbf{b}$ | the scalar product of two arrows, a number | Chapter 8 |
| $N!$ | $1 \times 2 \times 3$ and so on, up to $N$ | Chapter 11 |

**Leaning and upright.** A letter that leans stands for a quantity, such as the mass $m$. An upright letter is a unit or a name: m is the metre. So $m = \qty{5}{g}$ and a length of 5 m have nothing in common but the letter.

**Two logarithms.** We write $\log_{10}$ for the logarithm with base ten and $\ln$ for the one with base e. Other books write "log" and mean one or the other. On a calculator the button "log" is nearly always base ten. When you are not sure, type 100: the button that shows 2 is base ten.

**A logarithm eats only pure numbers.** The pH is minus the logarithm of a concentration *divided by* 1 mol/L @eq:lgs-ph. When a formula has $\ln k$ in it, we mean the number of $k$ in the unit that the text names.

**Where the unit stands.** At the axis of a figure you read $t$ (min). At the head of a column you may also find $t/\mathrm{min}$, or "Time, min". All three mean the same thing: the numbers are minutes.
