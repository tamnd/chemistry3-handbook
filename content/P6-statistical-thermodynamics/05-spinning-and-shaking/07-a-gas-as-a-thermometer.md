---
title: A gas as a thermometer
---

This chapter has no lab for your kitchen. A gas cannot be heated and weighed at a kitchen table with a result that means something: the vessel takes more heat than the gas in it. But light can count the molecules on each level, and from the counts you can read a temperature. Nobody has to put a thermometer into the gas.

When a CO molecule goes over to the next faster turn, it takes in light. The wavelengths here lie between 2.6 and 0.2 mm. For each level $J$ there is one line, on which a molecule goes from $J$ to $J+1$. A line is strong when many molecules sit on its lower level. In the dark clouds between the stars this is how one reads how cold they are.

::: lab lab:stp-carbon-monoxide-thermometer (Read a temperature from twelve lines) {kind=data data=P6/co-line-strengths}

All the work is with numbers. The table is from a catalog of lines [@jplco2026]. Nobody measured these strengths. They were *computed* for 300 K. So you know the answer before you begin, and you do not test the thermometer. You learn to read it. Keep the 300 K in mind, for the end has a surprise.

| $J$ | $\log_{10}$ of the strength | $J$ | $\log_{10}$ of the strength |
| ---: | ------: | ---: | ------: |
| 0 | −5.0105 | 6 | −2.6716 |
| 1 | −4.1197 | 7 | −2.5590 |
| 2 | −3.6118 | 8 | −2.4751 |
| 3 | −3.2657 | 9 | −2.4156 |
| 4 | −3.0118 | 10 | −2.3773 |
| 5 | −2.8193 | 11 | −2.3581 |

The strength of a line has more in it than the number of molecules. The catalog explains the parts [@pickett2003]:

- *The light.* A line from $J$ to $J+1$ has the packet $2(J+1)\,k\theta_\mathrm{r}$. A larger packet takes more energy out of the beam. This gives a factor $J+1$.
- *The grip.* Light can lift a molecule from each of the $2J+1$ states of its level, but not from each with the same ease. Added up, a stiff molecule gives a second factor $J+1$.
- *Both ways.* Light also pushes molecules from $J+1$ down to $J$, and gives energy back. What counts is the difference of the two shares. While the packet is small compared with $kT$ this gives a third factor $J+1$.

What is left is the factor of Boltzmann, for an energy between the two levels. That energy is $(J+1)^2\,k\theta_\mathrm{r}$. So the strength is a fixed number times
$$ (J+1)^3\;\mathrm{e}^{-(J+1)^2\,\theta_\mathrm{r}/T}. $$ {#eq:stp-line-strength}

1. *Take the light out.* For each line compute $y = \log_{10}(\text{strength}) - 3\log_{10}(J+1)$.
2. *Draw.* Plot $y$ against $(J+1)^2$ on squared paper. Which form has the line?
3. *Read the slope* from the first point and the last one.
4. *Find the temperature.* The slope is $-0.4343\,\theta_\mathrm{r}/T$, with $\theta_\mathrm{r} = 2.766$ K. (The number 0.4343 is $\log_{10}\mathrm{e}$.)
5. *Compare* with the 300 K for which the table was made.
6. *Find the fault.* Look at the three parts of the light again. In which of them stands a condition that a true molecule may not keep?

:::

Finish your own work before you read on. @fig:stp-lines has the points.

::: figure fig:stp-lines {fig=p6-05-line-strengths-of-co width=1}
The strengths of the twelve lines after the light is taken out, against $(J+1)^2$. The line goes through the first and the last point. The numbers are from the catalog [@jplco2026] and were computed for 300 K.
:::

| $J$ | $(J+1)^2$ | $y$ | $J$ | $(J+1)^2$ | $y$ |
| ---: | ---: | ------: | ---: | ---: | ------: |
| 0 | 1 | −5.0105 | 6 | 49 | −5.2069 |
| 1 | 4 | −5.0228 | 7 | 64 | −5.2683 |
| 2 | 9 | −5.0432 | 8 | 81 | −5.3378 |
| 3 | 16 | −5.0719 | 9 | 100 | −5.4156 |
| 4 | 25 | −5.1087 | 10 | 121 | −5.5015 |
| 5 | 36 | −5.1538 | 11 | 144 | −5.5956 |

Table: The strengths without the light.

**The line.** The points lie on a straight line so well that you see no bend. The slope is $(-5.5956 + 5.0105)/143 = -0.004092$, and
$$ T = \frac{\qty{0.4343}{}\times\qty{2.766}{K}}{\qty{0.004092}{}} = \qty{293.6}{K}. $$

**The surprise.** It should be 300 K, and it is six degrees less. The line is straight, the arithmetic is right, and the answer is wrong by 2 %. *A straight line is no proof that you took out the right factors.*

**The fault.** It sits in the grip, in the words "for a stiff molecule". The page of the catalog says that its strengths have a correction for a molecule that is stretched when it turns fast. We went back from the 300 K and found what the correction does. The light grips a CO molecule with $J = 11$ by 2.9 % less than one with $J = 0$. In the drawing this looks just like a gas that is a little colder.

**What an astronomer does.** She takes the grip from the catalog and not from our short rule. Then the strengths of a cloud give its temperature. It would not help her to use only the first lines. The fault grows with $(J+1)^2$, just as the exponent does, so it hides in each piece of the slope. Try it: the lines $J$ = 0 and $J$ = 2 give 293.9 K.

## The sum at seven temperatures {#sec:stp-lab-sums}

The same page prints the sum of the turning states of CO, computed term by term. Compare it with a short formula that has the third of a state in it.

| $T$ in K | 300 | 225 | 150 | 75 | 37.5 | 18.75 | 9.375 |
| ---------------------- | ------: | ------: | ------: | ------: | ------: | ------: | ------: |
| catalog | 108.865 | 81.718 | 54.581 | 27.455 | 13.897 | 7.122 | 3.744 |
| $T/\theta_\mathrm{r}$ | 108.460 | 81.345 | 54.230 | 27.115 | 13.557 | 6.779 | 3.389 |
| $T/\theta_\mathrm{r} + \tfrac13$ | 108.793 | 81.678 | 54.563 | 27.448 | 13.891 | 7.112 | 3.723 |

Table: The sum over the turning levels of CO. The first line is from [@jplco2026].

Two things are to be seen. In the cold the third of a state is a good friend: at 9.4 K it makes an error of 9 % into one of 0.6 %. In the warm end the catalog is higher than our sum by 0.07 %. There the molecule is stretched again. Its high levels lie a little lower than $J(J+1)$ says, so a few more of them are open. The same small fault of the stiff molecule shows in the lines and in the sum.
