---
title: Atoms with one electron left
---

**A lab on paper.** You need the table below and a calculator, or a spreadsheet. All wavelengths are from one database, and a program copied them. No person has compared the table with the database yet.

## The question {#sec:col-data-question}

Take all electrons but one away from an atom of argon. What is left is a hydrogen atom with a nucleus of the charge 18. Our law says that its energies are $18^2 = 324$ times those of hydrogen. Is this right? And if it is a little wrong, can you find out *how* it goes wrong from the numbers themselves?

::: lab lab:col-one-electron-left (Divide by the square) {kind=data data=one-electron-ions}

The table has the light that an electron sends out when it falls from the second level to the first. The wavelengths are measured [@kramida2024]. A number in brackets is the uncertainty of the last digit. Where it is missing, the database gives none, and you should not trust the last digit fully.

| Ion | $Z$ | $\lambda$, nm | your $E$, eV | your $E/Z^2$, eV |
| --- | ---: | ---: | --- | --- |
| $\ce{H}$ | 1 | 121.5670(2) | | |
| $\ce{Li^2+}$ | 3 | 13.50 | | |
| $\ce{Be^3+}$ | 4 | 7.593 | | |
| $\ce{B^4+}$ | 5 | 4.859(6) | | |
| $\ce{Na^10+}$ | 11 | 1.0027(3) | | |
| $\ce{Mg^11+}$ | 12 | 0.84201 | | |
| $\ce{Al^12+}$ | 13 | 0.71709 | | |
| $\ce{Ar^17+}$ | 18 | 0.373111(2) | | |

From sodium on there are two lines close together. The table has the stronger one.

**Your work.**

1. **Energies.** Turn each wavelength into an energy with $E = \qty{1239.842}{eV.nm}/\lambda$.
2. **Divide.** Compute $E/Z^2$. What should come out if @law:col-scaling holds for ever?
3. **Look at the digits.** How far can the last digit of $\lambda$ move $E/Z^2$ for $\ce{Li^2+}$ and for argon? Which of your numbers differ by more than that?
4. **Draw.** Plot $E/Z^2$ against $Z^2$, with the axis upward from 10.19 to 10.27 eV. Is it flat? Is it a line?
5. **The rise.** By how much, in percent, does argon lie above hydrogen? Compare this with $(v/c)^2$ from @eq:col-speed.
6. **Predict.** Sulfur has $Z$ = 16 and is not in the table. Draw your line by eye or fit it. Which wavelength does $\ce{S^15+}$ have? Write the number down before you go on.

:::

## Compare {#sec:col-data-compare}

Do your own work first. These are our numbers.

| Ion | $E$, eV | $E/Z^2$, eV |
| --- | ---: | ---: |
| $\ce{H}$ | 10.199 | 10.199 |
| $\ce{Li^2+}$ | 91.84 | 10.204 |
| $\ce{Be^3+}$ | 163.29 | 10.205 |
| $\ce{B^4+}$ | 255.16 | 10.207 |
| $\ce{Na^10+}$ | 1236.5 | 10.219 |
| $\ce{Mg^11+}$ | 1472.5 | 10.226 |
| $\ce{Al^12+}$ | 1729.0 | 10.231 |
| $\ce{Ar^17+}$ | 3323.0 | 10.256 |

- **Flat or not.** From $Z^2 = 1$ to $Z^2 = 324$ the energy grows from 10 to 3323 eV, and the ratio moves by half a percent. As a first answer the law is excellent. But the rise is real. For argon the uncertainty of the wavelength moves the ratio by less than 0.0001 eV, and the rise is 0.057 eV.
- **The line.** A fit gives $E/Z^2 = 10.2013 + 1.68 \times 10^{-4}\,Z^2$ (@fig:col-lab-line). A small part of the first steps, up to about 0.005 eV, is the reduced mass: a nucleus of lithium is heavier than a proton and moves less.
- **The rise.** Argon lies 0.56 percent above hydrogen, and $(v/c)^2 = (18/137)^2$ is 1.73 percent. So the rise is about a third of $(v/c)^2$. The complete theory gives $\tfrac{5}{16}$ of it for this step, or 0.54 percent, and the reduced mass adds a few hundredths of a percent.
- **Sulfur.** The line gives $E = 10.2444 \times 256 = 2622.6$ eV and 0.47276 nm. The database has a measured line at 0.47276(4) nm. Without the rise you would have said 0.4749 nm, which is wrong by fifty times the uncertainty.

::: figure fig:col-lab-line {fig=q1-01-lab-line-of-ions width=0.85}
The energies divided by $Z^2$ against $Z^2$, with the line of the fit. The open point is sulfur. It was not used for the line.
:::

::: pitfall pit:col-computed-values (Measured or computed?)
The database also has the energy that takes the last electron away from each of these ions: 4426.224 eV for argon, with seven good digits. Would this not be a better test? No. These values stand in parentheses there, and this means that somebody computed them. They come from the theory that you want to test. So always ask first if a number in a table was read from an instrument.
:::

**What the data rule out.** That energies go exactly as $Z^2$. The formula $p^2/(2m)$ is at its limit, and you have seen it.

**What they cannot tell.** *Why* the ratio rises. The numbers say only that it goes with $Z^2$, like the square of the speed. This is a good hint, and no proof.
