---
title: A Reaction that Shrinks
---

## Feldspar under pressure {#sec:gba-feldspar-under-pressure}

Squeeze a rock. Which mineral gives up first? A good guess is the one with the loosest frame. Feldspar is such a mineral. Its silicon and aluminium stand in an open frame of corners, with large ions in the holes. Garnet is packed tightly. Its calcium has eight oxygen neighbours and its aluminium has six (@fig:gba-three-views).

::: figure fig:gba-three-views {fig=e4-06-three-views-garnet width=1}
Garnet in three views: red grains in a grey rock, two kinds of seats in the crystal, and the reaction that makes it from feldspar.
:::

Take the calcium feldspar, anorthite. Under pressure it falls apart into three denser things:
$$ \ce{3CaAl2Si2O8 -> Ca3Al2Si3O12 + 2Al2SiO5 + SiO2}. $$ {#eq:gba-shrink}
Count the atoms: 3 calcium, 6 aluminium, 6 silicon and 24 oxygen on both sides. On the right stand the calcium garnet, which is called *grossular*, then two kyanite and one quartz. No gas and no water take part. That is a large advantage, because nobody has to guess how much water the rock once had.

Now lay the volumes side by side, for one mole of each.

| mineral | formula | cm³ for one mole | times |
| --- | --- | ---: | ---: |
| anorthite | $\ce{CaAl2Si2O8}$ | 100.79 | 3 |
| grossular | $\ce{Ca3Al2Si3O12}$ | 125.28 | 1 |
| kyanite | $\ce{Al2SiO5}$ | 44.15 | 2 |
| quartz | $\ce{SiO2}$ | 22.69 | 1 |

Table: The volumes at 25 °C and 1 bar [@robie1995].

::: figure fig:gba-three-become-four {fig=e4-06-three-become-four width=1}
The volumes of @eq:gba-shrink to scale. The same atoms take 236 cm³ after the reaction, and 302 before.
:::

Before: 302.37 cm³. After: 236.27 cm³. The atoms save 66.10 cm³, more than a fifth of the room. The mass is the same, so the density goes from 2.76 to 3.53 g/cm³. This is the pressure gauge that we were looking for. With $\Delta V = \qty{-66.10}{cm^3}$ each 0.1 GPa makes the right side cheaper by 6.6 kJ.

## The price at 1 bar {#sec:gba-price-at-one-bar}

At the surface the reaction does not run. Feldspar is the cheap side there. How much must pressure pay? For this we need the Gibbs energies at 650 °C, and tables give them in steps of 100 kelvins.

| mineral | 900 K | 1000 K | at 650 °C (923 K) |
| --- | ---: | ---: | ---: |
| anorthite | −3554.0 | −3478.1 | −3536.4 |
| grossular | −5553.0 | −5432.2 | −5525.0 |
| kyanite | −2139.9 | −2088.8 | −2128.1 |
| quartz | −747.7 | −730.2 | −743.6 |

Table: Gibbs energies of formation in kJ/mol [@robie1995]. The last column is on a straight line between the other two.

The sum for @eq:gba-shrink is products minus feldspar:
$$ \Delta G_T = -5525.0 + 2 \times (-2128.1) - 743.6 - 3 \times (-3536.4) = \qty{+84.4}{kJ}. $$
Without rounding on the way it is 84.46 kJ. It is positive, so nothing happens at 1 bar. You are looking at a small difference of numbers that are more than a hundred times larger. We shall pay for this later.

## Where the pressure has paid {#sec:gba-paid}

Pressure changes the Gibbs energy of the reaction by $P\,\Delta V$, if the volumes stay constant (@sec:gib-g-against-p). The recipes of the crystals add $RT \ln K$, where $K$ is built from the activities. In balance the sum is zero:
$$ \Delta G_T + P\,\Delta V + RT \ln K = 0. $$
Solve it for the pressure:
$$ \boxed{P = -\frac{\Delta G_T + RT \ln K}{\Delta V}} $$ {#eq:gba-line}
This is the working equation of the chapter. For $P$ take the pressure above 1 bar, which here is the same as the pressure. Energies in kJ over volumes in cm³ give GPa at once.

::: example ex:gba-pure-garnet (The line of the pure minerals)
Four pure minerals are in balance at 650 °C. What is the pressure? And how does it change with the temperature?

*Pure means* $K = 1$, so $\ln K = 0$. Each solid counts as one (@sec:ext-solids).

*At 650 °C* $P = 84.46/66.10 = \qty{1.28}{GPa}$.

*At two more temperatures* the tables give $\Delta G_T$ as 75.2 kJ at 577 °C and as 94.3 kJ at 727 °C. So the pressure is 1.14 GPa and 1.43 GPa.

*The slope.* From the first to the last it is 0.29 GPa for 150 °C, about 1.9 MPa for each kelvin. This agrees with $\Delta S/\Delta V = -127.0/(-66.10)$ from @fig:gba-entropy-and-volume. The two ways use different columns of the table, so the agreement is a real test.
:::

::: figure fig:gba-line-of-the-pure-minerals {fig=e4-06-line-of-the-pure-minerals width=1}
The line for pure minerals. Above it garnet, kyanite and quartz are the stable set, and below it anorthite is. A model from the tables of [@robie1995].
:::

::: check chk:gba-read-a-pressure
1. Read the pressure at 700 °C from @fig:gba-check-read-a-pressure.
2. A rock has pure anorthite, pure grossular, kyanite and quartz, all in balance. A thermometer gives 700 °C, but it may be wrong by 50 °C. How much can the pressure be wrong for this reason?
3. The rock now sinks and stays at 700 °C. Which minerals disappear?
:::

::: figure fig:gba-check-read-a-pressure {fig=e4-06-check-read-a-pressure width=1}
For the check above.
:::

There is one more thing to see on the line. Our rock on the mountain has garnet, kyanite, quartz *and* feldspar. If its minerals were pure, it would have been at 1.28 GPa. That is the pressure under 45 km of rock. But its garnet is red, and pure grossular is not. So something is still missing.
