---
title: Take the formula away
---

**A lab on paper.** You need nine numbers, a calculator and squared paper. A program took the numbers from the answers of a database, without typing. No person has compared them with its pages yet.

## The question

@eq:hli-row is a formula with one fraction in it, $\tfrac5{16}$. Does the table know this fraction, too, if we do not tell it? And what is left when you take the formula away?

::: lab lab:hli-one-family (One formula for nine prices) {kind=data data=helium-like-ions}

All the work here is with numbers. The price of the first electron, in eV [@kramida2024]:

| Ion | He | Li⁺ | Be²⁺ | B³⁺ | C⁴⁺ | N⁵⁺ | O⁶⁺ | Ne⁸⁺ | Ca¹⁸⁺ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $Z$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 20 |
| $I$ | 24.587 | 75.640 | 153.896 | 259.374 | 392.091 | 552.067 | 739.327 | 1195.808 | 5128.858 |

Only the price of helium is measured. The other eight come from a complete theory.

**Your work.**

1. **Make it a line.** For one electron the price is $13.6057\ \mathrm{eV} \times Z^2$. So take the root, $\sqrt{I/13.6057\ \mathrm{eV}}$, and draw it against $Z$.
2. **Read the line.** Find its slope between Li⁺ and O⁶⁺. Where does it cut the axis of $Z$?
3. **Take the formula away.** Compute $\left[\left(Z - \tfrac5{16}\right)^2 - \tfrac12Z^2\right] \times 27.21138$ eV for each ion, and subtract it from the table.
4. **Draw the rest.** Put it against $Z$. Where is it flat, and where does it leave the flat part?
5. **Take the one electron as a witness.** The prices of the *second* electron are 54.418 (He⁺), 122.454 (Li²⁺), 489.993 (C⁵⁺), 871.410 (O⁷⁺), 1362.199 (Ne⁹⁺) and 5469.864 eV (Ca¹⁹⁺). Subtract $13.6057\ \mathrm{eV} \times Z^2$ from them. There is no partner here. What is this rest?
6. **A second look.** What does the formula say for $Z = 1$?

:::

::: figure fig:hli-data-lab-roots {fig=q1-08-data-lab-roots width=0.9}
The first step of the lab. The root of the price against the charge of the nucleus, for the nine ions. The dashed line is the same for one electron without a partner.
:::

## Compare

Do your own work first. These are our numbers.

- **The roots.** 1.344, 2.358, 3.363, 4.366, 5.368, 6.370, 7.372, 9.375 and 19.416.
- **The line.** The slope between Li⁺ and O⁶⁺ is 1.003. The line cuts the axis near $Z = 0.65$. So the first electron costs about as much as in an atom with one electron and with 0.63 to 0.65 of a proton less.
- **Is that $\tfrac5{16}$?** It is twice as much, $\tfrac58 = 0.625$. For large $Z$ @eq:hli-row is close to $\tfrac12\left(Z - \tfrac58\right)^2$: multiply both out, and the first two terms agree. So the table knows the fraction. It shows it doubled, because the push belongs to the pair. In the size each electron has half of it, and the electron that leaves takes the whole push with it (@sec:hli-not-the-nucleus).
- **The rest.** 1.52, 1.55, 1.58, 1.61, 1.67, 1.78, 1.96, 2.65 and 24.07 eV.
- **The witness.** −0.005, 0.003, 0.19, 0.65, 1.63 and 27.6 eV. The first number is below zero, because the nucleus of helium moves a little.
- **The second look.** −0.74 eV. By the formula H⁻ does not hold its second electron. With a rest of 1.52 eV it does.

**What the data say.** The rest has two parts. One is there from the start and hardly changes, about 1.5 eV. The witness does not have it, so it needs *two* electrons: it is what they gain by the better form of the cloud and by avoiding each other. The other part is nothing at first and grows much faster than $Z^2$. The witness has it, too, so it needs only *one* electron, a fast one. It is relativity.

**What stays.** At calcium the witness misses 27.6 eV and the pair 24.1 eV. If you subtract the one from the other, minus 3.5 eV are left and not plus 1.5. So the two parts do not add up. With a partner the first electron is a little slower, and the partner speeds up when it stays behind by itself. Nine numbers cannot tell more.

**The question at the end.** Eight of the nine numbers are not measured. They come from a theory that is far better than ours. Which conclusions of this lab would still hold if you had only the one measured number? And which measurement would you ask for first?
