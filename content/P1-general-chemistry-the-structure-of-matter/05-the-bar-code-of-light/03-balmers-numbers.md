---
title: Balmer's numbers
---

Here is a puzzle that stood open for years. Hydrogen is the lightest atom, with one electron. Its four lines have been measured to five digits, and @fig:lin-four-lines has the numbers. Is there a rule in them, or are they four accidents?

::: figure fig:lin-four-lines {fig=p1-05-four-lines width=1}
The four numbers and the distances between them, in nanometres. If there is a fifth line, where would you look for it?
:::

The distances become smaller: 170, then 52, then 24. That looks like a rule, but it does not tell the next number. Take some minutes with a calculator before you read on. Divide the numbers by each other.

## A game with fractions {#sec:lin-a-game-with-fractions}

The first division gives a surprise: 656.28/486.13 = 1.3500. The third one gives another: 656.28/410.17 = 1.6000. Accidents do not end in zeros. The wavelengths are related by fractions of small whole numbers, as the notes of a string are.

In 1885 Johann Balmer looked for one length from which all four come by such fractions, and he found it. In the numbers that Anders Ångström had measured, the length was 364.56 nm [@balmer1885]. @fig:lin-balmer-puzzle has his fractions.

::: figure fig:lin-balmer-puzzle {fig=p1-05-balmer-puzzle width=1}
The numbers on Balmer's desk. 364.56 nm times the fraction gives each measured wavelength to within 0.01 nm. The boxes are for you: write the second and the fourth fraction with larger numbers, so that the row becomes regular.
:::

Look at 9/5 and 25/21. Above stand squares, $3^2$ and $5^2$. Below stands a number that is less by 4. Then the second fraction should have $4^2 = 16$ above and 12 below, and it has: 16/12 is 4/3. The last one should be 36/32, and that is 9/8. So the row is
$$ \frac{9}{5}, \quad \frac{16}{12}, \quad \frac{25}{21}, \quad \frac{36}{32}, \qquad\text{or}\qquad \frac{n^2}{n^2 - 4} \ \text{ with } n = 3, 4, 5, 6. $$

::: example ex:lin-balmer (The rule with the numbers of today)
The best length for the four numbers in @fig:lin-four-lines is 364.60 nm. Test the rule.

| $n$ | fraction | rule, nm | measured, nm |
|---|---|---|---|
| 3 | 9/5 | 656.28 | 656.28 |
| 4 | 16/12 | 486.13 | 486.13 |
| 5 | 25/21 | 434.05 | 434.05 |
| 6 | 36/32 | 410.18 | 410.17 |

One length and one whole number for each line give twenty digits. That is not an accident.
:::

Four lines made the rule, so four lines cannot test it. The test is a fifth one.

::: experiment xp:lin-fifth-line (The line that he did not know)
For $n = 7$ the fraction is 49/45, and Balmer computed 396.97 nm. He knew of no such line. He told his number to a professor named Hagenbach, who had news for him. Hermann Vogel and William Huggins had measured more lines of hydrogen, in the violet and in the ultraviolet, and Huggins had found his in the light of white stars. One line of Vogel stood at 396.9 nm. Others fitted the numbers 8, 9, 10 and 11 [@balmer1885].
:::

The wavelength measured today for $n = 7$ is 397.01 nm [@sansonetti2005].

## Turn the formula over {#sec:lin-turn-the-formula-over}

The formula works, but it hides its meaning. Turn it over. Write $\lambda_\infty$ for the length that Balmer found; the reason for this name comes soon. Then
$$ \frac{1}{\lambda} = \frac{1}{\lambda_\infty}\cdot\frac{n^2-4}{n^2} = \frac{4}{\lambda_\infty}\left(\frac{1}{4} - \frac{1}{n^2}\right). $$ {#eq:lin-turned}

The fraction has become a difference, with one term for the number 4, which is $2^2$, and one term for $n^2$. @fig:lin-balmer-straight tests it with a graph. If you plot $1/\lambda$ against $1/n^2$, the points must lie on a straight line.

::: figure fig:lin-balmer-straight {fig=p1-05-balmer-straight width=0.85}
Seven measured lines of hydrogen, from $n = 3$ to 9, with the wavelengths in empty space, in micrometres. The line through them falls by 10.97 for each 1 on the axis below. It starts at 2.742, and four times this is again 10.97.
:::

You read the same number from the slope and from the start of the line. This number, $4/\lambda_\infty$, is the [Rydberg constant]{.idx} of hydrogen, $R_\mathrm{H} = \qty{1.09678e7}{1/m}$. It carries the name of Johannes Rydberg. Use it with wavelengths in empty space. The table above has wavelengths in air, and they are shorter by three parts in ten thousand.

What happens for large $n$? The term $1/n^2$ goes to zero, and the lines come closer and closer to $1/\lambda = R_\mathrm{H}/4$. In air this is 364.6 nm, the length with which Balmer started. It is the line for a number without end, and so we wrote $\lambda_\infty$. @fig:lin-crowd-at-the-limit shows the crowd. There are 44 lines between 365 and 370 nm. Between 365 nm and the end there is no last one, and beyond the end there is none.

::: figure fig:lin-crowd-at-the-limit {fig=p1-05-crowd-at-the-limit width=1}
The lines up to $n = 30$, computed. Below, the ultraviolet end is stretched nine times. The lilac lines are ultraviolet, or so close to it that an eye hardly sees them.
:::

## Why the number two? {#sec:lin-why-two}

The rule has a 2 in it that never moves. Balmer asked at once whether another number could stand in its place. Put $n_1$ for the 2 and $n_2$ for $n$:

::: law law:lin-rydberg (The lines of hydrogen) {evidence=xp:lin-fifth-line lean="none: an empirical law"}
The lines of atomic hydrogen in the ultraviolet, the visible and the infrared have the wavelengths in empty space
$$ \frac{1}{\lambda} = R_\mathrm{H}\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right), $$ {#eq:lin-rydberg}
where $n_1$ and $n_2$ are whole numbers and $n_2$ is larger than $n_1$.
:::

With $n_1 = 1$ the formula foretells lines that no one had seen in 1885.

::: example ex:lin-lyman (A line that no eye sees)
Take the smallest numbers, $n_1 = 1$ and $n_2 = 2$. Then
$$ \frac{1}{\lambda} = \qty{1.09678e7}{1/m} \times \left(1 - \frac{1}{4}\right) = \qty{8.2258e6}{1/m}, $$
and the wavelength is 121.57 nm. One packet has 1239.84/121.57 = 10.20 eV, more than five times the packet of the red line. No eye sees this light, and air does not let it through, so the lamp and the grating have to stand in a vacuum. The measured value is 121.567 nm [@sansonetti2005].
:::

All the lines with $n_1 = 1$ lie in the ultraviolet. Theodore Lyman found them, and they are called the [Lyman series]{.idx}. The lines with $n_1 = 3$ lie in the infrared. Friedrich Paschen found them in 1908 [@millikan1917, pp. 206 and 207]. @fig:lin-three-series has the three groups on one scale.

::: figure fig:lin-three-series {fig=p1-05-three-series width=1}
Three series of hydrogen, computed for empty space. The number beside each name is $n_1$. Each series crowds toward an end of its own, at 91.2, 364.7 and 820.6 nm. The lines that you see belong to one series only by chance: that is where our eyes work.
:::

How far does the rule reach? It holds for the hydrogen *atom*, from the ultraviolet through the visible to the infrared. (One famous radio line of hydrogen, at 21 cm, has another cause, and the formula does not give it.) It does not hold for the hydrogen molecule, which has thousands of other lines. It does not hold for helium, sodium or any other neutral atom. Something about one electron and one nucleus makes it simple.

A formula is not yet a reason. But look at its shape. Each line is a difference of two terms, and each term has one whole number in it. And you know from @sec:light-comes-in-packets what $1/\lambda$ is. It is an energy, apart from the factor $hc$. What has an energy with a whole number in it, and gives away a difference?

::: check chk:balmers-numbers
1. Compute the line with $n = 8$ from 364.60 nm. Can you see it?
2. Which numbers $n_1$ and $n_2$ give the longest wavelength of the Paschen series? Compute it.
3. The line $n_1 = 1$, $n_2 = 4$ has the wavelength 97.25 nm. Is there a line of hydrogen between 97.25 and 102.57 nm? Use the formula, not the figure.
4. Balmer's formula fitted four lines to 0.01 nm. Why was the fifth line a better test than these four together?
:::
