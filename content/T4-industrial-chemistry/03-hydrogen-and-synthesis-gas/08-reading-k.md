---
title: Eight temperatures and one slope
---

**Not yet tested by a person.** A program computed the numbers of this lab, and no reader has drawn the lines yet.

## The question

You have two numbers of a reaction at 25 °C. How far can you go with them? As far as 1000 °C? And how wrong is it there?

Before you compute, guess: for reforming, the simple sum gives a constant at 850 °C that is (nearly right, three times too small, thirty times too small).

::: lab lab:rfm-reading-k (The slope that is a heat) {kind=activity materials=none}

You need a calculator with $\ln$ and $\mathrm{e}^x$, graph paper or a spreadsheet, and an hour. No substance is needed.

**The table.** All numbers hold for 25 °C and 1 bar, and all substances are gases [@wagman1968].

| Gas | $\Delta_\mathrm{f}H^\circ$, kJ/mol | $S^\circ$, J/(K mol) | $C_p^\circ$, J/(K mol) |
| --- | ---: | ---: | ---: |
| $\ce{H2}$ | 0 | 130.68 | 28.82 |
| $\ce{H2O}$ | −241.82 | 188.82 | 33.58 |
| $\ce{CO}$ | −110.52 | 197.67 | 29.12 |
| $\ce{CO2}$ | −393.51 | 213.74 | 37.11 |
| $\ce{CH4}$ | −74.81 | 186.26 | 35.31 |

**Part 1. The line.**

1. Compute $\Delta H^\circ$ and $\Delta S^\circ$ for reforming and for the shift: what comes out, less what goes in, each times its number in the equation.
2. From $\Delta G^\circ = -RT\ln K$ comes
$$ \ln K = -\frac{\Delta H^\circ}{R}\cdot\frac{1}{T} + \frac{\Delta S^\circ}{R} . $$ {#eq:rfm-straight-line}
Compute $\ln K$ of both reactions for 300, 400, 500, 600, 700, 800, 900 and 1000 °C. Take $T$ in kelvin and $R = 8.314$ J/(K mol).
3. Draw $\ln K$ upwards and $1000/T$ to the right. Lay a ruler along the points.
4. Read the slope between the first and the last point. Multiply it by $-R$. What do you get?
5. Where does each line cross zero? Turn this place back into a temperature.

**Part 2. The bend.**

6. Compute $\Delta C_p^\circ$ of both reactions from the last column.
7. Heat and entropy grow with the temperature when $\Delta C_p^\circ$ is not zero. If $\Delta C_p^\circ$ itself stays the same, this adds to $\ln K$ the amount
$$ \frac{\Delta C_p^\circ}{R}\left(\ln\frac{T}{T_0} - 1 + \frac{T_0}{T}\right) , \qquad T_0 = \qty{298.15}{K} . $$ {#eq:rfm-bend}
Add it to your sixteen numbers, and draw the new points in another colour.
8. Do steps 4 and 5 again with the new points.

:::

## Compare {#sec:rfm-k-compare}

Do your own drawing first.

| °C | $1000/T$ | reforming, line | with the bend | shift, line | with the bend |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 300 | 1.745 | −17.44 | −16.46 | 3.58 | 3.65 |
| 400 | 1.486 | −11.01 | −9.57 | 2.30 | 2.40 |
| 500 | 1.293 | −6.25 | −4.35 | 1.34 | 1.48 |
| 600 | 1.145 | −2.58 | −0.24 | 0.61 | 0.77 |
| 700 | 1.028 | 0.34 | 3.09 | 0.03 | 0.22 |
| 800 | 0.932 | 2.71 | 5.85 | −0.45 | −0.23 |
| 900 | 0.852 | 4.68 | 8.19 | −0.84 | −0.60 |
| 1000 | 0.785 | 6.34 | 10.19 | −1.17 | −0.90 |

**The slope is the heat.** For reforming it is $(-17.44 - 6.34)/(1.745 - 0.785) = -24.8$, in thousands of kelvin. Times $-8.314$ this is $+206$ kJ/mol. You have put a heat in and got it back. That proves nothing about methane, but it shows that your drawing is right. The other way round it is a tool: *whoever has measured $K$ at some temperatures gets the heat of the reaction for nothing, with a ruler.* In Chapter 4 you do this with numbers that people have measured.

**One line falls and one rises.** On this paper hot is on the left. Reforming, which takes heat, has a line that falls to the right. The shift gives heat, and its line rises to the right.

**The bend.** $\Delta C_p^\circ$ is $+46.7$ J/(K mol) for reforming and $+3.2$ for the shift. With it, the slope of reforming between the first and the last point gives 231 kJ/mol, and that is a kind of mean over the way. At 25 °C it is 206.1, and at 650 °C it is 235. For the shift hardly anything happens, −39 in place of −41.

**How wrong was the simple sum?** At 850 °C the line gives $\ln K = 3.74$, so $K = 42$. With the bend it is 7.07, so $K = 1171$, almost *thirty times* as much. And the bend goes too far. It takes $\Delta C_p^\circ$ as fixed, and that is not true. Hot methane and hot steam begin to swing, and they take up more and more heat, so the lead of the products melts away. For reforming $\Delta C_p^\circ$ is 46 J/(K mol) at 25 °C, 26 at 400 °C and only 7 at 850 °C. When a program follows this with measured heat capacities [@nistheats2026; @nistmethane2026; @nistcarbonmonoxide2026], it finds $K = 524$. All curves of this chapter are made in this way.

| At 850 °C and 25 bar, S/C = 3 | $K$ of reforming | methane that is left | $K = 1$ at |
| --- | ---: | ---: | ---: |
| the line, heat and entropy fixed | 42 | 47 percent | 687 °C |
| with the bend, $\Delta C_p^\circ$ fixed | 1171 | 13 percent | 607 °C |
| heat capacities that follow the temperature | 524 | 20 percent | 619 °C |

Is this much or little? It depends on the question. "Does this reaction need a fire?" All three answers say yes. "How much methane is left?" With the first number you would build the wrong plant, and with the second one you would promise too much. *A rough number is good for a direction and bad for a size.* And a correction is not yet the truth because it is a correction. Ask what it still leaves out.

**What is still missing.** At 25 bar gases are no longer ideal, and a real tube stops a little before it comes to rest. We have left both out. So our curves are models.

**If your numbers are far away.** $\ln K$ is a thousand times too small: the heat was in kJ and $R$ in J. All points lie on one steep curve: you took degrees Celsius for $T$. The shift has the wrong sign: you took "in, less out".
